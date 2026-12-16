"""Applique les arbitrages de Ronan au lot 10, avec cellules du registre."""
from pathlib import Path
import json,re,hashlib,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1]
b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_text(encoding='utf-8');text=before
user=b/'pavillon-noir-reference-fluviale-corrections.svg';uh=hashlib.sha256(user.read_bytes()).hexdigest()
root=ET.fromstring(text);paths={e.get('id'):e for e in root.iter() if e.tag.endswith('path')}
data=json.loads((b/'diagnostic-reseau.json').read_text(encoding='utf-8'))
def substitute(k,a):
 global text
 tag='' if a is None else '<path '+' '.join(key+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for key,v in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1,k
removed=['axe-a-identifier-048','axe-a-identifier-049','repere-cotier-045-lot10']
for k in removed:substitute(k,None)
checks=[]
for k,course in [('rio-negro-main','rio-negro-main'),('rio-de-los-redes-main','rio-de-los-redes-main'),('rio-grande-del-darien-main','rio-grande-del-darien-main'),('repere-cotier-047-lot10','f-106-90-main')]:
 a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in paths[k].attrib.items()};meta=data['courses'][course]
 if k!=course:
  a.update({'id':course,'inkscape:label':meta['riverId'],'data-course-id':course,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-direction':'amont-aval','d':parse_path(a['d']).reversed().d()})
  a.pop('data-navigable',None);a.pop('data-feature-type',None)
 a.pop('data-review-required',None);a.update({'data-status':'identifie','stroke':'#168046','stroke-width':'2.5','data-position-confirmed-by-user':'2026-12-14','data-mouth-extension-policy':'ne-pas-prolonger-vers-le-large'})
 z=parse_path(a['d']).end;cell=next(m['cellKey'] for m in data['mouths'] if m['courseId']==course);radius=data['radius']
 cells=[key for key,c in data['cells'].items() if abs(z.real-c['x'])<=math.sqrt(3)*radius/2+1e-8 and abs(z.imag-c['y'])<=radius-abs(z.real-c['x'])/math.sqrt(3)+1e-8]
 a.update({'data-mouth-cell':cell,'data-geometric-mouth-cells':' '.join(cells),'data-mouth-cell-alignment':'conforme' if cell in cells else 'position-confirmee-utilisateur'})
 substitute(k,a);checks.append({'courseId':course,'registeredMouthCell':cell,'geometricMouthCells':cells,'endpoint':[z.real,z.imag]})
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.tag.endswith('path')}
changed=set(removed+[c['courseId'] for c in checks]+['repere-cotier-047-lot10'])
for k,e in paths.items():
 if k not in changed:assert ap[k].attrib==e.attrib,k
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
assert hashlib.sha256(user.read_bytes()).hexdigest()==uh
f.write_text(text,encoding='utf-8',newline='\n')
q=b/'lot-10-suivi.json';report=json.loads(q.read_text(encoding='utf-8'));report.update({'userConfirmations':checks,'removedByUser':removed,'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'sourceCorrectionsSha256':uh})
q.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(checks,ensure_ascii=False,indent=2))
