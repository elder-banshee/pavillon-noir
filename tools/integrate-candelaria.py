"""Reprend l'identification et la géométrie utilisateur de l'ancien 201."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';source=b/'pavillon-noir-reference-fluviale-corrections.svg'
before=f.read_text(encoding='utf-8');root=ET.fromstring(before);sr=ET.parse(source).getroot();assert sr.get('viewBox')=='0 0 8500 5320'
e=next(e for e in sr.iter() if e.get('id')=='r-candelaria-main');parents={c:p for p in sr.iter() for c in p};p=e
while p is not None:
 assert not p.get('transform');p=parents.get(p)
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*corrections*.svg')}
curve=parse_path(e.get('d'));curve=curve.reversed()
a={'id':'r-candelaria-main','inkscape:label':'Rio Candelaria','data-course-id':'r-candelaria-main','data-river-name':'Rio Candelaria','data-watercourse-id':'candelaria','data-source-id':'axe-a-identifier-201_3_','data-user-revision-source':e.get('id'),'data-status':'identifie','data-direction':'amont-aval','data-batch':'19-correction-19','data-zone-editor-status':'mise-a-jour-differee','d':curve.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
tag='<path '+' '.join(k+'='+quoteattr(v) for k,v in a.items())+'/>'
text,n=re.subn(r'<path\b(?=[^>]*\sid="axe-a-identifier-201_3_")[^>]*/>',lambda _:tag,before);assert n==1
after=ET.fromstring(text);mp={e.get('id'):e for e in after.iter() if e.get('id')}
for e in root.iter():
 if e.get('id') and e.get('id')!='axe-a-identifier-201_3_':assert mp[e.get('id')].attrib==e.attrib
assert parse_path(mp[a['id']].get('d')).d()==curve.d()
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*corrections*.svg')}
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-15','source':str(source),'sourceHashes':hashes,'svgId':a['id'],'courseId':a['data-course-id'],'replaces':'axe-a-identifier-201_3_','userGeometryPreservedByReversal':True,'direction':'amont-aval vers le nord','maskAndBackgroundUnchanged':True,'zoneEditorUnchanged':True,'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
(b/'corrections-19-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
p=b/'lot-19-suivi.json';r=json.loads(p.read_text(encoding='utf-8'));r.update({'latestRevision':'corrections-19-suivi.json','remainingCandidates':[],'currentCourses':['r-candelaria-main','logwood-creek-main'],'afterSha256':report['afterSha256']});p.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Rio Candelaria intégré ; plus de candidat 201.')
