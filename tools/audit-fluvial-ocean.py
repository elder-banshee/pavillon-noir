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
hashes={str(p.relative_to(repo.parent)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [svg,repo/'js/ocean-hex-grid.js',repo/'js/zones-data.js']}
aliases=dict(zip(['f-93-119-main','f-106-90-main','f-98-73-c-main','f-66-32-c-main','f-98-73-a-main','f-98-73-b-main','f-82-39-main','f-11-59-main','f-10-62-main','f-55-5b-main','f-67-21-main'],['r-chama-main','r-turbo-main','r-indio-main','r-carrizal-main','r-grande-de-cocle-main','r-caimito-main','r-jiboa-main','r-ochlockonee-main','r-st_marks-main','r-cuyutlan-main','r-sabana-main']))
aliases.update({'panuco-main':'r-panuco-main','panuco-b':'r-panuco-b','panuco-c':'r-panuco-c','f-12-4-a-main':'r-tamesi-main','ochio-ou-belle-riviere-main':'r-ochio-main','ochio-ou-belle-riviere-b':'r-ochio-b','riviere-sablomuere-main':'r-sablomuere-main','riviere-sablomuere-b':'r-sablomuere-b','riviere-sablomuere-c':'r-sablomuere-c'})
aliases.update({'auyamas-main':'rio-auyamas-main','cesar-pompatao-main':'rio-cesar-pompatao-main','f-92-100-main':'rio-san-jorge-main','cenu-main':'rio-cenu-main'})
aliases.update({'f-59-55-main':'rio-valladolid-main','f-102-68-a-main':'rio-chiriqui-viejo-main','f-102-68-b-main':'rio-chiriqui-main','f-102-68-c-main':'rio-david-main'})
def canonical(k):return aliases.get(k,k)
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
objects=[];groups=defaultdict(list);issues=[]
def issue(kind,course='',svgid='',cell='',detail=''):
 issues.append({'type':kind,'courseId':course,'svgId':svgid,'cellule':cell,'detail':detail})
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
  rawassigned[old].add(key);assigned[canonical(old)].add(key);names[canonical(old)].add(v.get('riverId',''))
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
 cell_rows.append({'cellule':key,'courseIdsCourants':'; '.join(sorted({v.get('courseId','') for v in currents})),'nomsCourants':'; '.join(sorted({v.get('riverId','') for v in currents})),'courseIdsSVG':'; '.join(touched_ids),'geometriePresente':has_trace,'natureFluvialeSansCourantNominatif':not currents})
course_rows=[]
for cid in sorted(set(groups)|set(registry)|set(assigned)):
 obs=groups.get(cid,[]);g=actual.get(cid);reg=registry.get(cid,[]);decl=assigned[cid]
 touched=set(k for o in obs for k in o['cellulesGeometriques']);missing=sorted(decl-touched);extra=sorted(touched-decl)
 for k in missing:
  other=allgeom.intersection(keygeom[k]);issue('cellule_du_cours_sans_geometrie_correspondante',cid,cell=k,detail='Autre géométrie présente' if not other.is_empty else 'Aucune géométrie fluviale présente')
 for k in extra:issue('geometrie_dans_cellule_sans_courant_du_cours',cid,cell=k,detail='Cellule OCEAN existante ; autre identité ou absence de courant fluvial')
 if obs and not reg:issue('courseId_SVG_absent_registre',cid)
 if reg and not obs:issue('courseId_registre_sans_objet_SVG',cid,detail='Pas de correspondance exacte ni alias explicitement validé ; ne signifie pas nécessairement un cours à dessiner')
 for old,meta in reg:
  if old!=cid:issue('courseId_renomme',cid,detail=old+' → '+cid+' (alias validé, pas de modification de grille)')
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
for m in d['mouths']:
 cid=canonical(m['courseId']);key=m['cellKey'];g=actual.get(cid)
 if g is None:issue('embouchure_sans_objet_correspondant',cid,cell=key);continue
 if key not in keygeom:issue('embouchure_cellule_absente',cid,cell=key);continue
 ends=[o['_end'] for o in groups[cid] if o['_end'] is not None]
 surfaces=[o['_geom'] for o in groups[cid] if o['geometrie']=='surface']
 ok=any(keygeom[key].covers(p) for p in ends) or any(p.intersection(keygeom[key]).area>1e-6 for p in surfaces)
 if not ok:issue('embouchure_hors_terminaux_ou_surface',cid,cell=key,detail='Plus proche géométrie à '+str(round(g.distance(keygeom[key]),3))+' px ; pas de prolongement automatique')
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
  if sa and sb and inter.area<=1e-6 and inter.length<=1e-6:row['diagnostic']='pas_interface_surfacique_praticable'
  if row['diagnostic']!='contact_geometrique':issue('connexion_'+row['diagnostic'],a,detail=a+' → '+b+' ; distance '+str(round(distance,3))+' px')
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
counts=Counter(i['type'] for i in issues)
report={'date':'2026-12-16','sourcesSha256':hashes,'aliasValides':aliases,'statistiques':{'objetsSVG':len(objects),'courseIdsSVG':len(groups),'axes':sum(o['geometrie']=='axe' for o in objects),'surfaces':sum(o['geometrie']=='surface' for o in objects),'coursRegistre':len(d['courses']),'cellulesAvecCourantFluvial':len({k for s in rawassigned.values() for k in s}),'entreesDeConflit':len(issues)},'comptages':dict(counts),'cours':course_rows,'objets':[public(o) for o in objects],'cellulesFluviales':cell_rows,'conflits':issues,'connexions':connection_rows}
(out/'audit-complet.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
lines=['# Réconciliation du réseau fluvial SVG avec OCEAN','', 'État du 16 décembre 2026. Audit en lecture seule ; le dessin utilisateur reste prioritaire. Les résultats signalent des écarts, sans imposer de correction géométrique.','', '## Périmètre et méthode','',f"{len(objects)} objets graphiques, {len(groups)} courseId SVG ; {len(d['courses'])} cours du registre OCEAN. Axes et surfaces sont distingués ; les objets multiples d’un même cours sont regroupés sans supposer leur continuité.",'', 'Courbes échantillonnées par segment à un pas maximal de 0,5 px. Intersection avec les véritables hexagones (pas leur seul centre). Les surfaces sont intersectées avec le masque navigable courant, trous conservés. Une intersection de longueur/aire positive est retenue ; un contact ponctuel seul ne compte pas comme couverture. Les réparations topologiques éventuelles sont limitées à la copie d’analyse et signalées dans l’inventaire. Aucun SVG ni fichier runtime modifié.','', 'Les cellules attribuées viennent exclusivement des entrées fluvialCurrents[].courseId. Les embouchures et connexions sont contrôlées séparément. Une cellule fluviale générique sans courant nominatif ne constitue pas une attribution au cours. Les faibles empiètements de cellules sont listés sans seuil de suppression automatique.','', 'Seuls les renommages explicitement établis sont résolus par alias (voir JSON). Les ressemblances watercourseId sont des suggestions séparées ; notamment Charleston/Paria ne sont pas réaffectés selon leur ancienne position. Les noms différents ne prouvent pas à eux seuls une erreur d’identité.','', '## Comptages des écarts','', '| Type | Nombre d’entrées |','| --- | ---: |']
lines += [f'| {k} | {v} |' for k,v in sorted(counts.items())]
lines += ['', 'Une entrée de conflit représente selon le type une cellule, un objet ou une relation ; ces nombres ne sont donc pas des nombres de fleuves et ne se somment pas en nombre de corrections.','', '## Inventaire complet des cours et bras','', '| courseId SVG / registre normalisé | Nom SVG | Objets | ID du registre | Cellules attribuées / traversées | Écarts cellules (sans trace / sans attribution) |','| --- | --- | ---: | --- | ---: | ---: |']
for row in course_rows:
 lines.append('| '+' | '.join(str(v).replace('|','/') for v in [row['courseIdSVGouNormalise'],row['nomsSVG'] or '—',len(groups.get(row['courseIdSVGouNormalise'],[])),row['courseIdsRegistre'] or '—',str(row['nbCellulesAttribuees'])+' / '+str(row['nbCellulesTraversees']),str(len(row['cellulesAttribueesSansTrace'].split('; ')) if row['cellulesAttribueesSansTrace'] else 0)+' / '+str(len(row['cellulesTraceSansAttribution'].split('; ')) if row['cellulesTraceSansAttribution'] else 0)])+' |')
lines += ['', '## Fichiers détaillés','', '- [Inventaire des objets SVG](inventaire-objets.csv) : un objet par ligne, géométrie, source, cellules et couverture.', '- [Inventaire des cours et bras](inventaire-cours.csv) : une identité par ligne, avec les listes de cellules exactes.', '- [Conflits détaillés](conflits-cellules-et-identites.csv) : toutes les cellules et identités concernées.', '- [Connexions déclarées](connexions-registre.csv) : contrôle géométrique des relations du registre.', '- [Données complètes et empreintes des sources](audit-complet.json).','', '## Cas connus à traiter avec précaution','', '- Balsas A/B/C : candidats conservés ; aucune assimilation automatique à un cours unique ni priorité aux anciennes cellules de Zacatula.', '- Charleston et Paria : anciennes identités et cellules remises en cause par l’utilisateur ; les absences de correspondance doivent conduire à une révision du registre, pas à un déplacement des tracés.', '- Delta San Juan/Colorado : bras sortants, aucune correction du sens d’après les anciennes jonctions ; surface et bras distincts.', '- Lac Nicaragua : polygone utilisateur désormais présent ; calculer son intersection avec le masque et vérifier ses interfaces, sans imposer de point de passage fixe.', '- Les surfaces ne sont pas opérationnelles dans l’import et le routage. Le contrôle de contacts n’est pas un test de navigation. Les interfaces surface–surface doivent rester des lignes ou des zones navigables, jamais un point fixe.', '- Les axes hors masque peuvent correspondre à un masque non encore réconcilié ; cet audit ne tranche pas leur légitimité.', '', '## Ordre de réconciliation proposé','', '1. Valider la table de correspondance entre identités SVG et ancien registre ; traiter les identités remplacées sans les forcer.', '2. Définir les domaines surfaciques et leurs interfaces, dont Nicaragua, puis les intégrer à l’import/routage.', '3. Réaffecter les cellules et embouchures à partir des tracés validés, en conservant séparément les conditions de courant OCEAN.', '4. Revoir les jonctions et sens du delta, puis tester les passages réels.']
lines += ['', '## Points précis à examiner','', 'Les cellules ci-dessous sont celles du registre, pas de nouvelles positions proposées.']
for kind,title in [('surface_sans_espace_praticable','Surface entièrement exclue par le masque'),('embouchure_hors_terminaux_ou_surface','Embouchures en désaccord'),('connexion_sans_contact','Jonctions sans contact'),('reference_SVG_sans_courseId_cible','Références SVG sans cible')]:
 lines += ['', '### '+title,'']
 lines += ['- `'+i['courseId']+'`'+(' — cellule `'+i['cellule']+'`' if i['cellule'] else '')+(' : '+i['detail'] if i['detail'] else '') for i in issues if i['type']==kind] or ['Aucun cas.']
lines += ['', '[Inventaire de toutes les cellules fluviales](inventaire-cellules-fluviales.csv) : attribution OCEAN, objets rencontrés et cellules sans aucun tracé. Les différences de noms portés par les courants sont aussi relevées séparément de celles du registre. Les vitesses et directions des courants ne sont pas recalculées ici : leur cohérence hydrologique et le comportement de routage demandent une étape distincte.']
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
