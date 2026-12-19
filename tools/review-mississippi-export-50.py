"""Revue ciblée de l’export Mississippi, sans intégration native."""
from pathlib import Path
import json,copy,math,gzip,hashlib
from collections import defaultdict
from shapely.geometry import Polygon,Point,shape
from shapely.ops import unary_union
from shapely.strtree import STRtree
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revue-export-Mississippi-50';out.mkdir(exist_ok=True)
files={'natif':repo/'js/ocean-hex-grid.js','export':base/'ocean-hex-grid→Mississippi.js','svg':base/'pavillon-noir-reference-fluviale.svg','zones':repo/'js/zones-data.js'}
sources={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
old=load(sources['natif']);raw=load(sources['export']);grid=copy.deepcopy(raw)
archive=out/'avant-revue.json.gz'
if archive.exists():
 with gzip.open(archive,'rt',encoding='utf-8') as f:assert json.load(f)==sources,'Sources changées depuis la revue'
else:
 with gzip.open(archive,'wt',encoding='utf-8') as f:json.dump(sources,f,ensure_ascii=False)
proof49=json.loads((base/'Audit-OCEAN/Integration-Mississippi-49/integration-49.json').read_text(encoding='utf-8'))
ids=set(proof49['secteur'])
for local,archived in [('natif','oceanSource'),('svg','svgSource'),('zones','zonesSource')]:
 assert hashlib.sha256(files[local].read_bytes()).hexdigest()==proof49['fichiersApresSha256'][archived],'État natif différent du lot49'

assert all(old[k]==raw[k] for k in old if k!='cells'),'Métadonnées, bouches ou relations modifiées'
changed=sorted(k for k in set(old['cells'])|set(raw['cells']) if old['cells'].get(k)!=raw['cells'].get(k))
assert set(old['cells'])==set(raw['cells'])
outside=[k for k in changed if [v for v in old['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]!=[v for v in raw['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]]
assert not outside
refs={v[k] for v in raw['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in raw['fluvialMouths']}
allowed={'q','r','x','y','xKnot','yKnot','speedKnot','dirToDeg','maxSpeedKnot','source','calme'}
def empty(c):return set(c)<=allowed and not any(c.get(k) for k in ['xKnot','yKnot','speedKnot','maxSpeedKnot']) and c.get('dirToDeg') is None and c.get('source') in [None,'calm']
removed={k:c for k,c in grid['cells'].items() if empty(c) and k not in refs}
assert set(removed)=={'7_24','9_24','12_31','14_22','28_22','28_25'}
for k in removed:del grid['cells'][k]
objects=json.loads((base/'Audit-OCEAN/Integration-Mississippi-49/geometries-controle.json').read_text(encoding='utf-8'))
hexes={k:Polygon([(c['x']+raw['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+raw['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k,c in raw['cells'].items()}
keys=list(hexes);tree=STRtree(list(hexes.values()))
coverage={}
for cid in sorted(ids):
 assigned={k for k,c in grid['cells'].items() if any(v['courseId']==cid for v in c.get('fluvialCurrents',[]))}
 hits=set()
 for o in objects:
  if o['courseId']!=cid:continue
  g=shape(o['geometry'])
  hits|={keys[int(i)] for i in tree.query(g,predicate='intersects') if (g.intersection(hexes[keys[int(i)]]).area if o['surface'] else g.intersection(hexes[keys[int(i)]]).length)>1e-6}
 coverage[cid]={'attribuees':sorted(assigned),'sansGeometrie':sorted(assigned-hits),'sansCourant':sorted(hits-assigned),'cellulesSupprimeesRecoupees':sorted(hits&set(removed))}
areas={}
for k in ['7_23','7_24','8_24','10_22']:
 areas[k]={o['svgId']:shape(o['geometry']).intersection(hexes[k]).area for o in objects if o['surface'] and o['courseId'].startswith('mississippi')}
axis=next(shape(o['geometry']) for o in objects if o['svgId']=='mississippi-b--axe')
terminals={}
for side,pt in [('origine',Point(axis.coords[0])),('fin',Point(axis.coords[-1]))]:
 terminals[side]={'point':list(pt.coords[0]),'cellules':[k for k in keys if hexes[k].covers(pt)],'distanceSurfacePrincipalePx':min(pt.distance(shape(o['geometry'])) for o in objects if o['surface'] and o['courseId']=='mississippi')}
angles=[]
for o in objects:
 if o['surface']:continue
 totals=defaultdict(lambda:[0.,0.,0.]);line=shape(o['geometry'])
 for a,b in zip(line.coords,list(line.coords)[1:]):
  pt=Point((a[0]+b[0])/2,(a[1]+b[1])/2)
  for i in tree.query(pt,predicate='intersects'):
   k=keys[int(i)];v=totals[k];v[0]+=b[0]-a[0];v[1]+=b[1]-a[1];v[2]+=math.dist(a,b)
 for k,(x,y,length) in totals.items():
  for v in grid['cells'].get(k,{}).get('fluvialCurrents',[]):
   if v['courseId']!=o['courseId']:continue
   angle=math.degrees(math.atan2(y,x))%360;gap=abs((v['dirToDeg']-angle+180)%360-180)
   if gap>60:angles.append({'courseId':v['courseId'],'cellule':k,'direction':v['dirToDeg'],'angleAxialMoyen':angle,'ecartDeg':gap,'longueurPx':length})
report={'exportNonIntegre':True,'secteur':sorted(ids),'cellulesModifiees':changed,'cellulesVidesSupprimeesCopie':sorted(removed),'courantsHorsSecteurModifies':outside,'cellulesApresNettoyage':len(grid['cells']),'courantsExport':sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values()),'couverture':coverage,'surfacesParCellulePx2':areas,'terminauxMississippiB':terminals,'directionsAExaminer':angles,'embouchures':[v for v in raw['fluvialMouths'] if v['courseId'] in ids],'relationsAjoutees':[],'relationsMississippiBManquantes':[{'type':'fork','fromCourseId':'mississippi','fromCellKey':'8_24','toCourseId':'mississippi-b','toCellKey':'8_24'},{'type':'junction','fromCourseId':'mississippi-b','fromCellKey':'10_22','toCourseId':'mississippi','toCellKey':'10_22'}],'sourcesSha256':{k:hashlib.sha256(p.read_bytes()).hexdigest() for k,p in files.items()}}
for v in raw['fluvialMouths']:
 if v['courseId'] in ids:assert any(c['courseId']==v['courseId'] for c in grid['cells'][v['cellKey']]['fluvialCurrents'])
# Full equality: only six truly empty, unreferenced cells removed from export copy.
expected=copy.deepcopy(raw)
for k in removed:del expected['cells'][k]
assert expected==grid
s=sources['export'];(out/'export-nettoye.js').write_text(s[:s.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+s[s.rfind('}')+1:],encoding='utf-8',newline='\n')
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
(out/'geometries-revue.json').write_text(json.dumps(objects,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
