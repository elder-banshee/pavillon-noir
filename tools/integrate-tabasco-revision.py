"""Révision utilisateur Tabasco/Grijalva, Usumacinta et San Pedro y San Pablo."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
from scipy.optimize import minimize_scalar
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=b/'Audit-OCEAN'
f=b/'pavillon-noir-reference-fluviale.svg';source=b/'pavillon-noir-reference-fluviale-corrections.svg'
before=f.read_text(encoding='utf-8');text=before;r=ET.fromstring(before);sr=ET.parse(source).getroot();assert sr.get('viewBox')=='0 0 8500 5320'
mp={e.get('id'):e for e in r.iter() if e.get('id')};sp={e.get('id'):e for e in sr.iter() if e.get('id')};parents={c:p for p in sr.iter() for c in p}
protected={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in [repo/'js/zones-data.js',repo/'js/ocean-hex-grid.js',*b.glob('*.svg')] if p!=f}
jobs=[('tabasco-r-main','rio-tabasco-main','rio-tabasco-main','Rio Tabasco','main','tabasco'),('tabasco-r-b','rio-tabasco-b','rio-tabasco-b','Rio Tabasco','b','tabasco'),('tabasco-r-f','rio-tabasco-c','rio-tabasco-c','Rio Tabasco','c','tabasco'),('tabasco-r-c','san-pedro-y-san-pablo-river-main','san-pedro-y-san-pablo-river-main','San Pedro y San Pablo River','main','san-pedro-y-san-pablo'),('tabasco-r-main--embouchure-66-40','rio-usumacinta-main','rio-usumacinta-main','Rio Usumacinta','main','usumacinta'),('tabasco-r-d','rio-usumacinta-b','rio-usumacinta-b','Rio Usumacinta','b','usumacinta'),('tabasco-r-main--embouchure-66-41','rio-usumacinta-c_2_','rio-usumacinta-c','Rio Usumacinta','c','usumacinta')]
new={};records=[]
for old,sid,k,name,branch,water in jobs:
 assert old in mp and k not in mp;e=sp[sid];parent=e
 while parent is not None:
  assert not parent.get('transform');parent=parents.get(parent)
 a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[old].attrib.items()}
 for key in list(a):
  if key.startswith(('data-start-connection-','data-end-connection-','data-mouth-','data-geometric-mouth-')):a.pop(key)
 a.update({'id':k,'inkscape:label':name+(' ['+branch.upper()+']' if branch!='main' else ''),'data-course-id':k,'data-river-name':name,'data-watercourse-id':water,'data-branch':branch,'data-status':'identifie','data-direction':'amont-aval','data-direction-review':'verifie-geometrie','data-direction-reviewed':'2026-12-17','data-direction-evidence':'Amont et aval vérifiés sur la nouvelle géométrie utilisateur et les contacts du système révisé.','data-user-revision-source':sid,'data-user-geometry-confirmed':'2026-12-17','data-user-identification-confirmed':'2026-12-17','data-identification-status':'valide-utilisateur','data-legacy-svg-id':old,'data-zone-editor-status':'repartition-identites-et-cellules-a-reconcilier','d':e.get('d')})
 if water=='tabasco':a.update({'data-jaillot-river-name':'Rio Tabasco','data-modern-river-name':'Rio Grijalva'})
 new[k]=a;records.append({'ancienSvgId':old,'nouveauSvgId':k,'sourceId':sid,'ancienCourseId':mp[old].get('data-course-id'),'nouveauCourseId':k,'geometryPreservedFromUser':True})
curves={k:parse_path(a['d']) for k,a in new.items()};connections=[]
def declare(k,side,target):
 c=curves[k];z=c.start if side=='start' else c.end;tc=curves[target];fits=[]
 for i,seg in enumerate(tc):
  t=minimize_scalar(lambda t:abs(seg.point(t)-z)**2,bounds=(0,1),method='bounded').x
  for tt in [0.,1.,t]:fits.append((abs(seg.point(tt)-z),i,float(tt),seg.point(tt)))
 gap,i,t,tz=min(fits,key=lambda row:row[0]);assert gap<0.5
 prefix='data-'+side+'-connection-';new[k].update({prefix+'course':target,prefix+'object':target,prefix+'point':f'{tz.real:.9f},{tz.imag:.9f}',prefix+'gap-px':f'{gap:.9f}',prefix+'tolerance-px':'0.5',prefix+'status':'declaree-verifiee',prefix+'method':'projection-controlee',prefix+'reviewed':'2026-12-17',prefix+'target-segment':str(i),prefix+'target-t':f'{t:.12f}'})
 connections.append({'sourceSvgId':k,'extremite':side,'targetSvgId':target,'ecartExactPx':gap})
for k,target in [('rio-tabasco-b','rio-tabasco-main'),('rio-tabasco-c','rio-tabasco-main'),('san-pedro-y-san-pablo-river-main','rio-usumacinta-main'),('rio-usumacinta-b','rio-tabasco-main')]:declare(k,'end',target)
declare('rio-usumacinta-b','start','rio-usumacinta-main');declare('rio-usumacinta-c','start','rio-usumacinta-main')
new['rio-usumacinta-b'].update({'data-flow-role':'bras-de-liaison','data-origin-course-id':'rio-usumacinta-main'})
new['rio-usumacinta-c'].update({'data-flow-role':'bras-sortant','data-origin-course-id':'rio-usumacinta-main'})
mouths={'rio-tabasco-main':'66_39','rio-usumacinta-main':'66_40','rio-usumacinta-c':'66_41'}
for k,key in mouths.items():new[k].update({'data-mouth-cell':key,'data-mouth-cells':key,'data-geometric-mouth-cells':key,'data-mouth-cell-alignment':'conforme-dessin-revise'})
for old,_,_,_,_,_ in jobs:
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(old)+r'")[^>]*/>','',text);assert n==1,old
tags=['<path '+' '.join(key+'='+quoteattr(value) for key,value in a.items())+'/>' for a in new.values()]
start=text.index('<g id="reseau-fluvial"');end=text.index('</g>',start)
text=text[:end]+'\n'.join(tags)+'\n'+text[end:]
# Le réseau est plat : réordonner uniquement les fragments de ses objets, sans réécriture du fond/masque.
start=text.index('>',text.index('<g id="reseau-fluvial"'))+1;end=text.index('</g>',start)
fragments=re.findall(r'<(?:path|polygon)\b[^>]*/>',text[start:end]);assert len(fragments)==234
fragments.sort(key=lambda t:re.search(r'\sid="([^"]+)"',t).group(1))
text=text[:start]+'\n'+'\n'.join(fragments)+'\n'+text[end:]
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')};changed={j[0] for j in jobs}
for k,e in mp.items():
 if k not in changed:assert ap[k].attrib==e.attrib
for rec in records:assert ap[rec['nouveauSvgId']].get('d')==sp[rec['sourceId']].get('d')
for p,h in protected.items():assert hashlib.sha256(p.read_bytes()).hexdigest()==h
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
f.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-17','source':str(source),'objects':records,'connections':connections,'validatedMouths':mouths,'oldMainCourseSplit':['rio-tabasco-main','rio-usumacinta-main','rio-usumacinta-c'],'outsideObjectsUnchanged':True,'exactUserGeometries':True,'maskAndBackgroundUnchanged':True,'protectedHashes':{str(p):h for p,h in protected.items()},'oceanDataUnchanged':True,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
(out/'revision-tabasco-usumacinta-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('7 tracés révisés et renommés ; 6 raccords déclarés ; Tabasco/Usumacinta distincts ; OCEAN inchangé.')
