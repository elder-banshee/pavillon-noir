"""Applique les trois arbitrages utilisateur de la passe technique, sans mutation OCEAN."""
from pathlib import Path
import json,re,csv,math,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
from scipy.optimize import minimize_scalar
from shapely.geometry import Polygon,Point
from shapely import make_valid
from shapely.ops import unary_union,nearest_points
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=b/'Audit-OCEAN'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_text(encoding='utf-8');text=before;r=ET.fromstring(before);mp={e.get('id'):e for e in r.iter() if e.get('id')}
report=json.loads((out/'passe-technique-suivi.json').read_text(encoding='utf-8'));grid=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
for p,h in report['protectedHashes'].items():assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in grid['bounds'].values()])
changes={};extra=[]
decisions={'r-marateka-d':(True,'De Copanama vers Marateka B, confirmation utilisateur.'),'r-de-costaricha-main':(True,'Affluent débouchant dans la surface San Juan/Colorado, confirmation utilisateur.'),'r-panuco-b':(False,'De la surface B1 au sud vers B2 au nord, confirmation utilisateur.')}
for k,(reverse,evidence) in decisions.items():
 a={attr.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for attr,v in mp[k].attrib.items()}
 if reverse:a['d']=parse_path(a['d']).reversed().d()
 a.update({'data-direction':'amont-aval','data-direction-review':'confirme-utilisateur','data-direction-reviewed':'2026-12-17','data-direction-evidence':evidence})
 changes[k]=a
 row=next(row for row in report['directions'] if row['svgId']==k);row.update({'decision':'sens_inverse' if reverse else 'sens_conserve','inverse':reverse,'justification':evidence,'confirmationUtilisateur':True})
 if reverse:report['reversedIds'].append(k)
def surface(k):
 e=mp[k]
 if e.get('points'):
  nums=[float(v) for v in e.get('points').replace(',',' ').split()];pts=list(zip(nums[::2],nums[1::2]))
 else:
  c=parse_path(e.get('d'));pts=[]
  for s in c:
   n=max(2,math.ceil(s.length()/0.1));pts.extend((s.point(i/n).real,s.point(i/n).imag) for i in range(n))
  pts.append((c.end.real,c.end.imag))
 return make_valid(Polygon(pts)).intersection(mask)
def declare(k,endpoint,target,tolerance):
 a=changes[k];c=parse_path(a['d']);z=c.start if endpoint=='start' else c.end
 if mp[target].get('data-navigation-geometry')=='surface':
  p=nearest_points(Point(z.real,z.imag),surface(target))[1];tz=complex(p.x,p.y);segment=None;t=None
 else:
  tc=parse_path(mp[target].get('d'));options=[]
  for i,s in enumerate(tc):
   fit=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded')
   for tt in [0.,1.,float(fit.x)]:options.append((abs(s.point(tt)-z),i,tt,s.point(tt)))
  _,segment,t,tz=min(options,key=lambda row:row[0])
 gap=abs(tz-z);assert gap<=tolerance
 prefix='data-'+endpoint+'-connection-';a.update({prefix+'course':mp[target].get('data-course-id'),prefix+'object':target,prefix+'point':f'{tz.real:.9f},{tz.imag:.9f}',prefix+'gap-px':f'{gap:.9f}',prefix+'tolerance-px':str(tolerance),prefix+'status':'declaree-verifiee',prefix+'reviewed':'2026-12-17',prefix+'method':'contact-reel' if gap<1e-8 else 'projection-controlee'})
 if segment is not None:a.update({prefix+'target-segment':str(segment),prefix+'target-t':f'{t:.12f}'})
 extra.append({'sourceSvgId':k,'sourceExtremite':endpoint,'sourcePoint':[z.real,z.imag],'targetCourseId':mp[target].get('data-course-id'),'targetSvgId':target,'targetPoint':[tz.real,tz.imag],'ecartExactPx':gap,'toleranceLocaleMaxPx':tolerance,'decision':'confirmation_utilisateur_sans_deplacement'})
changes['r-marateka-d'].update({'data-origin-course-id':'r-copanama-main','data-flow-role':'liaison'})
changes['r-de-costaricha-main']['data-flow-role']='affluent'
declare('r-marateka-d','start','r-copanama-main',0.5)
declare('r-marateka-d','end','r-marateka-b',1.0)
declare('r-de-costaricha-main','end','r-colorado-main',0.5)
declare('r-panuco-b','start','r-panuco-b--surface-1',0.5)
declare('r-panuco-b','end','r-panuco-b--surface-2',0.5)
for k,a in changes.items():
 tag='<path '+' '.join(key+'='+quoteattr(value) for key,value in a.items())+'/>'
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text);assert n==1
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')}
for k,e in mp.items():
 if k not in changes:assert ap[k].attrib==e.attrib
for k,(rev,_) in decisions.items():
 if rev:assert parse_path(ap[k].get('d')).d()==parse_path(mp[k].get('d')).reversed().d()
 else:assert ap[k].get('d')==mp[k].get('d')
assert not any('non-revalide' in e.get('data-direction','') for e in after.iter() if e.get('data-course-id') and e.get('data-navigation-geometry')!='surface')
for p,h in report['protectedHashes'].items():assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
f.write_text(text,encoding='utf-8',newline='\n')
report.update({'sensEnAttente':[],'userConfirmedConnections':extra,'afterSha256':hashlib.sha256(text.encode()).hexdigest()});report['reversedIds']=sorted(set(report['reversedIds']))
(out/'passe-technique-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
rows=report['directions'];cols=list(dict.fromkeys(k for row in rows for k in row))
with (out/'revue-sens-88.csv').open('w',encoding='utf-8',newline='') as file:
 w=csv.DictWriter(file,fieldnames=cols,delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
print('88 sens vérifiés : 82 conservés, 6 inversés. Trois décisions utilisateur intégrées ; OCEAN inchangé.')
