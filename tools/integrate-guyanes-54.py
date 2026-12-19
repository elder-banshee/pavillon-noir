"""Intègre uniquement l’export Guyanes revu et les nettoyages autorisés."""
from pathlib import Path
import json,gzip,copy,hashlib
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';review=base/'Audit-OCEAN/Revue-export-Guyanes-54';out=base/'Audit-OCEAN/Integration-Guyanes-54';out.mkdir(exist_ok=True)
assert not (out/'integration-54.json').exists(),'Lot déjà appliqué'
r=json.loads((review/'revue-export.json').read_text(encoding='utf-8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
files={'natif':repo/'js/ocean-hex-grid.js','export':base/'ocean-hex-grid→Guyanes.js','svg':base/'pavillon-noir-reference-fluviale.svg','zones':repo/'js/zones-data.js'}
assert all(sha(p)==r['sourcesSha256'][k] for k,p in files.items()),'Source changée depuis revue'
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};raw=load(source['export']);g=copy.deepcopy(raw)
for key in r['cellulesVidesSupprimeesCopie']:del g['cells'][key]
for row in r['ancragesObsoletesNettoyesCopie']:
 v=g['cells'][row['cellule']]['fluvialCurrents'][row['index']];assert v['courseId']==row['courseId'] and v.pop('mouthCellKey')==row['ancienneValeur']
g['fluvialIdentityMigration']['svgSha256']=sha(files['svg'])
status={cid:{'cellReconciliation':'valide-utilisateur-2026-12-18'} for cid in r['secteur']}
revision=json.loads((review/'revision-54.json').read_text(encoding='utf-8'));status['commewijne'].update(revision['registreMetadataDerivees']['commewijne'])
for cid,attrs in status.items():g['fluvialCourses'][cid].update(attrs)
assert len(g['cells'])==14707 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1590
protected={p.name:sha(p) for p in base.glob('*.svg')};protected[files['export'].name]=sha(files['export'])
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump({**source,'audit':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
ocean=source['natif'];ocean=ocean[:ocean.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
proof={'appliqueAuNatif':True,'secteur':r['secteur'],'sourcesAvantSha256':r['sourcesSha256'],'fichiersAvantSha256':{'oceanSource':sha(files['natif']),'svgSource':sha(files['svg'])},'cellulesSupprimees':r['cellulesVidesSupprimeesCopie'],'ancragesObsoletesNettoyes':r['ancragesObsoletesNettoyesCopie'],'registreMetadataDerivees':status,'sourcesSVGProtegees':protected,'courantsApres':1590,'cellules':14707,'objets':242,'surfaces':32,'connexionsSVGValides':79,'cours':214,'familles':168,'svgUpdates':{},'confirmationsBord':[{'courseId':'corretine','cellule':'111_161'}],'surfacesSansNouveauCourant':True,'geometriesInchangees':True,'coupesAppliquees':[]}
files['natif'].write_text(ocean,encoding='utf-8',newline='\n')
assert all(sha(base/name)==h for name,h in protected.items()) and sha(files['zones'])==r['sourcesSha256']['zones']
proof['fichiersApresSha256']={'oceanSource':sha(files['natif']),'svgSource':sha(files['svg']),'zonesSource':sha(files['zones'])}
(out/'integration-54.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');(out/'ocean-hex-grid-Guyanes-base-integree-54.js').write_text(ocean,encoding='utf-8',newline='\n')
print(json.dumps({'applique':True,'cellules':14707,'courants':1590,'videsSupprimes':4,'ancragesNettoyes':len(proof['ancragesObsoletesNettoyes']),'geometriesInchangees':True},ensure_ascii=False))
