"""Révision utilisateur Charles Town et validation Barania ; surface anonyme en attente."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';user=b/'pavillon-noir-reference-fluviale-corrections.svg';before=f.read_text(encoding='utf-8');text=before;raw=user.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(raw)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
objects=lambda r:{e.get('id'):e for e in r.iter() if e.get('id')};mp,up=objects(root),objects(ur)
sources={'rat-island-creek-main':'rat-island-creek-main','green-creek-main':'green-creek-main','folly-r-main':'folly-r-main_1_','stono-r-main':'stono-r-main_2_','cooper-r-main':'cooper-r-main','wando-r-main':'wando-r-main_1_','ashley-r-main':'ashley-r-main_2_','five-fathom-creek-main':'five-fathom-creek-main'}
names={'rat-island-creek-main':'Rat Island Creek','green-creek-main':'Green Creek','folly-r-main':'Folly River','stono-r-main':'Stono River','cooper-r-main':'Cooper River','wando-r-main':'Wando River','ashley-r-main':'Ashley River','five-fathom-creek-main':'Five Fathom Creek'}
removed=set()
for k,e in mp.items():
 if k.startswith('f-8-87-') or k=='repere-cotier-194-lot16':removed.add(k)
 if re.match(r'axe-a-identifier-(19\d|200)$',k) and k not in up:removed.add(k)
removed.update(['barania-r-main','barania-r-b','barania-r-c','lac-de-mexico-main','repere-cotier-164-lot16'])
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
new=[];records=[]
for k,s in sources.items():
 a={'id':k,'inkscape:label':names[k],'data-course-id':k,'data-river-name':names[k],'data-branch':'main','data-status':'identifie','data-user-revision-source':s,'data-user-geometry-confirmed':'2026-12-15','data-qualification-status':'dessin-utilisateur-prioritaire','data-direction':'dessin-utilisateur-non-revalide','data-zone-editor-status':'toponymie-et-cellules-a-reconcilier','d':up[s].get('d'),'fill':'none','stroke':'#168046','stroke-width':'2.5'};new.append(tag(a));records.append({'svgId':k,'sourceId':s,'courseId':k,'geometry':'axe','geometryCopiedExactly':True})
for k,s in [('barania-r-main','barania-r-main'),('barania-r-b','barania-r-b_1_'),('barania-r-c','barania-r-c'),('lac-de-mexico-main','lac-de-mexico-main--surface')]:
 a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[k].attrib.items()};surface=k=='lac-de-mexico-main';svg=s if surface else k
 a.pop('data-review-required',None);a.update({'id':svg,'data-status':'identifie','data-qualification-status':'valide-utilisateur','data-user-geometry-confirmed':'2026-12-15','data-user-revision-source':s,'data-direction':'dessin-utilisateur-non-revalide','d':up[s].get('d'),'stroke':'#7a39a4' if surface else '#168046'})
 if surface:assert parse_path(a['d']).isclosed();a['data-navigation-geometry']='surface'
 new.append(tag(a));records.append({'svgId':svg,'sourceId':s,'courseId':k,'geometry':'surface' if surface else 'axe','geometryCopiedExactly':True})
for k in removed:
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
text=text.replace('</svg>','<g id="corrections-15-charlestown-barania" inkscape:groupmode="layer" inkscape:label="Charles Town révisé et Barania validé">'+''.join(new)+'</g>\n</svg>')
after=ET.fromstring(text);ap=objects(after)
for k,e in mp.items():
 if k not in removed and e.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==e.attrib,k
for r in records:assert ap[r['svgId']].get('d')==up[r['sourceId']].get('d')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert user.read_bytes()==raw
pending=[e for e in ur.iter() if e.tag.endswith('path') and not e.get('id') and parse_path(e.get('d')).isclosed()];assert len(pending)==1
report={'date':'2026-12-15','source':str(user),'objects':records,'removedOrReplacedObjects':sorted(removed),'previousCharlestownCourseIdsInvalidated':['f-8-87-a-main','f-8-87-b-main','f-8-87-c-main','f-8-87-d-main'],'anonymousConfluenceSurfacePendingCourseId':True,'userSha256':hashlib.sha256(raw).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'zoneEditorUnchanged':True}
f.write_text(text,encoding='utf-8',newline='\n');(b/'corrections-15-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');q=b/'lot-16-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'latestCorrection':'corrections-15-suivi.json','afterSha256':report['afterSha256'],'oldCharlestownNamesInvalidated':True,'currentObjects':records,'anonymousSurfacePendingCourseId':True});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print('8 cours Charles Town et 4 objets Barania validés ; surface anonyme en attente de courseId.')
