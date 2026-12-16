"""Paria : révision toponymique utilisateur et San Juan Monagas distinct."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';user=b/'pavillon-noir-reference-fluviale-corrections-01.svg';before=f.read_text(encoding='utf-8');text=before;raw=user.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(raw)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
objects=lambda r:{e.get('id'):e for e in r.iter() if e.get('id')};mp,up=objects(root),objects(ur)
jobs=[('r-san-juan-monagas-main','r-san-juan-monagas-main_2_','Rio San Juan (Monagas)',True),('ovarabiche-r-main','ovarabiche-r-main_1_','Rio Ovarabiche',True),('cano-bariquen-main','cano-bariquen-main','Caño Bariquen',False),('europa-river-main','europa-river-main','Rio Europa',True),('r-uracoa-main','r-uracoa-main_2_','Rio Uracoa',False)]
removed=['ovarabiche-r-main','ovarabiche-r-main--embouchure-96-145','europa-river-main','axe-a-identifier-030_2_','axe-a-identifier-031_1_','axe-a-identifier-033','axe-a-identifier-031_4_','axe-a-identifier-034_2_','axe-a-identifier-035_2_']
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
new=[];records=[]
for k,s,name,reverse in jobs:
 c=parse_path(up[s].get('d'));geometry=c.reversed().d() if reverse else up[s].get('d')
 a={'id':k,'inkscape:label':name,'data-course-id':k,'data-river-name':name,'data-branch':'main','data-status':'identifie','data-direction':'amont-aval','data-user-revision-source':s,'data-user-geometry-confirmed':'2026-12-15','data-qualification-status':'dessin-utilisateur-prioritaire','data-zone-editor-status':'toponymie-et-cellules-a-reconcilier','d':geometry,'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 new.append(tag(a));records.append({'svgId':k,'courseId':k,'sourceId':s,'name':name,'directionReversedWithoutGeometryChange':reverse,'geometryPreserved':True})
for k in removed:
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
text=text.replace('</svg>','<g id="corrections-17-paria-toponymies" inkscape:groupmode="layer" inkscape:label="Paria — identités corrigées">'+''.join(new)+'</g>\n</svg>')
after=ET.fromstring(text);ap=objects(after)
for k,e in mp.items():
 if k not in removed and e.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==e.attrib,k
for r in records:
 c=parse_path(up[r['sourceId']].get('d'));expected=c.reversed() if r['directionReversedWithoutGeometryChange'] else c;assert parse_path(ap[r['svgId']].get('d')).d()==expected.d()
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert user.read_bytes()==raw
report={'date':'2026-12-15','source':str(user),'courses':records,'removedOrReplacedObjects':removed,'oldManamoHypothesisInvalidated':True,'previousOvarabicheTwoMouthIdentityInvalidated':True,'userSha256':hashlib.sha256(raw).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'maskUnchanged':True,'zoneEditorUnchanged':True}
f.write_text(text,encoding='utf-8',newline='\n');(b/'corrections-17-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');q=b/'lot-18-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'latestCorrection':'corrections-17-suivi.json','afterSha256':report['afterSha256'],'oldQualificationsSuperseded':True,'currentCourses':records,'pendingCandidates':[],'coastalGuides':[]});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print('Paria : cinq cours corrigés, hypothèse Mánamo retirée, source intacte.')
