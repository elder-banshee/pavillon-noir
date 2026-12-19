"""Intègre la passe Mississippi50 et les corrections explicitement validées."""
from pathlib import Path
import json,gzip,hashlib,copy,re,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
review=base/'Audit-OCEAN/Revue-export-Mississippi-50'
out=base/'Audit-OCEAN/Integration-Mississippi-50';out.mkdir(exist_ok=True)
assert not (out/'integration-50.json').exists(),'Lot déjà appliqué'
r=json.loads((review/'revue-export.json').read_text(encoding='utf-8'))
files={'natif':repo/'js/ocean-hex-grid.js','export':base/'ocean-hex-grid→Mississippi.js','svg':base/'pavillon-noir-reference-fluviale.svg','zones':repo/'js/zones-data.js'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert all(sha(p)==r['sourcesSha256'][k] for k,p in files.items()),'Source changée depuis revue'
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
raw=load(source['export']);g=copy.deepcopy(raw)
for k in r['cellulesVidesSupprimeesCopie']:del g['cells'][k]
v=g['cells']['7_23']['fluvialCurrents'][0];assert v['courseId']=='mississippi';v['courseId']='mississippi-b'
connections=r['relationsMississippiBManquantes'];assert len(connections)==2
for c in connections:assert c not in g['fluvialConnections'];g['fluvialConnections'].append(c)
g['fluvialCourses']['mississippi-b']['terminalPolicy']={'type':'junction'}
root=ET.fromstring(source['svg']);mp={e.get('id'):e for e in root.iter() if e.get('id')}
p=parse_path(mp['mississippi-b--axe'].get('d'));nums=[float(v) for v in mp['mississippi--surface-2'].get('points').replace(',',' ').split()];surface=Polygon(list(zip(nums[::2],nums[1::2])))
updates={}
for side,z in [('start',p.start),('end',p.end)]:
 assert surface.covers(Point(z.real,z.imag))
 prefix='data-'+side+'-connection-'
 updates.update({prefix+'course':'mississippi',prefix+'object':'mississippi--surface-2',prefix+'point':f'{z.real:.9f},{z.imag:.9f}',prefix+'gap-px':'0',prefix+'tolerance-px':'0.5',prefix+'status':'declaree-verifiee',prefix+'method':'extremite-dans-surface-verifiee'})
pattern=r'<path\b[^>]*\bid="mississippi-b--axe"[^>]*>'
m=re.search(pattern,source['svg']);assert m
assert not any(k in m[0] for k in updates)
tag=m[0];pos=len(tag)-2 if tag.endswith('/>') else len(tag)-1
tag=tag[:pos]+''.join(' '+k+'='+quoteattr(v) for k,v in updates.items())+tag[pos:]
svg=source['svg'][:m.start()]+tag+source['svg'][m.end():]
metadata={'svgConnections':[{'sourceSvgId':'mississippi-b--axe','extremite':side,'targetCourseId':'mississippi','targetSvgId':'mississippi--surface-2','status':'declaree-verifiee'} for side in ['start','end']]}
g['fluvialCourses']['mississippi-b'].update(metadata)
g['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
assert len(g['cells'])==14716 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1596
protected={str(p.relative_to(base)):sha(p) for p in base.glob('*.svg') if p!=files['svg']};protected[files['export'].name]=sha(files['export'])
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump({**source,'audit':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
ocean=source['natif'];ocean=ocean[:ocean.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
proof={'appliqueAuNatif':True,'secteur':r['secteur'],'sourcesAvantSha256':r['sourcesSha256'],'fichiersAvantSha256':{'oceanSource':sha(files['natif']),'svgSource':sha(files['svg'])},'cellulesSupprimees':r['cellulesVidesSupprimeesCopie'],'reaffectation':{'cellule':'7_23','avant':'mississippi','apres':'mississippi-b'},'connexionsAjoutees':connections,'svgUpdates':{'mississippi-b--axe':updates},'registreMetadataDerivees':{'mississippi-b':metadata},'sourcesSVGProtegees':protected,'courantsApres':1596,'cellules':14716,'objets':241,'surfaces':32,'connexionsSVGValides':77,'cours':214,'familles':168}
files['svg'].write_text(svg,encoding='utf-8',newline='\n');files['natif'].write_text(ocean,encoding='utf-8',newline='\n')
assert all(sha(base/name)==h for name,h in protected.items())
assert sha(files['zones'])==r['sourcesSha256']['zones']
proof['fichiersApresSha256']={'oceanSource':sha(files['natif']),'svgSource':sha(files['svg']),'zonesSource':sha(files['zones'])}
(out/'integration-50.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
(out/'ocean-hex-grid-Mississippi-base-integree-50.js').write_text(ocean,encoding='utf-8',newline='\n')
print(json.dumps({'applique':True,'cellules':len(g['cells']),'courants':1596,'connexionsAjoutees':2,'declarationsSVG':77},ensure_ascii=False))
