"""Finalise le découpage du composite 218 au retournement géométrique de Palmas."""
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
if 'axe-a-identifier-218' not in els:raise ValueError('Composite déjà traité')
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
helper=(REPO/'tools/qualify-fluvial-batch-01.py').read_text(encoding='utf-8')
node=next(n for n in ast.parse(helper).body if isinstance(n,ast.FunctionDef) and n.name=='connect_mouth')
ns=dict(globals());ns['water']=rotate(water,90,origin=(0,0))
exec(compile(ast.Module(body=[node],type_ignores=[]),'<connect_mouth_nord>','exec'),ns)
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
def substitute(id,new):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\bid="'+re.escape(id)+r'")[^>]*/>',lambda _:new,text)
 if n!=1:raise ValueError((id,n))
p=parse_path(els['axe-a-identifier-218'].get('d'))
cut=minimize_scalar(lambda t:p[2].point(t).real,bounds=(0,1),method='bounded',options={'xatol':1e-13}).x
palmas=SvgPath(*list(p[:2]),p[2].cropped(0,cut))
cheq=SvgPath(*list(p[8:])).reversed()
report=json.loads((BASE/'lot-02-suivi.json').read_text(encoding='utf-8'))
tags=[]
for course,curve in [('rio-palmas-dos-bogas-main',palmas),('chequapeque-main',cheq)]:
 completed,check=ns['connect_mouth'](curve.rotated(90,origin=0j))
 if completed is None:raise ValueError((course,check))
 completed=completed.rotated(-90,origin=0j);z=completed.end
 assert water.covers(Point(z.real,z.imag)) and water.covers(LineString([(z.real,z.imag),(z.real,z.imag-80)]))
 if 'connectorPoints' in check:check['connectorPoints']=[[y,-x] for x,y in check['connectorPoints']]
 check['endpoint']=[z.real,z.imag];check['seaDirection']='north'
 meta=data['courses'][course];mouth=next(m['cellKey'] for m in data['mouths'] if m['courseId']==course);c=data['cells'][mouth];r=data['radius']
 dx,dy=abs(z.real-c['x']),abs(z.imag-c['y'])
 if not(dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3)):raise ValueError('Bouche hors cellule')
 attrs={'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':'axe-a-identifier-218','data-status':'identifie','data-direction':'amont-aval','data-mouth-cell':mouth,'data-geometric-mouth-cells':mouth,'data-mouth-cell-alignment':'conforme','data-mouth-mask-check':'dans-masque-et-acces-marin-continu','data-batch':'02','d':completed.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 tags.append(tag(attrs))
 rec=next(r for r in report['courses'] if r['courseId']==course)
 rec.update({'status':'ready','mouthCheck':check,'geometricMouthCells':[mouth],'endpointInDeclaredMouthCell':True,'registeredMouthCell':mouth,'upstreamGapToMaskPx':water.distance(Point(completed.start.real,completed.start.imag))})
 rec.pop('writeDeferred',None)
 if course=='rio-palmas-dos-bogas-main':rec['details']={'cut':'Retournement du 218, minimum x du segment 2 : transition du lit fluvial vers le littoral','segmentIndex':2,'segmentT':float(cut),'cutPoint':[curve.end.real,curve.end.imag]}
substitute('axe-a-identifier-218','\n'.join(tags))

# Carrizal : atteindre l'hexagone déclaré tout en restant dans l'accès marin.
id='f-66-32-c-main';el=els[id];curve=parse_path(el.get('d'));z=curve.end;c=data['cells']['65_32'];r=data['radius']
def inside(q):
 dx,dy=abs(q.real-c['x']),abs(q.imag-c['y']);return dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3)
lo,hi=0.,15.
if not inside(z-hi*1j):raise ValueError('Carrizal : ancrage trop éloigné')
for _ in range(40):
 t=(lo+hi)/2
 if inside(z-t*1j):hi=t
 else:lo=t
end=z-(hi+.25)*1j
assert water.covers(LineString([(z.real,z.imag),(end.real,end.imag)]))
curve.append(Line(z,end));attrs={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in el.attrib.items()}
attrs.update({'d':curve.d(),'data-mouth-cells':'65_32 66_32','data-geometric-mouth-cells':'65_32','data-mouth-cell-alignment':'conforme'})
substitute(id,tag(attrs));rec=next(r for r in report['courses'] if r['courseId']==id)
rec.update({'geometricMouthCells':['65_32'],'endpointInDeclaredMouthCell':True,'terminalCells':['65_32','66_32'],'registeredCellExtensionPx':abs(end-z)})
rec['mouthCheck']['endpoint']=[end.real,end.imag]
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
for id,el in els.items():
 if id not in ['axe-a-identifier-218','f-66-32-c-main']:assert el.attrib==ap[id].attrib,id
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
FILE.write_text(text,encoding='utf-8',newline='\n')
report.update({'afterSha256':hashlib.sha256(FILE.read_bytes()).hexdigest(),'identifiedAxes':sum(bool(e.get('data-course-id')) for e in ap.values()),'unqualified':sum(e.get('data-status')=='a-identifier' for e in ap.values()),'finalizationBeforeSha256':hashlib.sha256(before.encode()).hexdigest()})
(BASE/'lot-02-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'palmasCutT':float(cut),'carrizalExtensionPx':abs(end-z),'identifiedAxes':report['identifiedAxes'],'unqualified':report['unqualified'],'status':[r['status'] for r in report['courses']]},indent=2))
