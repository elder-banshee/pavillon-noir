"""Salinas, Sarstún, Pech et bras B, Michataya : découpe selon les identités du registre."""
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
if 'salinas-main' in els:raise ValueError('Lot déjà appliqué')
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
helper=(REPO/'tools/qualify-fluvial-batch-01.py').read_text(encoding='utf-8')
node=next(n for n in ast.parse(helper).body if isinstance(n,ast.FunctionDef) and n.name=='connect_mouth')
def connect(curve,angle):
 ns=dict(globals());ns['water']=rotate(water,angle,origin=(0,0))
 exec(compile(ast.Module(body=[node],type_ignores=[]),'<connect_mouth>','exec'),ns)
 result,check=ns['connect_mouth'](curve.rotated(angle,origin=0j))
 if result is None:return None,check
 result=result.rotated(-angle,origin=0j);z=result.end;v=complex(math.cos(math.radians(-angle)),math.sin(math.radians(-angle)))
 check['endpoint']=[z.real,z.imag];check['seaDirection']={0:'east',90:'north',-90:'south'}[angle]
 if 'connectorPoints' in check:
  check['connectorPoints']=[[(complex(x,y)*v).real,(complex(x,y)*v).imag] for x,y in check['connectorPoints']]
 assert water.covers(Point(z.real,z.imag)) and water.covers(LineString([(z.real,z.imag),((z+80*v).real,(z+80*v).imag)]))
 return result,check
def p(n):return parse_path(els['axe-a-identifier-'+str(n)].get('d'))
def project(curve,z):
 candidates=[]
 for i,s in enumerate(curve):
  t=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
  candidates.append((float(t.fun**.5),i,float(t.x)))
 distance,i,t=min(candidates)
 if distance>1.5:raise ValueError('Projection trop éloignée')
 return curve[i].point(t),i,t,distance
q,i,t,ds=project(p(139),p(152).end)
salinas=SvgPath(*list(p(139)[:i]),p(139)[i].cropped(0,t))
q,i,t,dp=project(p('123-c'),p('128_2_').start)
upper=SvgPath(*list(p('123-c')[:i]),p('123-c')[i].cropped(0,t))
lower=SvgPath(p('123-c')[i].cropped(t,1),*list(p('123-c')[i+1:]))
pech=SvgPath(*list(p('128_2_').reversed()))
pech.append(Line(pech.end,q))
for seg in upper.reversed():pech.append(seg)
branch=lower.reversed()
jobs=[
 ('salinas-main',['139'],salinas,-90,{'cut':'Retrait côtier au repère 152','projectionGapPx':ds}),
 ('f-66-32-a-main',['127_2_'],p('127_2_').reversed(),0,{'cut':'Axe isolé par Ronan ; sens inversé'}),
 ('r-pech-main',['123-c','128_2_'],pech,90,{'cut':'Branche occidentale conservée comme principal selon les cellules','junctionGapPx':dp}),
 ('r-pech-b',[],branch,None,{'sourceId':'axe-a-identifier-123-c','endConnectionCourse':'r-pech-main','endConnectionCell':'78_44'}),
 ('r-michataya-main',['136_2_'],p('136_2_'),-90,{'cut':'Axe issu du lac Amuitan ; aucune traversée du lac inventée','upstreamFeature':'axe-a-identifier-136__x2192__lac__x22_Lac_Amuitan_x22_'}),
]
results=[]
for course,sources,curve,angle,details in jobs:
 completed,check=(connect(curve,angle) if angle is not None else (curve,{}))
 record={'courseId':course,'name':data['courses'][course]['riverId'],'sources':sources,'details':details,'status':'ready' if completed is not None else 'pending','mouthCheck':check}
 if completed is not None:
  z=completed.end;r=data['radius'];hits=[k for k,c in data['cells'].items() if abs(z.real-c['x'])<=math.sqrt(3)*r/2 and abs(z.imag-c['y'])<=r-abs(z.real-c['x'])/math.sqrt(3)]
  mouth=next((m['cellKey'] for m in data['mouths'] if m['courseId']==course),None)
  record.update({'geometricEndCells':hits,'registeredMouthCell':mouth,'insideRegisteredMouthCell':bool(mouth in hits) if mouth else None,'upstreamGapToMaskPx':water.distance(Point(completed.start.real,completed.start.imag)),'_curve':completed})
 results.append(record)
# Le principal et B partagent 123-c : différer les deux si le principal ne sort pas.
pech_results=[r for r in results if r['courseId'] in ['r-pech-main','r-pech-b']]
if not all(r['status']=='ready' for r in pech_results):
 for r in pech_results:r['status']='pending'
public=[{k:v for k,v in r.items() if k!='_curve'} for r in results]
print(json.dumps(public,ensure_ascii=False,indent=2))
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
groups={}
for rec in results:
 if rec['status']!='ready':continue
 course=rec['courseId'];meta=data['courses'][course]
 attrs={'id':course,'inkscape:label':meta['riverId']+(' [B]' if course=='r-pech-b' else ''),'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':' '.join('axe-a-identifier-'+s for s in rec['sources']) or rec['details']['sourceId'],'data-status':'identifie','data-direction':'amont-aval','data-batch':'04','d':rec['_curve'].d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 if rec['registeredMouthCell']:
  attrs.update({'data-mouth-cell':rec['registeredMouthCell'],'data-geometric-mouth-cells':' '.join(rec['geometricEndCells']),'data-mouth-cell-alignment':'conforme' if rec['insideRegisteredMouthCell'] else 'a-reconcilier','data-mouth-mask-check':'dans-masque-et-acces-marin-continu'})
 if course=='r-pech-b':attrs.update({'data-end-connection-course':'r-pech-main','data-end-connection-cell':'78_44'})
 if course=='r-michataya-main':attrs['data-upstream-feature']=rec['details']['upstreamFeature']
 if course=='r-pech-b':groups.setdefault('axe-a-identifier-123-c',[]).append(tag(attrs))
 else:
  for j,s in enumerate(rec['sources']):groups.setdefault('axe-a-identifier-'+s,[]).append(tag(attrs) if j==0 else '')
for id,parts in groups.items():
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(id)+r'")[^>]*/>',lambda _:'\n'.join(parts),text)
 if n!=1:raise ValueError((id,n))
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
for id,el in els.items():
 if id not in groups:assert el.attrib==ap[id].attrib,id
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
report={'date':'2026-12-14','batch':'04','beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'courses':public,'unrelatedPathsUnchanged':True,'siteDataUnchanged':True,'identifiedCourseIds':len({e.get('data-course-id') for e in ap.values() if e.get('data-course-id')}),'namedSegments':sum(bool(e.get('data-course-id')) for e in ap.values())}
report_text=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'lot-04-suivi.json').write_text(report_text,encoding='utf-8')
