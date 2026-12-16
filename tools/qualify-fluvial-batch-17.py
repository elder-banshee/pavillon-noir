"""Nicaragua : cinq affluents et quatre rives, sans inventer la surface du lac."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';user=b/'pavillon-noir-reference-fluviale-corrections.svg';before=f.read_text(encoding='utf-8');text=before;root=ET.fromstring(before);objects={e.get('id'):e for e in root.iter() if e.get('id')};uh=hashlib.sha256(user.read_bytes()).hexdigest();d=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
jobs=[('axe-a-identifier-077_2_','lac-nicaragua-bras-1',True),('axe-a-identifier-077_1_','lac-nicaragua-bras-2',False),('axe-a-identifier-072_1_','lac-nicaragua-bras-3',True),('axe-a-identifier-095_1_','lac-nicaragua-bras-4',False),('axe-a-identifier-090_2_','lac-nicaragua-bras-5',True)]
guides=['axe-a-identifier-069-b_2_','axe-a-identifier-072-b','axe-a-identifier-095_4_','axe-a-identifier-096_1_']
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
def replace(k,a):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag(a),text);assert n==1,k
def attrs(e):return {k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()}
records=[]
for source,course,reverse in jobs:
 assert course not in objects
 a=attrs(objects[source]);old=parse_path(a['d']);c=old.reversed() if reverse else old;meta=d['courses'][course];conn=next(v for v in d['connections'] if v['type']=='junction' and v['fromCourseId']==course);z=c.end;r=d['radius'];cells=[k for k,v in d['cells'].items() if abs(z.real-v['x'])<=3**.5*r/2+1e-8 and abs(z.imag-v['y'])<=r-abs(z.real-v['x'])/3**.5+1e-8];review=conn['fromCellKey'] not in cells
 a.update({'id':course,'inkscape:label':'Affluent du lac Nicaragua — '+meta['branch'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':'Affluent du lac Nicaragua','data-branch':meta['branch'],'data-status':'identifie','data-direction':'amont-aval','data-flow-role':'affluent-lac','data-registry-target-course-id':'lac-nicaragua-main','data-zone-editor-status':'mise-a-jour-differee','data-batch':'17','data-source-id':source,'d':c.d(),'stroke':'#b77a00' if review else '#168046','stroke-width':'2.5'})
 if review:a['data-review-required']='limite-lacustre-a-confirmer'
 replace(source,a);records.append({'courseId':course,'previousSvgId':source,'sourceDirectionReversed':reverse,'geometryPreserved':True,'registryJunctionCell':conn['fromCellKey'],'geometricTerminalCells':cells,'endpoint':[z.real,z.imag],'reviewRequired':review})
for k in guides:
 a=attrs(objects[k]);a.update({'data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','data-source-id':k,'data-batch':'17','stroke':'#777777','stroke-width':'1.8'});replace(k,a)
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')};changed={s for s,_,_ in jobs}|set(guides)
for k,e in objects.items():
 if k not in changed and e.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==e.attrib,k
for source,course,reverse in jobs:
 old=parse_path(objects[source].get('d'));expected=old.reversed() if reverse else old;assert parse_path(ap[course].get('d')).d()==expected.d()
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert hashlib.sha256(user.read_bytes()).hexdigest()==uh
report={'date':'2026-12-15','batch':'17','courses':records,'preservedNonNavigableCoastalGuides':guides,'remainingUnclassifiedSectorPaths':0,'lakeNicaraguaSurfaceStillToDefine':True,'noLakeContourInvented':True,'noNewConnectionsDeclared':True,'zoneEditorUnchanged':True,'userSha256':uh,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
f.write_text(text,encoding='utf-8',newline='\n');(b/'lot-17-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(records,ensure_ascii=False,indent=2))
