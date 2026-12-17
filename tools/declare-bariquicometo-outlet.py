"""Raccord supplémentaire révélé par la revue des sens : Bariquicometo vers Orénoque."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
from scipy.optimize import minimize_scalar
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';f=b/'pavillon-noir-reference-fluviale.svg'
text=f.read_text(encoding='utf-8');root=ET.fromstring(text);mp={e.get('id'):e for e in root.iter() if e.get('id')}
k='bariquicometo-r-main';target='orenoque-main';a={key.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for key,v in mp[k].attrib.items()};source=parse_path(a['d']);tc=parse_path(mp[target].get('d'));z=source.end;fits=[]
for i,s in enumerate(tc):
 t=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded').x
 for tt in [0.,1.,t]:fits.append((abs(s.point(tt)-z),i,float(tt),s.point(tt)))
gap,i,t,point=min(fits,key=lambda row:row[0]);assert 0.5<gap<1
a.update({'data-end-connection-course':target,'data-end-connection-object':target,'data-end-connection-point':f'{point.real:.9f},{point.imag:.9f}','data-end-connection-gap-px':f'{gap:.9f}','data-end-connection-tolerance-px':'1.0','data-end-connection-status':'declaree-verifiee','data-end-connection-reviewed':'2026-12-17','data-end-connection-method':'projection-controlee','data-end-connection-target-segment':str(i),'data-end-connection-target-t':f'{t:.12f}'})
tag='<path '+' '.join(key+'='+quoteattr(value) for key,value in a.items())+'/>'
text,n=re.subn(r'<path\b(?=[^>]*\sid="'+k+r'")[^>]*/>',lambda _:tag,text);assert n==1
after=ET.fromstring(text);ap={e.get('id'):e for e in after.iter() if e.get('id')}
for key,e in mp.items():
 if key!=k:assert ap[key].attrib==e.attrib
assert ap[k].get('d')==mp[k].get('d')
report_path=b/'Audit-OCEAN/passe-technique-suivi.json';report=json.loads(report_path.read_text(encoding='utf-8'))
for p,h in report['protectedHashes'].items():assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
f.write_text(text,encoding='utf-8',newline='\n')
report['additionalReviewedConnections']=[{'sourceSvgId':k,'sourceExtremite':'end','sourcePoint':[z.real,z.imag],'targetSvgId':target,'targetCourseId':target,'targetPoint':[point.real,point.imag],'ecartExactPx':gap,'toleranceLocaleMaxPx':1.0,'decision':'Confluence dessinée identifiable, raccord explicitement déclaré après contrôle individuel ; aucune tolérance globale ni modification de forme.'}]
report['afterSha256']=hashlib.sha256(text.encode()).hexdigest();report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Confluence Bariquicometo / Orénoque déclarée : écart local '+str(round(gap,6))+' px, formes inchangées.')
