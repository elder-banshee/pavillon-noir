"""Paria : deux cours, deux débouchés Ovarabiche et candidats non raccordés."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';user=b/'pavillon-noir-reference-fluviale-corrections.svg';before=f.read_text(encoding='utf-8');text=before;root=ET.fromstring(before);mp={e.get('id'):e for e in root.iter() if e.get('id')};uh=hashlib.sha256(user.read_bytes()).hexdigest()
jobs=[('axe-a-identifier-032_2_','ovarabiche-r-main','ovarabiche-r-main','Rio Ovarabiche',True),('axe-a-identifier-032_1_','ovarabiche-r-main--embouchure-96-145','ovarabiche-r-main','Rio Ovarabiche — débouché sud',False),('axe-a-identifier-030_3_','europa-river-main','europa-river-main','Rio Europa',False)]
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
def replace(k,a):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag(a),text);assert n==1,k
def attrs(k):return {key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[k].attrib.items()}
records=[]
for source,k,course,name,reverse in jobs:
 a=attrs(source);c=parse_path(a['d']);a.update({'id':k,'inkscape:label':name,'data-course-id':course,'data-river-name':name,'data-branch':'main','data-status':'identifie','data-direction':'amont-aval','data-batch':'18','data-source-id':source,'data-zone-editor-status':'mise-a-jour-differee','d':c.reversed().d() if reverse else a['d'],'stroke':'#168046','stroke-width':'2.5'});replace(source,a);records.append({'svgId':k,'courseId':course,'source':source,'reversedWithoutGeometryChange':reverse})
candidates=[]
for k,label,course in [('axe-a-identifier-030_2_','Mánamo ? [030]','f-95-143-a-main'),('axe-a-identifier-031_1_','Mánamo ? [031]','f-95-143-a-main'),('axe-a-identifier-033','Affluent Europa ? [033]',None)]:
 a=attrs(k);a.update({'inkscape:label':label,'data-river-name':label,'data-status':'a-identifier','data-feature-type':'candidat-a-confirmer','data-navigable':'false','data-batch':'18','data-source-id':k,'data-review-required':'identite-et-role-a-confirmer','stroke':'#b77a00','stroke-width':'2.5'})
 if course:a['data-candidate-course-id']=course
 replace(k,a);candidates.append({'svgId':k,'label':label,'candidateCourseId':course,'noAxialCourseIdAssigned':True})
guides=['axe-a-identifier-031_4_','axe-a-identifier-034_2_','axe-a-identifier-035_2_']
for k in guides:
 a=attrs(k);a.update({'data-status':'classe-non-axial','data-feature-type':'repere-cotier','data-navigable':'false','data-source-id':k,'data-batch':'18','stroke':'#777777','stroke-width':'1.8'});replace(k,a)
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')};changed={s for s,_,_,_,_ in jobs}|{r['svgId'] for r in candidates}|set(guides)
for k,e in mp.items():
 if k not in changed and e.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==e.attrib,k
for r in records:
 old=parse_path(mp[r['source']].get('d'));expected=old.reversed() if r['reversedWithoutGeometryChange'] else old;assert parse_path(ap[r['svgId']].get('d')).d()==expected.d()
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert hashlib.sha256(user.read_bytes()).hexdigest()==uh
report={'date':'2026-12-15','batch':'18','qualifiedObjects':records,'pendingCandidates':candidates,'coastalGuides':guides,'noConnectorsAdded':True,'zoneEditorUnchanged':True,'userSha256':uh,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
f.write_text(text,encoding='utf-8',newline='\n');(b/'lot-18-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print('Paria : 2 cours / 3 objets axiaux, 3 candidats ocre, 3 repères gris.')
