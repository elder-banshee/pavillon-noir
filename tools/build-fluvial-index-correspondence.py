"""Prépare la table de migration d'identités ; ne modifie aucun index ni cellule."""
from pathlib import Path
from collections import defaultdict,Counter
import json,csv,xml.etree.ElementTree as ET
import gzip
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=b/'Audit-OCEAN'
config=json.loads((repo/'tools/fluvial-research/correspondance-courseids-svg-ocean.json').read_text(encoding='utf-8'));d=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'));r=ET.parse(b/'pavillon-noir-reference-fluviale.svg').getroot();groups=defaultdict(list)
current_registry=d['courses']
migrated=d.get('fluvialSchemaVersion',0)>=3
if migrated:
 # La table ancien registre → canonique conserve ses 192 entrées historiques.
 with gzip.open(out/'Migration-index/avant-migration-ocean.json.gz','rt',encoding='utf-8') as f:d['courses']=json.load(f)['fluvialCourses']
plan=json.loads((repo/'tools/fluvial-research/corrections-donnees-ocean.json').read_text(encoding='utf-8'))
for e in r.iter():
 if e.get('data-course-id') and e.tag.endswith(('}path','}polygon')):groups[e.get('data-course-id')].append(e)
rows=[];targets=set()
for old,meta in d['courses'].items():
 target=config['aliases'].get(old,old);pending=old in config['casNonResolus'];exists=target in groups
 if pending:target='';exists=False
 if not pending:assert exists,(old,target)
 obs=groups.get(target,[])
 row={'ancienCourseId':old,'ancienNom':meta['riverId'],'nouveauCourseId':target,'nomSVG':'; '.join(sorted({e.get('data-river-name') or e.get('data-feature-name','') for e in obs})),'statut':'arbitrage_requis' if pending else 'renommage_valide' if old!=target else 'identite_conservee','objetsSVG':'; '.join(e.get('id') for e in obs),'geometries':'; '.join(sorted({'surface' if e.get('data-navigation-geometry')=='surface' else 'axe' for e in obs})),'candidats':'; '.join(config['casNonResolus'].get(old,{}).get('candidats',[])),'note':config['notes'].get(old,'') or ('Trois candidats Balsas ; ne pas choisir B automatiquement malgré son ancien ID de provenance.' if pending else ''),'migrationCellules':'à revoir séparément ; aucune affectation automatique','nomModerne':'; '.join(sorted({e.get('data-modern-river-name') for e in obs if e.get('data-modern-river-name')}))}
 row.update({'ancienWatercourseId':meta.get('watercourseId',''),'watercourseIdsSVG':'; '.join(sorted({e.get('data-watercourse-id') for e in obs if e.get('data-watercourse-id')})),'ancienneBranche':meta.get('branch',''),'anciennePolitiqueTerminale':json.dumps(meta.get('terminalPolicy',{}),ensure_ascii=False)})
 row.update({'embouchuresValideesUtilisateur':'; '.join(plan['embouchuresValidees'].get(target,[])),'correctionNomenclatureOCEAN':plan['correctionsNomenclature'].get(target,'')})
 split=config.get('repartitionsCourseIds',{}).get(old)
 if split:row.update({'statut':'repartition_par_objet_et_cellule','destinationsReparties':'; '.join(split['destinations']),'repartitionEmbouchures':json.dumps(split['embouchures'],ensure_ascii=False),'repartitionObjets':json.dumps(split['objetsReattribues'],ensure_ascii=False),'migrationCellules':'répartition ciblée obligatoire ; aucun remplacement global'})
 rows.append(row)
 if target:targets.add(target)
rows.sort(key=lambda r:r['ancienCourseId']);new=[]
pending_candidates={cid for case in config['casNonResolus'].values() for cid in case.get('candidats',[])}
for cid,obs in sorted(groups.items()):
 if cid in targets:continue
 new.append({'courseIdSVG':cid,'nomSVG':'; '.join(sorted({e.get('data-river-name') or e.get('data-feature-name','') for e in obs})),'objetsSVG':'; '.join(e.get('id') for e in obs),'statut':'candidat_Balsas' if cid in pending_candidates else 'valide_utilisateur_sans_entree_registre' if cid in config.get('validationsBalsasZacatula',{}) else 'identite_SVG_sans_entree_registre','decision':'préparer une entrée propre, réconcilier les cellules séparément' if cid in config.get('validationsBalsasZacatula',{}) else 'ne pas créer automatiquement ; examiner le rôle et la hiérarchie'})
 if any(cid in v['destinations'] and cid!=v['destinationPrincipale'] for v in config.get('repartitionsCourseIds',{}).values()):new[-1].update({'statut':'issu_repartition_courseId','decision':'Créer une entrée propre issue de la répartition validée de l’ancien courseId, puis réaffecter ses cellules.'})
