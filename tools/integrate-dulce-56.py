"""Intégration autorisée Dulce, masque utilisateur et nettoyage des vides."""
from pathlib import Path
from datetime import date
from xml.sax.saxutils import quoteattr
import json,gzip,copy,hashlib,re,subprocess,xml.etree.ElementTree as ET
from shapely.geometry import Polygon,shape
from shapely.ops import unary_union
from shapely import make_valid
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';review=base/'Audit-OCEAN/Revue-export-Dulce-56';out=base/'Audit-OCEAN/Integration-Dulce-56';out.mkdir(exist_ok=True)
assert not (out/'integration-56.json').exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
r=json.loads((review/'revue-export.json').read_text(encoding='utf-8'));ids=set(r['secteur'])
files={'natif':repo/'js/ocean-hex-grid.js','export':base/'ocean-hex-grid→Dulce.js','svg':base/'pavillon-noir-reference-fluviale.svg','zones':repo/'js/zones-data.js'}
assert all(sha(files[k])==r['sourcesSha256'][k] for k in ['natif','svg'])
src={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};raw=load(src['export']);prior=load(src['natif'])
with gzip.open(review/'avant-revue.json.gz','rt',encoding='utf-8') as f:rev=load(json.load(f)['export'])
assert all(raw[k]==rev[k] for k in rev if k!='cells') and set(raw['cells'])==set(rev['cells'])
changed=[k for k in rev['cells'] if rev['cells'][k]!=raw['cells'][k]];assert set(changed)=={'77_43','85_64'}
for k,cid,angle in [('77_43','pech',300),('85_64','n-segovia',0)]:
 a=rev['cells'][k];b=raw['cells'][k];assert {n:v for n,v in a.items() if n!='fluvialCurrents'}=={n:v for n,v in b.items() if n!='fluvialCurrents'}
 u=a['fluvialCurrents'][0];v=b['fluvialCurrents'][0];ignore={'xKnot','yKnot','dirToDeg','mouthCellKey'}
 assert len(a['fluvialCurrents'])==len(b['fluvialCurrents'])==1 and v['courseId']==cid and v['dirToDeg']==angle
 assert {n:w for n,w in u.items() if n not in ignore}=={n:w for n,w in v.items() if n not in ignore}
for k in prior['cells']:
 assert [v for v in prior['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]==[v for v in raw['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]
before=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))['bounds']
js="const fs=require('fs'),vm=require('vm');let c={};vm.createContext(c);vm.runInContext(fs.readFileSync('js/zones-data.js','utf8')+';this.b=ZONES_OCEAN_BOUNDS',c);process.stdout.write(JSON.stringify(c.b));"
after=json.loads(subprocess.check_output(['node','-e',js],cwd=repo,encoding='utf-8'));keys=[k for k in after if after[k]!=before[k]];assert keys==['ocean-bounds-atlantique']
geom=lambda b:unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in b.values()]);mask=geom(after);delta=geom(before).symmetric_difference(mask);assert delta.bounds==(3001.,3183.,3107.,3461.)
objects=json.loads((review/'geometries-revue.json').read_text(encoding='utf-8'));maskcheck={o['svgId']:shape(o['geometry']).difference(mask).length for o in objects if o['svgId'] in ['granda--axe','guaiapo--axe','xagua--axe','xagua-b--axe']}
assert maskcheck['granda--axe']<1e-6 and maskcheck['guaiapo--axe']<1e-6,maskcheck
svg=src['svg'];updates={}
for key in keys:
 z=after[key]['zone'];d=' '.join(' '.join(('M' if i==0 else 'L')+str(p[0])+','+str(p[1]) for i,p in enumerate(ring))+' Z' for ring in [z['exterior']]+z.get('holes',[]))
 def replace(m):
  v,n=re.subn(r'(?<=\s)d="[^"]*"',lambda _:'d='+quoteattr(d),m[0],count=1);assert n==1;return v
 svg,n=re.subn(r'<path\b[^>]*\sid="'+re.escape(key)+r'"[^>]*>',replace,svg);assert n==1;updates[key]={'d':d}
old={e.get('id'):e for e in ET.fromstring(src['svg']).iter() if e.get('id')};new={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')};assert set(old)==set(new)
for k,e in old.items():assert new[k].attrib=={**e.attrib,**updates.get(k,{})} and new[k].text==e.text,k
# Exact source replacement affects only the specified mask path, preserving embedded background and other XML.
g=copy.deepcopy(raw);removed=r['cellulesVidesSupprimeesCopie'];assert set(removed)=={'74_35','76_36','77_62','78_42','80_56'}
refs={v[k] for v in g['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in g['fluvialMouths']}
for k in removed:
 c=g['cells'].pop(k);assert k not in refs and not c.get('fluvialCurrents') and not c.get('domain') and not c.get('natureNav') and c['source']=='calm' and c['dirToDeg'] is None
 assert all(c[n]==0 for n in ['xKnot','yKnot','speedKnot','maxSpeedKnot'])
assert not r['ancragesObsoletesNettoyesCopie']
status={cid:{'cellReconciliation':'valide-utilisateur-'+date.today().isoformat()} for cid in sorted(ids)}
for cid,attrs in status.items():g['fluvialCourses'][cid].update(attrs)
g['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
assert len(g['cells'])==14698 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1583
protected={p.name:sha(p) for p in base.glob('*.svg') if p!=files['svg']};protected[files['export'].name]=sha(files['export'])
archive={**src,'exportRevue':rev,'boundsAvant':before,'boundsApres':after,'audit':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')}
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump(archive,f,ensure_ascii=False)
ocean=src['natif'];ocean=ocean[:ocean.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
proof={'appliqueAuNatif':True,'secteur':sorted(ids),'cellulesSupprimees':removed,'ancragesObsoletesNettoyes':[],'registreMetadataDerivees':status,'sourcesSVGProtegees':protected,'fichiersAvantSha256':{'oceanSource':sha(files['natif']),'svgSource':sha(files['svg'])},'svgUpdates':updates,'masqueApres':after,'deltaEmprise':list(delta.bounds),'deltaAirePx2':delta.area,'controleHorsMasquePx':maskcheck,'directionsFinalesModifiees':changed,'courantsApres':1583,'cellules':14698,'objets':242,'surfaces':32,'connexionsSVGValides':79,'cours':214,'familles':168,'coupesAppliquees':[]}
files['svg'].write_text(svg,encoding='utf-8',newline='\n');files['natif'].write_text(ocean,encoding='utf-8',newline='\n')
proof['fichiersApresSha256']={'oceanSource':sha(files['natif']),'svgSource':sha(files['svg']),'zonesSource':sha(files['zones'])}
assert all(sha(base/name)==h for name,h in protected.items())
(out/'integration-56.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');(out/'ocean-hex-grid-Dulce-base-integree-56.js').write_text(ocean,encoding='utf-8',newline='\n');print(json.dumps(proof,ensure_ascii=False)[:500])
