"""Dix cours du nord du golfe : qualification graphique, cellules non modifiées."""
from pathlib import Path
import json,re,math,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve
from scipy.optimize import minimize_scalar
from shapely import make_valid
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1];BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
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
def cells(z):
 r=data['radius'];return [k for k,c in data['cells'].items() if abs(z.real-c['x'])<=math.sqrt(3)*r/2+1e-8 and abs(z.imag-c['y'])<=r-abs(z.real-c['x'])/math.sqrt(3)+1e-8]
snelo,r185=cut(p(185),p(182).end)
perdido,rest181=cut(p(181),p(182).start)
r181,escambia=cut(rest181,p(173).end)
ostras,r176=cut(p(176),p(173).start)
yellow,r177=split(p(177),7,0)
canaveral,r172=cut(p(172),p(174).end)
flores,r174=cut(p(174),p(180).end)
nieves,r171=cut(p(171),p(178).start)
r178,ochlockonee=cut(p(178),p(179).end)
jobs=[('r-snelo-main',185,snelo,'Coupe au raccord du 182.'),('perdido-main',181,perdido,'Coupe au raccord du 182.'),('escambia-r-main',181,escambia.reversed(),'Extrémité orientale du 181, arrêt au raccord du 173.'),('ostras-main',176,ostras,'Coupe au raccord du 173.'),('marpequeue-main',186,p(186),'Axe isolé, terminal à la rencontre du 177.'),('yellow-river-main',177,yellow,'Coupe au passage axe/baie, limite à confirmer.'),('rio-del-canaveral-main',172,canaveral,'Coupe près du 174 ; rives conservées.'),('r-flores-main',174,flores,'Coupe au raccord du 180.'),('nieves-r-main',171,nieves,'Coupe au raccord du 178.'),('f-11-59-main',178,ochlockonee.reversed(),'Queue du 178 inversée, coupe près du 179.')]
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
named=[];records=[]
for course,n,axis,note in jobs:
 assert course not in paths
 meta=data['courses'][course];expected=next(v['cellKey'] for v in data['mouths'] if v['courseId']==course);z=axis.end;geo=cells(z);distance=water.distance(Point(z.real,z.imag));reasons=[]
 if expected not in geo:reasons.append('ecart-cellule-indicatif')
 if distance>0.1:reasons.append('terminal-hors-masque')
 if course=='yellow-river-main':reasons.append('limite-fleuve-baie-a-confirmer')
 a={'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':sid(n),'data-status':'identifie','data-direction':'amont-aval','data-batch':'13','data-mouth-cell':expected,'data-geometric-mouth-cells':' '.join(geo),'data-zone-editor-status':'mise-a-jour-differee','data-mouth-extension-policy':'ne-pas-prolonger-vers-le-large','d':axis.d(),'fill':'none','stroke':'#b77a00' if reasons else '#168046','stroke-width':'2.5'}
 if reasons:a['data-review-required']=' '.join(reasons)
 named.append(tag(a));votes={}
 for s in axis:
  for i in range(5):
   for key in cells(s.point(i/4)):
    for v in data['cells'][key].get('fluvialCurrents',[]):votes[v['courseId']]=votes.get(v['courseId'],0)+1
 records.append({'courseId':course,'sourceId':sid(n),'expectedMouthCell':expected,'geometricMouthCells':geo,'endpoint':[z.real,z.imag],'distanceToMaskPx':distance,'reviewReasons':reasons,'note':note,'cellCourseVotesIndicativeOnly':votes})
guides=[]
for n,c in [(185,r185),(181,r181),(176,r176),(177,r177),(172,r172),(174,r174),(171,r171),(178,r178)]:
 guides.append(tag({'id':f'repere-cotier-{n:03}-lot13','data-source-id':sid(n),'data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','data-batch':'13','d':c.d(),'fill':'none','stroke':'#777777','stroke-width':'1.8'}))
consumed={n for _,n,_,_ in jobs}
for n in consumed:
 text,count=re.subn(r'<path\b(?=[^>]*\sid="'+sid(n)+r'")[^>]*/>','',text);assert count==1,n
text=text.replace('</svg>','<g id="lot-13" inkscape:groupmode="layer" inkscape:label="Lot 13 — Nord du golfe du Mexique">'+''.join(named+guides)+'</g>\n</svg>')
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('path')}
for k,e in paths.items():
 if k not in {sid(n) for n in consumed}:assert ap[k].attrib==e.attrib,k
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert hashlib.sha256(USER.read_bytes()).hexdigest()==uh
report={'batch':'13','date':'2026-12-15','courses':records,'preservedCoastalGuides':8,'sourceCorrectionsSha256':uh,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'zoneEditorUnchanged':True,'sources':['js/ocean-hex-grid.js','js/zones-data.js'],'noMouthExtensions':True}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'lot-13-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(records,ensure_ascii=False,indent=2))
