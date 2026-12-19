"""Revue sectorielle en lecture seule et contrôle du départ exact du Caño."""
from pathlib import Path
import json,math,hashlib,gzip,sys,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point,LineString
from scipy.optimize import minimize_scalar
from render_ovarabiche_review import render
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
integrated='--lot42' in sys.argv
out=base/('Audit-OCEAN/Integration-Ovarabiche-42' if integrated else 'Audit-OCEAN/Revue-export-Ovarabiche-41')
paths=[base/'ocean-hex-grid→Ovarabiche.js',base/'pavillon-noir-reference-fluviale.svg',base/'pavillon-noir-reference-fluviale-corrections.svg',repo/'js/ocean-hex-grid.js',repo/'js/zones-data.js']
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected={p:sha(p) for p in paths}
def load(p):
 s=p.read_text(encoding='utf-8-sig');return json.loads(s[s.index('{'):s.rfind('}')+1])
before=load(repo/'js/ocean-hex-grid.js');grid=load(paths[0]);ids={'ovarabiche','cano-bariquen'}
if integrated:
 grid=load(repo/'js/ocean-hex-grid.js')
 with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:
  s=json.load(f)['oceanSource'];before=json.loads(s[s.index('{'):s.rfind('}')+1])
curves={};geom={}
for e in ET.parse(paths[1]).getroot().iter():
 cid=e.get('data-course-id')
 if cid not in ids:continue
 p=parse_path(e.get('d'));curves[cid]=p;pts=[]
 for s in p:
  n=max(2,math.ceil(s.length()/.05));pts.extend((s.point(j/n).real,s.point(j/n).imag) for j in range(n))
 pts.append((p.end.real,p.end.imag));geom[cid]=LineString(pts)
h={k:Polygon([(c['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k,c in grid['cells'].items()}
coverage={};flow=[]
for cid,line in geom.items():
 assigned={k for k,c in grid['cells'].items() if any(v['courseId']==cid for v in c.get('fluvialCurrents',[]))};hits={k for k,v in h.items() if line.intersection(v).length>1e-6}
 coverage[cid]={'attribuees':sorted(assigned),'traversees':sorted(hits),'sansCourant':sorted(hits-assigned),'sansTrace':[{'cellule':k,'distancePx':line.distance(h[k])} for k in sorted(assigned-hits)]}
 for key in assigned&hits:
  sx=sy=w=0
  for s in curves[cid]:
   n=max(2,math.ceil(s.length()/.1))
   for j in range(n):
    a,b=s.point(j/n),s.point((j+1)/n);z=(a+b)/2
    if h[key].covers(Point(z.real,z.imag)):sx+=b.real-a.real;sy+=b.imag-a.imag;w+=abs(b-a)
  if w and math.hypot(sx,sy)>1e-6:
   angle=math.degrees(math.atan2(sy,sx))%360;v=next(v for v in grid['cells'][key]['fluvialCurrents'] if v['courseId']==cid)
   flow.append({'courseId':cid,'cellule':key,'directionExport':v['dirToDeg'],'angleAxialMoyen':angle,'ecartDeg':abs((v['dirToDeg']-angle+180)%360-180),'longueurPx':w})
p=curves['cano-bariquen'].start;best=None
for i,s in enumerate(curves['ovarabiche']):
 sol=minimize_scalar(lambda t:abs(s.point(t)-p)**2,bounds=(0,1),method='bounded',options={'xatol':1e-14})
 for t in [0.,1.,float(sol.x)]:
  row=(abs(s.point(t)-p),i,t,s.point(t))
  if best is None or row[0]<best[0]:best=row
contact={'source':'ovarabiche','cible':'cano-bariquen','typeAttendu':'fork','cellule':'97_142','point':[p.real,p.imag],
 'distanceExactePx':best[0],'segmentCible':best[1],'parametreCible':best[2],
 'pointDans97_142':h['97_142'].covers(Point(p.real,p.imag)),
 'declarationsExport':[v for v in grid['fluvialConnections'] if v['fromCourseId'] in ids or v['toCourseId'] in ids]}
changed=[{'cellule':k,'avant':before['cells'].get(k),'apres':grid['cells'].get(k)} for k in sorted(set(before['cells'])|set(grid['cells'])) if before['cells'].get(k)!=grid['cells'].get(k)]
mouths=[{'embouchure':m,'terminalDansCellule':h[m['cellKey']].covers(Point(curves[m['courseId']].end.real,curves[m['courseId']].end.imag))} for m in grid['fluvialMouths'] if m['courseId'] in ids]
invalid=[]
for k,c in grid['cells'].items():
 cids=[v['courseId'] for v in c.get('fluvialCurrents',[])]
 if len(cids)!=len(set(cids)) or any(cid not in grid['fluvialCourses'] for cid in cids):invalid.append(k)
report={'source':paths[0].name,'sourceSha256':sha(paths[0]),'integrationEffectuee':integrated,'cellulesModifiees':changed,'couverture':coverage,
 'directionsIndicatives':flow,'raccordControle':contact,'embouchures':mouths,'politiques':{cid:grid['fluvialCourses'][cid]['terminalPolicy'] for cid in ids},
 'courantsExport':sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values()),'referencesInvalides':invalid,
 'horsSecteur':[r['cellule'] for r in changed if not(6800<r['apres']['x']<7250 and 4050<r['apres']['y']<4300)],
 'registresHorsSecteurModifies':[cid for cid in set(before['fluvialCourses'])|set(grid['fluvialCourses']) if cid not in ids and before['fluvialCourses'].get(cid)!=grid['fluvialCourses'].get(cid)],
 'autresProprietesGlobalesModifiees':[k for k in set(before)|set(grid) if k not in ['cells','fluvialMouths','fluvialCourses','fluvialConnections','fluvialIdentityMigration'] and before.get(k)!=grid.get(k)],
 'ancragesHerites':[{'cellule':k,'courseId':v['courseId'],'mouthCellKey':v['mouthCellKey']} for k,c in grid['cells'].items() for v in c.get('fluvialCurrents',[]) if v['courseId'] in ids and 'mouthCellKey' in v],
 'sourcesProtegeesSha256':{str(p.relative_to(repo.parent)):v for p,v in protected.items()}}
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
render(grid,curves,contact,lot=42 if integrated else 41)
assert all(sha(p)==v for p,v in protected.items())
print(json.dumps({k:report[k] for k in ['courantsExport','couverture','raccordControle','embouchures','horsSecteur','referencesInvalides']},ensure_ascii=False,indent=2))
