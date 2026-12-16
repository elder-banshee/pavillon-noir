"""Identités et surfaces validées des lacs Dulce/Michataya, géométries conservées."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_text(encoding='utf-8');text=before;root=ET.fromstring(before)
objects={e.get('id'):e for e in root.iter() if e.get('id')}
jobs=[('axe-a-identifier-126__x2192__lac__x22_Lago_de_Izabal_x22_','lago-de-izabal','r-dulce-main','Lago de Izabal'),('axe-a-identifier-123-a__x2192__lac__x22_El_Golfete_x22_','el-golfete','r-dulce-main','El Golfete'),('axe-a-identifier-136__x2192__lac__x22_Lac_Amuitan_x22_','lac-amuitan','r-michataya-main','Lac Amuitan')]
renames={old:new for old,new,_,_ in jobs};changed=set();records=[]
for old,k,course,name in jobs:
 e=objects[old];assert parse_path(e.get('d')).isclosed();a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in e.attrib.items()};a.pop('data-navigable',None)
 a.update({'id':k,'inkscape:label':name,'data-course-id':course,'data-navigation-geometry':'surface','data-feature-type':'surface-fluviale','data-feature-name':name,'data-status':'identifie','data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer','data-zone-editor-status':'mise-a-jour-differee','data-user-geometry-role-confirmed':'2026-12-15'})
 tag='<path '+' '.join(key+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for key,v in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(old)+r'")[^>]*/>',lambda _:tag,text);assert n==1;changed.add(old);records.append({'previousSvgId':old,'svgId':k,'courseId':course,'navigationGeometry':'surface','geometryUnchanged':True})
refs=[]
for key,e in objects.items():
 for attr,value in e.attrib.items():
  if attr in ['data-feature-id','data-start-feature','data-end-feature','data-upstream-feature'] and value in renames:
   old=attr+'="'+value+'"';new=attr+'="'+renames[value]+'"';text=text.replace(old,new);changed.add(key);refs.append({'svgId':key,'attribute':attr,'from':value,'to':renames[value]})
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')}
for old,k,_,_ in jobs:assert ap[k].get('d')==objects[old].get('d')
for k,e in objects.items():
 if k not in changed and e.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==e.attrib,k
for r in refs:
 assert ap[r['svgId']].get(r['attribute'])==r['to']
 assert ap[r['svgId']].get('d')==objects[r['svgId']].get('d')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
report={'date':'2026-12-15','surfaces':records,'updatedReferences':refs,'maskUnchanged':True,'userExportsUntouched':True,'zoneEditorUnchanged':True,'surfaceRoutingOperational':False,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
f.write_text(text,encoding='utf-8',newline='\n');(b/'convention-lacs-dulce-michataya-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print('3 surfaces validées ; références des axes et des quatre repères lacustres actualisées :',len(refs))
