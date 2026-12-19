"""Audit en lecture seule du SVG édité et de l'instantané OCEAN courant."""
from pathlib import Path
from collections import defaultdict, Counter
import json,csv,math,hashlib,unicodedata,re,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely.strtree import STRtree
from shapely import make_valid

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN';out.mkdir(exist_ok=True)
svg=base/'pavillon-noir-reference-fluviale.svg';gridfile=base/'diagnostic-reseau-courant.json'
d=json.loads(gridfile.read_text(encoding='utf-8'));root=ET.parse(svg).getroot()
parents={c:p for p in root.iter() for c in p}
hashes={str(p.relative_to(repo.parent)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [svg,repo/'js/ocean-hex-grid.js',repo/'js/zones-data.js',repo/'tools/fluvial-research/correspondance-courseids-svg-ocean.json']}
identity_config=json.loads((repo/'tools/fluvial-research/correspondance-courseids-svg-ocean.json').read_text(encoding='utf-8'))
aliases=identity_config['aliases']
planfile=repo/'tools/fluvial-research/corrections-donnees-ocean.json'
plan=json.loads(planfile.read_text(encoding='utf-8'))
hashes[str(planfile.relative_to(repo.parent))]=hashlib.sha256(planfile.read_bytes()).hexdigest()

def canonical(k):
 # Une ancienne identité composite ne devient pas arbitrairement son principal.
 return k if d['courses'].get(k,{}).get('identityMigrationPending') else aliases.get(k,k)

def current_name(v):return d['courses'].get(v.get('courseId'),{}).get('riverId') or v.get('riverId','')
def norm(v):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',v).encode('ascii','ignore').decode().lower())
def polys(g):
 if g.geom_type=='Polygon':return [g]
 return [p for c in getattr(g,'geoms',[]) for p in polys(c)]
maskparts=[]
for v in d['bounds'].values():
 z=v['zone'];maskparts.extend(polys(make_valid(Polygon(z['exterior'],z.get('holes',[])))))
mask=unary_union(maskparts)
keys=list(d['cells']);radius=d['radius']
hexes=[Polygon([(d['cells'][k]['x']+radius*math.cos(math.radians(30+i*60)),d['cells'][k]['y']+radius*math.sin(math.radians(30+i*60))) for i in range(6)]) for k in keys]
tree=STRtree(hexes);keygeom=dict(zip(keys,hexes))
def cells(g,area=False):
 return sorted(keys[int(i)] for i in tree.query(g,predicate='intersects') if (g.intersection(hexes[int(i)]).area>1e-6 if area else g.intersection(hexes[int(i)]).length>1e-6))
objects=[];groups=defaultdict(list);issues=[];exact_curves={}
def issue(kind,course='',svgid='',cell='',detail=''):
 row={'type':kind,'courseId':course,'svgId':svgid,'cellule':cell,'detail':detail}
 if kind.startswith(('embouchure_','connexion_')) and course in plan['correctionsNomenclature']:
  row.update({'nature':'correction-donnees-ocean-nomenclature','noteUtilisateur':plan['correctionsNomenclature'][course]})
 issues.append(row)
for e in root.iter():
 if not e.get('data-course-id') or not e.tag.endswith(('}path','}polygon')):continue
 cid=e.get('data-course-id');surface=e.get('data-navigation-geometry')=='surface'
 ancestor=e
 while ancestor is not None:
  if ancestor.get('transform'):raise ValueError('Transformation non prise en charge : '+e.get('id'))
  ancestor=parents.get(ancestor)
 if e.tag.endswith('}path'):
  curve=parse_path(e.get('d'));parts=[]
  for sub in curve.continuous_subpaths():
   pts=[]
   for seg in sub:
    n=max(2,math.ceil(seg.length()/0.5));pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
   pts.append((sub.end.real,sub.end.imag));parts.append(Polygon(pts) if surface else LineString(pts))
  raw=unary_union([make_valid(p) for p in parts]);end=Point(curve.end.real,curve.end.imag) if not surface else None
 else:
  nums=[float(x) for x in e.get('points').replace(',',' ').split()];raw=make_valid(Polygon(list(zip(nums[::2],nums[1::2]))));end=None
 effective=raw.intersection(mask) if surface else raw
 rec={'svgId':e.get('id'),'courseId':cid,'nom':e.get('data-river-name') or e.get('data-feature-name') or e.get('{http://www.inkscape.org/namespaces/inkscape}label',''),'geometrie':'surface' if surface else 'axe','statut':e.get('data-status',''),'direction':e.get('data-direction',''),'watercourseId':e.get('data-watercourse-id',''),'legacyCourseId':e.get('data-legacy-course-id',''),'sourceId':e.get('data-source-id',''),'cellulesGeometriques':cells(effective,surface),'cellulesBrutes':cells(raw,surface),'longueurPx':round(raw.length,3) if not surface else None,'aireBrutePx2':round(raw.area,3) if surface else None,'airePraticablePx2':round(effective.area,3) if surface else None,'longueurHorsMasquePx':round(raw.difference(mask).length,3) if not surface else None,'reparationTopologiqueAnalyse':not all(p.is_valid for p in parts) if e.tag.endswith('}path') else False,'_geom':effective,'_raw':raw,'_end':end}
 objects.append(rec);groups[cid].append(rec)
 if not surface:
  exact_curves[e.get('id')]=curve;rec['_start']=Point(curve.start.real,curve.start.imag)
 rec['declarationsConnexions']={side:{key[len('data-'+side+'-connection-'):]:value for key,value in e.attrib.items() if key.startswith('data-'+side+'-connection-')} for side in ['start','end']}
 if surface and effective.area<1e-6:issue('surface_sans_espace_praticable',cid,e.get('id'))
 if not surface and raw.difference(mask).length>0.5:issue('axe_partiellement_hors_masque',cid,e.get('id'),detail=str(rec['longueurHorsMasquePx'])+' px ; diagnostic, ne pas déformer automatiquement')
 for k in ['data-end-connection-course','data-start-connection-course','data-origin-course-id']:
  if e.get(k):rec.setdefault('referencesSVG',{})[k]=e.get(k)
actual={cid:unary_union([o['_geom'] for o in obs]) for cid,obs in groups.items()}
assigned=defaultdict(set);rawassigned=defaultdict(set);names=defaultdict(set)
for key,c in d['cells'].items():
 for v in c.get('fluvialCurrents',[]):
  old=v.get('courseId')
  if not old:
   issue('courant_sans_courseId',cell=key,detail=v.get('riverId',''));continue
  rawassigned[old].add(key);assigned[canonical(old)].add(key);names[canonical(old)].add(current_name(v))
  if d['courses'].get(old,{}).get('identityMigrationPending'):issue('identite_courant_a_repartir',old,cell=key,detail='Ancien groupe composite conservé ; réconciliation sectorielle nécessaire.')
registry=defaultdict(list)
for cid,meta in d['courses'].items():registry[canonical(cid)].append((cid,meta))
allgeom=unary_union(list(actual.values()))
cell_rows=[]
for key,c in d['cells'].items():
 currents=c.get('fluvialCurrents',[])
 natures=set(c.get('naturesNav',[]))|{c.get('natureNav','')}
 if not currents and 'fluviale' not in natures:continue
 hit=allgeom.intersection(keygeom[key]);has_trace=hit.length>1e-6 or hit.area>1e-6
 touched_ids=sorted(cid for cid,g in actual.items() if g.intersects(keygeom[key]) and (g.intersection(keygeom[key]).length>1e-6 or g.intersection(keygeom[key]).area>1e-6))
 if not has_trace:issue('cellule_fluviale_sans_aucun_trace',cell=key,detail='; '.join(sorted({v.get('courseId','') for v in currents})))
 if not currents:issue('cellule_fluviale_sans_courant_nominatif',cell=key,detail='; '.join(touched_ids))
 cell_rows.append({'cellule':key,'courseIdsCourants':'; '.join(sorted({v.get('courseId','') for v in currents})),'nomsCourants':'; '.join(sorted({current_name(v) for v in currents})),'courseIdsSVG':'; '.join(touched_ids),'geometriePresente':has_trace,'natureFluvialeSansCourantNominatif':not currents})
course_rows=[]
for cid in sorted(set(groups)|set(registry)|set(assigned)):
 obs=groups.get(cid,[]);g=actual.get(cid);reg=registry.get(cid,[]);decl=assigned[cid]
 touched=set(k for o in obs for k in o['cellulesGeometriques']);missing=sorted(decl-touched);extra=sorted(touched-decl)
 for k in missing:
  other=allgeom.intersection(keygeom[k]);issue('cellule_du_cours_sans_geometrie_correspondante',cid,cell=k,detail='Autre géométrie présente' if not other.is_empty else 'Aucune géométrie fluviale présente')
 for k in extra:issue('geometrie_dans_cellule_sans_courant_du_cours',cid,cell=k,detail='Cellule OCEAN existante ; autre identité ou absence de courant fluvial')
 if obs and not reg:issue('courseId_SVG_absent_registre',cid)
 if reg and not obs:
  if any(m.get('identityMigrationPending') for _,m in reg):issue('identite_transitoire_a_repartir',cid,detail='Entrée composite de migration ; aucun nouveau dessin à créer.')
  else:issue('courseId_registre_sans_objet_SVG',cid,detail='Pas de correspondance exacte ni alias explicitement validé ; ne signifie pas nécessairement un cours à dessiner')
 for old,meta in reg:
  if old!=cid:
   split=identity_config.get('repartitionsCourseIds',{}).get(old)
   if split:issue('courseId_a_repartir',cid,detail=old+' → '+', '.join(split['destinations'])+' ; répartition par objet/embouchure/cellule, pas de remplacement global.')
   else:issue('courseId_renomme',cid,detail=old+' → '+cid+' (alias validé, pas de modification de grille)')
  svgnames={o['nom'] for o in obs if o['nom']}
  if svgnames and norm(meta.get('riverId','')) not in {norm(n) for n in svgnames}:issue('nomenclature_distincte',cid,detail=meta.get('riverId','')+' / '+', '.join(sorted(svgnames)))
 for old in rawassigned:
  if canonical(old)==cid and old not in d['courses']:issue('courseId_courant_absent_registre',cid,detail=old)
 if obs:
  svgnames={norm(o['nom']) for o in obs if o['nom']}
  for name in sorted(names[cid]):
   if norm(name) not in svgnames:issue('nom_courant_distinct_du_SVG',cid,detail=name+' / '+', '.join(sorted({o['nom'] for o in obs})))
 uncovered=0
 if obs:
  expected=unary_union([keygeom[k] for k in decl]) if decl else Polygon()
  for o in obs:
   diff=o['_geom'].difference(expected)
   o['horsCellulesDuCours']=round(diff.area if o['geometrie']=='surface' else diff.length,3)
   ocean=unary_union([hexes[int(i)] for i in tree.query(o['_geom'],predicate='intersects')])
   outside=o['_geom'].difference(ocean);o['horsTouteCelluleOCEAN']=round(outside.area if o['geometrie']=='surface' else outside.length,3)
   if o['horsTouteCelluleOCEAN']>0.5:issue('geometrie_hors_toute_cellule_OCEAN',cid,o['svgId'],detail=str(o['horsTouteCelluleOCEAN'])+(' px²' if o['geometrie']=='surface' else ' px'))
 # Suggestions sémantiques uniquement, jamais utilisées pour les calculs.
 candidates=[]
 if reg and not obs:
  for scid,sobs in groups.items():
   if any(o['watercourseId'] and o['watercourseId']==m.get('watercourseId') for o in sobs for _,m in reg):candidates.append(scid)
 course_rows.append({'courseIdSVGouNormalise':cid,'nomsSVG':'; '.join(sorted({o['nom'] for o in obs})),'objetsSVG':'; '.join(o['svgId'] for o in obs),'geometries':'; '.join(sorted({o['geometrie'] for o in obs})),'courseIdsRegistre':'; '.join(k for k,_ in reg),'nomsRegistre':'; '.join(sorted({m.get('riverId','') for _,m in reg})),'nbCellulesAttribuees':len(decl),'nbCellulesTraversees':len(touched),'cellulesAttribueesSansTrace':'; '.join(missing),'cellulesTraceSansAttribution':'; '.join(extra),'rapprochementsSemantiquesNonValides':'; '.join(sorted(candidates))})
mouths_effective=[]
for m in d['mouths']:
 cid=canonical(m['courseId']);validated=plan['embouchuresValidees'].get(cid)
 if validated is None:mouths_effective.append(m)
 elif m['cellKey'] not in validated:
  destination=plan.get('reaffectationsEmbouchures',{}).get(cid,{}).get(m['cellKey'])
  issue('embouchure_registre_a_reaffecter',cid,cell=m['cellKey'],detail=('Cible validée pour cette cellule : '+destination+'. ' if destination else '')+'Embouchures exclusives de '+cid+' : '+', '.join(validated)+'. Runtime non modifié.')
for cid,targets in plan['embouchuresValidees'].items():
 mouths_effective.extend({'courseId':cid,'cellKey':key} for key in targets)
for m in mouths_effective:
 cid=canonical(m['courseId']);key=m['cellKey'];g=actual.get(cid)
 if g is None:issue('embouchure_sans_objet_correspondant',cid,cell=key);continue
 if key not in keygeom:issue('embouchure_cellule_absente',cid,cell=key);continue
 ends=[o['_end'] for o in groups[cid] if o['_end'] is not None]
 surfaces=[o['_geom'] for o in groups[cid] if o['geometrie']=='surface']
 ok=any(keygeom[key].covers(p) for p in ends) or any(p.intersection(keygeom[key]).area>1e-6 for p in surfaces)
 if not ok:issue('embouchure_hors_terminaux_ou_surface',cid,cell=key,detail='Plus proche géométrie à '+str(round(g.distance(keygeom[key]),3))+' px ; pas de prolongement automatique')
by_svg={o['svgId']:o for o in objects};declared_connections=[]
for source in objects:
 for side,decl in source['declarationsConnexions'].items():
  if decl.get('status')!='declaree-verifiee':continue
  valid=False;detail=''
  try:
   target=by_svg[decl['object']];x,y=[float(v) for v in decl['point'].split(',')];point=Point(x,y)
   origin=source['_start' if side=='start' else '_end'];gap=origin.distance(point);tolerance=float(decl['tolerance-px'])
   valid=target['courseId']==decl['course'] and 0<tolerance<=1 and gap<=tolerance+1e-8 and abs(gap-float(decl['gap-px']))<1e-6
   if target['geometrie']=='axe':
    curve=exact_curves[target['svgId']];p=curve[int(decl['target-segment'])].point(float(decl['target-t']));valid=valid and abs(p-complex(x,y))<1e-6
   else:valid=valid and target['_geom'].distance(point)<0.001
   detail='Déclaration locale contrôlée ; écart '+str(round(gap,6))+' px, maximum '+str(tolerance)+' px.'
  except (KeyError,ValueError,TypeError,IndexError) as error:detail=str(error)
  row={'sourceSvgId':source['svgId'],'sourceCourseId':source['courseId'],'extremite':side,'targetCourseId':decl.get('course'),'targetSvgId':decl.get('object'),'point':decl.get('point'),'valide':valid,'detail':detail}
  declared_connections.append(row)
  if not valid:issue('declaration_connexion_invalide',source['courseId'],source['svgId'],detail=detail)
connection_rows=[]
for c in d['connections']:
 if c.get('type')!='junction':continue
 a,b=canonical(c['fromCourseId']),canonical(c['toCourseId']);ga,gb=actual.get(a),actual.get(b)
 row={**c,'fromCourseIdNormalise':a,'toCourseIdNormalise':b}
 if ga is None or gb is None:row['diagnostic']='objet_absent';issue('connexion_registre_objet_absent',a,detail=a+' → '+b)
 else:
  distance=ga.distance(gb);inter=ga.intersection(gb);row.update({'distancePx':round(distance,4),'aireInterfacePx2':round(inter.area,4),'longueurContactPx':round(inter.length,4)})
  sa=all(o['geometrie']=='surface' for o in groups[a]);sb=all(o['geometrie']=='surface' for o in groups[b])
  row['diagnostic']='contact_geometrique' if distance<=0.01 else 'proximite_a_verifier' if distance<=0.5 else 'sans_contact'
  row['contactGeometriqueReel']=distance<=0.01
  matching=[v for v in declared_connections if v['valide'] and v['sourceCourseId']==a and v['targetCourseId']==b]
  if matching:
   row['diagnostic']='connexion_declaree_verifiee';row['declarationsSVG']=matching
  if sa and sb and inter.area<=1e-6 and inter.length<=1e-6:row['diagnostic']='pas_interface_surfacique_praticable'
  if row['diagnostic'] not in ['contact_geometrique','connexion_declaree_verifiee']:issue('connexion_'+row['diagnostic'],a,detail=a+' → '+b+' ; distance '+str(round(distance,3))+' px')
 connection_rows.append(row)
for o in objects:
 for attr,target in o.get('referencesSVG',{}).items():
  if target not in groups:issue('reference_SVG_sans_courseId_cible',o['courseId'],o['svgId'],detail=attr+'='+target)
def public(o):return {k:v for k,v in o.items() if not k.startswith('_')}
def writecsv(name,rows):
 if not rows:return
 cols=list(dict.fromkeys(k for row in rows for k in row))
 with (out/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=cols,delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
writecsv('inventaire-cours.csv',course_rows)
writecsv('inventaire-objets.csv',[{k:('; '.join(v) if isinstance(v,list) else json.dumps(v,ensure_ascii=False) if isinstance(v,dict) else v) for k,v in public(o).items()} for o in objects])
writecsv('conflits-cellules-et-identites.csv',issues);writecsv('connexions-registre.csv',connection_rows)
writecsv('inventaire-cellules-fluviales.csv',cell_rows)
writecsv('connexions-SVG-declarees.csv',declared_connections)
counts=Counter(i['type'] for i in issues)
report={'date':'2026-12-17','sourcesSha256':hashes,'aliasValides':aliases,'statistiques':{'objetsSVG':len(objects),'courseIdsSVG':len(groups),'axes':sum(o['geometrie']=='axe' for o in objects),'surfaces':sum(o['geometrie']=='surface' for o in objects),'coursRegistre':len(d['courses']),'cellulesAvecCourantFluvial':len({k for s in rawassigned.values() for k in s}),'entreesDeConflit':len(issues)},'comptages':dict(counts),'cours':course_rows,'objets':[public(o) for o in objects],'cellulesFluviales':cell_rows,'conflits':issues,'connexions':connection_rows,'connexionsSVGDeclarees':declared_connections}
(out/'audit-complet.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
lines=['# Réconciliation du réseau fluvial SVG avec OCEAN','', 'État du 17 décembre 2026. Audit en lecture seule ; le dessin utilisateur reste prioritaire. Les résultats signalent des écarts, sans imposer de correction géométrique.','', '## Périmètre et méthode','',f"{len(objects)} objets graphiques, {len(groups)} courseId SVG ; {len(d['courses'])} cours du registre OCEAN. Axes et surfaces sont distingués ; les objets multiples d’un même cours sont regroupés sans supposer leur continuité.",'', 'Courbes échantillonnées par segment à un pas maximal de 0,5 px. Intersection avec les véritables hexagones (pas leur seul centre). Les surfaces sont intersectées avec le masque navigable courant, trous conservés. Une intersection de longueur/aire positive est retenue ; un contact ponctuel seul ne compte pas comme couverture. Les réparations topologiques éventuelles sont limitées à la copie d’analyse et signalées dans l’inventaire. Aucun SVG ni fichier runtime modifié.','', 'Les cellules attribuées viennent exclusivement des entrées fluvialCurrents[].courseId. Les embouchures et connexions sont contrôlées séparément. Une cellule fluviale générique sans courant nominatif ne constitue pas une attribution au cours. Les faibles empiètements de cellules sont listés sans seuil de suppression automatique.','', 'Seuls les renommages explicitement établis sont résolus par alias (voir JSON). Les ressemblances watercourseId sont des suggestions séparées ; notamment Charleston/Paria ne sont pas réaffectés selon leur ancienne position. Les noms différents ne prouvent pas à eux seuls une erreur d’identité.','', '## Comptages des écarts','', '| Type | Nombre d’entrées |','| --- | ---: |']
lines += [f'| {k} | {v} |' for k,v in sorted(counts.items())]
lines += ['', 'Une entrée de conflit représente selon le type une cellule, un objet ou une relation ; ces nombres ne sont donc pas des nombres de fleuves et ne se somment pas en nombre de corrections.','', '## Inventaire complet des cours et bras','', '| courseId SVG / registre normalisé | Nom SVG | Objets | ID du registre | Cellules attribuées / traversées | Écarts cellules (sans trace / sans attribution) |','| --- | --- | ---: | --- | ---: | ---: |']
for row in course_rows:
 lines.append('| '+' | '.join(str(v).replace('|','/') for v in [row['courseIdSVGouNormalise'],row['nomsSVG'] or '—',len(groups.get(row['courseIdSVGouNormalise'],[])),row['courseIdsRegistre'] or '—',str(row['nbCellulesAttribuees'])+' / '+str(row['nbCellulesTraversees']),str(len(row['cellulesAttribueesSansTrace'].split('; ')) if row['cellulesAttribueesSansTrace'] else 0)+' / '+str(len(row['cellulesTraceSansAttribution'].split('; ')) if row['cellulesTraceSansAttribution'] else 0)])+' |')
lines += ['', '## Fichiers détaillés','', '- [Inventaire des objets SVG](inventaire-objets.csv) : un objet par ligne, géométrie, source, cellules et couverture.', '- [Inventaire des cours et bras](inventaire-cours.csv) : une identité par ligne, avec les listes de cellules exactes.', '- [Conflits détaillés](conflits-cellules-et-identites.csv) : toutes les cellules et identités concernées.', '- [Connexions déclarées](connexions-registre.csv) : contrôle géométrique des relations du registre.', '- [Données complètes et empreintes des sources](audit-complet.json).','', '## Cas connus à traiter avec précaution','', '- Balsas/Zacatula : balsas-a et balsas (ancien B) validés ; ancien C désormais zacatula, cours distinct validé. Les anciennes cellules erronées de Zacatula restent à réconcilier.', '- Charleston et Paria : anciennes identités et cellules remises en cause par l’utilisateur ; les absences de correspondance doivent conduire à une révision du registre, pas à un déplacement des tracés.', '- Delta San Juan/Colorado : bras sortants, aucune correction du sens d’après les anciennes jonctions ; surface et bras distincts.', '- Lac Nicaragua : polygone utilisateur désormais présent ; calculer son intersection avec le masque et vérifier ses interfaces, sans imposer de point de passage fixe.', '- Les surfaces ne sont pas opérationnelles dans l’import et le routage. Le contrôle de contacts n’est pas un test de navigation. Les interfaces surface–surface doivent rester des lignes ou des zones navigables, jamais un point fixe.', '- Les axes hors masque peuvent correspondre à un masque non encore réconcilié ; cet audit ne tranche pas leur légitimité.', '', '## Ordre de réconciliation proposé','', '1. Valider la table de correspondance entre identités SVG et ancien registre ; traiter les identités remplacées sans les forcer.', '2. Définir les domaines surfaciques et leurs interfaces, dont Nicaragua, puis les intégrer à l’import/routage.', '3. Réaffecter les cellules et embouchures à partir des tracés validés, en conservant séparément les conditions de courant OCEAN.', '4. Revoir les jonctions et sens du delta, puis tester les passages réels.']
lines += ['', '## Passe technique du SVG', '', 'Le masque incorporé est synchronisé avec ZONES_OCEAN_BOUNDS. Les 88 sens précédemment non revalidés sont examinés, avec six inversions sans changement de forme et trois décisions utilisateur explicites. Les 25 raccords proches sont déclarés individuellement dans le SVG ; l’audit vérifie leurs points projetés et tolérances locales. Une déclaration validée est distinguée d’un contact géométrique exact et ne prouve pas une navigation opérationnelle. Voir [le suivi technique](passe-technique-suivi.json), [les 88 sens](revue-sens-88.csv) et [les déclarations SVG contrôlées](connexions-SVG-declarees.csv).']
lines += ['', '## Corrections utilisateur à porter dans OCEAN', '', 'Les embouchures sont contrôlées selon les cibles validées : Ovarabiche exclusivement 96_145, Caño Bariquen 95_144. L’affectation ancienne 95_144 à Ovarabiche reste signalée comme correction de données, sans mutation du registre. Charleston (Stono, Cooper, Ashley) et Marateka sont des conflits de nomenclature côté OCEAN, annotés comme tels dans le CSV ; ne pas déformer leurs géométries pour les résoudre.']
lines += ['', '## Révision Tabasco / Usumacinta', '', 'L’ancien tabasco-r-main représentait trois débouchés : 66_39 reste au nouveau tabasco, 66_40 appartient désormais à usumacinta et 66_41 à usumacinta-c. Les géométries et noms utilisateur sont intégrés ; les courants de l’ancien courseId ne sont pas redistribués automatiquement. Voir [le suivi de révision](revision-tabasco-usumacinta-suivi.json) et la table de correspondance pour la répartition par objet/cellule. Les anciennes jonctions San Pedro/Tabasco et Usumacinta B/San Pedro sont des corrections de données à préparer.']
lines += ['', '## Points précis à examiner','', 'Les cellules ci-dessous sont celles du registre, pas de nouvelles positions proposées.']
for kind,title in [('surface_sans_espace_praticable','Surface entièrement exclue par le masque'),('embouchure_hors_terminaux_ou_surface','Embouchures en désaccord'),('connexion_sans_contact','Jonctions sans contact'),('reference_SVG_sans_courseId_cible','Références SVG sans cible')]:
 lines += ['', '### '+title,'']
 lines += ['- `'+i['courseId']+'`'+(' — cellule `'+i['cellule']+'`' if i['cellule'] else '')+(' : '+i['detail'] if i['detail'] else '') for i in issues if i['type']==kind] or ['Aucun cas.']
lines += ['', '[Inventaire de toutes les cellules fluviales](inventaire-cellules-fluviales.csv) : attribution OCEAN, objets rencontrés et cellules sans aucun tracé. Les différences de noms portés par les courants sont aussi relevées séparément de celles du registre. Les vitesses et directions des courants ne sont pas recalculées ici : leur cohérence hydrologique et le comportement de routage demandent une étape distincte.']
if d.get('fluvialSchemaVersion',0)>=3:
 pending_count=sum(bool(d['courses'].get(c.get('courseId'),{}).get('identityMigrationPending')) for cell in d['cells'].values() for c in cell.get('fluvialCurrents',[]))
 lines += ['', '## Index migré, géographie à réconcilier', '', f'Les 213 identités SVG sont enregistrées, dont les 21 auparavant absentes du registre. Une entrée technique transitoire tabasco-r-main conserve {pending_count} courants composites ; elle n’est ni un cours supplémentaire à dessiner ni un alias global vers tabasco. Les noms des courants sont maintenant résolus dans le registre. Les familles watercourseId sont explicites, y compris les affluents indépendants numérotés de Dulce et Nicaragua.', '', 'Les comparaisons par identité tiennent compte des cellules transitoires restantes : elles ne sont plus attribuées artificiellement au seul principal Tabasco. Aucune géométrie ni cellule n’a été déplacée ; les catégories de conflits ne doivent pas être comparées sans tenir compte de cette exception. Les anciennes embouchures, ancrages et connexions sont conservés pour la réconciliation sectorielle, même lorsque leur nomenclature cible est déjà connue comme obsolète.', '', '[Rapport de migration et suites](Migration-index/MIGRATION-INDEX.md). La table historique de 192 correspondances reste distincte du registre courant de 213 identités canoniques et une entrée transitoire.']
if d.get('fluvialSchemaVersion',0)>=3 and not pending_count:
 lines=[v.replace('Une entrée technique transitoire tabasco-r-main conserve 0 courants composites ; elle n’est ni un cours supplémentaire à dessiner ni un alias global vers tabasco.', 'Les vingt courants composites initiaux de Tabasco–Usumacinta sont désormais répartis ; l’entrée transitoire a été supprimée.').replace('213 identités canoniques et une entrée transitoire','213 identités canoniques, sans entrée transitoire') for v in lines]
if (out/'Integration-Charleston-35/integration-35.json').exists():
 lines += ['', '## Charleston réconcilié — lot 35', '', 'Export corrigé intégré : 14 cellules, débouché Folly en 12_88 déclaré, courant Cooper supprimé de 8_88. La baie ne déborde plus dans 11_89. Sept connexions géométriques explicitement déclarées dans le SVG, soit 44 déclarations locales valides au total. Les anciennes indications de nomenclature Charleston ci-dessus sont désormais historiques. La nature fluviale sans courant en 8_88 est conservée selon l’export, sans déplacer l’axe.', '', '[Rapport Charleston](Integration-Charleston-35/INTEGRATION-CHARLESTON.md).']
(out/'BILAN-RECONCILIATION.md').write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
annex=['# Identités à réconcilier','', '| Ancien courseId OCEAN | courseId SVG |','| --- | --- |']
annex += ['| '+a+' | '+v+' |' for a,v in aliases.items()]
annex += ['', '## Identités SVG absentes du registre','']
annex += ['- `'+i['courseId']+'`' for i in issues if i['type']=='courseId_SVG_absent_registre']
annex += ['', '## Identités du registre sans correspondance établie','', '| courseId | Nom registre | Suggestions non validées |','| --- | --- | --- |']
annex += ['| '+' | '.join([r['courseIdsRegistre'],r['nomsRegistre'],r['rapprochementsSemantiquesNonValides'] or '—'])+' |' for r in course_rows if r['courseIdsRegistre'] and not r['objetsSVG']]
(out/'IDENTITES-A-RECONCILIER.md').write_text('\n'.join(annex)+'\n',encoding='utf-8',newline='\n')
for path,h in hashes.items():assert hashlib.sha256((repo.parent/path).read_bytes()).hexdigest()==h
print(json.dumps({'statistiques':report['statistiques'],'comptages':dict(counts)},ensure_ascii=False,indent=2))
