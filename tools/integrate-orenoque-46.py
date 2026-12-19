"""Intégration ciblée de l'export accepté, des formes et des quatre coupes."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json,gzip,hashlib,copy,re,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point
from shapely import make_valid
from shapely.ops import unary_union,nearest_points
from scipy.optimize import minimize_scalar

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Orenoque-46';out.mkdir(exist_ok=True)
assert not (out/'integration-46.json').exists(),'Intégration déjà effectuée.'
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
sha=lambda b:hashlib.sha256(b).hexdigest()
review=json.loads((base/'Audit-OCEAN/Revue-export-Orenoque-45/revue-export.json').read_text(encoding='utf-8'))
assert all(sha((repo.parent/p).read_bytes())==v for p,v in review['sourcesSha256'].items()),'Sources modifiées depuis la revue45.'
files={'oceanSource':repo/'js/ocean-hex-grid.js','svgSource':base/'pavillon-noir-reference-fluviale.svg','zonesSource':repo/'js/zones-data.js',
 'exportSource':base/'ocean-hex-grid→Orenoque.js.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections-01.svg'}
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
before=load(source['oceanSource']);grid=load(source['exportSource']);ids=set(review['couverture'])
protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
assert set(before)==set(grid) and set(before['cells'])==set(grid['cells'])
assert set(before['fluvialCourses'])==set(grid['fluvialCourses'])
for cid in set(grid['fluvialCourses'])-ids:assert grid['fluvialCourses'][cid]==before['fluvialCourses'][cid],cid
for k in set(grid)-{'cells','fluvialCourses','fluvialConnections','fluvialMouths'}:assert grid[k]==before[k],k
for prop in ['fluvialConnections','fluvialMouths']:
 def outside(row):return row.get('courseId') not in ids if prop=='fluvialMouths' else row['fromCourseId'] not in ids and row['toCourseId'] not in ids
 assert [v for v in grid[prop] if outside(v)]==[v for v in before[prop] if outside(v)]
for key in before['cells']:
 a,b=before['cells'][key],grid['cells'][key]
 assert [v for v in a.get('fluvialCurrents',[]) if v['courseId'] not in ids]==[v for v in b.get('fluvialCurrents',[]) if v['courseId'] not in ids],key
 if a!=b:
  assert any(v['courseId'] in ids for v in a.get('fluvialCurrents',[])+b.get('fluvialCurrents',[])),key
  assert {k:v for k,v in a.items() if k not in ['fluvialCurrents','domain','natureNav','natureNavSource','naturesNav']}=={k:v for k,v in b.items() if k not in ['fluvialCurrents','domain','natureNav','natureNavSource','naturesNav']},key

root=ET.fromstring(source['svgSource']);mp={e.get('id'):e for e in root.iter() if e.get('id')}
user=ET.fromstring(source['correctionsSource']);um={e.get('id'):e for e in user.iter() if e.get('id')}
assert user.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in user.iter())
updates={};removals={};imported={}
def update(key,attrs,remove=()):
 updates.setdefault(key,{}).update(attrs);removals.setdefault(key,set()).update(remove)
 for attr in remove:mp[key].attrib.pop(attr,None)
 mp[key].attrib.update(attrs)
for key in ['bariquicometo--axe','coyrama--axe','orenoque--axe-amont','san-juan-monagas--axe']:
 uk='san-juan-monagas--axe_1_' if key=='san-juan-monagas--axe' else key
 update(key,{'d':um[uk].get('d')});imported[key]=uk
assert len(review['coupesPreparees'])==4
cuts=[]
for cut in review['coupesCandidates']:
 if cut['svgId'] not in review['coupesPreparees']:continue
 update(cut['svgId'],{'d':cut['dPropose']});cuts.append(cut)

diag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diag['bounds'].values()])
curves={};surfaces={}
for key,e in mp.items():
 if not e.get('data-course-id'):continue
 if e.get('data-navigation-geometry')!='surface':curves[key]=parse_path(e.get('d'));continue
 if e.get('points'):
  nums=[float(x) for x in e.get('points').replace(',',' ').split()];poly=Polygon(list(zip(nums[::2],nums[1::2])))
 else:
  points=[]
  for seg in parse_path(e.get('d')):
   n=max(2,math.ceil(seg.length()/.1));points.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
  poly=Polygon(points)
 surfaces[key]=make_valid(poly).intersection(mask)
def best_target(cid,z):
 choices=[]
 for key,g in surfaces.items():
  if mp[key].get('data-course-id')!=cid:continue
  point=nearest_points(Point(z.real,z.imag),g)[1];q=complex(point.x,point.y)
  choices.append((abs(q-z),key,q,None,None))
 if any(v[0]<1e-7 for v in choices):return min(choices,key=lambda v:v[0])
 for key,p in curves.items():
  if mp[key].get('data-course-id')!=cid:continue
  for i,seg in enumerate(p):
   best=min((v[0] for v in choices),default=float('inf'))
   if min(abs(seg.start-z),abs(seg.end-z))>seg.length()+best:continue
   sol=minimize_scalar(lambda t:abs(seg.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-14})
   for t in [0.,1.,float(sol.x)]:choices.append((abs(seg.point(t)-z),key,seg.point(t),i,t))
 return min(choices,key=lambda v:v[0])
def valid_existing(key,side,target):
 e=mp[key];prefix='data-'+side+'-connection-'
 try:
  assert e.get(prefix+'status')=='declaree-verifiee' and e.get(prefix+'course')==target
  tk=e.get(prefix+'object');z=complex(*[float(v) for v in e.get(prefix+'point').split(',')]);p=curves[key];origin=p.start if side=='start' else p.end
  gap=abs(origin-z);assert gap<=float(e.get(prefix+'tolerance-px'))+1e-8 and abs(gap-float(e.get(prefix+'gap-px')))<1e-6
  if tk in surfaces:assert surfaces[tk].distance(Point(z.real,z.imag))<.001
  else:assert abs(curves[tk][int(e.get(prefix+'target-segment'))].point(float(e.get(prefix+'target-t')))-z)<1e-6
  return True
 except (AssertionError,TypeError,ValueError,KeyError,IndexError):return False
new=[];changed=[];contacts=[]
for c in grid['fluvialConnections']:
 a,b=c['fromCourseId'],c['toCourseId']
 if a not in ids and b not in ids:continue
 sc,tc,side=(b,a,'start') if c['type']=='fork' else (a,b,'end')
 candidates=[key for key in curves if mp[key].get('data-course-id')==sc]
 if not candidates:
  sc,tc,side=(a,b,'end') if c['type']=='fork' else (b,a,'start')
  candidates=[key for key in curves if mp[key].get('data-course-id')==sc]
 options=[]
 for key in candidates:
  p=curves[key];z=p.start if side=='start' else p.end;target=best_target(tc,z);options.append((target[0],key,z,target))
 gap,key,z,target=min(options,key=lambda v:v[0]);assert gap<=.5,(c,key,gap)
 if valid_existing(key,side,tc):continue
 assert sc in ids,'Ne pas modifier un objet source hors secteur.'
 prefix='data-'+side+'-connection-';existing=mp[key].get(prefix+'status')=='declaree-verifiee'
 _,tk,point,seg,t=target
 attrs={prefix+'course':tc,prefix+'object':tk,prefix+'point':f'{point.real:.9f},{point.imag:.9f}',prefix+'gap-px':f'{gap:.9f}',prefix+'tolerance-px':'0.5',prefix+'status':'declaree-verifiee',prefix+'reviewed':'2026-12-18',prefix+'method':'entree-surface-verifiee' if tk in surfaces else 'projection-axe-controlee'}
 remove=[]
 if tk in surfaces:remove=[prefix+'target-segment',prefix+'target-t']
 else:attrs.update({prefix+'target-segment':str(seg),prefix+'target-t':f'{t:.15f}'})
 update(key,attrs,remove);(changed if existing else new).append({'sourceSvgId':key,'extremite':side,'targetSvgId':tk,'courseIdCible':tc,'gapPx':gap})
 contacts.append({'declarationOcean':c,'sourceSvgId':key,'extremite':side,'targetSvgId':tk,'point':[point.real,point.imag],'gapPx':gap})

svg=source['svgSource']
for key,attrs in updates.items():
 def replace(m):
  frag=m.group()
  for name in removals.get(key,set()):frag=re.sub(r'\s'+re.escape(name)+r'="[^"]*"','',frag)
  for name,value in attrs.items():
   pat=r'(?<=\s)'+re.escape(name)+r'="[^"]*"'
   if re.search(pat,frag):frag=re.sub(pat,lambda _:name+'='+quoteattr(value),frag,count=1)
   else:frag=frag[:-2]+' '+name+'='+quoteattr(value)+'/>'
  return frag
 svg,n=re.subn(r'<path\b[^>]*\sid="'+re.escape(key)+r'"[^>]*>',replace,svg);assert n==1,key
after={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')};assert set(after)==set(mp)
for key,e in mp.items():assert after[key].attrib==e.attrib,key
for layer in ['fond-jaillot','masque-navigable','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,source['svgSource'],re.S)[0]
cleaned=[]
mouths={(v['courseId'],v['cellKey']) for v in grid['fluvialMouths']}
for key,c in grid['cells'].items():
 for i,v in enumerate(c.get('fluvialCurrents',[])):
  if v['courseId'] in ids and 'mouthCellKey' in v and (v['courseId'],v['mouthCellKey']) not in mouths:
   cleaned.append({'cellule':key,'index':i,'courseId':v['courseId'],'ancienneValeur':v.pop('mouthCellKey')})
assert len(cleaned)==99
metadata={}
for cid in ids:
 refs=[]
 for e in after.values():
  if e.get('data-course-id')!=cid:continue
  for side in ['start','end']:
   if e.get('data-'+side+'-connection-course'):refs.append({'sourceSvgId':e.get('id'),'extremite':side,'targetCourseId':e.get('data-'+side+'-connection-course'),'targetSvgId':e.get('data-'+side+'-connection-object'),'status':e.get('data-'+side+'-connection-status','declaree')})
 metadata[cid]={'svgConnections':refs,'cellReconciliation':'valide-utilisateur-2026-12-18'};grid['fluvialCourses'][cid].update(metadata[cid])
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
assert len(grid['fluvialCourses'])==214 and sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1612
ocean=source['oceanSource'];ocean=ocean[:ocean.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump({**source,'auditSource':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
proof={'date':'2026-12-18','secteur':sorted(ids),'sourceUtilisateur':files['exportSource'].name,'sourceSha256':sha(files['exportSource'].read_bytes()),
 'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},'sourcesSVGProtegees':protected,'svgUpdates':updates,'svgAttributsRetires':{k:sorted(v) for k,v in removals.items() if v},
 'geometriesUtilisateurImportees':imported,'coupesAppliquees':cuts,'declarationsAjoutees':new,'declarationsActualisees':changed,'contactsVerifies':contacts,
 'registreMetadataDerivees':metadata,'ancragesNettoyes':cleaned,'cours':214,'familles':168,'objets':238,'cellules':len(grid['cells']),'courantsApres':1612,
 'connexionsSVGValides':50+len(new),'valeursPhysiquesExportExactes':True,'fondMasqueAutresSecteursPreserves':True}
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(ocean,encoding='utf-8',newline='\n')
assert all(sha((base/name).read_bytes())==value for name,value in protected.items())
for key in ['zonesSource','exportSource','correctionsSource']:assert sha(files[key].read_bytes())==proof['fichiersAvantSha256'][key]
proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
(out/'integration-46.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:proof[k] for k in ['courantsApres','connexionsSVGValides','declarationsAjoutees','declarationsActualisees']},ensure_ascii=False))
