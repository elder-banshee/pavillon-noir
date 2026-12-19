"""Vérification indépendante des valeurs, du périmètre et des raccords du lot50."""
from pathlib import Path
import json,gzip,hashlib,copy,re,xml.etree.ElementTree as ET,math
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Integration-Mississippi-50'
r=json.loads((out/'integration-50.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
prior=load(archive['natif']);raw=load(archive['export']);g=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));expected=copy.deepcopy(raw)
removed={'7_24','9_24','12_31','14_22','28_22','28_25'};assert set(r['cellulesSupprimees'])==removed
refs={v[k] for v in raw['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in raw['fluvialMouths']}
for k in removed:
 c=expected['cells'].pop(k);assert k not in refs and not c.get('fluvialCurrents') and not c.get('natureNav') and not c.get('domain') and c['source']=='calm' and c['dirToDeg'] is None
 assert all(c[k]==0 for k in ['xKnot','yKnot','speedKnot','maxSpeedKnot'])
expected['cells']['7_23']['fluvialCurrents'][0]['courseId']='mississippi-b'
links=[{'type':'fork','fromCourseId':'mississippi','fromCellKey':'8_24','toCourseId':'mississippi-b','toCellKey':'8_24'},{'type':'junction','fromCourseId':'mississippi-b','fromCellKey':'10_22','toCourseId':'mississippi','toCellKey':'10_22'}]
assert r['connexionsAjoutees']==links
expected['fluvialConnections']+=links
expected['fluvialCourses']['mississippi-b']['terminalPolicy']={'type':'junction'}
svg=(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');old={e.get('id'):e for e in ET.fromstring(archive['svg']).iter() if e.get('id')};mp={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')};assert set(old)==set(mp)
for k,e in old.items():
 attrs=dict(e.attrib);attrs.update(r['svgUpdates'].get(k,{}));assert mp[k].attrib==attrs,k
 assert mp[k].text==e.text and mp[k].tail==e.tail,k
# Exact source identity after removing only the newly added attributes.
tagmatch=re.search(r'<path\b[^>]*\bid="mississippi-b--axe"[^>]*>',svg);assert tagmatch
stripped=tagmatch[0]
for key,val in r['svgUpdates']['mississippi-b--axe'].items():
 import xml.sax.saxutils as sx
 stripped=stripped.replace(' '+key+'='+sx.quoteattr(val),'',1)
assert svg[:tagmatch.start()]+stripped+svg[tagmatch.end():]==archive['svg']
curve=parse_path(mp['mississippi-b--axe'].get('d'));vals=[float(v) for v in mp['mississippi--surface-2'].get('points').replace(',',' ').split()];surface=Polygon(list(zip(vals[::2],vals[1::2])))
for side,z,cell in [('start',curve.start,'8_24'),('end',curve.end,'10_22')]:
 assert surface.covers(Point(z.real,z.imag))
 c=g['cells'][cell];hex=Polygon([(c['x']+g['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+g['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)])
 assert hex.covers(Point(z.real,z.imag));assert {v['courseId'] for v in c['fluvialCurrents']}=={'mississippi','mississippi-b'}
 prefix='data-'+side+'-connection-';assert mp['mississippi-b--axe'].get(prefix+'status')=='declaree-verifiee' and mp['mississippi-b--axe'].get(prefix+'course')=='mississippi'
expected['fluvialCourses']['mississippi-b']['svgConnections']=[{'sourceSvgId':'mississippi-b--axe','extremite':side,'targetCourseId':'mississippi','targetSvgId':'mississippi--surface-2','status':'declaree-verifiee'} for side in ['start','end']]
expected['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
assert expected==g,'Grille non conforme à l’export et aux seules corrections autorisées'
assert raw['fluvialMouths']==g['fluvialMouths']==prior['fluvialMouths']
assert [v for v in g['fluvialMouths'] if v['courseId']=='mississippi']==[{'courseId':'mississippi','cellKey':'31_24'},{'courseId':'mississippi','cellKey':'30_25'}]
sector=set(r['secteur'])
for k in set(prior['cells'])|set(g['cells']):
 assert [v for v in prior['cells'].get(k,{}).get('fluvialCurrents',[]) if v['courseId'] not in sector]==[v for v in g['cells'].get(k,{}).get('fluvialCurrents',[]) if v['courseId'] not in sector]
for k,c in g['cells'].items():
 ids=[v['courseId'] for v in c.get('fluvialCurrents',[])];assert len(ids)==len(set(ids)) and all(cid in g['fluvialCourses'] for cid in ids)
assert len(g['cells'])==14716 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1596
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert all(sha(base/name)==h for name,h in r['sourcesSVGProtegees'].items())
for key,p in [('oceanSource',repo/'js/ocean-hex-grid.js'),('svgSource',base/'pavillon-noir-reference-fluviale.svg'),('zonesSource',repo/'js/zones-data.js')]:assert sha(p)==r['fichiersApresSha256'][key]
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'));assert all(sha(repo.parent/name)==h for name,h in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees'])==77 and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
result={'valide':True,'cellules':14716,'courants':1596,'declarationsSVGValides':77,'cellulesSupprimees':sorted(removed),'valeursPhysiquesExportPreservees':True,'sourcesUtilisateurProtegees':True,'geometriesFondMasqueInchanges':True,'connexionsOCEANAjoutees':2,'reaffectation7_23':'mississippi-b'}
(out/'verification-50.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
