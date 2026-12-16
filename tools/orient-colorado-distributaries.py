"""Sens aval des six bras sortants du delta, sans connexion au polygone."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_text(encoding='utf-8');text=before;root=ET.fromstring(before)
paths={e.get('id'):e for e in root.iter() if e.tag.endswith('path')}
keys=['r-yayrepo-main','boccades-r-main','boccades-r-b','trigu-r-main','r-colorado-delta--bras-1','r-colorado-delta--bras-2'];reverse={'r-yayrepo-main','trigu-r-main','r-colorado-delta--bras-2'}
records=[]
for k in keys:
 e=paths[k];a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in e.attrib.items()};old=parse_path(a['d']);c=old.reversed() if k in reverse else old
 for key in list(a):
  if key.startswith(('data-end-connection','data-registry-connection','data-obstacle','data-feature-type')) or key in ['data-navigable','data-legacy-course-id']:a.pop(key)
 a.update({'data-course-id':k,'data-status':'identifie','data-direction':'amont-aval','data-flow-role':'bras-sortant-delta','data-delta-name':'San Juan / Colorado','data-terminal-role':'embouchure-maritime','data-flow-direction-confirmed-by-user':'2026-12-15','data-polygon-connection-policy':'aucun-rattachement-explicite','data-zone-editor-status':'a-reconcilier-dessin-prioritaire','d':c.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'})
 if k.startswith('r-colorado-delta--bras-'):
  a.update({'inkscape:label':'Colorado — bras '+k[-1],'data-river-name':'Colorado — bras '+k[-1],'data-watercourse-id':'colorado-delta','data-branch':k[-1],'data-registry-status':'a-enregistrer'})
 tag='<path '+' '.join(key+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for key,v in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1
 assert c.end.real>c.start.real,(k,c.start,c.end)
 records.append({'courseId':k,'directionReversed':k in reverse,'start':[c.start.real,c.start.imag],'mouth':[c.end.real,c.end.imag],'outflowToEast':True,'polygonConnection':None})
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')}
for e in root.iter():
 k=e.get('id')
 if k and k not in keys and e.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==e.attrib,k
for k in keys:
 c=parse_path(ap[k].get('d'));old=parse_path(paths[k].get('d'));expected=old.reversed() if k in reverse else old;assert c.d()==expected.d()
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
report={'date':'2026-12-15','courses':records,'polygonPreservedUnattached':True,'zoneEditorUnchanged':True,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
f.write_text(text,encoding='utf-8',newline='\n');(b/'correction-delta-colorado-sens-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');q=b/'lot-15-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'afterSha256':report['afterSha256'],'latestDirectionCorrection':'correction-delta-colorado-sens-suivi.json','deltaOutflowCourses':keys,'coloradoDeltaBranchesAxial':True});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(records,ensure_ascii=False,indent=2))
