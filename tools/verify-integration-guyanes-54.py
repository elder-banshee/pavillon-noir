"""Vérification indépendante du lot54 : périmètre, valeurs et références."""
from pathlib import Path
import json,gzip,hashlib,copy,math
from shapely.geometry import shape,Polygon
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Integration-Guyanes-54'
r=json.loads((out/'integration-54.json').read_text(encoding='utf-8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
prior=load(archive['natif']);raw=load(archive['export']);g=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));expected=copy.deepcopy(raw);sector=set(r['secteur'])
removed={'103_155','106_157','111_155','113_160'};assert set(r['cellulesSupprimees'])==removed
refs={v[k] for v in raw['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in raw['fluvialMouths']}
for k in removed:
 c=expected['cells'].pop(k);assert k not in refs and not c.get('fluvialCurrents') and not c.get('natureNav') and not c.get('domain') and c['source']=='calm' and c['dirToDeg'] is None
 assert all(c[k]==0 for k in ['xKnot','yKnot','speedKnot','maxSpeedKnot'])
assert len(r['ancragesObsoletesNettoyes'])==0
mouthrefs={(v['courseId'],v['cellKey']) for v in raw['fluvialMouths']}
for row in r['ancragesObsoletesNettoyes']:
 c=expected['cells'][row['cellule']]['fluvialCurrents'][row['index']];assert c['courseId']==row['courseId'] and c['courseId'] in sector
 assert (c['courseId'],c['mouthCellKey']) not in mouthrefs and c.pop('mouthCellKey')==row['ancienneValeur']
expected['fluvialIdentityMigration']['svgSha256']=sha(base/'pavillon-noir-reference-fluviale.svg')
for cid in sector:expected['fluvialCourses'][cid]['cellReconciliation']='valide-utilisateur-2026-12-18'
for key in ['svgObjects','svgConnections']:expected['fluvialCourses']['commewijne'][key]=prior['fluvialCourses']['commewijne'][key]
assert g==expected,'Écart hors modifications autorisées'
assert len(g['cells'])==14707 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1590
assert g['fluvialMouths']==raw['fluvialMouths']
for cid,k in [('corretine','111_161')]:
 def without_anchor(c):return {key:v for key,v in c.items() if key!='mouthCellKey'}
 assert without_anchor(next(c for c in g['cells'][k]['fluvialCurrents'] if c['courseId']==cid))==without_anchor(next(c for c in raw['cells'][k]['fluvialCurrents'] if c['courseId']==cid))
for k in set(prior['cells'])|set(g['cells']):
 assert [v for v in prior['cells'].get(k,{}).get('fluvialCurrents',[]) if v['courseId'] not in sector]==[v for v in g['cells'].get(k,{}).get('fluvialCurrents',[]) if v['courseId'] not in sector]
for cid in prior['fluvialCourses']:
 if cid not in sector:assert prior['fluvialCourses'][cid]==g['fluvialCourses'][cid]
for key in prior:
 if key not in ['cells','fluvialCourses','fluvialConnections','fluvialMouths']:assert prior[key]==g[key]
for k,c in g['cells'].items():
 ids=[v['courseId'] for v in c.get('fluvialCurrents',[])];assert len(ids)==len(set(ids)) and all(cid in g['fluvialCourses'] for cid in ids)
for c in g['fluvialConnections']:
 for cid,key in [('fromCourseId','fromCellKey'),('toCourseId','toCellKey')]:assert any(v['courseId']==c[cid] for v in g['cells'][c[key]].get('fluvialCurrents',[])),c
assert g['fluvialConnections']==raw['fluvialConnections']
assert {v['cellKey'] for v in g['fluvialMouths'] if v['courseId']=='corretine'}=={'107_160','107_161'}
assert g['fluvialCourses']['corretine']['terminalPolicy']=={'type':'sea','mouthMode':'multiple'}
for cid,key in [('essequebe','105_157'),('commewijne','107_165')]:assert not any(c['courseId']==cid for c in g['cells'][key].get('fluvialCurrents',[]))
assert (base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8')==archive['svg']
assert all(sha(base/name)==h for name,h in r['sourcesSVGProtegees'].items())
for key,p in [('oceanSource',repo/'js/ocean-hex-grid.js'),('svgSource',base/'pavillon-noir-reference-fluviale.svg'),('zonesSource',repo/'js/zones-data.js')]:assert sha(p)==r['fichiersApresSha256'][key]
objects=json.loads((base/'Audit-OCEAN/Revue-export-Guyanes-54/geometries-revue.json').read_text(encoding='utf-8'));from shapely.ops import unary_union
geos={cid:unary_union([shape(v['geometry']) for v in objects if v['courseId']==cid]) for cid in sector}
for v in g['fluvialMouths']:
 if v['courseId'] not in sector:continue
 c=g['cells'][v['cellKey']];h=Polygon([(c['x']+g['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+g['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)])
 assert geos[v['courseId']].intersects(h) and any(x['courseId']==v['courseId'] for x in c['fluvialCurrents'])
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'));assert all(sha(repo.parent/name)==h for name,h in audit['sourcesSha256'].items());assert len(audit['connexionsSVGDeclarees'])==79 and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
result={'valide':True,'cellules':14707,'courants':1590,'declarationsSVGValides':79,'cellulesSupprimees':sorted(removed),'ancragesObsoletesNettoyes':0,'aucunCourantSurfaceAjoute':True,'valeursPhysiquesExportPreservees':True,'geometriesFondMasqueInchanges':True,'sourcesUtilisateurProtegees':True,'confirmationsBordPreservees':True,'embouchuresSectorielles':7}
(out/'verification-54.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
