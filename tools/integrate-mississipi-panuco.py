"""Import ciblé des 17 objets du groupe utilisateur Import, sans toucher au reste."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';source=b/'pavillon-noir-reference-fluviale-corrections.svg'
before=f.read_text(encoding='utf-8');root=ET.fromstring(before);sr=ET.parse(source).getroot();assert sr.get('viewBox')=='0 0 8500 5320'
group=next(e for e in sr.iter() if e.get('id')=='Import');parents={c:p for p in sr.iter() for c in p}
old={e.get('id'):e for e in root.iter() if e.get('id')};hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
names={'r-panuco':'Rio Pánuco','r-tamesi':'Rio Tamesí','r-ouachita':'Rio Ouachita','r-sablomuere':'Rivière Sablomuere','r-ochio':'Rio Ochio','mississipi':'Mississippi'}
tags=[];records=[]
for e in group.iter():
 if not e.tag.endswith(('}path','}polygon')):continue
 p=e
 while p is not None:
  assert not p.get('transform');p=parents.get(p)
 sid=e.get('id');kid=re.sub(r'_\d+_$','',sid);assert kid not in old
 surface='--surface' in kid;course=kid.split('--surface')[0];family=next(k for k in names if kid.startswith(k+'-'));branch=course[len(family)+1:]
 a={'id':kid,'inkscape:label':names[family]+(' — surface' if surface else (' ['+branch.upper()+']' if branch!='main' else '')),'data-course-id':course,'data-river-name':names[family],'data-branch':branch,'data-status':'identifie','data-user-revision-source':sid,'data-user-geometry-confirmed':'2026-12-16','data-zone-editor-status':'mise-a-jour-differee','data-batch':'20-import-utilisateur','fill':'none','stroke':'#7a39a4' if surface else '#168046','stroke-width':'2.5'}
 if surface:a.update({'data-navigation-geometry':'surface','data-feature-type':'surface-fluviale','data-feature-name':names[family],'data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer'})
 else:a['data-direction']='dessin-utilisateur-sens-non-revalide'
 geom='d' if e.tag.endswith('}path') else 'points';a[geom]=e.get(geom)
 if surface and geom=='d':assert parse_path(a[geom]).isclosed()
 typ='path' if geom=='d' else 'polygon';tags.append('<'+typ+' '+' '.join(k+'='+quoteattr(v) for k,v in a.items())+'/>');records.append({'svgId':kid,'courseId':course,'sourceId':sid,'geometry':'surface' if surface else 'axe','directionRevalidated':False})
assert len(records)==17
text=before.replace('</svg>','<g id="import-mississipi-panuco-2026-12-16">'+''.join(tags)+'</g>\n</svg>')
after=ET.fromstring(text);mp={e.get('id'):e for e in after.iter() if e.get('id')}
for k,e in old.items():assert mp[k].attrib==e.attrib
for rec in records:
 user=next(e for e in group.iter() if e.get('id')==rec['sourceId']);a=mp[rec['svgId']];assert a.get('d')==user.get('d') and a.get('points')==user.get('points')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
assert hashes=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-16','source':str(source),'sourceHashes':hashes,'objects':records,'outsideObjectsUnchanged':True,'exactUserGeometries':True,'maskAndBackgroundUnchanged':True,'zoneEditorUnchanged':True,'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
out=b/'Audit-OCEAN';out.mkdir(exist_ok=True);(out/'import-mississipi-panuco-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('17 objets importés : 12 axes et 5 surfaces, géométries exactes.')
