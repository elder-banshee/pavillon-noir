"""Revue de la première version Marateka, sans intégration des courants."""
from pathlib import Path
import json,math,hashlib,copy,gzip,sys,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
from shapely import make_valid
from render_marateka_review import render
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
integrated='--lot40' in sys.argv
out=base/('Audit-OCEAN/Integration-Marateka-40' if integrated else 'Audit-OCEAN/Revue-export-Marateka');out.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
paths=[base/('ocean-hex-grid→Saramacca.js' if integrated else 'ocean-hex-grid→Marateka.js'),base/'pavillon-noir-reference-fluviale.svg',base/'pavillon-noir-reference-fluviale-corrections.svg',repo/'js/ocean-hex-grid.js',repo/'js/zones-data.js']
protected={p:sha(p) for p in paths}
load=lambda p:json.loads((s:=p.read_text(encoding='utf-8-sig'))[s.index('{'):s.rfind('}')+1])
raw=load(paths[0]);grid=copy.deepcopy(raw);before=load(repo/'js/ocean-hex-grid.js')
if integrated:
 grid=load(repo/'js/ocean-hex-grid.js')
 with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:
  s=json.load(f)['oceanSource'];before=json.loads(s[s.index('{'):s.rfind('}')+1])
def remap(o):
 if isinstance(o,dict):return {('copanama-b' if k=='marateka-d' else k):remap(v) for k,v in o.items()}
 if isinstance(o,list):return [remap(v) for v in o]
 if o=='marateka-d':return 'copanama-b'
 if o=='marateka-d--axe':return 'copanama-b--axe'
 return o
grid=remap(grid)
ids={'marateka','marateka-b','copanama-b','copanama','saramacca','marrawini-b'}
curves={};pieces={};surfaces={}
diagnostic=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diagnostic['bounds'].values()])
root=ET.parse(paths[1]).getroot()
for e in root.iter():
 cid=e.get('data-course-id')
 if cid not in ids|{'suriname','marrawini'}:continue
 p=parse_path(e.get('d'));curves.setdefault(cid,[]).append(p);pts=[]
 for s in p:
  n=max(2,math.ceil(s.length()/.05));pts.extend((s.point(j/n).real,s.point(j/n).imag) for j in range(n))
 pts.append((p.end.real,p.end.imag))
 if e.get('data-navigation-geometry')=='surface':
  effective=make_valid(Polygon(pts)).intersection(mask);pieces.setdefault(cid,[]).append(effective);surfaces.setdefault(cid,[]).append(effective)
 else:pieces.setdefault(cid,[]).append(LineString(pts))
geom={cid:unary_union(v) for cid,v in pieces.items()}
h={k:Polygon([(c['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k,c in grid['cells'].items()}
coverage={};flow=[];contacts=[];mouths=[]
for cid in sorted(ids):
 g=geom[cid];assigned={k for k,c in grid['cells'].items() if any(v.get('courseId')==cid for v in c.get('fluvialCurrents',[]))};hits={k for k,v in h.items() if g.intersection(v).length>1e-6}
 coverage[cid]={'attribuees':sorted(assigned),'traversees':sorted(hits),'sansCourant':sorted(hits-assigned),'sansTrace':[{'cellule':k,'distancePx':g.distance(h[k])} for k in sorted(assigned-hits)]}
 for k in assigned&hits:
  sx=sy=w=0
  for curve in curves[cid]:
   for s in curve:
    n=max(2,math.ceil(s.length()/.1))
    for j in range(n):
     a,b=s.point(j/n),s.point((j+1)/n);z=(a+b)/2
     if h[k].covers(Point(z.real,z.imag)):sx+=b.real-a.real;sy+=b.imag-a.imag;w+=abs(b-a)
  if w and math.hypot(sx,sy)>1e-6:
   angle=math.degrees(math.atan2(sy,sx))%360;v=next(v for v in grid['cells'][k]['fluvialCurrents'] if v['courseId']==cid)
   flow.append({'courseId':cid,'cellule':k,'directionExport':v['dirToDeg'],'angleAxialMoyen':angle,'ecartDeg':abs((v['dirToDeg']-angle+180)%360-180),'longueurPx':w})
for c in grid['fluvialConnections']:
 if c['fromCourseId'] not in ids and c['toCourseId'] not in ids:continue
 src,tgt=c['fromCourseId'],c['toCourseId'];p=curves[src][0].end if c['type']=='junction' else curves[tgt][0].start
 target=geom[tgt] if c['type']=='junction' else geom[src];pt=Point(p.real,p.imag)
 contacts.append({'connexion':c,'distancePx':target.distance(pt),'pointDansCellules':all(h[c[k]].covers(pt) for k in ['fromCellKey','toCellKey'])})
for m in grid['fluvialMouths']:
 if m['courseId'] not in ids:continue
 ends=[c.end for c in curves[m['courseId']]];mouths.append({'embouchure':m,'terminalDansCellule':any(h[m['cellKey']].covers(Point(p.real,p.imag)) for p in ends)})
changed=[{'cellule':k,'avant':before['cells'].get(k),'apres':grid['cells'].get(k)} for k in sorted(set(before['cells'])|set(grid['cells'])) if before['cells'].get(k)!=grid['cells'].get(k)]
invalid=[]
for k,c in grid['cells'].items():
 names=[v.get('courseId') for v in c.get('fluvialCurrents',[])]
 if len(names)!=len(set(names)) or any(cid not in grid['fluvialCourses'] for cid in names):invalid.append(k)
report={'source':paths[0].name,'sourceSha256':sha(paths[0]),'integrationEffectuee':integrated,'normalisationIdentite':'marateka-d → copanama-b',
 'cellulesModifiees':changed,'couverture':coverage,'directionsIndicatives':flow,'connexions':contacts,'embouchures':mouths,
 'politiques':{cid:grid['fluvialCourses'][cid]['terminalPolicy'] for cid in ids},'courantsExport':sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values()),
 'referencesInvalides':invalid,'horsSecteur':[r['cellule'] for r in changed if not(7970<r['apres']['x']<8380 and 4480<r['apres']['y']<4930)],
 'sourcesProtegeesSha256':{str(p.relative_to(repo.parent)):v for p,v in protected.items()}}
report['nombreCellulesModifiees']=len(changed)
report['courantsVoisinsModifies']=[r['cellule'] for r in changed if [v for v in r['avant'].get('fluvialCurrents',[]) if v.get('courseId') not in ids]!=[v for v in r['apres'].get('fluvialCurrents',[]) if v.get('courseId') not in ids]]
report['ancragesHerites']=[{'cellule':k,'courseId':v['courseId'],'mouthCellKey':v['mouthCellKey']} for k,c in grid['cells'].items() for v in c.get('fluvialCurrents',[]) if v.get('courseId') in ids and 'mouthCellKey' in v]
report['autresProprietesGlobalesModifiees']=[k for k in set(grid)|set(before) if k not in ['cells','fluvialCourses','fluvialConnections','fluvialMouths','fluvialIdentityMigration'] and grid.get(k)!=before.get(k)]
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
render(grid,curves,coverage,surfaces,lot=40 if integrated else 39)
assert all(sha(p)==v for p,v in protected.items())
print(json.dumps({k:report[k] for k in ['courantsExport','nombreCellulesModifiees','referencesInvalides','horsSecteur','courantsVoisinsModifies','autresProprietesGlobalesModifiees']},ensure_ascii=False,indent=2))
