"""Cinq affluents Nicaragua : correction utilisateur exacte, IDs stables."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';user=b/'pavillon-noir-reference-fluviale-corrections.svg';before=f.read_text(encoding='utf-8');text=before;raw=user.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(raw)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
objects=lambda r:{e.get('id'):e for e in r.iter() if e.get('id')};mp,up=objects(root),objects(ur)
mapping={'lac-nicaragua-bras-1':'lac-nicaragua-bras-1_1_','lac-nicaragua-bras-2':'lac-nicaragua-bras-2_1_','lac-nicaragua-bras-3':'lac-nicaragua-bras-3','lac-nicaragua-bras-4':'lac-nicaragua-bras-4_1_','lac-nicaragua-bras-5':'lac-nicaragua-bras-5_2_'}
removed=['axe-a-identifier-069-b_2_','axe-a-identifier-072-b','axe-a-identifier-095_4_','axe-a-identifier-096_1_']
records=[]
for k,s in mapping.items():
 a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[k].attrib.items()};a.pop('data-review-required',None)
 a.update({'d':up[s].get('d'),'data-user-revision-source':s,'data-user-geometry-confirmed':'2026-12-15','data-qualification-status':'valide-utilisateur','data-zone-editor-status':'mise-a-jour-differee','stroke':'#168046'})
 tag='<path '+' '.join(key+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for key,v in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1,k
 records.append({'svgId':k,'courseId':k,'sourceId':s,'geometryCopiedExactly':True})
for k in removed:
 assert k not in up,k
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
after=ET.fromstring(text);ap=objects(after)
for k,e in mp.items():
 if k not in set(mapping)|set(removed) and e.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==e.attrib,k
for k,s in mapping.items():assert ap[k].get('d')==up[s].get('d')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert user.read_bytes()==raw
report={'date':'2026-12-15','source':str(user),'courses':records,'removedObsoleteCoastalGuides':removed,'lakeSurfaceStillToDefine':True,'userSha256':hashlib.sha256(raw).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'maskUnchanged':True,'zoneEditorUnchanged':True}
f.write_text(text,encoding='utf-8',newline='\n');(b/'corrections-16-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');q=b/'lot-17-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'latestCorrection':'corrections-16-suivi.json','afterSha256':report['afterSha256'],'currentCourses':records,'preservedNonNavigableCoastalGuides':[],'removedObsoleteCoastalGuides':removed});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print('5 courbes utilisateur exactes, 4 restes de rive absents de l’export supprimés.')
