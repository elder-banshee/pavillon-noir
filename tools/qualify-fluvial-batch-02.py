"""Lot du littoral nord : Carrizal, Guazacoalco, Tondelo, Palmas, Chequapeque."""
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
if 'f-66-32-c-main' in els:raise ValueError('Lot déjà appliqué')
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
helper=(REPO/'tools/qualify-fluvial-batch-01.py').read_text(encoding='utf-8')
node=next(n for n in ast.parse(helper).body if isinstance(n,ast.FunctionDef) and n.name=='connect_mouth')
# Une rotation de +90° transforme le nord marin en est, pour réutiliser le
# contrôle local ; retour dans le repère Jaillot après calcul du raccord.
helper_ns=dict(globals());helper_ns['water']=rotate(water,90,origin=(0,0))
exec(compile(ast.Module(body=[node],type_ignores=[]),'<connect_mouth_nord>','exec'),helper_ns)
def connect(curve):
 result,check=helper_ns['connect_mouth'](curve.rotated(90,origin=0j))
 if result is None:return None,check
 result=result.rotated(-90,origin=0j)
 check['endpoint']=[result.end.real,result.end.imag];check['seaDirection']='north'
 if 'connectorPoints' in check:check['connectorPoints']=[[y,-x] for x,y in check['connectorPoints']]
 assert water.covers(Point(result.end.real,result.end.imag))
 assert water.covers(LineString([(result.end.real,result.end.imag),(result.end.real,result.end.imag-80)]))
 return result,check
def p(n):return parse_path(els['axe-a-identifier-'+str(n)].get('d'))
def crop_head(curve,z):
 candidates=[]
 for i,s in enumerate(curve):
  t=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
  candidates.append((float(t.fun**.5),i,float(t.x)))
 distance,i,t=min(candidates)
 if distance>3:raise ValueError('Repère trop éloigné')
 return SvgPath(*list(curve[:i]),curve[i].cropped(0,t)),{'cutPoint':[curve[i].point(t).real,curve[i].point(t).imag],'referenceDistancePx':distance}

guaz,cut=crop_head(p(207),p(230).end)
up=p(206);gap=abs(up.end-guaz.start)
if gap>1:raise ValueError('Guazacoalco : raccord de fragments trop grand')
joined=SvgPath(*list(up))
if gap>1e-8:joined.append(Line(up.end,guaz.start))
for seg in guaz:joined.append(seg)
jobs=[
 ('f-66-32-c-main',['232'],p(232).reversed(),{'cut':'Axe isolé, sens inversé'}),
 ('r-guazacoalco-ou-guashigwalp-main',['206','207'],joined,{**cut,'joinedGapPx':gap,'coastRemoved':True}),
 ('tondelo-main',['238'],p(238).reversed(),{'cut':'Axe isolé, sens inversé'}),
 ('rio-palmas-dos-bogas-main',['218'],SvgPath(*list(p(218)[:3])),{'cut':'Tête du composite 218, arrêt au changement de direction côtier après segment 2'}),
 ('chequapeque-main',['218'],SvgPath(*list(p(218)[8:])).reversed(),{'cut':'Queue fluviale du composite 218 à partir du segment 8 ; littoral intermédiaire retiré'}),
]
results=[]
for course,sources,curve,details in jobs:
 complete,check=connect(curve)
 record={'courseId':course,'name':data['courses'][course]['riverId'],'sourceIds':sources,'details':details,'mouthCheck':check,'status':'ready' if complete else 'pending'}
 if complete:
  z=complete.end;r=data['radius']
  hits=[k for k,c in data['cells'].items() if abs(z.real-c['x'])<=math.sqrt(3)*r/2 and abs(z.imag-c['y'])<=r-abs(z.real-c['x'])/math.sqrt(3)]
  mouth=next(m['cellKey'] for m in data['mouths'] if m['courseId']==course)
  record.update({'registeredMouthCell':mouth,'geometricMouthCells':hits,'endpointInDeclaredMouthCell':mouth in hits,'upstreamGapToMaskPx':water.distance(Point(complete.start.real,complete.start.imag)),'_curve':complete})
 results.append(record)
# Ne pas perdre une moitié du 218 si l'autre nécessite un arbitrage.
parts=[r for r in results if r['sourceIds']==['218']]
if not all(r['status']=='ready' for r in parts):
 for r in parts:r['status']='pending';r['writeDeferred']='Composite 218 conservé intégralement tant que ses deux portions ne sont pas prêtes'
public=[{k:v for k,v in r.items() if k!='_curve'} for r in results]
print(json.dumps(public,ensure_ascii=False,indent=2))
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def newtag(r):
 course=r['courseId'];meta=data['courses'][course]
 attrs={'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':' '.join('axe-a-identifier-'+s for s in r['sourceIds']),'data-status':'identifie','data-direction':'amont-aval','data-mouth-cell':r['registeredMouthCell'],'data-geometric-mouth-cells':' '.join(r['geometricMouthCells']),'data-mouth-cell-alignment':'conforme' if r['endpointInDeclaredMouthCell'] else 'a-reconcilier','data-mouth-mask-check':'dans-masque-et-acces-marin-continu','data-batch':'02','d':r['_curve'].d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in attrs.items())+'/>'
substitutions={}
for r in results:
 if r['status']!='ready':continue
 for i,s in enumerate(r['sourceIds']):substitutions.setdefault('axe-a-identifier-'+s,[]).append(newtag(r) if i==0 else '')
for id,parts in substitutions.items():
 text,n=re.subn(r'<path\b(?=[^>]*\bid="'+re.escape(id)+r'")[^>]*/>',lambda _:'\n'.join(parts),text)
 if n!=1:raise ValueError((id,n))
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
for id,el in els.items():
 if id not in substitutions:assert el.attrib==ap[id].attrib,id
assert [e.attrib for e in root.iter() if e.tag.endswith('}image')]==[e.attrib for e in after.iter() if e.tag.endswith('}image')]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
FILE.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-14','batch':'02','beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(FILE.read_bytes()).hexdigest(),'courses':public,'unrelatedPathsUnchanged':True,'deferredBayStAnns':True,'sourceDataUnchanged':True,'identifiedAxes':sum(bool(e.get('data-course-id')) for e in ap.values()),'unqualified':sum(e.get('data-status')=='a-identifier' for e in ap.values())}
(BASE/'lot-02-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
