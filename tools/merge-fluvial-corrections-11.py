"""Lot 14 corrigé : IDs utilisateur, Yopes complété et trois candidats Balsas."""
from pathlib import Path
import json,re,math,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
before=FILE.read_text(encoding='utf-8');text=before;raw=USER.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(raw)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('path') and e.get('id')}
mp,up=paths(root),paths(ur);data=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
jobs=[('f-55-5a-main','r-cihuatlan-main','r-cihuatlan-main',False,'Rio Cihuatlán'),('f-55-5b-main','r-cuyutlan-main','r-cuyutlan-main',False,'Rio de Cuyutlán'),('atoyac-r-main','atoyac-r-main','atoyac-r-main_1_',False,'Rio Atoyac'),('subutla-main','subutla-main','subutla-main',False,'Subutla'),('f-42-14-e-main','r-coyuquilla-m','r-coyuquilla-m',False,'Rio Coyuquilla'),('r-de-los-yopes-main','r-de-los-yopes-main','r-de-los-yopes-main',True,'Rio de los Yopes'),('f-67-21-main','r-sabana-main','r-sabana-main',False,'Rio de la Sabana'),('matapec-r-main','matapec-r-main','matapec-r-main',False,'Rio Matapec'),('r-galer-main','r-galer-main','r-galer-main',False,'Rio Galer'),(None,'r-balsas-a','r-balsas-a_1_',True,'Rio Balsas — candidat A'),('f-42-14-d-d1','r-balsas-b','r-balsas-b',False,'Rio Balsas — candidat B'),(None,'r-balsas-c','r-balsas-c',True,'Rio Balsas — candidat C')]
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
def remove(k):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
new=[];records=[]
for old,k,s,reverse,name in jobs:
 a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[old].attrib.items()} if old else {}
 archived={key:v for key,v in a.items() if key.startswith(('data-mouth','data-geometric','data-review'))}
 for key in archived:a.pop(key)
 c=parse_path(up[s].get('d'));geometry=c.reversed().d() if reverse else up[s].get('d');candidate=k.startswith('r-balsas-')
 a.update({'id':k,'inkscape:label':name,'data-course-id':k,'data-river-name':name,'data-branch':'main','data-status':'candidat' if candidate else 'identifie','data-direction':'amont-aval','data-batch':'14-correction-11','data-zone-editor-status':'cellules-erronees-a-reconstruire' if candidate else 'mise-a-jour-differee','data-user-revision-source':s,'data-user-geometry-confirmed':'2026-12-15','d':geometry,'fill':'none','stroke':'#b77a00' if candidate else '#168046','stroke-width':'2.5'})
 if candidate:a.update({'data-candidate-group':'balsas-zacatula','data-identification-status':'a-arbitrer-ulterieurement','data-review-required':'trois-candidats-balsas-cellules-ocean-invalides','data-watercourse-id':'balsas'})
 if old and old!=k:a['data-legacy-course-id']=old
 if k=='r-de-los-yopes-main':a['data-source-id']='axe-a-identifier-141 axe-a-identifier-202'
 if old:remove(old)
 new.append(tag(a));record={'svgId':k,'sourceId':s,'previousCourseId':old,'reversedWithoutGeometryChange':reverse,'candidateBalsas':candidate,'previousTerminalMetadataArchived':archived}
 if k=='r-sabana-main':
  z=parse_path(geometry).end;r=data['radius'];cells=[key for key,v in data['cells'].items() if abs(z.real-v['x'])<=3**.5*r/2+1e-8 and abs(z.imag-v['y'])<=r-abs(z.real-v['x'])/3**.5+1e-8];record.update({'endpoint':[z.real,z.imag],'indicativeGeometricCell':cells,'legacyExpectedCell':'70_19'})
 records.append(record)
removed=[]
for k,e in mp.items():
 if k.endswith('-lot14') and e.get('data-feature-type')=='repere-cotier':removed.append(k)
 if re.match(r'axe-a-identifier-(14\d|15\d|16[0-2]|202)$',k) and k not in up:removed.append(k)
for k in removed:remove(k)
text=text.replace('</svg>','<g id="lot-14-corrections-11" inkscape:groupmode="layer" inkscape:label="Lot 14 corrigé — Zacatula à arbitrer">'+''.join(new)+'</g>\n</svg>')
after=ET.fromstring(text);ap=paths(after);changed=set(removed+[old for old,_,_,_,_ in jobs if old])
for k,e in mp.items():
 if k not in changed:assert ap[k].attrib==e.attrib,k
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert USER.read_bytes()==raw
report={'date':'2026-12-15','courses':records,'removedOrConsumedPaths':removed,'userSha256':hashlib.sha256(raw).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'zoneEditorUnchanged':True,'zacatulaOceanCellsInvalidatedByUser':True}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'corrections-11-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
q=BASE/'lot-14-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'latestCorrection':'corrections-11-suivi.json','afterSha256':report['afterSha256'],'currentCourses':records,'pendingArbitrations':['Trois candidats Balsas de Zacatula, résolution différée'],'zacatulaOceanCellsInvalid':True});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps({'sabana':next(v for v in records if v['svgId']=='r-sabana-main'),'removed':removed},ensure_ascii=False,indent=2))
