"""Lot 15 corrigé : géométries prioritaires, Colorado surfacique et obstacles."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
REPO=Path(__file__).resolve().parents[1];BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections-01-01.svg'
before=FILE.read_text(encoding='utf-8');text=before;raw=USER.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(raw)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
allids=lambda r:{e.get('id'):e for e in r.iter() if e.get('id')}
mp,up=allids(root),allids(ur);data=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
mapping={'yare-r-main':'yare-r-main','n-segovia-river-main':'n-segovia-river-main','n-segovia-river-b':'n-segovia-river-b','r-yayrepo-main':'r-yayrepo-main','r-yayrepo-b':'r-yayrepo-b_2_','boccades-r-main':'boccades-r-main_3_','boccades-r-b':'boccades-r-b_2_','trigu-r-main':'trigu-r-main_3_','r-serapique-main':'r-serapique-main','r-de-costaricha-main':'r-de-costaricha-main'}
removed=set()
for k,e in mp.items():
 if e.tag.endswith('path') and (e.get('data-batch')=='15' or k.endswith('-lot15')):removed.add(k)
 if re.match(r'axe-a-identifier-(089|090|091|092|093|094|095|096|097|098|099|10\d)(?:_|$)',k):removed.add(k)
 if k=='axe-a-identifier-075_2_':removed.add(k)
for k in ['axe-a-identifier-069_1_','axe-a-identifier-070_2_']:
 if k in mp and k not in up:removed.add(k)
def tag(typ,a):return '<'+typ+' '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
new=[];records=[]
for k,s in mapping.items():
 old=mp.get(k);a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in old.attrib.items()} if old is not None else {}
 archived={key:v for key,v in a.items() if key.startswith(('data-mouth','data-registry','data-review'))}
 for key in archived:a.pop(key)
 meta=data['courses'][k]
 a.update({'id':k,'inkscape:label':meta['riverId'],'data-course-id':k,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-status':'identifie','data-batch':'15-correction-12','data-user-revision-source':s,'data-user-geometry-confirmed':'2026-12-15','data-qualification-status':'dessin-utilisateur-prioritaire','data-direction':'dessin-utilisateur-non-revalide','data-zone-editor-status':'a-reconcilier-dessin-prioritaire','data-topology-status':'a-reconstruire-ulterieurement','d':up[s].get('d'),'fill':'none','stroke':'#168046','stroke-width':'2.5'})
 new.append(tag('path',a));records.append({'svgId':k,'sourceId':s,'geometryCopiedExactly':True,'previousRegistryMetadataInvalidated':archived})
for s in ['r-colorado-delta--bras-1','r-colorado-delta--bras-2_1_']:
 k=re.sub(r'_\d+_$','',s);new.append(tag('path',{'id':k,'inkscape:label':'Colorado — bras '+k[-1],'data-river-name':'Colorado — bras '+k[-1],'data-status':'classe-non-axial','data-feature-type':'repere-delta','data-navigable':'false','data-user-revision-source':s,'data-zone-editor-status':'a-reconcilier-dessin-prioritaire','d':up[s].get('d'),'fill':'none','stroke':'#7a39a4','stroke-width':'2.5'}))
surfaces=[]
for k,e in up.items():
 if not e.tag.endswith('polygon') or not k.startswith('r-colorado'):continue
 island='--island-' in k
 surfaces.append(tag('polygon',{'id':k,'inkscape:label':k,'data-status':'classe-non-axial','data-feature-type':'obstacle-ile' if island else 'plan-eau-provisoire','data-feature-name':'San Juan / Colorado — plan d’eau provisoire','data-navigable':'false' if island else 'a-definir','data-obstacle-role':'ile' if island else 'emprise-eau','data-zone-editor-status':'a-reconcilier-dessin-prioritaire','data-legacy-course-id':'rio-san-juan-main','points':e.get('points'),'fill':'none','stroke':'#80522a' if island else '#7a39a4','stroke-width':'1.5' if island else '2.5'}))
assert len(surfaces)==16,len(surfaces)
remaining=[]
for s in ['axe-a-identifier-090_2_','axe-a-identifier-095_4_','axe-a-identifier-095_1_','axe-a-identifier-096_1_']:
 remaining.append(tag('path',{'id':s,'inkscape:label':s,'data-status':'a-identifier','data-user-revision-source':s,'d':up[s].get('d'),'fill':'none','stroke':'#e55816','stroke-width':'2.5'}))
for k in removed:
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
text=text.replace('</svg>','<g id="lot-15-corrections-12" inkscape:groupmode="layer" inkscape:label="Lot 15 corrigé et Colorado surfacique">'+''.join(new+surfaces+remaining)+'</g>\n</svg>')
after=ET.fromstring(text);ap=allids(after)
for k,e in mp.items():
 if k not in removed and e.tag.endswith(('path','image','circle','polygon')):assert ap[k].attrib==e.attrib,k
for k,s in mapping.items():assert ap[k].get('d')==up[s].get('d')
for k,e in up.items():
 if e.tag.endswith('polygon') and k.startswith('r-colorado'):assert ap[k].get('points')==e.get('points')
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert USER.read_bytes()==raw
report={'date':'2026-12-15','source':str(USER),'courses':records,'removedOrReplacedPaths':sorted(removed),'coloradoWaterPolygon':'r-colorado-main','obstacleIslands':15,'coloradoSimpleAxisRemoved':True,'deltaBranchesNonAxial':True,'geometryAuthoritativeOverOceanCells':True,'zoneEditorUnchanged':True,'userSha256':hashlib.sha256(raw).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'corrections-12-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
q=BASE/'lot-15-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'latestCorrection':'corrections-12-suivi.json','afterSha256':report['afterSha256'],'oldQualificationsSuperseded':True,'coloradoRepresentation':'plan-eau-provisoire-avec-15-iles','geometryAuthoritativeOverOceanCells':True,'currentCourses':records});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print('10 axes corrigés, Costaricha inclus ; Colorado : 1 surface et 15 îles, 2 repères delta non axiaux.')
