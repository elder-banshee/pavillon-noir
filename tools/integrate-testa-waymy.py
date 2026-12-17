"""Import ciblé Testa/Chiquito et Waymy, sans modifier l'export utilisateur."""
from pathlib import Path
import json,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';source=b/'pavillon-noir-reference-fluviale-corrections.svg'
before=f.read_text(encoding='utf-8');root=ET.fromstring(before);sr=ET.parse(source).getroot();assert sr.get('viewBox')=='0 0 8500 5320'
parents={c:p for p in sr.iter() for c in p};old={e.get('id'):e for e in root.iter() if e.get('id')}
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f};tags=[]
for k,name in [('rio-testa-main','Rio Testa'),('r-waymy-main','R. Waymy')]:
 assert k not in old;e=next(e for e in sr.iter() if e.get('id')==k);p=e
 while p is not None:
  assert not p.get('transform');p=parents.get(p)
 a={'id':k,'inkscape:label':name,'data-course-id':k,'data-river-name':name,'data-branch':'main','data-status':'identifie','data-user-revision-source':k,'data-user-geometry-confirmed':'2026-12-16','data-zone-editor-status':'mise-a-jour-differee','data-batch':'24-import-utilisateur','data-direction':'dessin-utilisateur-sens-non-revalide','fill':'none','stroke':'#168046','stroke-width':'2.5','d':e.get('d')}
 if k=='rio-testa-main':a.update({'data-modern-river-name':'Rio Chiquito','data-jaillot-river-name':'Rio Testa','data-legacy-course-id':'pacific-1','data-watercourse-id':'chiquito'})
 else:a['data-watercourse-id']='waymy'
 tags.append('<path '+' '.join(key+'='+quoteattr(v) for key,v in a.items())+'/>')
text=before.replace('</svg>','<g id="import-testa-waymy-2026-12-16">'+''.join(tags)+'</g>\n</svg>')
after=ET.fromstring(text);mp={e.get('id'):e for e in after.iter() if e.get('id')}
for k,e in old.items():assert mp[k].attrib==e.attrib
for k in ['rio-testa-main','r-waymy-main']:assert mp[k].get('d')==next(e for e in sr.iter() if e.get('id')==k).get('d')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-16','source':str(source),'sourceHashes':hashes,'imported':['rio-testa-main','r-waymy-main'],'identityConfirmedByUser':{'f-8-87-d-main':'five-fathom-creek-main','f-95-143-a-main':'r-san-juan-monagas-main','pacific-1':'rio-testa-main'},'outsideObjectsUnchanged':True,'exactUserGeometries':True,'maskAndBackgroundUnchanged':True,'zoneEditorUnchanged':True,'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
(b/'Audit-OCEAN/import-testa-waymy-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Rio Testa / Rio Chiquito et R. Waymy importés.')
