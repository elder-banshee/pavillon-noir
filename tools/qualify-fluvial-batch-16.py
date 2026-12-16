"""Dix propositions en trois secteurs : Charles Town, Barania et Salvador."""
from pathlib import Path
import json,re,math,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve,Line
from scipy.optimize import minimize_scalar
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';user=b/'pavillon-noir-reference-fluviale-corrections.svg';before=f.read_text(encoding='utf-8');text=before;root=ET.fromstring(before);paths={e.get('id'):e for e in root.iter() if e.tag.endswith('path')};uh=hashlib.sha256(user.read_bytes()).hexdigest();d=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
def sid(n):return f'axe-a-identifier-{n:03}'
def p(n):return parse_path(paths[sid(n)].get('d'))
def split(c,i,t):
 a=list(c[:i]);bb=list(c[i+1:])
 if t>1e-10:a.append(c[i].cropped(0,t))
 if t<1-1e-10:bb.insert(0,c[i].cropped(t,1))
 return Curve(*a),Curve(*bb)
def cut(c,z):
 opts=[]
 for i,s in enumerate(c):
  fit=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded');opts.append((fit.fun,i,fit.x))
 _,i,t=min(opts);return split(c,i,t)
ashley,coast194=cut(p(194),p(200).start)
jiboa,rest134=cut(p(134),p(135).end);coast134,lempa=cut(rest134,p(138).start)
lake,branch164=split(p(164),19,0)
lakeClosingGap=abs(lake.end-lake.start);assert lakeClosingGap<8
lake.append(Line(lake.end,lake.start))
coast164,barania_c=cut(branch164,p(165).end)
jobs=[('f-8-87-a-main',189,p(189),'axe',True,'Identité Cooper et limite estuarienne à confirmer.'),('f-8-87-b-main',194,ashley,'axe',True,'Identité Ashley, coupe près du 200 à confirmer.'),('f-8-87-c-main',196,p(196),'axe',True,'Identité Stono et limite estuarienne à confirmer ; source pouvant mêler rive et axe.'),('f-8-87-d-main',195,p(195),'axe',True,'Identification North Edisto proposée par le registre, à confirmer.'),('barania-r-main',163,p(163),'axe',False,'Source continue, terminal en bord de carte.'),('barania-r-b',165,p(165).reversed(),'axe',False,'Petit bras entre principal et lac, courbe inversée sans raccord ajouté.'),('barania-r-c',164,barania_c.reversed(),'axe',False,'Queue fluviale du 164 ; reste lacustre séparé.'),('lac-de-mexico-main',164,lake,'surface',True,'Enveloppe lacustre proposée ; fermeture locale de '+str(round(lakeClosingGap,2))+' px à confirmer.'),('f-82-39-main',134,jiboa,'axe',False,'Coupe à la rencontre du 135.'),('r-lempa-main',134,lempa.reversed(),'axe',False,'Partie orientale du 134 inversée, coupe près du 138.')]
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
def cells(z):
 r=d['radius'];return [k for k,v in d['cells'].items() if abs(z.real-v['x'])<=3**.5*r/2+1e-8 and abs(z.imag-v['y'])<=r-abs(z.real-v['x'])/3**.5+1e-8]
new=[];records=[]
for course,n,c,geometry,review,note in jobs:
 assert course not in paths
 meta=d['courses'][course];expected=next((v['cellKey'] for v in d['mouths'] if v['courseId']==course),None)
 conn=next((v for v in d['connections'] if v['type']=='junction' and v['fromCourseId']==course),None)
 expected=expected or (conn['fromCellKey'] if conn else None);geo=cells(c.end);review=review or (geometry=='axe' and expected not in geo)
 a={'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-status':'identifie','data-source-id':sid(n),'data-batch':'16','data-zone-editor-status':'mise-a-jour-differee','data-qualification-status':'provisoire' if review else 'propose','d':c.d(),'fill':'none','stroke':'#b77a00' if review else '#168046','stroke-width':'2.5'}
 if geometry=='surface':a.update({'data-navigation-geometry':'surface','data-feature-type':'surface-fluviale','data-feature-name':meta['riverId'],'data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer'})
 else:a['data-direction']='amont-aval'
 if review:a['data-review-required']='identite-ou-limite-a-confirmer'
 new.append(tag(a));records.append({'courseId':course,'source':sid(n),'geometry':geometry,'reviewRequired':review,'registryTerminalCellIndicative':expected,'geometricTerminalCells':geo if geometry=='axe' else None,'note':note})
for n,c in [(194,coast194),(134,coast134),(164,coast164)]:new.append(tag({'id':f'repere-cotier-{n:03}-lot16','data-source-id':sid(n),'data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','d':c.d(),'fill':'none','stroke':'#777777','stroke-width':'1.8'}))
consumed={n for _,n,_,_,_,_ in jobs}
for n in consumed:
 text,count=re.subn(r'<path\b(?=[^>]*\sid="'+sid(n)+r'")[^>]*/>','',text);assert count==1,n
text=text.replace('</svg>','<g id="lot-16" inkscape:groupmode="layer" inkscape:label="Lot 16 — trois secteurs, dix propositions">'+''.join(new)+'</g>\n</svg>')
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')}
for k,e in paths.items():
 if k not in {sid(n) for n in consumed}:assert ap[k].attrib==e.attrib,k
for typ in ['image','circle','polygon']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert hashlib.sha256(user.read_bytes()).hexdigest()==uh
report={'date':'2026-12-15','batch':'16','courses':records,'lakeClosureAddedPx':lakeClosingGap,'userSha256':uh,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'zoneEditorUnchanged':True}
f.write_text(text,encoding='utf-8',newline='\n');(b/'lot-16-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(records,ensure_ascii=False,indent=2))
