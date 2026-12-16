"""Maracaibo et Buchia : axes séparés des contours, contrôle des données courantes."""
from pathlib import Path
import json,re,math,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve
from scipy.optimize import minimize_scalar
from shapely import make_valid
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
before=FILE.read_text(encoding='utf-8');text=before;userhash=hashlib.sha256(USER.read_bytes()).hexdigest()
root=ET.fromstring(text);paths={e.get('id'):e for e in root.iter() if e.tag.endswith('path')}
data=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
def sid(n):return f'axe-a-identifier-{n:03}'
def p(n):return parse_path(paths[sid(n)].get('d'))
def cut(c,z):
 candidates=[]
 for i,s in enumerate(c):
  fit=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-12});candidates.append((fit.fun,i,fit.x))
 dist,i,t=min(candidates)
 return Curve(*c[:i],c[i].cropped(0,t)),Curve(c[i].cropped(t,1),*c[i+1:]),math.sqrt(dist)
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
def replace(k,tags):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tags,text);assert n==1,k
def cells(z):
 radius=data['radius'];return [k for k,c in data['cells'].items() if abs(z.real-c['x'])<=math.sqrt(3)*radius/2+1e-8 and abs(z.imag-c['y'])<=radius-abs(z.real-c['x'])/math.sqrt(3)+1e-8]
coast36,meracaybo,gap36=cut(p(36),p(38).start)
buchia,coast41,gap41=cut(p(41),p(43).end)
jobs=[(36,'meracaybo-river-main',meracaybo.reversed(),coast36,'99_121','lac-maracaibo-main',gap36),(39,'f-93-119-main',p(39).reversed(),None,'98_120','lac-maracaibo-main',0),(41,'r-buchia-main',buchia,coast41,'90_110',None,gap41)]
records=[]
for n,course,axis,coast,cell,target,gap in jobs:
 meta=data['courses'][course];z=axis.end;geo=cells(z)
 samples=[s.point(t/10) for s in axis for t in range(11)]
 votes={}
 for point in samples:
  for k in cells(point):
   for current in data['cells'][k].get('fluvialCurrents',[]):votes[current['courseId']]=votes.get(current['courseId'],0)+1
 aligned=cell in geo
 a={'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':sid(n),'data-status':'identifie','data-direction':'amont-aval','data-batch':'11','d':axis.d(),'fill':'none','stroke':'#168046' if aligned else '#b77a00','stroke-width':'2.5'}
 if target:a.update({'data-end-connection-course':target,'data-end-connection-cell':cell,'data-geometric-connection-cells':' '.join(geo)})
 else:a.update({'data-mouth-cell':cell,'data-geometric-mouth-cells':' '.join(geo),'data-mouth-extension-policy':'ne-pas-prolonger-vers-le-large'})
 if not aligned:a['data-review-required']='cellule-terminale'
 tags=tag(a)
 if coast:
  tags+=tag({'id':f'repere-cotier-{n:03}-lot11','data-source-id':sid(n),'data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','d':coast.d(),'fill':'none','stroke':'#777777','stroke-width':'1.8'})
 replace(sid(n),tags)
 records.append({'courseId':course,'source':sid(n),'expectedCell':cell,'geometricCells':geo,'endpoint':[z.real,z.imag],'target':target,'cutReferenceGapPx':gap,'courseCellVotes':votes,'terminalDistanceToWaterPx':water.distance(Point(z.real,z.imag)),'axisSamplesNearMaskBoundaryFraction':sum(water.boundary.distance(Point(q.real,q.imag))<3 for q in samples)/len(samples)})
# Ces fragments suivent les contours du lac ou du littoral, sans courseId axial.
guides=[]
for n in [37,38,40,42,43,44]:
 c=p(n);samples=[s.point(t/10) for s in c for t in range(11)]
 a={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in paths[sid(n)].attrib.items()}
 a.update({'data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','data-batch':'11','stroke':'#777777','stroke-width':'1.8'})
 replace(sid(n),tag(a));guides.append({'id':sid(n),'nearMaskBoundaryFraction':sum(water.boundary.distance(Point(q.real,q.imag))<3 for q in samples)/len(samples)})
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('path')}
for k,e in paths.items():
 if k not in [sid(n) for n in range(36,45)]:assert ap[k].attrib==e.attrib,k
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert hashlib.sha256(USER.read_bytes()).hexdigest()==userhash
report={'batch':'11','courses':records,'preservedNonNavigableGuides':guides,'sources':['js/ocean-hex-grid.js','js/zones-data.js'],'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'userSha256':userhash,'siteDataUnchanged':True}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'lot-11-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(report,ensure_ascii=False,indent=2))
