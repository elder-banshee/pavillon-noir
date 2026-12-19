"""Synchronise seulement le masque utilisateur ; export physique laissé en revue."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json,gzip,hashlib,re,subprocess,xml.etree.ElementTree as ET
from shapely.geometry import Polygon
from shapely import make_valid
from shapely.ops import unary_union
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revue-export-Ovarabiche-41';out.mkdir(exist_ok=True)
proofpath=out/'masque-41.json';assert not proofpath.exists(),'Synchronisation déjà effectuée.'
sha=lambda b:hashlib.sha256(b).hexdigest()
files={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','zonesSource':repo/'js/zones-data.js','exportSource':base/'ocean-hex-grid→Ovarabiche.js'}
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
before=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))['bounds']
js="const fs=require('fs'),vm=require('vm');let c={};vm.createContext(c);vm.runInContext(fs.readFileSync('js/zones-data.js','utf8')+';this.b=ZONES_OCEAN_BOUNDS',c);process.stdout.write(JSON.stringify(c.b));"
after=json.loads(subprocess.check_output(['node','-e',js],cwd=repo,encoding='utf-8'))
changed=[k for k in after if after[k]!=before[k]];assert changed==['ocean-bounds-atlantique']
geom=lambda b:unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in b.values()])
delta=geom(before).symmetric_difference(geom(after));assert delta.bounds==(7070.,4098.,7201.,4198.)
svg=source['svgSource'];updates={}
for key in changed:
 z=after[key]['zone'];d=' '.join(' '.join(('M' if i==0 else 'L')+str(p[0])+','+str(p[1]) for i,p in enumerate(r))+' Z' for r in [z['exterior']]+z.get('holes',[]))
 def replace(m):
  v,n=re.subn(r'(?<=\s)d="[^"]*"',lambda _:'d='+quoteattr(d),m.group(),count=1);assert n==1;return v
 svg,n=re.subn(r'<path\b[^>]*\sid="'+re.escape(key)+r'"[^>]*>',replace,svg);assert n==1;updates[key]={'d':d}
old={e.get('id'):e for e in ET.fromstring(source['svgSource']).iter() if e.get('id')};new={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')}
assert set(old)==set(new)
for k,e in old.items():assert new[k].attrib=={**e.attrib,**updates.get(k,{})},k
for layer in ['fond-jaillot','reseau-fluvial','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,source['svgSource'],re.S)[0]
s=source['oceanSource'];grid=json.loads(s[s.index('{'):s.rfind('}')+1]);grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
ocean=s[:s.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+s[s.rfind('}')+1:]
with gzip.open(out/'avant-synchronisation.json.gz','wt',encoding='utf-8') as f:json.dump(source,f,ensure_ascii=False)
proof={'date':'2026-12-18','masqueAvant':before,'masqueApres':after,'deltaEmprise':list(delta.bounds),'deltaAirePx2':delta.area,'svgUpdates':updates,'exportNonIntegre':True,
 'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},'sourcesSVGProtegees':protected}
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(ocean,encoding='utf-8',newline='\n')
for k in ['zonesSource','exportSource']:assert sha(files[k].read_bytes())==proof['fichiersAvantSha256'][k]
assert all(sha((base/name).read_bytes())==value for name,value in protected.items())
proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
proofpath.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'masqueSynchronise':changed,'deltaAirePx2':delta.area,'exportNonIntegre':True}))
