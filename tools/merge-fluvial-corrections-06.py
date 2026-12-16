"""Reprend les géométries utilisateur du lot 10, sans importer ses métadonnées."""
from pathlib import Path
import hashlib,json,re,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
before=FILE.read_text(encoding='utf-8');text=before;source=USER.read_bytes()
root=ET.fromstring(before);ur=ET.fromstring(source)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('path')}
mp,up=paths(root),paths(ur)
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
mapping={'rio-negro-main':'rio-negro-main','rio-de-los-redes-main':'rio-de-los-redes-main_2_','rio-grande-del-darien-main':'rio-grande-del-darien-main','f-106-90-main':'f-106-90-main'}
def substitute(k,a):
 global text
 tag='' if a is None else '<path '+' '.join(key+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for key,v in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1,k
checks=[]
for k,s in mapping.items():
 a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[k].attrib.items()}
 a['d']=up[s].get('d');a['data-user-revision-source']=s
 z=parse_path(a['d']).end;radius=data['radius'];cell=next(m['cellKey'] for m in data['mouths'] if m['courseId']==k)
 cells=[key for key,c in data['cells'].items() if abs(z.real-c['x'])<=math.sqrt(3)*radius/2+1e-8 and abs(z.imag-c['y'])<=radius-abs(z.real-c['x'])/math.sqrt(3)+1e-8]
 assert cell in cells,(k,cell,cells)
 a.update({'data-mouth-cell':cell,'data-geometric-mouth-cells':' '.join(cells),'data-mouth-cell-alignment':'conforme'})
 substitute(k,a);checks.append({'courseId':k,'sourceId':s,'mouthCell':cell,'endpoint':[z.real,z.imag],'geometryCopiedExactly':True})
substitute('repere-cotier-046-lot10',None)
after=ET.fromstring(text);ap=paths(after)
for k,e in mp.items():
 if k not in mapping and k!='repere-cotier-046-lot10':assert ap[k].attrib==e.attrib,k
for k,s in mapping.items():assert ap[k].get('d')==up[s].get('d')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
assert USER.read_bytes()==source
report={'date':'2026-12-14','userSha256':hashlib.sha256(source).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'courses':checks,'removed':['repere-cotier-046-lot10'],'correction':'Rio de los Redes séparé du segment côtier vers Turbo ; ancien écart de cellule causé par la mauvaise découpe, désormais résolu','unrelatedElementsPreserved':True}
FILE.write_text(text,encoding='utf-8',newline='\n')
(BASE/'corrections-06-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
q=BASE/'lot-10-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'latestCorrection':'corrections-06-suivi.json','afterSha256':report['afterSha256'],'currentMouthChecks':checks,'obsoleteCellDisagreementResolved':True});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
