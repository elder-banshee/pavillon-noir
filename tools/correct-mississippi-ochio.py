"""Orthographe Mississippi, noms Ochio/Ouachita et sens du bras Ochio B."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_text(encoding='utf-8');text=before;r=ET.fromstring(before)
sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
renames={'mississipi-main':'mississippi-main','mississipi-b':'mississippi-b','mississipi-main--surface':'mississippi-main--surface'}
changed=[]
for e in r.iter():
 k=e.get('id');a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in e.attrib.items()}
 if k not in renames and k not in ['r-ochio-main','r-ochio-b','r-ouachita-main']:continue
 if k in renames:
  a['id']=renames[k];a['data-course-id']=renames.get(a['data-course-id'],a['data-course-id'])
 if k.startswith('r-ochio-'):a.update({'data-river-name':'Ochio River','inkscape:label':'Ochio River'+(' [B]' if k.endswith('-b') else '')})
 if k=='r-ouachita-main':a.update({'data-river-name':'Rivière Ouachita','inkscape:label':'Rivière Ouachita'})
 if k=='r-ochio-b':
  a.update({'d':parse_path(e.get('d')).reversed().d(),'data-direction':'amont-aval','data-flow-role':'bras-sortant','data-origin-course-id':'r-ochio-main','data-start-connection-course':'r-ochio-main','data-end-connection-course':'mississippi-main','data-user-direction-confirmed':'2026-12-16'})
 typ=e.tag.split('}')[-1];tag='<'+typ+' '+' '.join(key+'='+quoteattr(value) for key,value in a.items())+'/>'
 text,n=re.subn(r'<'+typ+r'\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1,k
 changed.append(k)
after=ET.fromstring(text);mp={e.get('id'):e for e in after.iter() if e.get('id')}
for e in r.iter():
 k=e.get('id')
 if k and k not in changed:assert mp[k].attrib==e.attrib
 if k in changed and k!='r-ochio-b':assert mp[renames.get(k,k)].get('d')==e.get('d') and mp[renames.get(k,k)].get('points')==e.get('points')
assert parse_path(mp['r-ochio-b'].get('d')).d()==parse_path(next(e for e in r.iter() if e.get('id')=='r-ochio-b').get('d')).reversed().d()
assert sources=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-16','renames':renames,'ochioB':'r-ochio-main → r-ochio-b → mississippi-main','geometryPreservedByReversal':True,'names':['Ochio River','Rivière Ouachita'],'sourceHashes':sources,'maskAndBackgroundUnchanged':True,'zoneEditorUnchanged':True,'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
(b/'Audit-OCEAN/correction-mississippi-ochio-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('3 IDs Mississippi corrigés ; Ochio B inversé ; noms Ochio et Ouachita corrigés.')
