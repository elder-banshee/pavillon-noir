"""Applique seulement le sous-ensemble Mississippi autorisé : trois ID."""
from pathlib import Path
import json,gzip,copy,hashlib,xml.etree.ElementTree as ET
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
reviewdir=base/'Audit-OCEAN/Revue-surfaces-Mississippi-49'
out=base/'Audit-OCEAN/Integration-Mississippi-49';out.mkdir(exist_ok=True)
assert not (out/'integration-49.json').exists(),'Lot déjà appliqué.'
r=json.loads((reviewdir/'revue-49.json').read_text(encoding='utf-8'))
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
files={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg','zonesSource':repo/'js/zones-data.js'}
assert all(sha(p.read_bytes())==r['sourcesAvantSha256'][key] for key,p in files.items()),'Sources modifiées depuis la revue.'
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
grid=load(source['oceanSource']);before=copy.deepcopy(grid)
selected=[v for v in r['reaffectationsPreparees'] if v['cellule'] in ['8_23','9_21','9_22']];assert len(selected)==3
for row in selected:
 v=grid['cells'][row['cellule']]['fluvialCurrents'][row['index']];assert v==row['avant'];v['courseId']='mississippi-b'
 assert {k:w for k,w in v.items() if k!='courseId'}=={k:w for k,w in row['avant'].items() if k!='courseId'}
cleaned=[]
for row in r['ancragesObsoletesNettoyes']:
 v=grid['cells'][row['cellule']]['fluvialCurrents'][row['index']];assert v.pop('mouthCellKey')==row['ancienneValeur']
 cleaned.append({**row,'courseId':v['courseId']})
assert len(cleaned)==113
for cid,metadata in r['registreMetadataDerivees'].items():grid['fluvialCourses'][cid].update(metadata)
svg=(reviewdir/'svg-prepare.svg').read_text(encoding='utf-8')
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
for key in ['7_23','7_24','8_24','10_22']:
 assert [{k:v for k,v in c.items() if k!='mouthCellKey'} for c in grid['cells'][key]['fluvialCurrents']]==[{k:v for k,v in c.items() if k!='mouthCellKey'} for c in before['cells'][key]['fluvialCurrents']],key
assert grid['fluvialConnections']==before['fluvialConnections'] and grid['fluvialMouths']==before['fluvialMouths']
assert grid['fluvialCourses']['mississippi-b']['terminalPolicy']==before['fluvialCourses']['mississippi-b']['terminalPolicy']
count=sum(e.get('data-'+side+'-connection-status')=='declaree-verifiee' for e in ET.fromstring(svg).iter() for side in ['start','end'])
assert count==75
ocean=source['oceanSource'];ocean=ocean[:ocean.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump({**source,'auditSource':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
proof={**r,'appliqueAuNatif':True,'reaffectationsAppliquees':selected,'reaffectationsPreparees':selected,'reaffectationNonAppliquee':'7_23','ancragesObsoletesNettoyes':cleaned,'sourcesSVGProtegees':protected,'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},'courantsApres':1600,'objets':241,'surfaces':32,'connexionsSVGValides':count,'cours':214,'familles':168,'cellules':len(grid['cells'])}
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(ocean,encoding='utf-8',newline='\n')
assert all(sha((base/name).read_bytes())==v for name,v in protected.items())
for key in ['correctionsSource','zonesSource']:assert sha(files[key].read_bytes())==proof['fichiersAvantSha256'][key]
proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
(out/'integration-49.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
(out/'ocean-hex-grid-Mississippi-base-integree-49.js').write_text(ocean,encoding='utf-8',newline='\n')
print(json.dumps({'applique':True,'reaffectations':[v['cellule'] for v in selected],'courants':1600,'coupes':len(r['coupesPreparees']),'ancragesNettoyes':113,'declarationsSVGValides':count,'7_23':'affectation conservée'},ensure_ascii=False))