def csvfile(name,rows):
 with (out/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for row in rows for k in row)),delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
csvfile('correspondance-index.csv',rows);csvfile('identites-SVG-sans-index.csv',new)
counts=Counter(r['statut'] for r in rows)
for status in ['renommage_valide','identite_conservee','arbitrage_requis','repartition_par_objet_et_cellule']:counts.setdefault(status,0)
report={'date':'2026-12-17','migrationAppliquee':False,'statistiques':dict(counts),'table':rows,'identitesSVGNonIndexees':new,'configuration':'pavillon-noir/tools/fluvial-research/correspondance-courseids-svg-ocean.json'}
report.update({'repartitionsCourseIds':config.get('repartitionsCourseIds',{}),'renommagesObjetsSVG':config.get('renommagesObjetsSVG',{})})
(out/'correspondance-index.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
lines=['# Correspondance des identités OCEAN et SVG','', 'Table préparatoire du 17 décembre 2026. Aucune modification de l’index, des cellules ou du runtime.','',f"{len(rows)} entrées du registre : {counts['renommage_valide']} renommages validés, {counts['identite_conservee']} identités conservées, {counts['repartition_par_objet_et_cellule']} répartition par objet/cellule, {counts['arbitrage_requis']} arbitrage restant. {len(new)} identités SVG ne correspondent à aucune entrée ancienne, dont Balsas A et Zacatula désormais validés.",'', '## Renommages à prévoir','', '| Ancien courseId OCEAN | Nouveau courseId SVG | Nom actuel | Géométrie |','| --- | --- | --- | --- |']
lines += ['| '+' | '.join([r['ancienCourseId'],r['nouveauCourseId'],r['nomSVG'],r['geometries']])+' |' for r in rows if r['statut']=='renommage_valide']
lines += ['', '## Validation Balsas et Zacatula','', '`f-42-14-d-d1` correspond à `balsas` (ancien r-balsas-b). `balsas-a` est validé ; l’ancien r-balsas-c devient `zacatula`, cours distinct. Ces deux identités sont listées parmi les entrées à préparer. Aucun arbitrage Balsas restant ; les cellules OCEAN sont à réconcilier ultérieurement.','', '## Utilisation de la table','', '- [Table complète des 192 entrées](correspondance-index.csv), y compris les identités conservées et les objets graphiques de chaque cours.', '- [Identités SVG sans entrée ancienne](identites-SVG-sans-index.csv) : examiner leur création éventuelle et leur hiérarchie, en conservant les validations utilisateur.', '- [Version structurée](correspondance-index.json).','', 'Cette table porte sur les courseId. L’ID SVG désigne un objet graphique : plusieurs axes/surfaces peuvent représenter un même cours et doivent rester distincts. Pour les surfaces, préserver la politique d’intersection avec le masque ; les cellules continuent à porter les courants.','', 'Un renommage valide ne valide pas les anciennes cellules, embouchures ou jonctions. En particulier, Charleston, Paria et Zacatula ont fait l’objet de corrections géographiques et de toponymie. La migration ne doit pas consister en un remplacement global de chaînes.','', 'Correspondances utilisateur explicites : North Edisto → Five Fathom Creek ; Caño Mánamo → San Juan de Monagas ; Rio Chiquito moderne → Rio Testa sur Jaillot. Les noms historiques du registre restent conservés dans les colonnes ancienNom.','', '## Inventaire complet','', '| Ancien courseId | Nouveau courseId | Statut |','| --- | --- | --- |']
lines += ['| '+' | '.join([r['ancienCourseId'],r['nouveauCourseId'] or 'À arbitrer',r['statut']])+' |' for r in rows]
lines += ['', '## Renommages des objets graphiques','', 'Ces changements portent sur les ID SVG ; les colonnes précédentes portent sur les courseId du registre.','', '| Ancien ID SVG | Nouvel ID SVG |','| --- | --- |']
lines += ['| '+old+' | '+new+' |' for old,new in config.get('renommagesObjetsSVG',{}).items()]
lines += ['', '## Répartitions d’anciens courseId','', 'Une répartition ne doit pas être traitée comme un renommage global. Les anciennes embouchures/cellules doivent être ventilées vers les nouvelles identités.']
for old,split in config.get('repartitionsCourseIds',{}).items():
 lines += ['', '### '+old, '', split['note'], '', '| Cellule d’embouchure | Nouvelle identité |','| --- | --- |']
 lines += ['| '+cell+' | '+cid+' |' for cell,cid in split['embouchures'].items()]
(out/'CORRESPONDANCE-INDEX.md').write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
(out/'COURS-SANS-TRACE.md').write_text('# Cours du registre sans tracé identifié\n\nÉtat du 17 décembre 2026 après import Testa/Chiquito et Waymy et validation des correspondances par l’utilisateur.\n\nTous les cours du registre disposent désormais d’un objet correspondant ou d’une correspondance d’identité validée. Le dossier Balsas est validé : `f-42-14-d-d1` correspond à `balsas` (ancien B), `balsas-a` est conservé et l’ancien C devient `zacatula`. Aucune absence d’identité ne subsiste. Cela ne valide pas pour autant la couverture des cellules, les sens ou les connexions.\n\nNorth Edisto correspond à `five-fathom-creek`, Caño Mánamo à `san-juan-monagas`, Rio Chiquito à `testa` (nom Jaillot Rio Testa), et Waymy est importé sous `waymy`.\n\nVoir [la table complète pour l’index](CORRESPONDANCE-INDEX.md).\n',encoding='utf-8',newline='\n')
p=out/'BILAN-RECONCILIATION.md'
link='[Table ancien ID → nouvel ID pour préparer l’index](CORRESPONDANCE-INDEX.md)'
if p.exists() and link not in p.read_text(encoding='utf-8'):p.write_text(p.read_text(encoding='utf-8')+'\n'+link+' ; [état des cours sans tracé identifié](COURS-SANS-TRACE.md).\n',encoding='utf-8',newline='\n')
print(json.dumps({'registry':len(rows),'statuts':dict(counts),'identitesSVGNonIndexees':len(new)},ensure_ascii=False))
if migrated:
 added=new
 missing=[row for row in added if row['courseIdSVG'] not in current_registry]
 report.update({'migrationAppliquee':True,'identitesSVGNonIndexees':missing,'identitesSVGAjouteesAuRegistre':added,'registreActuel':{'canoniques':len(groups),'transitoires':sum(bool(v.get('identityMigrationPending')) for v in current_registry.values())}})
 (out/'correspondance-index.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
 csvfile('identites-SVG-ajoutees-index.csv',added)
 with (out/'identites-SVG-sans-index.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(added[0]),delimiter=';',lineterminator='\n');w.writeheader();w.writerows(missing)
 p=out/'CORRESPONDANCE-INDEX.md'
 s=p.read_text(encoding='utf-8')
 banner='> Migration des identités appliquée : 213 entrées canoniques et une entrée transitoire Tabasco/Usumacinta. Les 21 identités absentes de l’ancien registre sont maintenant créées ; aucune identité SVG ne manque au registre actuel. La table de 192 lignes ci-dessous décrit le registre de départ, conservé dans Migration-index/avant-migration-ocean.json.gz. Les cellules et relations héritées restent à réconcilier. Voir [le rapport de migration](Migration-index/MIGRATION-INDEX.md).\n\n'
 if not any(v.get('identityMigrationPending') for v in current_registry.values()):banner=banner.replace('213 entrées canoniques et une entrée transitoire Tabasco/Usumacinta','213 entrées canoniques, sans entrée transitoire Tabasco/Usumacinta')
 p.write_text(banner+s.replace('## Renommages à prévoir','## Correspondances historiques appliquées').replace('Table préparatoire du 17 décembre 2026. Aucune modification de l’index, des cellules ou du runtime.','Table historique de correspondance du 17 décembre 2026 ; migration des identités appliquée, géographie des cellules conservée.'),encoding='utf-8',newline='\n')
 (out/'COURS-SANS-TRACE.md').write_text('# Couverture actuelle des identités SVG\n\nLes 213 identités SVG sont enregistrées. Les 21 identités absentes de l’ancien registre sont désormais créées. La répartition des anciens courants composites Tabasco–Usumacinta est suivie dans le dernier rapport sectoriel ; ce groupe ne représente aucun cours supplémentaire à dessiner.\n\nLes affectations géographiques et ancrages hérités restent à réconcilier : voir [le rapport de migration](Migration-index/MIGRATION-INDEX.md).\n',encoding='utf-8',newline='\n')
 print(json.dumps({'registreCanonique':len(groups),'identitesSVGNonIndexeesActuelles':len(missing),'identitesAjoutees':len(added)},ensure_ascii=False))
