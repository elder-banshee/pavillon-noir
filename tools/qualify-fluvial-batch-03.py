"""Qualification du Tabasco et du tronc St Anns, sans inventer de route dans sa baie."""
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
if 'tabasco-r-main' in els:raise ValueError('Lot déjà appliqué')
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
helper=(REPO/'tools/qualify-fluvial-batch-01.py').read_text(encoding='utf-8')
node=next(n for n in ast.parse(helper).body if isinstance(n,ast.FunctionDef) and n.name=='connect_mouth')
ns=dict(globals());ns['water']=rotate(water,90,origin=(0,0))
exec(compile(ast.Module(body=[node],type_ignores=[]),'<connect_mouth_nord>','exec'),ns)
def p(n):return parse_path(els['axe-a-identifier-'+str(n)].get('d'))
def project(curve,z):
 candidates=[]
 for i,s in enumerate(curve):
  t=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
  candidates.append((float(t.fun**.5),i,float(t.x)))
 distance,i,t=min(candidates)
 if distance>1.5:raise ValueError('Jonction source trop éloignée')
 q=curve[i].point(t)
 return q,i,t,distance
def join(a,b):
 result=SvgPath(*list(a))
 if abs(result.end-b.start)>1.5:raise ValueError('Raccord trop grand')
 if abs(result.end-b.start)>1e-9:result.append(Line(result.end,b.start))
 for seg in b:result.append(seg)
 return result
main=p('221_2_').reversed()
qb,_,_,db=project(main,p(214).start)
branch_b=p(214).reversed();branch_b.append(Line(branch_b.end,qb))
qj,i,t,dj=project(p('228_2_'),p('227_2_').start)
head=SvgPath(*list(p('228_2_')[:i]),p('228_2_')[i].cropped(0,t))
tail=SvgPath(p('228_2_')[i].cropped(t,1),*list(p('228_2_')[i+1:]))
branch_c=join(p('227_2_').reversed(),head.reversed())
qc,_,_,dc=project(main,branch_c.end);branch_c.append(Line(branch_c.end,qc))
branch_d=tail.reversed()
qfork,_,_,df=project(branch_c,p('223_2_').end)
mouth2=join(SvgPath(Line(qfork,p('223_2_').end)),p('223_2_').reversed())
qfork3,_,_,df3=project(mouth2,p('231_2_').end)
mouth3=join(SvgPath(Line(qfork3,p('231_2_').end)),p('231_2_').reversed())
jobs=[
 ('tabasco-r-main','tabasco-r-main',['221_2_'],main,'66_39',{}),
 ('tabasco-r-main--embouchure-66-40','tabasco-r-main',['223_2_'],mouth2,'66_40',{'data-start-connection-course':'tabasco-r-c','data-start-connection-cell':'68_39'}),
 ('tabasco-r-main--embouchure-66-41','tabasco-r-main',['231_2_'],mouth3,'66_41',{'data-start-connection-svg':'tabasco-r-main--embouchure-66-40'}),
 ('tabasco-r-b','tabasco-r-b',['214'],branch_b,None,{'data-end-connection-course':'tabasco-r-main','data-end-connection-cell':'70_37'}),
 ('tabasco-r-c','tabasco-r-c',['227_2_','228_2_'],branch_c,None,{'data-end-connection-course':'tabasco-r-main','data-end-connection-cell':'67_38'}),
 ('tabasco-r-d','tabasco-r-d',[],branch_d,None,{'data-source-id':'axe-a-identifier-228_2_','data-end-connection-course':'tabasco-r-c','data-end-connection-cell':'69_39'}),
 ('st-anns-main','st-anns-main',['230_1_'],p('230_1_'),None,{'data-terminal-type':'baie','data-terminal-feature':'axe-a-identifier-236__x2192__St_Ann_Bay','data-status':'identifie-raccord-baie-en-attente'}),
]
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
groups={};records=[]
for svg_id,course,sources,curve,mouth,extra in jobs:
 check={};complete=curve
 if mouth:
  candidate,check=ns['connect_mouth'](curve.rotated(90,origin=0j))
  if candidate is None:raise ValueError((svg_id,check))
  complete=candidate.rotated(-90,origin=0j);z=complete.end
  check['endpoint']=[z.real,z.imag];check['seaDirection']='north'
  if 'connectorPoints' in check:check['connectorPoints']=[[y,-x] for x,y in check['connectorPoints']]
  assert water.covers(Point(z.real,z.imag)) and water.covers(LineString([(z.real,z.imag),(z.real,z.imag-80)]))
  c=data['cells'][mouth];r=data['radius'];dx,dy=abs(z.real-c['x']),abs(z.imag-c['y'])
  check['insideRegisteredCell']=bool(dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3))
  if not check['insideRegisteredCell']:raise ValueError('Bouche hors cellule : '+svg_id)
 meta=data['courses'][course]
 attrs={'id':svg_id,'inkscape:label':meta['riverId']+(' ['+meta['branch'].upper()+']' if meta['branch']!='main' else ''),'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':' '.join('axe-a-identifier-'+s for s in sources),'data-status':'identifie','data-direction':'amont-aval','data-batch':'03','d':complete.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 if mouth:attrs.update({'data-mouth-cell':mouth,'data-geometric-mouth-cells':mouth,'data-mouth-cell-alignment':'conforme','data-mouth-mask-check':'dans-masque-et-acces-marin-continu'})
 attrs.update(extra)
 if svg_id=='st-anns-main':attrs['stroke']='#c09000'
 if svg_id=='tabasco-r-d':groups.setdefault('axe-a-identifier-228_2_',[]).append(tag(attrs))
 else:
  for j,s in enumerate(sources):groups.setdefault('axe-a-identifier-'+s,[]).append(tag(attrs) if j==0 else '')
 records.append({'svgId':svg_id,'courseId':course,'sources':attrs['data-source-id'],'mouthCheck':check,'terminalType':attrs.get('data-terminal-type',meta['terminalPolicy']['type']),'status':attrs['data-status']})
for id,parts in groups.items():
 text,n=re.subn(r'<path\b(?=[^>]*\bid="'+re.escape(id)+r'")[^>]*/>',lambda _:'\n'.join(parts),text)
 if n!=1:raise ValueError((id,n))
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
for id,el in els.items():
 if id not in groups:assert el.attrib==ap[id].attrib,id
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
assert abs(parse_path(ap['tabasco-r-b'].get('d')).end-qb)<1e-7
assert abs(parse_path(ap['tabasco-r-c'].get('d')).end-qc)<1e-7
assert abs(parse_path(ap['tabasco-r-d'].get('d')).end-qj)<1e-7
report={'date':'2026-12-14','batch':'03','beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'segments':records,'snapsPx':{'bToMain':db,'cToMain':dc,'dToC':dj,'mouth2ToC':df,'mouth3ToMouth2':df3},'registeredTopologyPreserved':True,'unchangedOutsideBatch':True,'identifiedCourseIds':len({e.get('data-course-id') for e in ap.values() if e.get('data-course-id')}),'namedSegments':sum(bool(e.get('data-course-id')) for e in ap.values()),'bayStAnnRoutingDeferred':True}
report_text=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
FILE.write_text(text,encoding='utf-8',newline='\n')
(BASE/'lot-03-suivi.json').write_text(report_text,encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
