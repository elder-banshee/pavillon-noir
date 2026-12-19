"""Prépare puis intègre la seconde passe Madalena, avec protections exhaustives."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json,gzip,hashlib,copy,re,math,sys,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as SvgPath
from shapely.geometry import Polygon,Point,LineString
from shapely import make_valid
from shapely.ops import unary_union,nearest_points
from scipy.optimize import minimize_scalar

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Madalena-48';out.mkdir(exist_ok=True)
assert not (out/'integration-48.json').exists(),'Intégration déjà effectuée.'
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
sha=lambda b:hashlib.sha256(b).hexdigest()
apply='--apply' in sys.argv
files={'oceanSource':repo/'js/ocean-hex-grid.js','svgSource':base/'pavillon-noir-reference-fluviale.svg','zonesSource':repo/'js/zones-data.js',
 'exportSource':base/'ocean-hex-grid→Magdalena.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg'}
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
before=load(source['oceanSource']);grid=load(source['exportSource']);ids=set(json.loads((base/'Audit-OCEAN/proposition-madalena-elargie.json').read_text(encoding='utf-8'))['identites'])
acceptedExport=copy.deepcopy(grid)
allowed={'q','r','x','y','xKnot','yKnot','speedKnot','dirToDeg','maxSpeedKnot','source','calme'}
refs={c[k] for c in grid['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{m['cellKey'] for m in grid['fluvialMouths']}
removedCells={k:c for k,c in grid['cells'].items() if set(c)<=allowed and not any(c.get(v) for v in ['xKnot','yKnot','speedKnot','maxSpeedKnot']) and c.get('dirToDeg') is None and c.get('source') in [None,'calm'] and k not in refs}
for key in removedCells:del grid['cells'][key]
assert len(removedCells)==21 and len(grid['cells'])==14722

protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
assert set(before)==set(grid)
assert not set(grid['cells'])-set(before['cells'])
assert all(k in removedCells or k in grid['cells'] for k in before['cells'])
assert set(before['fluvialCourses'])==set(grid['fluvialCourses'])
for cid in set(grid['fluvialCourses'])-ids:assert grid['fluvialCourses'][cid]==before['fluvialCourses'][cid],cid
for k in set(grid)-{'cells','fluvialCourses','fluvialConnections','fluvialMouths','fluvialIdentityMigration'}:assert grid[k]==before[k],k
assert {k:v for k,v in grid['fluvialIdentityMigration'].items() if k!='svgSha256'}=={k:v for k,v in before['fluvialIdentityMigration'].items() if k!='svgSha256'}
for prop in ['fluvialConnections','fluvialMouths']:
 def outside(row):return row.get('courseId') not in ids if prop=='fluvialMouths' else row['fromCourseId'] not in ids and row['toCourseId'] not in ids
 assert [v for v in grid[prop] if outside(v)]==[v for v in before[prop] if outside(v)]
for key in before['cells']:
 a,b=before['cells'][key],grid['cells'].get(key,removedCells.get(key))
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
for key in ['cesar-pompatao--axe','grande-de-la-madalena--axe','san-jorge--axe']:
 update(key,{'d':um[key].get('d')});imported[key]=key
newId='grande-de-la-madalena--surface-2'
assert newId not in mp
nums=[float(v) for v in um[newId].get('points').replace(',',' ').split()]
newPoints=list(zip(nums[::2],nums[1::2]));poly=Polygon(newPoints)
assert poly.is_valid and poly.area>0
newattrs={'id':newId,'points':um[newId].get('points'),'data-course-id':'grande-de-la-madalena','data-watercourse-id':'grande-de-la-madalena','data-river-name':'Rio Grande de la Madalena','data-feature-name':'Rio Grande de la Madalena — largeur','data-branch':'main','data-navigation-geometry':'surface','data-feature-type':'surface-fluviale','data-status':'identifie','data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer','data-user-revision-source':newId,'data-user-geometry-confirmed':'2026-12-18','fill':'#7a39a4','fill-opacity':'0.18','stroke':'#7a39a4','stroke-width':'2.5'}
mp[newId]=ET.Element('{http://www.w3.org/2000/svg}polygon',newattrs)
cuts=[]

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
# Crop only a terminal suffix entering the new parent surface, preserving all assigned cells.
hexes={k:Polygon([(c['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k,c in grid['cells'].items()}
def sampled(p):
 points=[]
 for seg in p:
  n=max(2,math.ceil(seg.length()/.1));points.extend((seg.point(j/n).real,seg.point(j/n).imag) for j in range(n))
 points.append((p.end.real,p.end.imag));return LineString(points)
rejectedCuts=[]
for key,p in list(curves.items()):
 cid=mp[key].get('data-course-id')
 if cid not in ids or cid=='grande-de-la-madalena':continue
 target=surfaces[newId];z=p.end
 if not target.covers(Point(z.real,z.imag)) or target.covers(Point(p.start.real,p.start.imag)):continue
 if not any(c['fromCourseId']==cid and c['toCourseId']=='grande-de-la-madalena' for c in grid['fluvialConnections']):continue
 last=None
 for i,seg in enumerate(p):
  n=max(2,math.ceil(seg.length()/.03));prev=target.covers(Point(seg.start.real,seg.start.imag))
  for j in range(1,n+1):
   t=j/n;z=seg.point(t);inside=target.covers(Point(z.real,z.imag))
   if inside and not prev:
    lo=(j-1)/n;hi=t
    for _ in range(45):
     mid=(lo+hi)/2;z=seg.point(mid)
     if target.covers(Point(z.real,z.imag)):hi=mid
     else:lo=mid
    last=(i,hi)
   prev=inside
 if last is None:continue
 i,t=last;q=SvgPath(*p[:i],p[i].cropped(0,t))
 assigned=[k for k,c in grid['cells'].items() if any(v['courseId']==cid for v in c.get('fluvialCurrents',[]))]
 lost=[k for k in assigned if sampled(p).intersection(hexes[k]).length>1e-6 and sampled(q).intersection(hexes[k]).length<1e-6]
 if lost:rejectedCuts.append({'svgId':key,'cellulesAvecCourantQuiSeraientPerdues':lost});continue
 cut={'svgId':key,'surface':newId,'longueurRetireePx':p.length()-q.length(),'terminal':[q.end.real,q.end.imag],'dAvant':p.d(),'dPropose':q.d()}
 cuts.append(cut);update(key,{'d':q.d()});curves[key]=q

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
network=next(e for e in root.iter() if e.get('id')=='reseau-fluvial')
nextId=next(e.get('id') for e in network if e.get('id')>newId)
fragment='<polygon '+' '.join(k+'='+quoteattr(v) for k,v in newattrs.items())+'/>'
match=re.search(r'<(?:path|polygon)\b[^>]*\sid="'+re.escape(nextId)+r'"[^>]*>',svg);assert match
svg=svg[:match.start()]+fragment+'\n'+svg[match.start():]
layer=next(e for e in root.iter() if e.get('id')=='connexions-a-declarer')
removedLayerXml=ET.tostring(layer,encoding='unicode')
removedIds=['connexions-a-declarer']+[e.get('id') for e in layer if e.get('id')]
assert len(layer)==4 and all(e.tag.endswith('}circle') and not e.get('data-course-id') for e in layer)
for key in removedIds:mp.pop(key)
svg,n=re.subn(r'<g\b[^>]*\sid="connexions-a-declarer"[^>]*>.*?</g>','',svg,flags=re.S);assert n==1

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
for layer in ['fond-jaillot','masque-navigable']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,source['svgSource'],re.S)[0]
cleaned=[]
mouths={(v['courseId'],v['cellKey']) for v in grid['fluvialMouths']}
for key,c in grid['cells'].items():
 for i,v in enumerate(c.get('fluvialCurrents',[])):
  if v['courseId'] in ids and 'mouthCellKey' in v and (v['courseId'],v['mouthCellKey']) not in mouths:
   cleaned.append({'cellule':key,'index':i,'courseId':v['courseId'],'ancienneValeur':v.pop('mouthCellKey')})
assert all(row['courseId'] in ids for row in cleaned)
metadata={}
for cid in ids:
 refs=[]
 for e in after.values():
  if e.get('data-course-id')!=cid:continue
  for side in ['start','end']:
   if e.get('data-'+side+'-connection-course'):refs.append({'sourceSvgId':e.get('id'),'extremite':side,'targetCourseId':e.get('data-'+side+'-connection-course'),'targetSvgId':e.get('data-'+side+'-connection-object'),'status':e.get('data-'+side+'-connection-status','declaree')})
 metadata[cid]={'svgConnections':refs,'cellReconciliation':'valide-utilisateur-2026-12-18'}
 if cid=='grande-de-la-madalena':metadata[cid]['svgObjects']=[{'id':e.get('id'),'geometry':'surface' if e.get('data-navigation-geometry')=='surface' else 'axe',**({'featureName':e.get('data-feature-name')} if e.get('data-feature-name') else {})} for e in sorted(after.values(),key=lambda e:e.get('id')) if e.get('data-course-id')==cid]
 grid['fluvialCourses'][cid].update(metadata[cid])
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
assert len(grid['fluvialCourses'])==214 and sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1600
ocean=source['oceanSource'];ocean=ocean[:ocean.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
proof={'date':'2026-12-18','secteur':sorted(ids),'sourceUtilisateur':files['exportSource'].name,'sourceSha256':sha(files['exportSource'].read_bytes()),
 'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},'sourcesSVGProtegees':protected,'svgUpdates':updates,'svgAttributsRetires':{k:sorted(v) for k,v in removals.items() if v},
 'nouveauxObjets':{newId:newattrs},'calqueRetire':removedLayerXml,'idsRetires':removedIds,'cellulesSupprimees':removedCells,'coupesEcarteesPourPreserverCourants':rejectedCuts,'geometriesUtilisateurImportees':imported,'coupesAppliquees':cuts,'declarationsAjoutees':new,'declarationsActualisees':changed,'contactsVerifies':contacts,
 'registreMetadataDerivees':metadata,'ancragesNettoyes':cleaned,'cours':214,'familles':168,'objets':239,'cellules':len(grid['cells']),'courantsApres':1600,
 'connexionsSVGValides':66+len(new),'valeursPhysiquesExportExactes':True,'fondMasqueAutresSecteursPreserves':True}
(out/'svg-prepare.svg').write_text(svg,encoding='utf-8',newline='\n')
(out/'export-prepare.js').write_text(ocean,encoding='utf-8',newline='\n')
(out/'preparation-48.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'preparation':True,'coupes':[{k:v for k,v in c.items() if k not in ['dAvant','dPropose']} for c in cuts],'coupesEcartees':rejectedCuts,'cellules':len(grid['cells']),'courants':1600,'ancragesNettoyes':len(cleaned),'declarationsNouvelles':len(new)},ensure_ascii=False))
if not apply:raise SystemExit(0)
assert '--accept-300' in sys.argv or grid['cells']['102_100']['fluvialCurrents'][0]['dirToDeg']!=300,'Direction102_100 encore à confirmer.'
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump({**source,'auditSource':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(ocean,encoding='utf-8',newline='\n')
assert all(sha((base/name).read_bytes())==value for name,value in protected.items())
for key in ['zonesSource','exportSource','correctionsSource']:assert sha(files[key].read_bytes())==proof['fichiersAvantSha256'][key]
proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
(out/'integration-48.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:proof[k] for k in ['courantsApres','connexionsSVGValides','declarationsAjoutees','declarationsActualisees']},ensure_ascii=False))
