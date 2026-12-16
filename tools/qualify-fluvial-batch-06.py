"""Trois ensembles : Sal/B, Xagua/B, Granda/Guaiapo."""
from pathlib import Path
import ast,json,math,re,hashlib,xml.etree.ElementTree as ET
from collections import deque
import numpy as np
from scipy.optimize import minimize_scalar
from svgpathtools import parse_path,Path as SvgPath,Line
from shapely import make_valid,contains_xy
from shapely.affinity import rotate
from shapely.geometry import Polygon,Point,LineString
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg'
text=FILE.read_text(encoding='utf-8');before=text;root=ET.fromstring(text)
els={e.get('id'):e for e in root.iter() if e.tag.endswith('}path')}
if 'sal-r-main' in els:raise ValueError('Lot déjà appliqué')
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
helper=(REPO/'tools/qualify-fluvial-batch-01.py').read_text(encoding='utf-8')
node=next(n for n in ast.parse(helper).body if isinstance(n,ast.FunctionDef) and n.name=='connect_mouth')
ns=dict(globals());ns['water']=rotate(water,90,origin=(0,0))
exec(compile(ast.Module(body=[node],type_ignores=[]),'<connect_mouth_nord>','exec'),ns)
def p(n):return parse_path(els['axe-a-identifier-'+str(n)].get('d'))
def project(curve,z,limit=2.5):
 candidates=[]
 for i,s in enumerate(curve):
  t=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
  candidates.append((float(t.fun**.5),i,float(t.x)))
 distance,i,t=min(candidates)
 if distance>limit:raise ValueError(('Projection hors tolérance',distance))
 return curve[i].point(t),i,t,distance
def append(curve,q):
 result=SvgPath(*list(curve))
 if abs(result.end-q)>1e-9:result.append(Line(result.end,q))
 return result
def join(a,b,limit=2.5):
 gap=abs(a.end-b.start)
 if gap>limit:raise ValueError(('Fragments trop éloignés',gap))
 result=append(a,b.start)
 for s in b:result.append(s)
 return result,gap
