"""Retire du candidat Yayrepo la rive remontant vers Yare, au repère 097."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as Curve
from scipy.optimize import minimize_scalar
b=Path(__file__).resolve().parents[2]/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';f=b/'pavillon-noir-reference-fluviale.svg';t=f.read_text(encoding='utf-8');p={e.get('id'):e for e in ET.fromstring(t).iter() if e.get('id')};k='r-yayrepo-main--segment-2';c=parse_path(p[k].get('d'));z=parse_path(p['axe-a-identifier-097'].get('d')).start
opts=[]
for i,s in enumerate(c):
 fit=minimize_scalar(lambda v:abs(s.point(v)-z)**2,bounds=(0,1),method='bounded');opts.append((fit.fun,i,fit.x))
_,i,v=min(opts);axis=Curve(*c[:i],c[i].cropped(0,v));coast=Curve(c[i].cropped(v,1),*c[i+1:]);t,n=re.subn(r'(<path\b(?=[^>]*\sid="'+k+r'")[^>]*\sd=")[^"]*',lambda m:m[1]+axis.d(),t);assert n==1
guide='<path id="repere-cotier-100-lot15" data-source-id="axe-a-identifier-100" data-status="classe-non-axial" data-feature-type="repere-cotier" data-navigable="false" fill="none" stroke="#777777" stroke-width="1.8" d="'+coast.d()+'"/>'
t=t.replace('</svg>',guide+'\n</svg>');f.write_text(t,encoding='utf-8',newline='\n');q=b/'lot-15-suivi.json';report=json.loads(q.read_text(encoding='utf-8'));record=next(v for v in report['courses'] if v['courseId']=='r-yayrepo-main');d=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'));r=d['radius'];z=axis.end;record['geometricTerminalCells']=[key for key,v in d['cells'].items() if abs(z.real-v['x'])<=3**.5*r/2 and abs(z.imag-v['y'])<=r-abs(z.real-v['x'])/3**.5];record['coastalRemainder100Preserved']=True;report['afterSha256']=hashlib.sha256(t.encode()).hexdigest();q.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(record)
