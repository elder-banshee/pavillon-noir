"""Importe les corrections Buchia/Chama et retire les rives du lot 11."""
from pathlib import Path
import json,re,hashlib,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
before=FILE.read_text(encoding='utf-8');text=before;source=USER.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(source)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('path')}
mp,up=paths(root),paths(ur)
data=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
mapping={'r-buchia-main':'r-buchia-main_2_','f-93-119-main':'f-93-119-main_1_'}
removed=['repere-cotier-036-lot11','repere-cotier-041-lot11']+[f'axe-a-identifier-{n:03}' for n in [37,38,40,42,43,44]]
def substitute(k,a):
 global text
 tag='' if a is None else '<path '+' '.join(key+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for key,v in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1,k
checks=[]
for k,s in mapping.items():
 a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[k].attrib.items()}
 old=parse_path(a['d']);a['d']=up[s].get('d');c=parse_path(a['d']);z=c.end;radius=data['radius'];cell=a.get('data-mouth-cell') or a['data-end-connection-cell']
 cells=[key for key,v in data['cells'].items() if abs(z.real-v['x'])<=math.sqrt(3)*radius/2+1e-8 and abs(z.imag-v['y'])<=radius-abs(z.real-v['x'])/math.sqrt(3)+1e-8]
 assert cell in cells,(k,cell,cells)
 a.pop('data-review-required',None);a.update({'stroke':'#168046','data-user-revision-source':s,'data-position-confirmed-by-user':'2026-12-14'})
 if k=='r-buchia-main':a.update({'data-geometric-mouth-cells':' '.join(cells),'data-mouth-cell-alignment':'conforme'})
 else:a.update({'data-geometric-connection-cells':' '.join(cells),'data-connection-cell-alignment':'conforme'})
 substitute(k,a);checks.append({'courseId':k,'sourceId':s,'terminalCell':cell,'geometricTerminalCells':cells,'endpoint':[z.real,z.imag],'previousLengthPx':old.length(),'correctedLengthPx':c.length(),'geometryCopiedExactly':True})
for k in removed:
 assert mp[k].get('data-navigable')=='false',k
 substitute(k,None)
after=ET.fromstring(text);ap=paths(after)
for k,e in mp.items():
 if k not in mapping and k not in removed:assert ap[k].attrib==e.attrib,k
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
for k,s in mapping.items():assert ap[k].get('d')==up[s].get('d')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert USER.read_bytes()==source
report={'date':'2026-12-14','courses':checks,'removedNonNavigableGuides':removed,'userSha256':hashlib.sha256(source).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'sourceCorrectionsUntouched':True,'unrelatedElementsPreserved':True}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'corrections-07-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
q=BASE/'lot-11-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'latestCorrection':'corrections-07-suivi.json','afterSha256':report['afterSha256'],'preservedNonNavigableGuides':[],'removedNonNavigableGuides':removed,'currentTerminalChecks':checks,'pendingArbitrations':[]});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
