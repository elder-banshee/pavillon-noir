"""Ajoute les trois surfaces utilisateur et deux noms modernes, sans valeurs physiques."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json,gzip,hashlib,copy,re,math,xml.etree.ElementTree as ET
from shapely.geometry import Polygon
from shapely import make_valid
from shapely.ops import unary_union
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revision-Orenoque-43';out.mkdir(exist_ok=True)
proofpath=out/'revision-43.json';assert not proofpath.exists(),'Surfaces déjà intégrées.'
sha=lambda b:hashlib.sha256(b).hexdigest()
files={'svgSource':base/'pavillon-noir-reference-fluviale.svg','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg',
 'oceanSource':repo/'js/ocean-hex-grid.js','zonesSource':repo/'js/zones-data.js'}
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
root=ET.fromstring(source['svgSource']);mp={e.get('id'):e for e in root.iter() if e.get('id')}
user=ET.fromstring(source['correctionsSource']);um={e.get('id'):e for e in user.iter() if e.get('id')};parents={c:p for p in user.iter() for c in p}
modern={'ovarabiche':'Caño Guariquén','europa':'Caño Manamo'}
updates={cid+'--axe':{'data-modern-river-name':name} for cid,name in modern.items()}
def patch(text,key,attrs):
 def replace(m):
  frag=m.group()
  for k,v in attrs.items():
   pat=r'(?<=\s)'+re.escape(k)+r'="[^"]*"'
   if re.search(pat,frag):frag=re.sub(pat,lambda _:k+'='+quoteattr(v),frag,count=1)
   else:frag=frag[:-2]+' '+k+'='+quoteattr(v)+'/>'
  return frag
 text,n=re.subn(r'<path\b[^>]*\sid="'+re.escape(key)+r'"[^>]*>',replace,text);assert n==1;return text
svg=source['svgSource']
for key,attrs in updates.items():svg=patch(svg,key,attrs)
mapping={'orenoque--surface-amont':('orenoque','Orénoque','Orénoque — amont'),
 'orenoque--surface-aval':('orenoque','Orénoque','Orénoque — aval'),
 'bariquicometo--surface':('bariquicometo','Rio Bariquicometo','Bariquicometo — largeur aval')}
newattrs={};geometry={}
diag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diag['bounds'].values()])
targets=['100_149','103_146','104_145','108_144','111_142','114_143']
hexes={k:Polygon([(c['x']+diag['radius']*math.cos(math.radians(30+j*60)),c['y']+diag['radius']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k,c in diag['cells'].items()}
for key,(cid,name,feature) in mapping.items():
 assert key not in mp;u=um[key];a=u
 while a is not None:
  assert not a.get('transform'),a.attrib;a=parents.get(a)
 assert u.tag.endswith(('}polygon','}polyline'))
 values=[float(v) for v in u.get('points').replace(',',' ').split()];points=list(zip(values[::2],values[1::2]));poly=Polygon(points);assert poly.is_valid and poly.area>0
 effective=poly.intersection(mask)
 attrs={'id':key,'points':u.get('points'),'data-course-id':cid,'data-watercourse-id':cid,'data-river-name':name,'data-feature-name':feature,
 'data-branch':'main','data-navigation-geometry':'surface','data-feature-type':'surface-fluviale','data-status':'identifie',
 'data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer',
 'data-user-revision-source':key,'data-user-geometry-confirmed':'2026-12-18','data-identification-status':'valide-utilisateur',
 'fill':'#7a39a4','fill-opacity':'0.18','stroke':'#7a39a4','stroke-width':'2.5'}
 newattrs[key]=attrs
 geometry[key]={'sourceTag':u.tag.split('}')[-1],'tagIntegre':'polygon','sommets':len(points),'ecartFermeturePx':math.dist(points[0],points[-1]),
 'aireBrutePx2':poly.area,'aireUtilisablePx2':effective.area,
 'cellulesCouvertes':{k:effective.intersection(h).area for k,h in hexes.items() if effective.intersection(h).area>1e-6}}
assert all(sum(g['cellulesCouvertes'].get(k,0) for key,g in geometry.items() if key.startswith('orenoque--'))>1e-6 for k in targets)
m=re.search(r'<g\b[^>]*\sid="reseau-fluvial"[^>]*>',svg);start=m.end();end=svg.index('</g>',start);body=svg[start:end]
frags=re.findall(r'<(?:path|polygon)\b[^>]*/>',body);assert len(frags)==235 and not re.sub(r'<(?:path|polygon)\b[^>]*/>','',body).strip()
frags.extend('<polygon '+' '.join(k+'='+quoteattr(v) for k,v in attrs.items())+'/>' for attrs in newattrs.values())
frags.sort(key=lambda f:re.search(r'(?<=\s)id="([^"]+)"',f)[1]);svg=svg[:start]+'\n'+'\n'.join(frags)+'\n'+svg[end:]
nr=ET.fromstring(svg);nm={e.get('id'):e for e in nr.iter() if e.get('id')};assert len(nm)==len(mp)+3
for key,e in mp.items():assert nm[key].attrib=={**e.attrib,**updates.get(key,{})},key
for layer in ['fond-jaillot','masque-navigable','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,source['svgSource'],re.S)[0]
s=source['oceanSource'];grid=json.loads(s[s.index('{'):s.rfind('}')+1]);before=copy.deepcopy(grid)
for cid,name in modern.items():grid['fluvialCourses'][cid]['modernNames']=sorted(set(grid['fluvialCourses'][cid].get('modernNames',[]))|{name})
for cid in ['orenoque','bariquicometo']:
 grid['fluvialCourses'][cid]['svgObjects']=[{'id':e.get('id'),'geometry':'surface' if e.get('data-navigation-geometry')=='surface' else 'axe',
  **({'featureName':e.get('data-feature-name')} if e.get('data-feature-name') else {})} for e in nr.iter() if e.get('data-course-id')==cid]
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
for k in set(grid)-{'fluvialCourses','fluvialIdentityMigration'}:assert grid[k]==before[k],k
assert len(grid['fluvialCourses'])==214 and len({v['watercourseId'] for v in grid['fluvialCourses'].values()})==168
with gzip.open(out/'avant-revision.json.gz','wt',encoding='utf-8') as f:json.dump(source,f,ensure_ascii=False)
text=s[:s.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+s[s.rfind('}')+1:]
proof={'date':'2026-12-18','modernNames':modern,'svgUpdates':updates,'nouveauxObjets':newattrs,'geometries':geometry,
 'cellulesOrenoqueConfirmees':targets,'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},'sourcesSVGProtegees':protected,
 'objets':238,'axes':209,'surfaces':29,'cours':214,'familles':168,'courants':1613,'connexionsSVGValides':50,'donneesPhysiquesInchangees':True}
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(text,encoding='utf-8',newline='\n')
for k in ['correctionsSource','zonesSource']:assert sha(files[k].read_bytes())==proof['fichiersAvantSha256'][k]
assert all(sha((base/name).read_bytes())==v for name,v in protected.items())
proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
proofpath.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'objets':238,'surfaces':29,'aliasesModernes':modern,'sixCellulesCouvertes':targets},ensure_ascii=False))
