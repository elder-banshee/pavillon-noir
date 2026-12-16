"""Qualification graphique prudente du secteur oriental du Darién."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve
from scipy.optimize import minimize_scalar
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg'
before=FILE.read_text(encoding='utf-8');text=before
user=BASE/'pavillon-noir-reference-fluviale-corrections.svg';fingerprint=hashlib.sha256(user.read_bytes()).hexdigest()
root=ET.fromstring(text);els={e.get('id'):e for e in root.iter() if e.tag.endswith('path')}
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
def p(n):return parse_path(els[f'axe-a-identifier-{n:03}'].get('d'))
def split(c,z):
 candidates=[]
 for i,s in enumerate(c):
  fit=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded')
  candidates.append((fit.fun,i,fit.x))
 _,i,t=min(candidates)
 return Curve(*c[:i],c[i].cropped(0,t)),Curve(c[i].cropped(t,1),*c[i+1:])
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
records=[]
for n,course,guide in [(46,'rio-negro-main',48),(47,'rio-de-los-redes-main',49),(45,'rio-grande-del-darien-main',49)]:
 c=p(n);g=p(guide)
 # Le repère côtier rejoint l'axe à l'une de ses extrémités.
 z=min([g.start,g.end],key=lambda z:min(abs(s.point(t)-z) for s in c for t in [0,.5,1]))
 a,b=split(c,z)
 # Les trois têtes sont à l'est ou au sud ; le débouché est à la coupe.
 axis,coast=(a,b) if n in [46,47] else (b.reversed(),a)
 meta=data['courses'][course]
 attrs={'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':f'axe-a-identifier-{n:03}','data-status':'identifie','data-direction':'amont-aval','data-batch':'10','data-review-required':'limite-fluviale-a-confirmer','d':axis.d(),'fill':'none','stroke':'#b77a00','stroke-width':'2.5','data-mouth-extension-policy':'ne-pas-prolonger-vers-le-large'}
 guideattrs={'id':f'repere-cotier-{n:03}-lot10','data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','data-source-id':f'axe-a-identifier-{n:03}','d':coast.d(),'fill':'none','stroke':'#777777','stroke-width':'1.8'}
 text,count=re.subn(r'<path\b(?=[^>]*\sid="axe-a-identifier-'+f'{n:03}'+r'")[^>]*/>',lambda _:tag(attrs)+tag(guideattrs),text);assert count==1
 records.append({'courseId':course,'source':n,'mouth':[axis.end.real,axis.end.imag],'review':'Confirmer la coupe fleuve/rive au raccord du repère '+str(guide)})
after=ET.fromstring(text);ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
ap={e.get('id'):e for e in after.iter() if e.tag.endswith('path')}
for key,e in els.items():
 if key not in ['axe-a-identifier-045','axe-a-identifier-046','axe-a-identifier-047']:assert ap[key].attrib==e.attrib
assert hashlib.sha256(user.read_bytes()).hexdigest()==fingerprint
FILE.write_text(text,encoding='utf-8',newline='\n')
(BASE/'lot-10-suivi.json').write_text(json.dumps({'courses':records,'userSha256':fingerprint,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()},ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(records)
