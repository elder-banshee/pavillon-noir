"""Dix cours/bras Nicaragua : propositions graphiques sans connexions inventées."""
from pathlib import Path
import json,re,math,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve
from scipy.optimize import minimize_scalar
REPO=Path(__file__).resolve().parents[1];BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
before=FILE.read_text(encoding='utf-8');text=before;uh=hashlib.sha256(USER.read_bytes()).hexdigest();root=ET.fromstring(text)
paths={e.get('id'):e for e in root.iter() if e.tag.endswith('path')};data=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
def sid(n):return 'axe-a-identifier-'+str(n).zfill(3)
def p(n):return parse_path(paths[sid(n)].get('d'))
def cut(c,z):
 opts=[]
 for i,s in enumerate(c):
  fit=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded');opts.append((fit.fun,i,fit.x))
 _,i,t=min(opts);return Curve(*c[:i],c[i].cropped(0,t)),Curve(c[i].cropped(t,1),*c[i+1:])
coast91,yare=cut(p('091_2_'),p(100).start)
segovia,segovia_b=cut(p(89),p(94).end)
yay_b,coast102=cut(p(102),p(105).start)
jobs=[('yare-r-main',['091_2_'],[yare.reversed()],False),('n-segovia-river-main',[89,94],[segovia,p(94).reversed()],False),('n-segovia-river-b',[89],[segovia_b.reversed()],False),('r-yayrepo-main',[92,100],[p(92).reversed(),p(100).reversed()],True),('r-yayrepo-b',[101,102],[p(101),yay_b],True),('boccades-r-main',[107,105],[p(107).reversed(),p(105).reversed()],True),('boccades-r-b',[98],[p(98).reversed()],True),('trigu-r-main',[108],[p(108)],True),('rio-san-juan-main',[93],[p(93).reversed()],True),('r-serapique-main',['075_1_'],[p('075_1_')],False)]
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
def cells(z):
 r=data['radius'];return [k for k,v in data['cells'].items() if abs(z.real-v['x'])<=3**.5*r/2+1e-8 and abs(z.imag-v['y'])<=r-abs(z.real-v['x'])/3**.5+1e-8]
named=[];records=[]
for course,ns,curves,uncertain in jobs:
 assert course not in paths
 meta=data['courses'][course];mouth=next((v['cellKey'] for v in data['mouths'] if v['courseId']==course),None)
 connection=next((v for v in data['connections'] if v['type']=='junction' and v['fromCourseId']==course),None)
 expected=mouth or (connection['fromCellKey'] if connection else None);geo=cells(curves[-1].end);gaps=[abs(a.end-b.start) for a,b in zip(curves,curves[1:])]
 review=uncertain or expected not in geo or any(g>2 for g in gaps)
 for i,c in enumerate(curves):
  a={'id':course if i==0 else course+'--segment-'+str(i+1),'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':' '.join(sid(n) for n in ns),'data-status':'identifie','data-direction':'amont-aval','data-batch':'15','data-zone-editor-status':'mise-a-jour-differee','data-qualification-status':'provisoire' if review else 'propose','d':c.d(),'fill':'none','stroke':'#b77a00' if review else '#168046','stroke-width':'2.5'}
  if review:a['data-review-required']='identite-limites-et-continuite-a-confirmer'
  if mouth:a['data-mouth-cell']=mouth
  if connection:a.update({'data-registry-connection-course':connection['toCourseId'],'data-registry-connection-cell':connection['fromCellKey']})
  named.append(tag(a))
 records.append({'courseId':course,'sources':ns,'segmentCount':len(curves),'interSegmentGapsPx':gaps,'noConnectorsAdded':True,'registryTerminalCell':expected,'geometricTerminalCells':geo,'reviewRequired':review,'note':'Les attributs registry décrivent le registre historique, pas une connexion SVG démontrée.'})
consumed={n for _,ns,_,_ in jobs for n in ns}
for n in consumed:
 text,count=re.subn(r'<path\b(?=[^>]*\sid="'+sid(n)+r'")[^>]*/>','',text);assert count==1,n
guides=[]
for k,c in [('091',coast91),('102',coast102)]:
 guides.append(tag({'id':'repere-cotier-'+k+'-lot15','data-source-id':sid(k),'data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','d':c.d(),'fill':'none','stroke':'#777777','stroke-width':'1.8'}))
text=text.replace('</svg>','<g id="lot-15" inkscape:groupmode="layer" inkscape:label="Lot 15 — Nicaragua, propositions">'+''.join(named+guides)+'</g>\n</svg>')
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('path')}
for k,e in paths.items():
 if k not in {sid(n) for n in consumed}:assert ap[k].attrib==e.attrib,k
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert hashlib.sha256(USER.read_bytes()).hexdigest()==uh
report={'date':'2026-12-15','batch':'15','courses':records,'userSha256':uh,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'zoneEditorUnchanged':True}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'lot-15-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(records,ensure_ascii=False,indent=2))
