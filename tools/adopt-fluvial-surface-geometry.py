"""Adopte la surface Colorado sans modifier le masque ni le routage."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_text(encoding='utf-8');text=before;root=ET.fromstring(before)
objects={e.get('id'):e for e in root.iter() if e.get('id')};e=objects['r-colorado-main'];assert e.tag.endswith('polygon')
a={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()}
a.pop('data-navigable',None);a.pop('data-obstacle-role',None)
a.update({'data-course-id':'r-colorado-main','data-navigation-geometry':'surface','data-status':'identifie','data-feature-type':'surface-fluviale','data-feature-name':'San Juan / Colorado','inkscape:label':'San Juan / Colorado — surface fluviale','data-river-name':'San Juan / Colorado','data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer','data-zone-editor-status':'mise-a-jour-differee'})
tag='<polygon '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
text,n=re.subn(r'<polygon\b(?=[^>]*\sid="r-colorado-main")[^>]*/>',lambda _:tag,text);assert n==1
removed=[k for k in objects if re.fullmatch(r'r-colorado--island-\d+',k)];assert len(removed)==15
for k in removed:
 text,n=re.subn(r'<polygon\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')}
assert ap['r-colorado-main'].get('points')==e.get('points')
for k,obj in objects.items():
 if k not in removed+['r-colorado-main'] and obj.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==obj.attrib,k
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
report={'date':'2026-12-15','svgId':'r-colorado-main','courseId':'r-colorado-main','navigationGeometry':'surface','defaultGeometryWhenAbsent':'axe','surfacePointsPreserved':True,'removedRedundantIslandObjects':removed,'maskUnchanged':True,'runtimeRoutingUnchanged':True,'zoneEditorUnchanged':True,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
f.write_text(text,encoding='utf-8',newline='\n');(b/'convention-surfaces-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');q=b/'lot-15-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'afterSha256':report['afterSha256'],'surfaceConvention':'convention-surfaces-suivi.json','coloradoRepresentation':'surface-fluviale-intersection-masque','svgIslandObstaclesRemoved':15,'surfaceRoutingOperational':False});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print('Surface Colorado qualifiée ; 15 îles SVG redondantes retirées ; masque et runtime inchangés.')
