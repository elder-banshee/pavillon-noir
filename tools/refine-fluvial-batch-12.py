"""Affinage des terminaux après lecture du PNG, sans extension artificielle."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';text=f.read_text(encoding='utf-8');p={e.get('id'):e for e in ET.fromstring(text).iter() if e.tag.endswith('path')}
data=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
q=b/'lot-12-suivi.json';report=json.loads(q.read_text(encoding='utf-8'))
def put(k,a):
 global text
 tag='<path '+' '.join(key+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for key,v in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1
def attrs(k):return {key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in p[k].attrib.items()}
# Le 010 continue au nord du raccord du 011 : son dernier virage nord est la limite visuelle retenue.
c=parse_path(p['repere-cotier-010-lot12'].get('d'));i=min(range(len(c)),key=lambda i:c[i].end.imag)
coast=Curve(*c[:i+1]);extension=Curve(*c[i+1:]).reversed();axis=parse_path(p['r-berbice-main'].get('d'));axis.extend(extension)
for k,curve in [('r-berbice-main',axis),('repere-cotier-010-lot12',coast)]:
 a=attrs(k);a['d']=curve.d();put(k,a)
record=next(v for v in report['courses'] if v['courseId']=='r-berbice-main');z=axis.end;r=data['radius'];cells=[key for key,v in data['cells'].items() if abs(z.real-v['x'])<=3**.5*r/2+1e-8 and abs(z.imag-v['y'])<=r-abs(z.real-v['x'])/3**.5+1e-8];record.update({'endpoint':[z.real,z.imag],'geometricTerminalCells':cells,'reviewReasons':[] if record['expectedCell'] in cells else ['cellule-terminale']})
a=attrs('r-berbice-main');a.update({'d':axis.d(),'data-geometric-mouth-cells':' '.join(cells),'stroke':'#168046' if not record['reviewReasons'] else '#b77a00'})
if not record['reviewReasons']:a.pop('data-review-required',None)
put('r-berbice-main',a)
# Marateka possède deux bouches déclarées : retenir celle qui correspond à ce segment.
a=attrs('r-marateka-main');a['data-mouth-cell']='107_162';a['data-review-required']='decoupe-estuaire-a-confirmer';put('r-marateka-main',a)
record=next(v for v in report['courses'] if v['courseId']=='r-marateka-main');record['expectedCell']='107_162';record['reviewReasons']=['decoupe-estuaire-a-confirmer']
f.write_text(text,encoding='utf-8',newline='\n');report['afterSha256']=hashlib.sha256(text.encode()).hexdigest();q.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print('Berbice',cells,z)
