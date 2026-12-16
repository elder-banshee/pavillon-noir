"""Réconcilie les géométries Guyanes/Paria validées, sans modifier Zone-Editor."""
from pathlib import Path
import json,re,hashlib,statistics,xml.etree.ElementTree as ET
from svgpathtools import parse_path
REPO=Path(__file__).resolve().parents[1];BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg';USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
before=FILE.read_text(encoding='utf-8');text=before;raw=USER.read_bytes();root=ET.fromstring(before);ur=ET.fromstring(raw)
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('path')}
mp,up=paths(root),paths(ur);assert ur.get('viewBox')=='0 0 8192 5320'
# Le fond est réduit séparément ; les axes présentent une translation additionnelle.
# Calage robuste sur les extrémités de chemins inchangés hors Guyanes/Paria.
scale=8192/8500;offsets=[]
for k in mp.keys() & up.keys():
 if not k.startswith('axe-a-identifier-'):continue
 m=re.match(r'axe-a-identifier-(\d+)',k)
 if not m or int(m[1])<45:continue
 a,c=parse_path(mp[k].get('d')),parse_path(up[k].get('d'))
 offsets.extend([c.start-scale*a.start,c.end-scale*a.end])
offset=complex(statistics.median(z.real for z in offsets),statistics.median(z.imag for z in offsets))
residuals=sorted(abs(z-offset)/scale for z in offsets)
assert residuals[int(len(residuals)*.9)]<1.5
def normalize(e):return parse_path(e.get('d')).translated(-offset).scaled(1/scale,origin=0j)
mapping={}
for s in up:
 if s.startswith(('r-','suriname-main')) and any(x in s for x in ['marraw','commewijne','suriname','saramacca','copanama','marateka','corretine','berbice','essequebe','poumaron']):
  k=re.sub(r'_\d+_$','',s)
  if k=='r-commewijne-main':k='commewijne-main'
  mapping[s]=k
assert len(mapping)>=14,len(mapping)
paria={s for s in up if re.match(r'axe-a-identifier-0(30|31|32|33|34|35)(?:_|$)',s)}
# Ces sources ont été réorganisées par Ronan : absence = retrait dans le secteur.
regional=set()
for k,e in mp.items():
 if k.startswith('ocean-bounds-'):continue
 c=parse_path(e.get('d'))
 if c.bbox()[0]>7700:regional.add(k)
 if re.match(r'axe-a-identifier-0(2[1-9]|3[0-5])(?:_|$)',k):regional.add(k)
assert all('axe-a-identifier-'+str(n).zfill(3) not in up for n in range(21,30))
def tag(a):return '<path '+' '.join(k+'="'+str(v).replace('&','&amp;').replace('"','&quot;')+'"' for k,v in a.items())+'/>'
new=[];records=[]
registry=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))['courses']
for s,k in mapping.items():
 a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[k].attrib.items()} if k in mp else {}
 meta=registry.get(k,{})
 name=meta.get('riverId') or {'r-saramacca-main':'Rio Saramacca','r-marrawani-b':'Marrawini [B]'}.get(k,k)
 # Les anciennes cellules et connexions sont historiquement conservées au rapport,
 # mais retirées des attributs actifs désormais invalidés par Ronan.
 removedmeta={key:v for key,v in a.items() if key.startswith(('data-mouth','data-end-connection','data-geometric','data-review','data-connection','data-shared-mouth'))}
 for key in removedmeta:a.pop(key,None)
 curve=normalize(up[s])
 a.update({'id':k,'inkscape:label':name,'data-course-id':k,'data-river-name':name,'data-branch':meta.get('branch','b' if k.endswith('-b') else 'main'),'data-status':'identifie','data-user-revision-source':s,'data-user-geometry-confirmed':'2026-12-15','data-zone-editor-status':'a-reconcilier','data-topology-status':'a-reconstruire-apres-correction-cellules','data-direction':'dessin-utilisateur-non-revalide','d':curve.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'})
 if meta:a['data-watercourse-id']=meta['watercourseId']
 else:a['data-registry-status']='nouveau-course-id-a-enregistrer'
 new.append(tag(a));records.append({'svgId':k,'sourceId':s,'registryExists':bool(meta),'oldTerminalMetadataInvalidated':removedmeta,'start':[curve.start.real,curve.start.imag],'end':[curve.end.real,curve.end.imag]})
for s in sorted(paria):
 curve=normalize(up[s]);a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[s].attrib.items()} if s in mp else {}
 a.update({'id':s,'inkscape:label':s,'data-status':'a-identifier','data-user-revision-source':s,'d':curve.d(),'fill':'none','stroke':'#e55816','stroke-width':'2.5'});new.append(tag(a))
for k in regional:
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>','',text);assert n==1,k
text=text.replace('</svg>','<g id="revision-guyanes-paria-2026-12-15" inkscape:groupmode="layer" inkscape:label="Guyanes corrigées et nettoyage Paria — 15 décembre">'+''.join(new)+'</g>\n</svg>')
after=ET.fromstring(text);ap=paths(after)
for k,e in mp.items():
 if k not in regional:assert ap[k].attrib==e.attrib,k
for typ in ['image','circle']:
 assert [ET.tostring(e) for e in root.iter() if e.tag.endswith('}'+typ)]==[ET.tostring(e) for e in after.iter() if e.tag.endswith('}'+typ)]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids));assert USER.read_bytes()==raw
report={'date':'2026-12-15','courses':records,'pariaPaths':sorted(paria),'removedOrReplacedMainPaths':sorted(regional),'registration':{'scale':scale,'offset':[offset.real,offset.imag],'controlEndpointCount':len(offsets),'residualMedianPx':statistics.median(residuals),'residual90PercentPx':residuals[int(len(residuals)*.9)],'maxResidualPx':max(residuals),'note':'Export arrondi à 0,1 unité ; réduction et translation inversées à partir des témoins hors secteur. Le fond utilisateur a un décalage différent : ne pas utiliser sa matrice pour les axes.'},'userSha256':hashlib.sha256(raw).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'zoneEditorUpdateDeferred':True,'userGeometryAuthoritativeOverOldCells':True}
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'corrections-08-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
q=BASE/'lot-12-suivi.json';lot=json.loads(q.read_text(encoding='utf-8'));lot.update({'supersededBy':'corrections-08-suivi.json','oldCellAndTopologyQualificationsInvalidatedByUser':True,'zoneEditorUpdateDeferred':True,'afterSha256':report['afterSha256']});q.write_text(json.dumps(lot,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'courses':[(r['svgId'],r['registryExists']) for r in records],'paria':sorted(paria),'registration':report['registration'],'removedCount':len(regional)},ensure_ascii=False,indent=2))
