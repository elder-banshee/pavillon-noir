"""Intègre uniquement la surface Logwood et les suppressions demandées."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';source=b/'pavillon-noir-reference-fluviale-corrections-01.svg'
before=f.read_text(encoding='utf-8');text=before;r=ET.fromstring(before);sr=ET.parse(source).getroot()
assert sr.get('viewBox')=='0 0 8500 5320'
parents={c:p for p in sr.iter() for c in p}
e=next(e for e in sr.iter() if e.get('id')=='logwood-creek--surface_1_')
p=e
while p is not None:
 assert not p.get('transform');p=parents.get(p)
curve=parse_path(e.get('d'));assert curve.isclosed()
sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*corrections*.svg')}
removed=['repere-cotier-134-lot16','axe-a-identifier-226_3_','axe-a-identifier-240','axe-a-identifier-241']
for k in removed:
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
a={'id':'logwood-creek--surface','inkscape:label':'Logwood Creek — surface','data-course-id':'logwood-creek-main','data-river-name':'Logwood Creek','data-watercourse-id':'logwood-creek','data-navigation-geometry':'surface','data-feature-type':'surface-fluviale','data-status':'identifie','data-batch':'19-correction-18','data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer','data-zone-editor-status':'mise-a-jour-differee','data-user-revision-source':e.get('id'),'data-user-geometry-confirmed':'2026-12-15','d':e.get('d'),'fill':'none','stroke':'#7a39a4','stroke-width':'2.5'}
tag='<path '+' '.join(k+'='+quoteattr(v) for k,v in a.items())+'/>'
text=text.replace('</svg>',tag+'\n</svg>')
after=ET.fromstring(text);mp={e.get('id'):e for e in after.iter() if e.get('id')}
for e in r.iter():
 if e.get('id') and e.get('id') not in removed:assert mp[e.get('id')].attrib==e.attrib
assert mp[a['id']].get('d')==a['d']
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
assert sources=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*corrections*.svg')}
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-15','removed':removed,'surfaceId':a['id'],'courseId':a['data-course-id'],'source':str(source),'sourceHashes':sources,'exactUserGeometry':True,'maskAndBackgroundUnchanged':True,'zoneEditorUnchanged':True,'remainingCandidate':'axe-a-identifier-201_3_','beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
(b/'corrections-18-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
p=b/'lot-19-suivi.json';report19=json.loads(p.read_text(encoding='utf-8'));report19.update({'latestRevision':'corrections-18-suivi.json','remainingCandidates':['axe-a-identifier-201_3_'],'currentSurface':a['id'],'afterSha256':report['afterSha256']});p.write_text(json.dumps(report19,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Surface Logwood intégrée ; 4 suppressions ; 201 conservé en attente.')
