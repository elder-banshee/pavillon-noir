"""Lot 13 : Yellow, St Marks, Spirito Sancto et ID toponymique Ochlockonee."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections-01.svg'
before=FILE.read_text(encoding='utf-8');text=before;raw=USER.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(raw)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('path') and e.get('id')}
mp,up=paths(root),paths(ur);data=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
unnamed=[e for e in ur.iter() if e.tag.endswith('path') and not e.get('id')];assert len(unnamed)==1
yellow=parse_path(unnamed[0].get('d'));assert 2100<yellow.start.real<2300 and yellow.end.imag<yellow.start.imag
jobs=[(k,k,k,k,False) for k in ['r-snelo-main','perdido-main','escambia-r-main','ostras-main','marpequeue-main','rio-del-canaveral-main','r-flores-main','nieves-r-main']]
jobs += [('f-11-59-main','r-ochlockonee-main','r-ochlockonee-main_1_','f-11-59-main',False),('candidat-yellow-river-lot13','yellow-river-main',None,'yellow-river-main',True),(None,'r-st_marks-main','r-st_x5F_marks-main_2_','f-10-62-main',True),(None,'rio-del-spirito-sancto-main','rio-del-spirito-sancto-main_1_','rio-del-spirito-sancto-main',False)]
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
def remove(k):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
new=[];records=[]
for old,k,s,registry,reverse in jobs:
 meta=data['courses'][registry];a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[old].attrib.items()} if old else {}
 source=unnamed[0] if s is None else up[s];curve=parse_path(source.get('d'));geometry=curve.reversed().d() if reverse else source.get('d')
 for key in list(a):
  if key.startswith(('data-review','data-geometric','data-mouth','data-candidate')) or key in ['data-navigable','data-feature-type']:a.pop(key)
 a.update({'id':k,'inkscape:label':meta['riverId'],'data-course-id':k,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-status':'identifie','data-direction':'amont-aval','data-batch':'13-correction-10','data-zone-editor-status':'mise-a-jour-differee','data-user-geometry-confirmed':'2026-12-15','data-user-revision-source':s or 'chemin-sans-id-yellow-river','d':geometry,'fill':'none','stroke':'#168046','stroke-width':'2.5'})
 if k!=registry:a['data-legacy-course-id']=registry
 if old:remove(old)
 new.append(tag(a));records.append({'svgId':k,'courseId':k,'legacyRegistryCourseId':registry,'sourceId':s,'directionReversedWithoutGeometryChange':reverse,'geometryCopiedExactly':not reverse})
removed=[]
for k,e in mp.items():
 if k.endswith('-lot13') and e.get('data-feature-type')=='repere-cotier':removed.append(k)
 if re.match(r'axe-a-identifier-(173|175|179|180|182|183|184|187|188)$',k) and k not in up:removed.append(k)
for k in removed:remove(k)
text=text.replace('</svg>','<g id="lot-13-corrections-10" inkscape:groupmode="layer" inkscape:label="Lot 13 corrigé — douze cours">'+''.join(new)+'</g>\n</svg>')
after=ET.fromstring(text);ap=paths(after);changed=set(removed+[old for old,_,_,_,_ in jobs if old])
for k,e in mp.items():
 if k not in changed:assert ap[k].attrib==e.attrib,k
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert USER.read_bytes()==raw
report={'date':'2026-12-15','source':str(USER),'courses':records,'removedObsoleteGuides':removed,'userSha256':hashlib.sha256(raw).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'zoneEditorUnchanged':True,'idDecode':'r-st_x5F_marks-main_2_ -> r-st_marks-main ; suffixe Illustrator retiré, underscore décodé conservé'}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'corrections-10-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
q=BASE/'lot-13-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'latestCorrection':'corrections-10-suivi.json','afterSha256':report['afterSha256'],'qualifiedAxialCourses':12,'coursesExamined':12,'yellowRiverNowQualified':True,'pendingArbitrations':[],'currentCourses':records});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps({'courses':records,'removed':removed},ensure_ascii=False,indent=2))
