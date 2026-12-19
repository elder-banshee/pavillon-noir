"""Intègre l'export accepté avec les décisions textuelles prioritaires et coupe Saramacca."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json,gzip,copy,re,hashlib,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as SVGPath,Line
from shapely.geometry import Polygon,Point
from shapely import make_valid
from shapely.ops import unary_union
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Marateka-40';out.mkdir(exist_ok=True)
proofpath=out/'integration-40.json';assert not proofpath.exists(),'Intégration déjà effectuée.'
sha=lambda b:hashlib.sha256(b).hexdigest()
files={'oceanSource':repo/'js/ocean-hex-grid.js','svgSource':base/'pavillon-noir-reference-fluviale.svg',
 'exportSource':base/'ocean-hex-grid→Saramacca.js','zonesSource':repo/'js/zones-data.js',
 'planSource':repo/'tools/fluvial-research/corrections-donnees-ocean.json'}
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
before=load(source['oceanSource']);raw=load(source['exportSource'])
def remap(o):
 if isinstance(o,dict):return {('copanama-b' if k=='marateka-d' else k):remap(v) for k,v in o.items()}
 if isinstance(o,list):return [remap(v) for v in o]
 if o=='marateka-d':return 'copanama-b'
 if o=='marateka-d--axe':return 'copanama-b--axe'
 return o
grid=remap(raw);sector={'marateka','marateka-b','copanama','copanama-b','saramacca','marrawini-b'}
assert set(before)==set(grid) and set(before['cells'])==set(grid['cells']) and len(grid['cells'])==14743
for k in set(grid)-{'cells','fluvialCourses','fluvialConnections','fluvialMouths','fluvialIdentityMigration'}:assert grid[k]==before[k],k
assert set(grid['fluvialCourses'])==set(before['fluvialCourses'])
for cid,entry in grid['fluvialCourses'].items():
 if cid not in sector:assert entry==before['fluvialCourses'][cid],cid
changed=[k for k in grid['cells'] if grid['cells'][k]!=before['cells'][k]]
assert len(changed)==17
for k in changed:
 c=grid['cells'][k];assert 7970<c['x']<8380 and 4480<c['y']<4930
 old=[v for v in before['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in sector]
 new=[v for v in c.get('fluvialCurrents',[]) if v['courseId'] not in sector]
 assert old==new or k=='111_167' and old and old[0]['courseId']=='marrawini' and not new,k
assert [m for m in grid['fluvialMouths'] if m['courseId'] not in sector]==[m for m in before['fluvialMouths'] if m['courseId'] not in sector]
assert [c for c in grid['fluvialConnections'] if c['fromCourseId'] not in sector and c['toCourseId'] not in sector]==[c for c in before['fluvialConnections'] if c['fromCourseId'] not in sector and c['toCourseId'] not in sector]
root=ET.fromstring(source['svgSource']);mp={e.get('id'):e for e in root.iter() if e.get('id')}
curve=parse_path(mp['saramacca--axe'].get('d'));c=grid['cells']['107_164'];r=grid['radiusPx'];pts=[complex(c['x']+r*math.cos(math.radians(30+j*60)),c['y']+r*math.sin(math.radians(30+j*60))) for j in range(6)];h=Polygon([(z.real,z.imag) for z in pts])
exits=[]
for i,s in enumerate(curve):
 for a,b in zip(pts,pts[1:]+pts[:1]):
  for t,u in s.intersect(Line(a,b)):
   p=s.point(max(0,t-1e-5));q=s.point(min(1,t+1e-5))
   if h.covers(Point(p.real,p.imag)) and not h.covers(Point(q.real,q.imag)):exits.append((i,t))
assert len(exits)==1
i,t=exits[0];cut=curve[i].ilength(curve[i].length(0,t)-.25)
short=SVGPath(*list(curve)[:i],curve[i].cropped(0,cut))
assert h.contains(Point(short.end.real,short.end.imag))
diag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diag['bounds'].values()])
surface=parse_path(mp['marrawini--surface'].get('d'));points=[]
for s in surface:
 n=max(2,math.ceil(s.length()/.02));points.extend((s.point(j/n).real,s.point(j/n).imag) for j in range(n))
effective=make_valid(Polygon(points)).intersection(mask)
endpoint=parse_path(mp['marrawini-b--axe'].get('d')).end
assert effective.covers(Point(endpoint.real,endpoint.imag))
updates={'saramacca--axe':{'d':short.d(),'data-mouth-cell':'107_164','data-mouth-review':'confirme-utilisateur-2026-12-18','data-user-geometry-confirmed':'2026-12-18'},
 'marrawini-b--axe':{'data-end-connection-course':'marrawini','data-end-connection-object':'marrawini--surface',
 'data-end-connection-point':f'{endpoint.real:.9f},{endpoint.imag:.9f}','data-end-connection-gap-px':'0',
 'data-end-connection-tolerance-px':'0.5','data-end-connection-status':'declaree-verifiee',
 'data-end-connection-reviewed':'2026-12-18','data-end-connection-method':'contact-reel-surface-masque'}}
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
nm={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')}
for k,e in mp.items():assert nm[k].attrib=={**e.attrib,**updates.get(k,{})},k
for layer in ['fond-jaillot','masque-navigable','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,source['svgSource'],re.S)[0]
# La décision textuelle 107_164 prévaut sur les anciennes bouches encore dans l'export.
grid['fluvialMouths']=[m for m in grid['fluvialMouths'] if m['courseId']!='saramacca']+[{'courseId':'saramacca','cellKey':'107_164'}]
grid['fluvialCourses']['saramacca']['terminalPolicy']={'type':'sea','mouthMode':'single'}
removed=[]
for key in ['106_164','106_165']:
 cell=grid['cells'][key];currents=cell.get('fluvialCurrents',[])
 removed.extend({'cellule':key,'courant':v} for v in currents if v['courseId']=='saramacca')
 cell['fluvialCurrents']=[v for v in currents if v['courseId']!='saramacca']
 if not cell['fluvialCurrents']:del cell['fluvialCurrents']
 if key=='106_165':
  assert not cell.get('fluvialCurrents');assert cell['naturesNav']==['cotiere','fluviale']
  cell.pop('naturesNav');cell['natureNav']='cotiere'
assert len(removed)==2
cleaned=[]
for key,c in grid['cells'].items():
 for j,v in enumerate(c.get('fluvialCurrents',[])):
  if v['courseId'] in sector and 'mouthCellKey' in v:
   cleaned.append({'cellule':key,'index':j,'courseId':v['courseId'],'ancienAncrage':v.pop('mouthCellKey')})
assert len(cleaned)==10
entry=grid['fluvialCourses']['copanama-b'];entry.update({'watercourseId':'copanama','riverId':'Copanama','branch':'b'})
metadata={}
for cid in sorted(sector):
 refs=[]
 for e in nm.values():
  if e.get('data-course-id')!=cid:continue
  for side in ['start','end']:
   if e.get('data-'+side+'-connection-course'):
    refs.append({'sourceSvgId':e.get('id'),'extremite':side,'targetCourseId':e.get('data-'+side+'-connection-course'),'targetSvgId':e.get('data-'+side+'-connection-object'),'status':e.get('data-'+side+'-connection-status','declaree')})
 entry=grid['fluvialCourses'][cid];entry.update({'svgConnections':refs,'cellReconciliation':'valide-utilisateur-2026-12-18'})
 metadata[cid]={'svgConnections':refs,'cellReconciliation':'valide-utilisateur-2026-12-18'}
assert grid['fluvialCourses']['copanama']['terminalPolicy']=={'type':'sea','mouthMode':'single'}
assert [m for m in grid['fluvialMouths'] if m['courseId']=='copanama']==[{'courseId':'copanama','cellKey':'106_164'}]
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
plan=json.loads(source['planSource']);plan['embouchuresValidees']['saramacca']=['107_164'];plan['embouchuresValidees']['copanama']=['106_164']
assert len(grid['cells'])==14743 and sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1612
for cell in grid['cells'].values():
 ids=[v['courseId'] for v in cell.get('fluvialCurrents',[])];assert len(ids)==len(set(ids)) and all(cid in grid['fluvialCourses'] for cid in ids)
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump(source,f,ensure_ascii=False)
text=source['oceanSource'];text=text[:text.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+text[text.rfind('}')+1:]
proof={'date':'2026-12-18','sourceUtilisateur':files['exportSource'].name,'sourceSha256':sha(files['exportSource'].read_bytes()),
 'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},'sourcesSVGProtegees':protected,'svgUpdates':updates,
 'coupeSaramacca':{'segment':i,'tSortie':t,'tCoupe':cut,'margeLongitudinalePx':.25,'longueurRetireePx':curve.length()-short.length(),'dAvant':curve.d(),'dApres':short.d()},
 'cellulesExportModifiees':changed,'courantsRetiresHorsTerminal':removed,'ancragesNettoyes':cleaned,'registreMetadataDerivees':metadata,
 'secteur':sorted(sector),'cours':214,'familles':168,'courantsApres':1612,'cellules':14743,'connexionsSVGValides':49,
 'precisionsValidees':{'copanama111_164':'Origine sud confirmée par utilisateur ; axe à environ 0,795 px, pas de prolongement.'},
 'decisionsPrioritairesSurExport':['Saramacca embouchure unique 107_164, sea/single','Retrait des courants Saramacca 106_164/106_165 et nature côtière seule en 106_165']}
for k,s in [('svgSource',svg),('oceanSource',text),('planSource',json.dumps(plan,ensure_ascii=False,indent=2)+'\n')]:files[k].write_text(s,encoding='utf-8',newline='\n')
for k in ['exportSource','zonesSource']:assert sha(files[k].read_bytes())==proof['fichiersAvantSha256'][k]
assert all(sha((base/name).read_bytes())==value for name,value in protected.items())
proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
proofpath.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'coupeSaramaccaPx':proof['coupeSaramacca']['longueurRetireePx'],'courants':1612,'ancragesNettoyes':10,'connexionsSVG':49}))
