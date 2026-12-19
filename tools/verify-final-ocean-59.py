"""Vérification indépendante exhaustive du lot59 intégré."""
from pathlib import Path
import json,gzip,copy,hashlib,re,xml.etree.ElementTree as ET
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Cloture-OCEAN-59';r=json.loads((out/'integration-59.json').read_text(encoding='utf-8'));load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1]);sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:a=json.load(f)
prior=load(a['natif']);raw=load(a['export']);g=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));expected=copy.deepcopy(raw);sector=set(r['secteur'])
refs={v[k] for v in raw['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in raw['fluvialMouths']}
for k in r['cellulesSupprimees']:
 c=expected['cells'].pop(k);assert k not in refs and not c.get('fluvialCurrents') and not c.get('domain') and not c.get('natureNav') and c['source']=='calm' and c['dirToDeg'] is None
 assert all(c[n]==0 for n in ['xKnot','yKnot','speedKnot','maxSpeedKnot'])
expected['fluvialIdentityMigration']['svgSha256']=sha(base/'pavillon-noir-reference-fluviale.svg')
for cid,attrs in r['registreMetadataDerivees'].items():expected['fluvialCourses'][cid].update(attrs)
assert g==expected and len(g['cells'])==14688 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1573
for k in set(prior['cells'])|set(g['cells']):
 assert [v for v in prior['cells'].get(k,{}).get('fluvialCurrents',[]) if v['courseId'] not in sector]==[v for v in g['cells'].get(k,{}).get('fluvialCurrents',[]) if v['courseId'] not in sector]
for cid in prior['fluvialCourses']:
 if cid not in sector:assert prior['fluvialCourses'][cid]==g['fluvialCourses'][cid]
for cid,k in r['confirmationsAvecCourant']:assert any(v['courseId']==cid for v in g['cells'][k]['fluvialCurrents'])
for k,c in g['cells'].items():
 ids=[v['courseId'] for v in c.get('fluvialCurrents',[])];assert len(ids)==len(set(ids)) and all(cid in g['fluvialCourses'] for cid in ids)
for v in g['fluvialConnections']:
 assert all(any(c['courseId']==v[side+'CourseId'] for c in g['cells'][v[side+'CellKey']].get('fluvialCurrents',[])) for side in ['from','to'])
for v in g['fluvialMouths']:assert any(c['courseId']==v['courseId'] for c in g['cells'][v['cellKey']].get('fluvialCurrents',[]))
assert (base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8')==a['svg']
assert (repo/'js/zones-data.js').read_text(encoding='utf-8')==a['zones']
assert all(sha(base/name)==h for name,h in r['sourcesSVGProtegees'].items())
assert sha(repo/'js/ocean-hex-grid.js')==r['fichiersApresSha256']['oceanSource']
for cid,k in r['confirmationsSansCourant']:assert not any(v['courseId']==cid for v in g['cells'][k].get('fluvialCurrents',[]))
assert any(v['courseId']=='auzuelos' for v in g['cells']['94_69'].get('fluvialCurrents',[]))
refs={(v['courseId'],v['cellKey']) for v in g['fluvialMouths']}
assert all((v['courseId'],v['mouthCellKey']) in refs for c in g['cells'].values() for v in c.get('fluvialCurrents',[]) if v['courseId'] in sector and 'mouthCellKey' in v)
result={'valide':True,'exportEntierVerifie':True,'aucuneReintroductionHorsSecteur':True,'svgMasqueEtSourcesUtilisateurPreserves':True,'affectationsConfirmeesPreservees':True,'videsSupprimes':3,'ancragesObsoletes':0,'cellules':14688,'courants':1573}
(out/'verification-59.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(result)
