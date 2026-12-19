"""Vérification indépendante exhaustive du lot57 intégré."""
from pathlib import Path
import json,gzip,copy,hashlib,re,xml.etree.ElementTree as ET
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Integration-Floride-57';r=json.loads((out/'integration-57.json').read_text(encoding='utf-8'));load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1]);sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:a=json.load(f)
prior=load(a['natif']);raw=load(a['export']);g=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));expected=copy.deepcopy(raw);sector=set(r['secteur'])
refs={v[k] for v in raw['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in raw['fluvialMouths']}
for k in r['cellulesSupprimees']:
 c=expected['cells'].pop(k);assert k not in refs and not c.get('fluvialCurrents') and not c.get('domain') and not c.get('natureNav') and c['source']=='calm' and c['dirToDeg'] is None
 assert all(c[n]==0 for n in ['xKnot','yKnot','speedKnot','maxSpeedKnot'])
expected['fluvialIdentityMigration']['svgSha256']=sha(base/'pavillon-noir-reference-fluviale.svg')
for cid,attrs in r['registreMetadataDerivees'].items():expected['fluvialCourses'][cid].update(attrs)
assert g==expected and len(g['cells'])==14695 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1580
for k in set(prior['cells'])|set(g['cells']):
 assert [v for v in prior['cells'].get(k,{}).get('fluvialCurrents',[]) if v['courseId'] not in sector]==[v for v in g['cells'].get(k,{}).get('fluvialCurrents',[]) if v['courseId'] not in sector]
for cid in prior['fluvialCourses']:
 if cid not in sector:assert prior['fluvialCourses'][cid]==g['fluvialCourses'][cid]
for cid,k in [('del-spirito-sancto','19_70')]:assert any(v['courseId']==cid for v in g['cells'][k]['fluvialCurrents'])
for k,c in g['cells'].items():
 ids=[v['courseId'] for v in c.get('fluvialCurrents',[])];assert len(ids)==len(set(ids)) and all(cid in g['fluvialCourses'] for cid in ids)
for v in g['fluvialConnections']:
 assert all(any(c['courseId']==v[side+'CourseId'] for c in g['cells'][v[side+'CellKey']].get('fluvialCurrents',[])) for side in ['from','to'])
for v in g['fluvialMouths']:assert any(c['courseId']==v['courseId'] for c in g['cells'][v['cellKey']].get('fluvialCurrents',[]))
svg=(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');old=a['svg']
added=r['objetsAjoutes'][0];pat=r'\n  <polygon\b[^>]*\sid="'+added+r'"[^>]*>';svg,n=re.subn(pat,'',svg);assert n==1
for key in r['svgUpdates']:
 pat=r'<path\b[^>]*\sid="'+re.escape(key)+r'"[^>]*>';newtag=re.search(pat,svg)[0];oldtag=re.search(pat,old)[0];svg=svg.replace(newtag,oldtag,1)
assert svg==old,'Changement SVG hors masque'
root=ET.fromstring((base/'pavillon-noir-reference-fluviale.svg').read_bytes());mp={e.get('id'):e for e in root.iter() if e.get('id')}
new=mp[r['objetsAjoutes'][0]];assert new.get('points')==next(e for e in ET.fromstring(a['corrections']).iter() if e.get('id')==new.get('id')).get('points')
assert new.get('data-course-id')=='del-spirito-sancto' and new.get('data-navigation-geometry')=='surface'
for k,attrs in r['svgUpdates'].items():assert all(mp[k].get(n)==v for n,v in attrs.items())
assert all(sha(base/name)==h for name,h in r['sourcesSVGProtegees'].items())
assert sha(repo/'js/zones-data.js')==r['fichiersApresSha256']['zonesSource'] and sha(repo/'js/ocean-hex-grid.js')==r['fichiersApresSha256']['oceanSource']
result={'valide':True,'exportEntierVerifie':True,'aucuneReintroductionHorsSecteur':True,'geometriesMetadonneesFondPreserves':True,'masqueSynchroniseEtSurfaceAjoutee':True,'affectationsConfirmeesPreservees':True,'videsSupprimes':3,'cellules':14695,'courants':1580}
(out/'verification-57.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
