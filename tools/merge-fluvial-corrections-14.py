"""St Ann et St Pedro : surfaces terminales ; correction Tispe."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';user=b/'pavillon-noir-reference-fluviale-corrections.svg';before=f.read_text(encoding='utf-8');text=before;raw=user.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(raw)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
objects=lambda r:{e.get('id'):e for e in r.iter() if e.get('id')};mp,up=objects(root),objects(ur);data=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
jobs=[('st-anns-main','st-anns-main','st-anns-main_1_',False),('r-tispe-main','r-tispe-main','r-tispe-main',False),('axe-a-identifier-210_1_','r-st-pedro-main','r-st-pedro-main_1_',True),('axe-a-identifier-224','r-st-pedro-b','r-st-pedro-b_1_',True)]
removed=set();new=[];records=[]
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
for old,k,s,reverse in jobs:
 meta=data['courses'][k];a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[old].attrib.items()}
 archived={key:v for key,v in a.items() if key.startswith(('data-mouth','data-end-connection','data-registry','data-review'))}
 for key in archived:a.pop(key)
 c=parse_path(up[s].get('d'));a.update({'id':k,'inkscape:label':meta['riverId'],'data-course-id':k,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-status':'identifie','data-direction':'amont-aval','data-user-revision-source':s,'data-user-geometry-confirmed':'2026-12-15','data-zone-editor-status':'mise-a-jour-differee','d':c.reversed().d() if reverse else up[s].get('d'),'fill':'none','stroke':'#168046','stroke-width':'2.5'});new.append(tag(a));removed.add(old);records.append({'svgId':k,'sourceId':s,'courseId':k,'geometry':'axe','reversedWithoutGeometryChange':reverse,'previousTerminalMetadataArchived':archived})
for k in ['st-anns-main','r-st-pedro-main']:
 s=k+'--surface';assert parse_path(up[s].get('d')).isclosed();meta=data['courses'][k]
 a={'id':s,'inkscape:label':meta['riverId']+' — surface','data-course-id':k,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-navigation-geometry':'surface','data-status':'identifie','data-feature-type':'surface-fluviale','data-feature-name':meta['riverId'],'data-user-revision-source':s,'data-user-geometry-confirmed':'2026-12-15','data-zone-editor-status':'mise-a-jour-differee','data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer','d':up[s].get('d'),'fill':'none','stroke':'#7a39a4','stroke-width':'2.5'};new.append(tag(a));records.append({'svgId':s,'sourceId':s,'courseId':k,'geometry':'surface','geometryCopiedExactly':True})
for k in ['axe-a-identifier-236__x2192__St_Ann_Bay','axe-a-identifier-229','axe-a-identifier-235']:
 assert k not in up,k
 removed.add(k)
for k in removed:
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
text=text.replace('</svg>','<g id="corrections-14-st-ann-st-pedro" inkscape:groupmode="layer" inkscape:label="St Ann et St Pedro — surfaces">'+''.join(new)+'</g>\n</svg>')
after=ET.fromstring(text);ap=objects(after)
for k,e in mp.items():
 if k not in removed and e.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==e.attrib,k
for rec in records:
 expected=parse_path(up[rec['sourceId']].get('d'));expected=expected.reversed() if rec.get('reversedWithoutGeometryChange') else expected
 assert parse_path(ap[rec['svgId']].get('d')).d()==expected.d()
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert user.read_bytes()==raw
report={'date':'2026-12-15','source':str(user),'objects':records,'removedOrReplacedObjects':sorted(removed),'removedIsland235RedundantWithMask':True,'maskUnchanged':True,'zoneEditorUnchanged':True,'surfaceRoutingOperational':False,'userSha256':hashlib.sha256(raw).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
f.write_text(text,encoding='utf-8',newline='\n');(b/'corrections-14-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print('4 axes corrigés/intégrés, 2 surfaces ; masque et source préservés.')
