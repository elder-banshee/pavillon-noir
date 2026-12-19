"""Intégration autorisée des affluents Mississippi et des quatre suppressions."""
from pathlib import Path
from datetime import date
import json,gzip,copy,hashlib
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';review=b/'Audit-OCEAN/Revue-export-Affluents-Mississippi-58';out=b/'Audit-OCEAN/Integration-Affluents-Mississippi-58';out.mkdir(exist_ok=True);assert not (out/'integration-58.json').exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1]);r=json.loads((review/'revue-export.json').read_text(encoding='utf-8'));ids=set(r['secteur'])
files={'natif':repo/'js/ocean-hex-grid.js','export':b/'ocean-hex-grid→Mississippi.js','svg':b/'pavillon-noir-reference-fluviale.svg','zones':repo/'js/zones-data.js'};assert all(sha(p)==r['sourcesSha256'][k] for k,p in files.items());src={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};raw=load(src['export']);prior=load(src['natif']);g=copy.deepcopy(raw)
assert all(raw[k]==prior[k] for k in prior if k!='cells')
for k in prior['cells']:assert [v for v in prior['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]==[v for v in raw['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]
refs={v[k] for v in g['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in g['fluvialMouths']};removed=r['cellulesVidesSupprimeesCopie'];assert set(removed)=={'10_33','11_25','21_17','23_16'}
for k in removed:
 c=g['cells'].pop(k);assert k not in refs and not c.get('fluvialCurrents') and not c.get('domain') and not c.get('natureNav') and c['source']=='calm' and c['dirToDeg'] is None
 assert all(c[n]==0 for n in ['xKnot','yKnot','speedKnot','maxSpeedKnot'])
cleaned=[];mouthrefs={(v['courseId'],v['cellKey']) for v in g['fluvialMouths']}
for k,c in g['cells'].items():
 for i,v in enumerate(c.get('fluvialCurrents',[])):
  if v['courseId'] in ids and 'mouthCellKey' in v and (v['courseId'],v['mouthCellKey']) not in mouthrefs:cleaned.append({'cellule':k,'index':i,'courseId':v['courseId'],'ancienneValeur':v.pop('mouthCellKey')})
assert not cleaned
status={cid:{'cellReconciliation':'valide-utilisateur-'+date.today().isoformat()} for cid in sorted(ids)}
for cid,v in status.items():g['fluvialCourses'][cid].update(v)
g['fluvialIdentityMigration']['svgSha256']=sha(files['svg']);assert len(g['cells'])==14691 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1576
protected={p.name:sha(p) for p in b.glob('*.svg')};protected[files['export'].name]=sha(files['export'])
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump({**src,'audit':(b/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
s=src['natif'];ocean=s[:s.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+s[s.rfind('}')+1:]
proof={'date':date.today().isoformat(),'appliqueAuNatif':True,'secteur':sorted(ids),'cellulesSupprimees':removed,'ancragesObsoletesNettoyes':cleaned,'registreMetadataDerivees':status,'sourcesSVGProtegees':protected,'svgUpdates':{},'fichiersAvantSha256':{'oceanSource':sha(files['natif']),'svgSource':sha(files['svg'])},'courantsApres':1576,'cellules':14691,'objets':243,'surfaces':33,'connexionsSVGValides':79,'cours':214,'familles':168,'coupesAppliquees':[]}
files['natif'].write_text(ocean,encoding='utf-8',newline='\n');proof['fichiersApresSha256']={'oceanSource':sha(files['natif']),'svgSource':sha(files['svg']),'zonesSource':sha(files['zones'])};assert all(sha(b/name)==h for name,h in protected.items())
(out/'integration-58.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');(out/'ocean-hex-grid-Mississippi-base-integree-58.js').write_text(ocean,encoding='utf-8',newline='\n');print({'integre':True,'cellules':14691,'courants':1576,'ancragesObsoletes':len(cleaned)})
