"""Actualise la projection locale devenue obsolète après changement du masque."""
from pathlib import Path
from datetime import date
import json,hashlib,re,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union,nearest_points
from shapely import make_valid
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=b/'Audit-OCEAN/Masque-60';proof=out/'masque-60.json';r=json.loads(proof.read_text(encoding='utf-8'));assert 'projectionActualisee' not in r;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();svgfile=b/'pavillon-noir-reference-fluviale.svg';gridfile=repo/'js/ocean-hex-grid.js';assert sha(svgfile)==r['fichiersApresSha256']['svgSource'] and sha(gridfile)==r['fichiersApresSha256']['oceanSource'];oldsha=sha(svgfile)
s=svgfile.read_text(encoding='utf-8');root=ET.fromstring(s);mp={e.get('id'):e for e in root.iter() if e.get('id')};e=mp['orenoque-b--axe'];target=mp['orenoque--surface-aval'];assert e.get('data-end-connection-object')==target.get('id') and e.get('data-end-connection-tolerance-px')=='0.5'
vals=[float(v) for v in target.get('points').replace(',',' ').split()];surface=make_valid(Polygon(list(zip(vals[::2],vals[1::2]))));mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in r['masqueApres'].values()]);p=parse_path(e.get('d'));endpoint=Point(p.end.real,p.end.imag);effective=surface.intersection(mask);point=nearest_points(endpoint,effective)[1];gap=point.distance(endpoint);assert 0<gap<.5
attrs={'data-end-connection-point':f'{point.x:.9f},{point.y:.9f}','data-end-connection-gap-px':f'{gap:.9f}','data-end-connection-method':'projection-interface-surface-masque','data-end-connection-reviewed':date.today().isoformat()};m=re.search(r'<path\b[^>]*\sid="orenoque-b--axe"[^>]*>',s);tag=m[0]
for k,v in attrs.items():
 pat=r'\b'+k+r'="[^"]*"'
 if re.search(pat,tag):tag=re.sub(pat,k+'='+quoteattr(v),tag,count=1)
 else:tag=tag[:-2]+' '+k+'='+quoteattr(v)+' />'
s=s[:m.start()]+tag+s[m.end():];grid=gridfile.read_text(encoding='utf-8');g=json.loads(grid[grid.index('{'):grid.rfind('}')+1]);g['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(s.encode()).hexdigest();newgrid=grid[:grid.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+grid[grid.rfind('}')+1:]
svgfile.write_text(s,encoding='utf-8',newline='\n');gridfile.write_text(newgrid,encoding='utf-8',newline='\n');r['svgUpdates']['orenoque-b--axe']=attrs;r['projectionActualisee']={'source':'orenoque-b--axe','cible':'orenoque--surface-aval','pointAvant':e.get('data-end-connection-point'),'pointApres':attrs['data-end-connection-point'],'ecartApresPx':gap,'toleranceLocalePx':.5,'geometriesInchangees':True};r['fichiersApresSha256']['svgSource']=sha(svgfile);r['fichiersApresSha256']['oceanSource']=sha(gridfile);proof.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
p=b/'Audit-OCEAN/Migration-index/identites-svg.json';v=json.loads(p.read_text(encoding='utf-8'));assert v['sourceSha256']==oldsha;v['sourceSha256']=r['fichiersApresSha256']['svgSource'];p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(r['projectionActualisee'])
