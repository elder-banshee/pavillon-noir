"""Six cours maritimes du littoral caraïbe, hors système lac Nicaragua/San Juan."""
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
if 'vergues-main' in els:raise ValueError('Lot déjà appliqué')
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
helper=(REPO/'tools/qualify-fluvial-batch-01.py').read_text(encoding='utf-8')
node=next(n for n in ast.parse(helper).body if isinstance(n,ast.FunctionDef) and n.name=='connect_mouth')
def sid(n):return 'axe-a-identifier-'+str(n).zfill(3)
def p(n):return parse_path(els[sid(n)].get('d'))
def project(curve,z):
 candidates=[]
 for i,s in enumerate(curve):
  t=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
  candidates.append((float(t.fun**.5),i,float(t.x)))
 distance,i,t=min(candidates)
 if distance>1:raise ValueError(('Repère de coupe incertain',distance))
 return i,t,distance,curve[i].point(t)
def cut(n,reference,side,keep):
 curve=p(n);i,t,distance,q=project(curve,getattr(p(reference),side))
 if keep=='head':result=SvgPath(*list(curve[:i]),curve[i].cropped(0,t))
 else:result=SvgPath(curve[i].cropped(t,1),*list(curve[i+1:])).reversed()
 return result,{'reference':sid(reference),'referenceSide':side,'cutPoint':[q.real,q.imag],'referenceDistancePx':distance,'retainedSourcePart':keep}
vergues,cv=cut(87,70,'start','tail')
suere,cs=cut(82,79,'start','tail')
caranaco,cc=cut(85,82,'start','tail')
talamanca,ct=cut(86,85,'start','head')
quemades,cq=cut(73,86,'end','tail')
jobs=[('vergues-main',87,vergues,cv),('r-auzuelos-main',88,p(88).reversed(),{'cut':'Axe fluvial isolé, sens inversé'}),('suere-ou-blewfield-river-main',82,suere,cs),('r-caranaco-main',85,caranaco,cc),('r-talamanca-main',86,talamanca,ct),('r-quemades-main',73,quemades,cq)]
results=[]
for course,n,curve,details in jobs:
 candidates=[];attempts=[]
 # Le large se trouve dans le quadrant nord-est, mais une île ou un cap peut
 # masquer une seule direction. Préférer un accès direct depuis le point
 # dessiné plutôt qu'un détour destiné à satisfaire une direction arbitraire.
 for angle in [45,0,90]:
  ns=dict(globals());ns['water']=rotate(water,angle,origin=(0,0))
  exec(compile(ast.Module(body=[node],type_ignores=[]),'<connect_mouth>','exec'),ns)
  completed,check=ns['connect_mouth'](curve.rotated(angle,origin=0j))
  attempts.append({'angle':angle,'result':check})
  if completed is not None:candidates.append((check.get('connectorLengthPx',0),0 if angle==45 else 1,angle,completed,check))
 if not candidates:raise ValueError((course,attempts))
 _,_,angle,completed,check=min(candidates,key=lambda x:(x[0],x[1]))
 completed=completed.rotated(-angle,origin=0j);z=completed.end
 vector=complex(math.cos(math.radians(-angle)),math.sin(math.radians(-angle)))
 check['endpoint']=[z.real,z.imag];check['seaDirection']={45:'north-east',0:'east',90:'north'}[angle]
 if 'connectorPoints' in check:check['connectorPoints']=[[(complex(x,y)*vector).real,(complex(x,y)*vector).imag] for x,y in check['connectorPoints']]
 assert water.covers(Point(z.real,z.imag)) and water.covers(LineString([(z.real,z.imag),((z+80*vector).real,(z+80*vector).imag)]))
 mouth=next(m['cellKey'] for m in data['mouths'] if m['courseId']==course);cell=data['cells'][mouth];r=data['radius'];dx,dy=abs(z.real-cell['x']),abs(z.imag-cell['y'])
 if not(dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3)):raise ValueError('Bouche hors cellule : '+course)
 results.append({'courseId':course,'name':data['courses'][course]['riverId'],'sourceId':sid(n),'details':details,'mouthCell':mouth,'mouthCheck':check,'upstreamGapToMaskPx':water.distance(Point(completed.start.real,completed.start.imag)),'_curve':completed})
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
groups={}
for rec in results:
 course=rec['courseId'];meta=data['courses'][course]
 attrs={'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':rec['sourceId'],'data-status':'identifie','data-direction':'amont-aval','data-batch':'07','data-mouth-cell':rec['mouthCell'],'data-geometric-mouth-cells':rec['mouthCell'],'data-mouth-cell-alignment':'conforme','data-mouth-mask-check':'dans-masque-et-acces-marin-continu','d':rec['_curve'].d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 groups[rec['sourceId']]=tag(attrs)
# Le 079 n'est que la côte entre Auzuelos et Suere, désormais isolés.
groups[sid(79)]=''
for id,tagtext in groups.items():
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(id)+r'")[^>]*/>',lambda _:tagtext,text)
 if n!=1:raise ValueError((id,n))
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
for id,el in els.items():
 if id not in groups:assert el.attrib==ap[id].attrib,id
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
public=[{k:v for k,v in rec.items() if k!='_curve'} for rec in results]
report={'date':'2026-12-14','batch':'07','beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'courses':public,'removedCoastalGuides':[79],'unrelatedPathsUnchanged':True,'siteDataUnchanged':True,'identifiedCourseIds':len({e.get('data-course-id') for e in ap.values() if e.get('data-course-id')}),'namedSegments':sum(bool(e.get('data-course-id')) for e in ap.values()),'unqualified':sum(e.get('data-status')=='a-identifier' for e in ap.values())}
serialized=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'lot-07-suivi.json').write_text(serialized,encoding='utf-8')
print(serialized)
