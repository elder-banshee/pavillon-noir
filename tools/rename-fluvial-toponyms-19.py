"""Suppressions et renommages explicitement demandés après le lot 19."""
from pathlib import Path
import re,json,hashlib,xml.etree.ElementTree as ET
repo=Path(__file__).resolve().parents[1]
b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_text(encoding='utf-8');text=before
mapping=dict(zip(['f-93-119-main','f-106-90-main','f-98-73-c-main','f-66-32-c-main','f-98-73-a-main','f-98-73-b-main','f-82-39-main'],['r-chama-main','r-turbo-main','r-indio-main','r-carrizal-main','r-grande-de-cocle-main','r-caimito-main','r-jiboa-main']))
removed=['axe-a-identifier-'+n for n in ['135','138','166']]
sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*corrections*.svg')}
root=ET.fromstring(before);old={e.get('id'):e for e in root.iter() if e.get('id')}
for k,v in mapping.items():assert k in old and v not in old
for k in removed:
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
# Attributs actifs seulement : les identifiants de provenance de l’export restent historiques.
active={'id','data-course-id','data-end-connection-course','data-start-connection-course','data-origin-course-id','data-target-course-id','data-registry-target-course-id','href','xlink:href'}
def attribute(m):
 key,value=m.group(1),m.group(2)
 if key not in active:return m.group(0)
 for src,dst in mapping.items():
  if value==src or value.startswith(src+'--'):value=dst+value[len(src):]
  elif value=='#'+src:value='#'+dst
 return key+'="'+value+'"'
text=re.sub(r'([\w:.-]+)="([^"]*)"',attribute,text)
after=ET.fromstring(text);new={e.get('id'):e for e in after.iter() if e.get('id')}
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
for k,e in old.items():
 if k in removed:assert k not in new;continue
 nk=mapping.get(k,k);assert nk in new
 assert new[nk].get('d')==e.get('d')
 for attr,value in e.attrib.items():
  if attr not in active:assert new[nk].get(attr)==value,(k,attr)
for src,dst in mapping.items():assert new[dst].get('data-course-id')==dst
assert sources=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*corrections*.svg')}
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-15','removed':removed,'renamedSvgIdsAndCourseIds':mapping,'geometryOfRetainedObjectsUnchanged':True,'userExportsUnchanged':sources,'zoneEditorUnchanged':True,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
(b/'renommages-lot19-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
p=b/'lot-19-suivi.json';r=json.loads(p.read_text(encoding='utf-8'));r.update({'latestRevision':'renommages-lot19-suivi.json','removedAfterUserReview':removed,'remainingCandidates':['axe-a-identifier-'+n for n in ['201_3_','226_3_','240','241']],'afterSha256':report['afterSha256']});p.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('3 suppressions ; 7 IDs SVG et courseId renommés ; géométries restantes et provenance préservées.')