sal=p('118_2_').reversed()
qs,_,_,ds=project(sal,p('132_1_').start);sal_b=append(p('132_1_').reversed(),qs)
qx,i,t,dx=project(p(113),p(114).end)
xagua=SvgPath(p(113)[i].cropped(t,1),*list(p(113)[i+1:])).reversed()
qxb,_,_,dxb=project(xagua,p(111).start);xagua_b=append(p(111).reversed(),qxb)
qg,i,t,dg=project(p(110),p(112).start)
lower=SvgPath(*list(p(110)[:i]),p(110)[i].cropped(0,t))
upper_aff=SvgPath(p(110)[i].cropped(t,1),*list(p(110)[i+1:])).reversed()
qgm,j,u,dgm=project(p(112),p(115).end)
main_upper=SvgPath(*list(p(112)[:j]),p(112)[j].cropped(0,u))
granda,granda_gap=join(lower,main_upper)
guaiapo,guaiapo_gap=join(p(116).reversed(),upper_aff)
jobs=[
 ('sal-r-main',['118_2_'],sal,None,{'operation':'Sens amont-aval, axe isolé de la côte'}),
 ('sal-r-b',['132_1_'],sal_b,('sal-r-main','80_50'),{'junctionGapPx':ds}),
 ('xagua-r-main',['113'],xagua,None,{'operation':'Suppression de la tête côtière au repère 114','coastCutGapPx':dx}),
 ('xagua-r-b',['111'],xagua_b,('xagua-r-main','79_56'),{'junctionGapPx':dxb}),
 ('r-granda-main',['110','112'],granda,None,{'operation':'Partie principale du 110 réunie au 112 puis retrait du littoral au repère 115','compositeSplitGapPx':dg,'joinedGapPx':granda_gap,'coastCutGapPx':dgm}),
 ('r-guaiapo-main',['116'],guaiapo,('r-granda-main','77_61'),{'operation':'Queue affluente du 110, complétée par le fragment 116','additionalSourceId':'axe-a-identifier-110','joinedGapPx':guaiapo_gap}),
]
results=[]
for course,sources,curve,target,details in jobs:
 check={};completed=curve
 if target is None:
  rotated,check=ns['connect_mouth'](curve.rotated(90,origin=0j))
  if rotated is None:raise ValueError((course,check))
  completed=rotated.rotated(-90,origin=0j);z=completed.end
  check['endpoint']=[z.real,z.imag];check['seaDirection']='north'
  if 'connectorPoints' in check:check['connectorPoints']=[[y,-x] for x,y in check['connectorPoints']]
  assert water.covers(Point(z.real,z.imag)) and water.covers(LineString([(z.real,z.imag),(z.real,z.imag-80)]))
  terminal=next(m['cellKey'] for m in data['mouths'] if m['courseId']==course)
  # Atteindre la cellule de référence, uniquement par une petite prolongation
  # dans l'accès marin déjà vérifié, sans réaffecter le fleuve aux cellules.
  c=data['cells'][terminal];r=data['radius']
  def inside(q):
   dx,dy=abs(q.real-c['x']),abs(q.imag-c['y']);return dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3)
  if not inside(z):
   lo,hi=0.,15.
   if not inside(z-hi*1j):raise ValueError('Bouche à réconcilier hors petite prolongation : '+course)
   for _ in range(40):
    mid=(lo+hi)/2
    if inside(z-mid*1j):hi=mid
    else:lo=mid
   end=z-(hi+.25)*1j
   assert water.covers(LineString([(z.real,z.imag),(end.real,end.imag)]))
   completed=append(completed,end);check['registeredCellExtensionPx']=abs(end-z);z=end;check['endpoint']=[z.real,z.imag]
  assert inside(z)
 else:terminal=target[1]
 z=completed.end;c=data['cells'][terminal];r=data['radius'];dx,dy=abs(z.real-c['x']),abs(z.imag-c['y'])
 if not(dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3)):raise ValueError('Point terminal hors cellule '+course)
 results.append({'courseId':course,'name':data['courses'][course]['riverId'],'sources':sources,'target':target,'terminalCell':terminal,'details':details,'mouthCheck':check,'upstreamGapToMaskPx':water.distance(Point(completed.start.real,completed.start.imag)),'_curve':completed})
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
groups={}
for rec in results:
 course=rec['courseId'];meta=data['courses'][course]
 sources=' '.join('axe-a-identifier-'+s for s in rec['sources'])
 if 'additionalSourceId' in rec['details']:sources+=' '+rec['details']['additionalSourceId']
 attrs={'id':course,'inkscape:label':meta['riverId']+(' [B]' if meta['branch']=='b' else ''),'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':sources,'data-status':'identifie','data-direction':'amont-aval','data-batch':'06','d':rec['_curve'].d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 if rec['target']:attrs.update({'data-end-connection-course':rec['target'][0],'data-end-connection-cell':rec['terminalCell']})
 else:attrs.update({'data-mouth-cell':rec['terminalCell'],'data-geometric-mouth-cells':rec['terminalCell'],'data-mouth-cell-alignment':'conforme','data-mouth-mask-check':'dans-masque-et-acces-marin-continu'})
 for j,s in enumerate(rec['sources']):groups.setdefault('axe-a-identifier-'+s,[]).append(tag(attrs) if j==0 else '')
groups['axe-a-identifier-114']=['']
groups['axe-a-identifier-115']=['']
for id,parts in groups.items():
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(id)+r'")[^>]*/>',lambda _:'\n'.join(parts),text)
 if n!=1:raise ValueError((id,n))
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
for id,el in els.items():
 if id not in groups:assert el.attrib==ap[id].attrib,id
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
public=[{k:v for k,v in rec.items() if k!='_curve'} for rec in results]
report={'date':'2026-12-14','batch':'06','beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'courses':public,'removedCoastalGuides':[114,115],'unrelatedPathsUnchanged':True,'siteDataUnchanged':True,'identifiedCourseIds':len({e.get('data-course-id') for e in ap.values() if e.get('data-course-id')}),'namedSegments':sum(bool(e.get('data-course-id')) for e in ap.values()),'unqualified':sum(e.get('data-status')=='a-identifier' for e in ap.values())}
serialized=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'lot-06-suivi.json').write_text(serialized,encoding='utf-8')
print(serialized)
