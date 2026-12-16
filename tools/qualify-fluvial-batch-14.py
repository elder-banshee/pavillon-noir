"""Dix cours/bras du Pacifique mexicain ; aucune réécriture de cellules."""
from pathlib import Path
import json,re,math,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve
from scipy.optimize import minimize_scalar
from shapely import make_valid
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1];BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections-01.svg'
before=FILE.read_text(encoding='utf-8');text=before;uh=hashlib.sha256(USER.read_bytes()).hexdigest()
root=ET.fromstring(text);paths={e.get('id'):e for e in root.iter() if e.tag.endswith('path')}
data=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in data['bounds'].values()])
def sid(n):return f'axe-a-identifier-{n:03}'
def p(n):return parse_path(paths[sid(n)].get('d'))
def cut(c,z):
 opts=[]
 for i,s in enumerate(c):
  fit=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-12});opts.append((fit.fun,i,fit.x))
 dist,i,t=min(opts);a=list(c[:i]);b=list(c[i+1:])
 if t>1e-10:a.append(c[i].cropped(0,t))
 if t<1-1e-10:b.insert(0,c[i].cropped(t,1))
 return Curve(*a),Curve(*b),math.sqrt(dist)
def cells(z):
 r=data['radius'];return [k for k,c in data['cells'].items() if abs(z.real-c['x'])<=math.sqrt(3)*r/2+1e-8 and abs(z.imag-c['y'])<=r-abs(z.real-c['x'])/math.sqrt(3)+1e-8]
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
specs=[('f-55-5a-main',144,155,'start','head'),('f-55-5b-main',156,None,None,None),('f-42-14-d-d1',146,148,'start','head'),('atoyac-r-main',145,161,'end','head'),('subutla-main',147,160,'start','head'),('f-42-14-e-main',143,148,'end','head'),('r-de-los-yopes-main',141,143,'end','head'),('f-67-21-main',140,158,'start','head'),('matapec-r-main',142,140,'end','head'),('r-galer-main',150,154,'start','tail')]
named=[];guides=[];records=[]
for course,n,ref,side,keep in specs:
 assert course not in paths
 if ref:
  a,b,gap=cut(p(n),getattr(p(ref),side));axis,coast=(a,b) if keep=='head' else (b.reversed(),a)
 else:axis,coast,gap=p(n),None,0
 meta=data['courses'][course];mouths=[v['cellKey'] for v in data['mouths'] if v['courseId']==course];z=axis.end;geo=cells(z);expected=next((k for k in mouths if k in geo),mouths[0]);distance=water.distance(Point(z.real,z.imag));reasons=[]
 if expected not in geo:reasons.append('ecart-cellule-indicatif')
 if distance>0.5:reasons.append('terminal-hors-masque')
 if gap>3:reasons.append('limite-fluviale-a-confirmer')
 if course=='f-55-5b-main':reasons.append('identite-cuyutlan-lagune-ou-axe')
 a={'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':sid(n),'data-status':'identifie','data-direction':'amont-aval','data-batch':'14','data-mouth-cell':expected,'data-geometric-mouth-cells':' '.join(geo),'data-zone-editor-status':'mise-a-jour-differee','data-mouth-extension-policy':'ne-pas-prolonger-vers-le-large','d':axis.d(),'fill':'none','stroke':'#b77a00' if reasons else '#168046','stroke-width':'2.5'}
 if reasons:a['data-review-required']=' '.join(reasons)
 named.append(tag(a))
 if coast:
  guides.append(tag({'id':f'repere-cotier-{n:03}-lot14','data-source-id':sid(n),'data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','data-batch':'14','d':coast.d(),'fill':'none','stroke':'#777777','stroke-width':'1.8'}))
 votes={}
 for s in axis:
  for i in range(5):
   for key in cells(s.point(i/4)):
    for v in data['cells'][key].get('fluvialCurrents',[]):votes[v['courseId']]=votes.get(v['courseId'],0)+1
 records.append({'courseId':course,'sourceId':sid(n),'referenceId':sid(ref) if ref else None,'cutReferenceGapPx':gap,'expectedMouthCell':expected,'geometricMouthCells':geo,'endpoint':[z.real,z.imag],'distanceToMaskPx':distance,'reviewReasons':reasons,'cellCourseVotesIndicativeOnly':votes})
 text,count=re.subn(r'<path\b(?=[^>]*\sid="'+sid(n)+r'")[^>]*/>','',text);assert count==1,n
text=text.replace('</svg>','<g id="lot-14" inkscape:groupmode="layer" inkscape:label="Lot 14 — Pacifique mexicain">'+''.join(named+guides)+'</g>\n</svg>')
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('path')}
for k,e in paths.items():
 if k not in {sid(n) for _,n,_,_,_ in specs}:assert ap[k].attrib==e.attrib,k
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert hashlib.sha256(USER.read_bytes()).hexdigest()==uh
report={'batch':'14','date':'2026-12-15','courses':records,'preservedCoastalGuides':len(guides),'sourceCorrectionsSha256':uh,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'zoneEditorUnchanged':True,'sources':['js/ocean-hex-grid.js','js/zones-data.js'],'noMouthExtensions':True}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'lot-14-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(records,ensure_ascii=False,indent=2))
