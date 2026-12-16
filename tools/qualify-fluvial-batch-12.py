"""Dix cours/bras des Guyanes, avec découpes et conservation des rives."""
from pathlib import Path
import json,re,math,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve,Line
from scipy.optimize import minimize_scalar
from shapely import make_valid
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
before=FILE.read_text(encoding='utf-8');text=before;uh=hashlib.sha256(USER.read_bytes()).hexdigest()
root=ET.fromstring(text);paths={e.get('id'):e for e in root.iter() if e.tag.endswith('path')}
data=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in data['bounds'].values()])
def sid(n):return f'axe-a-identifier-{n:03}'
def p(n):return parse_path(paths[sid(n)].get('d'))
def split(c,i,t):
 a=list(c[:i]);b=list(c[i+1:])
 if t>1e-10:a.append(c[i].cropped(0,t))
 if t<1-1e-10:b.insert(0,c[i].cropped(t,1))
 return Curve(*a),Curve(*b)
def cut(c,z):
 opts=[]
 for i,s in enumerate(c):
  fit=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-12});opts.append((fit.fun,i,fit.x))
 _,i,t=min(opts);return split(c,i,t)
connectors=[]
def join(a,b):
 gap=abs(a.end-b.start);assert gap<3,(gap,a.end,b.start)
 c=Curve(*a)
 if gap>1e-8:c.append(Line(a.end,b.start));connectors.append(gap)
 c.extend(b);return c
def cells(z):
 r=data['radius'];return [k for k,c in data['cells'].items() if abs(z.real-c['x'])<=math.sqrt(3)*r/2+1e-8 and abs(z.imag-c['y'])<=r-abs(z.real-c['x'])/math.sqrt(3)+1e-8]
coast6,essequibo=cut(p(6),p(5).start)
coast10,berbice=cut(p(10),p(11).start);berbice=join(berbice,p(12)).reversed()
cor_head,cor_b=cut(p(15),p(16).start)
c16a,cor_c=cut(p(16),p(17).start)
corentyne=join(join(p(17).reversed(),c16a.reversed()),cor_head.reversed())
arm_b,main_tip=cut(p(1),p(3).start)
main3,coast3=split(p(3),16,0)
marateka=join(main_tip.reversed(),main3)
marateka_d=join(p(9).reversed(),p(8).reversed())
east2,west2=split(p(2),31,0)
commewijne_candidate,coast2=split(east2,16,0)
suriname=west2.reversed()
jobs=[
 ('r-essequebe-main',[6],essequibo.reversed(),None),
 ('r-berbice-main',[10,12],berbice,None),
 ('r-corretine-main',[15,16,17],corentyne,None),
 ('r-corretine-b',[15],cor_b.reversed(),'r-corretine-main'),
 ('r-corretine-c',[16],cor_c.reversed(),'r-corretine-main'),
 ('r-marateka-main',[1,3],marateka,None),
 ('r-marateka-b',[1],arm_b,'r-marateka-main'),
 ('r-marateka-d',[9,8],marateka_d,'r-marateka-main'),
 ('r-copanama-main',[13],p(13).reversed(),None),
 ('suriname-main',[2],suriname,None),
]
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
records=[];named=[]
for course,ns,curve,target in jobs:
 assert course not in paths
 meta=data['courses'][course];z=curve.end;geo=cells(z)
 if target:
  connection=next(v for v in data['connections'] if v['type']=='junction' and v['fromCourseId']==course);expected=connection['fromCellKey']
 else:expected=next(v['cellKey'] for v in data['mouths'] if v['courseId']==course)
 reasons=[]
 if expected not in geo:reasons.append('cellule-terminale')
 if course in ['r-marateka-b','r-marateka-d']:reasons.append('topologie-bras-a-confirmer')
 if course=='r-marateka-main':reasons.append('decoupe-estuaire-a-confirmer')
 a={'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':' '.join(sid(n) for n in ns),'data-status':'identifie','data-direction':'amont-aval','data-batch':'12','d':curve.d(),'fill':'none','stroke':'#b77a00' if reasons else '#168046','stroke-width':'2.5'}
 if target:a.update({'data-end-connection-course':target,'data-end-connection-cell':expected,'data-geometric-connection-cells':' '.join(geo)})
 else:a.update({'data-mouth-cell':expected,'data-geometric-mouth-cells':' '.join(geo),'data-mouth-extension-policy':'ne-pas-prolonger-vers-le-large'})
 if reasons:a['data-review-required']=' '.join(reasons)
 named.append(tag(a));votes={}
 for s in curve:
  for i in range(6):
   for key in cells(s.point(i/5)):
    for v in data['cells'][key].get('fluvialCurrents',[]):votes[v['courseId']]=votes.get(v['courseId'],0)+1
 records.append({'courseId':course,'sourceIds':ns,'expectedCell':expected,'geometricTerminalCells':geo,'endpoint':[z.real,z.imag],'target':target,'reviewReasons':reasons,'courseCellVotes':votes,'terminalDistanceToMaskPx':water.distance(Point(z.real,z.imag))})
consumed={n for _,ns,_,_ in jobs for n in ns}
for n in consumed:
 text,count=re.subn(r'<path\b(?=[^>]*\sid="'+sid(n)+r'")[^>]*/>','',text);assert count==1,n
guides=[]
for n,c in [(6,coast6),(10,coast10),(3,coast3),(2,coast2)]:
 guides.append(tag({'id':f'repere-cotier-{n:03}-lot12','data-source-id':sid(n),'data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','data-batch':'12','d':c.d(),'fill':'none','stroke':'#777777','stroke-width':'1.8'}))
# Partie orientale du 002 : conservée orange pour Commewijne, sans identification forcée.
guides.append(tag({'id':'axe-a-identifier-002-reste-lot12','data-source-id':sid(2),'data-status':'a-identifier','d':commewijne_candidate.d(),'fill':'none','stroke':'#e55816','stroke-width':'2.5'}))
text=text.replace('</svg>','<g id="lot-12" inkscape:groupmode="layer" inkscape:label="Lot 12 — Guyanes">'+''.join(named+guides)+'</g>\n</svg>')
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('path')}
for k,e in paths.items():
 if k not in {sid(n) for n in consumed}:assert ap[k].attrib==e.attrib,k
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert hashlib.sha256(USER.read_bytes()).hexdigest()==uh
report={'batch':'12','courses':records,'shortJunctionConnectorsPx':connectors,'sourceCorrectionsSha256':uh,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'sources':['js/ocean-hex-grid.js','js/zones-data.js'],'siteDataUnchanged':True}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'lot-12-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(report,ensure_ascii=False,indent=2))
