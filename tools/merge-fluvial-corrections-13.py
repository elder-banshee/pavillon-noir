"""Guyanes : quatre portions axiales et cinq surfaces, métadonnées au principal."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];b=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';user=b/'pavillon-noir-reference-fluviale-corrections-01.svg';before=f.read_text(encoding='utf-8');text=before;raw=user.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(raw)
assert ur.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in ur.iter())
objects=lambda r:{e.get('id'):e for e in r.iter() if e.get('id')}
mp,up=objects(root),objects(ur)
axes={'r-essequebe-main':'r-essequebe-main_2_','r-corretine-main':'r-corretine-main_1_','suriname-main':'suriname-main_1_','r-marrawini-main':'r-marrawini-main_1_','r-marrawani-b':'r-marrawani-b_1_'}
surfaces={'r-essequebe-main':'r-essequebe-main--surface','r-corretine-main':'r-corretine-main--surface','suriname-main':'suriname-main--surface_2_','r-marrawini-main':'r-marrawini-main--surface_4_','commewijne-main':'commewijne-main--surface_2_'}
def attrs(e):return {k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()}
def tag(typ,a):return '<'+typ+' '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
def replace(k,replacement):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:replacement,text);assert n==1,k
records=[]
for k,s in axes.items():
 a=attrs(mp[k]);a.update({'d':up[s].get('d'),'data-user-revision-source':s,'data-user-geometry-confirmed':'2026-12-15','data-zone-editor-status':'a-reconcilier-dessin-prioritaire'})
 a.pop('data-navigation-geometry',None)
 replace(k,tag('path',a));records.append({'svgId':k,'sourceId':s,'courseId':a['data-course-id'],'geometry':'axe','geometryCopiedExactly':True})
replace('commewijne-main','')
new=[]
for course,s in surfaces.items():
 e=up[s];typ=e.tag.split('}')[-1];assert typ in ['path','polygon']
 if typ=='path':assert parse_path(e.get('d')).isclosed(),s
 k=course+'--surface';old=attrs(mp[course]);a={key:v for key,v in old.items() if key.startswith(('data-watercourse','data-river-name','data-branch'))}
 a.update({'id':k,'inkscape:label':old['data-river-name']+' — surface','data-course-id':course,'data-navigation-geometry':'surface','data-status':'identifie','data-feature-type':'surface-fluviale','data-feature-name':old['data-river-name'],'data-user-revision-source':s,'data-user-geometry-confirmed':'2026-12-15','data-zone-editor-status':'a-reconcilier-dessin-prioritaire','data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer','fill':'none','stroke':'#7a39a4','stroke-width':'2.5'})
 a['d' if typ=='path' else 'points']=e.get('d' if typ=='path' else 'points');new.append(tag(typ,a));records.append({'svgId':k,'sourceId':s,'courseId':course,'geometry':'surface','geometryCopiedExactly':True})
text=text.replace('</svg>','<g id="guyanes-surfaces-corrections-13" inkscape:groupmode="layer" inkscape:label="Guyanes — surfaces terminales corrigées">'+''.join(new)+'</g>\n</svg>')
after=ET.fromstring(text);ap=objects(after);changed=set(axes)|{'commewijne-main'}
for k,e in mp.items():
 if k not in changed and e.tag.endswith(('path','polygon','image','circle')):assert ap[k].attrib==e.attrib,k
for r in records:
 key='d' if up[r['sourceId']].tag.endswith('path') else 'points';assert ap[r['svgId']].get(key)==up[r['sourceId']].get(key)
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert user.read_bytes()==raw
report={'date':'2026-12-15','source':str(user),'objects':records,'commewijneAxisReplacedBySurface':True,'identityDoesNotImplyConnection':True,'runtimeSurfaceRoutingOperational':False,'zoneEditorUnchanged':True,'maskUnchanged':True,'userSha256':hashlib.sha256(raw).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
f.write_text(text,encoding='utf-8',newline='\n');(b/'corrections-13-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');q=b/'lot-12-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'latestSurfaceCorrection':'corrections-13-suivi.json','afterSha256':report['afterSha256'],'surfaceObjects':[r for r in records if r['geometry']=='surface']});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print('Cinq axes mis à jour (bras B compris), cinq surfaces intégrées ; Commewijne entièrement surfacique.')
