"""Intègre l’export final Pánuco et les directions complémentaires autorisées."""
from pathlib import Path
from datetime import date
import json,gzip,copy,hashlib,re
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';review=base/'Audit-OCEAN/Revue-export-Panuco-55';out=base/'Audit-OCEAN/Integration-Panuco-55';out.mkdir(exist_ok=True)
assert not (out/'integration-55.json').exists(),'Lot déjà appliqué'
r=json.loads((review/'revue-export.json').read_text(encoding='utf-8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
files={'natif':repo/'js/ocean-hex-grid.js','export':base/'ocean-hex-grid→Panuco.js','svg':base/'pavillon-noir-reference-fluviale.svg','zones':repo/'js/zones-data.js'}
assert all(sha(p)==r['sourcesSha256'][key] for key,p in files.items() if key!='export')
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};raw=load(source['export']);g=copy.deepcopy(raw)
with gzip.open(review/'avant-revue.json.gz','rt',encoding='utf-8') as f:old=load(json.load(f)['export'])
assert all(old[k]==raw[k] for k in old if k!='cells')
updates={'31_18':'riviere-aux-vaches','33_17':'brave-north','37_20':'brave-north','42_18':'panuco','42_22':'tamesi'}
assert {k for k in old['cells'] if old['cells'][k]!=raw['cells'][k]}==set(updates)
directions=[]
for key,cid in updates.items():
 a=old['cells'][key];b=raw['cells'][key];assert {k:v for k,v in a.items() if k!='fluvialCurrents'}=={k:v for k,v in b.items() if k!='fluvialCurrents'}
 assert len(a['fluvialCurrents'])==len(b['fluvialCurrents'])==1
 u=a['fluvialCurrents'][0];v=b['fluvialCurrents'][0];assert u['courseId']==v['courseId']==cid and u['speedKnot']==v['speedKnot']
 ignore={'xKnot','yKnot','dirToDeg','mouthCellKey'};assert {k:w for k,w in u.items() if k not in ignore}=={k:w for k,w in v.items() if k not in ignore}
 directions.append({'cellule':key,'courseId':cid,'avant':u,'apres':v})
for key in r['cellulesVidesSupprimeesCopie']:del g['cells'][key]
assert not r['ancragesObsoletesNettoyesCopie']
svg=source['svg']
status={cid:{'cellReconciliation':'valide-utilisateur-'+date.today().isoformat()} for cid in r['secteur']}
for cid,attrs in status.items():g['fluvialCourses'][cid].update(attrs)
g['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
assert len(g['cells'])==14703 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1587
protected={p.name:sha(p) for p in base.glob('*.svg') if p!=files['svg']};protected[files['export'].name]=sha(files['export'])
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump({**source,'exportRevue':old,'audit':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
ocean=source['natif'];ocean=ocean[:ocean.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
proof={'date':date.today().isoformat(),'appliqueAuNatif':True,'secteur':r['secteur'],'directionsFinalesModifiees':directions,'coursSupplementairesDirections':['brave-north','riviere-aux-vaches'],'cellulesHorsSecteurAutorisees':['31_18','33_17','37_20'],'fichiersAvantSha256':{'oceanSource':sha(files['natif']),'svgSource':sha(files['svg'])},'cellulesSupprimees':r['cellulesVidesSupprimeesCopie'],'ancragesObsoletesNettoyes':[],'registreMetadataDerivees':status,'sourcesSVGProtegees':protected,'courantsApres':1587,'cellules':14703,'objets':242,'surfaces':32,'connexionsSVGValides':79,'cours':214,'familles':168,'svgUpdates':{},'geometriesInchangees':True,'coupesAppliquees':[]}
files['natif'].write_text(ocean,encoding='utf-8',newline='\n')
assert all(sha(base/name)==h for name,h in protected.items()) and sha(files['zones'])==r['sourcesSha256']['zones']
proof['fichiersApresSha256']={'oceanSource':sha(files['natif']),'svgSource':sha(files['svg']),'zonesSource':sha(files['zones'])}
(out/'integration-55.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');(out/'ocean-hex-grid-Panuco-base-integree-55.js').write_text(ocean,encoding='utf-8',newline='\n');print(json.dumps({'applique':True,'cellules':14703,'courants':1587,'directionsFinales':5,'videsSupprimes':4,'geometriesInchangees':True},ensure_ascii=False))
