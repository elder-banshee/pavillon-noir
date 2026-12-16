"""Veragua, Belem, Coqueto/B et Chagre/B/C/Indio ; conserver les repères utiles."""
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
if 'veragua-r-main' in els:raise ValueError('Lot déjà appliqué')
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
 if distance>1.5:raise ValueError('Raccord incertain')
 return curve[i].point(t),i,t,distance
def append(curve,q):
 result=SvgPath(*list(curve))
 if abs(result.end-q)>1e-9:result.append(Line(result.end,q))
 return result
def join(a,b):
 result=append(a,b.start)
 for seg in b:result.append(seg)
 return result
coqueto=p('071_1_')
qc,_,_,dc=project(coqueto,p('081_2_').start);coqueto_b=append(p('081_2_').reversed(),qc)
q,i,t,db=project(p('080_1_'),p(83).end)
chagre_b=SvgPath(*list(p('080_1_')[:i]),p('080_1_')[i].cropped(0,t))
lower=SvgPath(p('080_1_')[i].cropped(t,1),*list(p('080_1_')[i+1:]))
chagre=join(p(83),lower)
qcc,_,_,dcc=project(chagre_b,p(84).end);chagre_c=append(p(84),qcc)
qi,_,_,di=project(chagre,p('076_1_').start);indio=append(p('076_1_').reversed(),qi)
jobs=[
 ('veragua-r-main',['074_2_'],p('074_2_').reversed(),None,{'operation':'Axe redessiné par Ronan, sens amont-aval'}),
 ('r-belem-main',['078_2_'],p('078_2_').reversed(),None,{'operation':'Axe isolé, sens amont-aval'}),
 ('r-coqueto-main',['071_1_'],coqueto,None,{'operation':'Axe prolongé par Ronan, débouché distinct du Chagre'}),
 ('r-coqueto-b',['081_2_'],coqueto_b,('r-coqueto-main','99_76'),{'junctionGapPx':dc}),
 ('chagre-r-main',['083','080_1_'],chagre,None,{'operation':'Partie principale du 080 réunie au 083','joinedGapPx':db}),
 ('chagre-r-b',[],chagre_b,('chagre-r-main','100_80'),{'sourceId':sid('080_1_'),'operation':'Partie affluente du 080'}),
 ('chagre-r-c',['084'],chagre_c,('chagre-r-b','99_80'),{'junctionGapPx':dcc}),
 ('f-98-73-c-main',['076_1_'],indio,('chagre-r-main','99_78'),{'operation':'Rio Indio','junctionGapPx':di}),
]
results=[]
for course,sources,curve,target,details in jobs:
 check={};completed=curve
 if target is None:
  candidates=[]
  for angle in [90,45,135,0]:
   ns=dict(globals());ns['water']=rotate(water,angle,origin=(0,0));exec(compile(ast.Module(body=[node],type_ignores=[]),'<connect_mouth>','exec'),ns)
   candidate,ch=ns['connect_mouth'](curve.rotated(angle,origin=0j))
   if candidate is not None:candidates.append((float(ch.get('connectorLengthPx',0)),[90,45,135,0].index(angle),angle,candidate,ch))
  if not candidates:raise ValueError('Pas de sortie locale contrôlée pour '+course)
  _,_,angle,completed,check=min(candidates,key=lambda x:(x[0],x[1]));completed=completed.rotated(-angle,origin=0j);z=completed.end
  v=complex(math.cos(math.radians(-angle)),math.sin(math.radians(-angle)))
  check['endpoint']=[z.real,z.imag];check['seaDirection']={90:'north',45:'north-east',135:'north-west',0:'east'}[angle]
  if 'connectorPoints' in check:check['connectorPoints']=[[(complex(x,y)*v).real,(complex(x,y)*v).imag] for x,y in check['connectorPoints']]
  assert water.covers(Point(z.real,z.imag)) and water.covers(LineString([(z.real,z.imag),((z+80*v).real,(z+80*v).imag)]))
  terminal=next(m['cellKey'] for m in data['mouths'] if m['courseId']==course)
 else:terminal=target[1]
 z=completed.end;c=data['cells'][terminal];r=data['radius'];dx,dy=abs(z.real-c['x']),abs(z.imag-c['y'])
 if not(dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3)):raise ValueError('Point terminal hors cellule '+course)
 results.append({'courseId':course,'name':data['courses'][course]['riverId'],'sources':sources,'target':target,'terminalCell':terminal,'details':details,'mouthCheck':check,'upstreamGapToMaskPx':water.distance(Point(completed.start.real,completed.start.imag)),'_curve':completed})
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
groups={}
for rec in results:
 course=rec['courseId'];meta=data['courses'][course];sources=' '.join(sid(s) for s in rec['sources']) or rec['details']['sourceId']
 attrs={'id':course,'inkscape:label':meta['riverId']+(' ['+meta['branch'].upper()+']' if meta['branch']!='main' else ''),'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':sources,'data-status':'identifie','data-direction':'amont-aval','data-batch':'08','d':rec['_curve'].d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 if rec['target']:attrs.update({'data-end-connection-course':rec['target'][0],'data-end-connection-cell':rec['terminalCell']})
 else:attrs.update({'data-mouth-cell':rec['terminalCell'],'data-geometric-mouth-cells':rec['terminalCell'],'data-mouth-cell-alignment':'conforme','data-mouth-mask-check':'dans-masque-et-acces-marin-continu'})
 if course=='chagre-r-b':groups.setdefault(sid('080_1_'),[]).append(tag(attrs))
 else:
  for j,s in enumerate(rec['sources']):groups.setdefault(sid(s),[]).append(tag(attrs) if j==0 else '')
for id,parts in groups.items():
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(id)+r'")[^>]*/>',lambda _:'\n'.join(parts),text)
 if n!=1:raise ValueError((id,n))
# Nouveau principe : préserver la rive de référence au lieu de la supprimer.
guide=sid('074-b');attrs={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in els[guide].attrib.items()}
attrs.update({'inkscape:label':'Repère côtier 074-b — non navigable','data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','data-source-id':guide,'stroke':'#777777','stroke-width':'1.5','stroke-dasharray':'4 3'})
text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(guide)+r'")[^>]*/>','',text);assert n==1
layer='<g id="reperes-temporaires" inkscape:groupmode="layer" inkscape:label="06 — Repères de découpe (non navigables)">\n'+tag(attrs)+'\n</g>\n'
if 'id="reperes-temporaires"' in text:raise ValueError('Calque de repères existant : fusion à adapter')
text=text.replace('</svg>',layer+'</svg>')
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
for id,el in els.items():
 if id not in groups and id!=guide:assert el.attrib==ap[id].attrib,id
assert ap[guide].get('d')==els[guide].get('d')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
public=[{k:v for k,v in rec.items() if k!='_curve'} for rec in results]
report={'date':'2026-12-14','batch':'08','beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'courses':public,'preservedNonNavigableCoastalGuide':guide,'coquetoAndChagreSeparatedDespiteSharedMouthCell':True,'unrelatedPathsUnchanged':True,'siteDataUnchanged':True,'identifiedCourseIds':len({e.get('data-course-id') for e in ap.values() if e.get('data-course-id')}),'namedSegments':sum(bool(e.get('data-course-id')) for e in ap.values()),'unqualified':sum(e.get('data-status')=='a-identifier' for e in ap.values())}
serialized=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'lot-08-suivi.json').write_text(serialized,encoding='utf-8')
print(serialized)
