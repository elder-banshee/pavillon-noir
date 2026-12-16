"""Copie directe des retouches Guyanes/Paria dans le repère natif 8500 × 5320."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
before=FILE.read_text(encoding='utf-8');text=before;raw=USER.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(raw)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('path')}
mp,up=paths(root),paths(ur)
previous=json.loads((BASE/'corrections-08-suivi.json').read_text(encoding='utf-8'))
targets=[r['svgId'] for r in previous['courses']]+previous['pariaPaths']
records=[]
for k in targets:
 assert k in up and k in mp,k
 a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[k].attrib.items()}
 old=parse_path(a['d']);new=parse_path(up[k].get('d'))
 a.update({'d':up[k].get('d'),'data-user-revision-source':k,'data-user-geometry-confirmed':'2026-12-15'})
 tag='<path '+' '.join(key+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for key,v in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1,k
 records.append({'svgId':k,'geometryCopiedExactly':True,'startShiftPx':abs(new.start-old.start),'endShiftPx':abs(new.end-old.end)})
after=ET.fromstring(text);ap=paths(after)
for k,e in mp.items():
 if k not in targets:assert ap[k].attrib==e.attrib,k
for k in targets:assert ap[k].get('d')==up[k].get('d')
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert USER.read_bytes()==raw
report={'date':'2026-12-15','coursesAndPariaPaths':records,'coordinatePolicy':'Copie directe dans le repère natif 8500 × 5320 ; aucune transformation ni recalage','userSha256':hashlib.sha256(raw).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'zoneEditorUpdateDeferred':True,'sourceCorrectionsUntouched':True,'unrelatedElementsPreserved':True}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'corrections-09-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
q=BASE/'lot-12-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'supersededBy':'corrections-09-suivi.json','afterSha256':report['afterSha256'],'nativeCoordinatesRestoredByUser':True});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Géométries copiées exactement :',len(targets),'; aucune transformation. Source utilisateur intacte.')
