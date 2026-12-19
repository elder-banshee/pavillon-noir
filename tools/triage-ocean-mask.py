"""Mesures locales des diagnostics de masque existants, sans correction native."""
from pathlib import Path
import json,hashlib,math,sys,xml.etree.ElementTree as ET
from collections import Counter
from svgpathtools import parse_path
import shapely
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union,nearest_points
from shapely.strtree import STRtree
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=b/('Audit-OCEAN/Masque-61' if '--lot61' in sys.argv else 'Audit-OCEAN/Masque-60' if '--lot60' in sys.argv else 'Audit-OCEAN/Triage-masque');out.mkdir(exist_ok=True)
a=json.loads((b/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'));assert all(hashlib.sha256((repo.parent/p).read_bytes()).hexdigest()==v for p,v in a['sourcesSha256'].items());d=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'));mask=unary_union([shapely.make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in d['bounds'].values()]);diagnostics={v['svgId'] for v in a['conflits'] if v['type']=='axe_partiellement_hors_masque'};keys=list(d['cells']);hexes=[Polygon([(d['cells'][k]['x']+d['radius']*math.cos(math.radians(30+j*60)),d['cells'][k]['y']+d['radius']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k in keys];tree=STRtree(hexes)
def lines(g):
 if g.is_empty:return []
 if g.geom_type=='LineString':return [g]
 return [p for v in getattr(g,'geoms',[]) for p in lines(v)]
assigned={}
for k,c in d['cells'].items():
 for v in c.get('fluvialCurrents',[]):assigned.setdefault(v['courseId'],set()).add(k)
hexmap=dict(zip(keys,hexes));rows=[];surfaces=[];geometries=[]
for e in ET.parse(b/'pavillon-noir-reference-fluviale.svg').getroot().iter():
 cid=e.get('data-course-id');sid=e.get('id');surface=e.get('data-navigation-geometry')=='surface'
 if not cid:continue
 parts=[];curve=None
 if e.get('d'):
  curve=parse_path(e.get('d'))
  for sub in curve.continuous_subpaths():
   pts=[]
   for seg in sub:
    n=max(2,math.ceil(seg.length()/.2));pts.extend((seg.point(j/n).real,seg.point(j/n).imag) for j in range(n))
   pts.append((sub.end.real,sub.end.imag));parts.append(shapely.make_valid(Polygon(pts)) if surface else LineString(pts))
 else:
  vals=[float(v) for v in e.get('points').replace(',',' ').split()];parts=[shapely.make_valid(Polygon(list(zip(vals[::2],vals[1::2]))))]
 raw=unary_union(parts);outside=raw.difference(mask)
 if surface:
  surfaces.append({'svgId':sid,'courseId':cid,'aireBrutePx2':raw.area,'aireHorsMasquePx2':outside.area,'aireNavigablePx2':raw.intersection(mask).area});continue
 chunks=lines(outside);coords=[]
 for part in chunks:
  n=max(1,math.ceil(part.length/.25));coords.extend(part.interpolate(j/n,normalized=True).coords[0] for j in range(n+1))
 if not coords:
  geometries.append({'svgId':sid,'courseId':cid,'axe':shapely.geometry.mapping(raw),'horsMasque':shapely.geometry.mapping(outside),'horsMasqueDansCellulesAttribuees':shapely.geometry.mapping(outside)});continue
 distances=shapely.distance(shapely.points(coords),mask);i=int(distances.argmax());pt=Point(coords[i]);depth=float(distances[i]);near=nearest_points(pt,mask)[1];start=Point(curve.start.real,curve.start.imag);end=Point(curve.end.real,curve.end.imag);interior=[p for p in chunks if p.distance(start)>1e-6 and p.distance(end)>1e-6];cellids=[keys[int(i)] for i in tree.query(pt,predicate='intersects')];outsidecells=[keys[int(i)] for i in tree.query(outside,predicate='intersects') if outside.intersection(hexes[int(i)]).length>1e-6]
 active=outside.intersection(unary_union([hexmap[k] for k in assigned.get(cid,[])]));activeparts=lines(active);activecoords=[]
 for part in activeparts:
  n=max(1,math.ceil(part.length/.25));activecoords.extend(part.interpolate(j/n,normalized=True).coords[0] for j in range(n+1))
 if activecoords:
  ad=shapely.distance(shapely.points(activecoords),mask);ai=int(ad.argmax());ap=Point(activecoords[ai]);amax=float(ad[ai]);acells=[keys[int(j)] for j in tree.query(ap,predicate='intersects')]
 else:amax=0;ap=None;acells=[]
 geometries.append({'svgId':sid,'courseId':cid,'axe':shapely.geometry.mapping(raw),'horsMasque':shapely.geometry.mapping(outside),'horsMasqueDansCellulesAttribuees':shapely.geometry.mapping(active)})
 if sid not in diagnostics:continue
 rows.append({'svgId':sid,'courseId':cid,'nom':e.get('data-river-name'),'longueurAxePx':raw.length,'longueurHorsMasquePx':outside.length,'proportionHorsMasque':outside.length/raw.length,'distanceMaxApproxPx':depth,'longueurHorsMasqueDansCellulesAttribueesPx':active.length,'distanceMaxDansCellulesAttribueesPx':amax,'pointMaxDansCellulesAttribuees':list(ap.coords[0]) if ap else None,'cellulesPointMaxAttribuees':acells,'pointMax':list(pt.coords[0]),'pointMasqueProche':list(near.coords[0]),'cellulesPointMax':cellids,'cellulesHorsMasque':outsidecells,'nombrePortions':len(chunks),'portionsInterieures':len(interior),'longueurInterieurePx':sum(p.length for p in interior),'longueurMaxPortionPx':max(p.length for p in chunks),'origineHorsMasquePx':start.distance(mask),'terminalHorsMasquePx':end.distance(mask),'connexionsVerifiees':[side for side in ['start','end'] if e.get('data-'+side+'-connection-status')=='declaree-verifiee']})
assert len(rows)==len(diagnostics)
rows.sort(key=lambda r:r['distanceMaxApproxPx'],reverse=True)
result={'auditSourceSha256':hashlib.sha256((b/'Audit-OCEAN/audit-complet.json').read_bytes()).hexdigest(),'sourcesSha256':a['sourcesSha256'],'pasCourbesMaxPx':.2,'pasMesureDistanceMaxPx':.25,'note':'Distances maximales approchées : sous-estimation sur polyligne <=0,125 px hors erreur de discrétisation des Bézier ; aucun seuil de décision appliqué aux sources.','axes':rows,'surfaces':surfaces}
(out/'geometries-triage.json').write_text(json.dumps(geometries,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
(out/'mesures-masque.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');assert all(hashlib.sha256((repo.parent/p).read_bytes()).hexdigest()==v for p,v in a['sourcesSha256'].items());print(json.dumps({'axes':len(rows),'surfaces':len(surfaces),'profondeur':dict(Counter('<=0.5' if r['distanceMaxApproxPx']<=.5 else '<=1' if r['distanceMaxApproxPx']<=1 else '<=2' if r['distanceMaxApproxPx']<=2 else '<=5' if r['distanceMaxApproxPx']<=5 else '>5' for r in rows)),'grands':[{'svgId':v['svgId'],'longueurHorsMasquePx':v['longueurHorsMasquePx'],'distanceMaxApproxPx':v['distanceMaxApproxPx']} for v in rows[:8]]},ensure_ascii=False))
