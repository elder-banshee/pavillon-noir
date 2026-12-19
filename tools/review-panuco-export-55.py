"""Revue locale de l’export Panuco sur les nouveaux axes natifs."""
from pathlib import Path
import json,gzip,copy,hashlib,math,xml.etree.ElementTree as ET
from collections import defaultdict
from svgpathtools import parse_path
from shapely.geometry import Polygon,LineString,Point,mapping
from shapely.strtree import STRtree
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Revue-export-Panuco-55';out.mkdir(exist_ok=True);r=json.loads((base/'Audit-OCEAN/Integration-Guyanes-54/integration-54.json').read_text(encoding='utf-8'));ids=set(json.loads((base/'Audit-OCEAN/proposition-panuco-tamesi-san-pedro.json').read_text(encoding='utf-8'))['secteur'])
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1]);sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files={'natif':repo/'js/ocean-hex-grid.js','export':base/'ocean-hex-grid→Panuco.js','svg':base/'pavillon-noir-reference-fluviale.svg','zones':repo/'js/zones-data.js'}
sources={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};hashes={k:sha(p) for k,p in files.items()}
for k,key in [('natif','oceanSource'),('svg','svgSource'),('zones','zonesSource')]:assert hashes[k]==r['fichiersApresSha256'][key]
archive=out/'avant-revue.json.gz'
if archive.exists():
 with gzip.open(archive,'rt',encoding='utf-8') as f:assert json.load(f)==sources
else:
 with gzip.open(archive,'wt',encoding='utf-8') as f:json.dump(sources,f,ensure_ascii=False)
old=load(sources['natif']);raw=load(sources['export']);g=copy.deepcopy(raw);g['fluvialIdentityMigration']['svgSha256']=hashes['svg']
assert set(old['cells'])==set(raw['cells'])
assert old['fluvialCourses']==raw['fluvialCourses'] and old['fluvialMouths']==raw['fluvialMouths']
changed=sorted(k for k in old['cells'] if old['cells'][k]!=raw['cells'][k])
for key in old:
 if key not in ['cells','fluvialConnections','fluvialMouths','fluvialCourses','fluvialIdentityMigration']:assert old[key]==raw[key],key
assert all(raw['fluvialCourses'][cid]==old['fluvialCourses'][cid] for cid in old['fluvialCourses'] if cid not in ids)
assert [v for v in raw['fluvialMouths'] if v['courseId'] not in ids]==[v for v in old['fluvialMouths'] if v['courseId'] not in ids]
meta=copy.deepcopy(raw['fluvialIdentityMigration']);meta['svgSha256']=old['fluvialIdentityMigration']['svgSha256'];assert meta==old['fluvialIdentityMigration']
outside=[k for k in changed if [v for v in old['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]!=[v for v in raw['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]];assert not outside
assert [v for v in old['fluvialConnections'] if v['fromCourseId'] not in ids and v['toCourseId'] not in ids]==[v for v in raw['fluvialConnections'] if v['fromCourseId'] not in ids and v['toCourseId'] not in ids]
refs={v[k] for v in g['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in g['fluvialMouths']};allowed={'q','r','x','y','xKnot','yKnot','speedKnot','dirToDeg','maxSpeedKnot','source','calme'}
def empty(c):return set(c)<=allowed and not any(c.get(k) for k in ['xKnot','yKnot','speedKnot','maxSpeedKnot']) and c.get('dirToDeg') is None and c.get('source') in [None,'calm']
removed={k:c for k,c in g['cells'].items() if empty(c) and k not in refs};assert set(removed)=={'33_14','38_20','46_22','56_22'}
for k in removed:del g['cells'][k]
cleaned=[];mouthrefs={(v['courseId'],v['cellKey']) for v in g['fluvialMouths']}
for k,c in g['cells'].items():
 for i,v in enumerate(c.get('fluvialCurrents',[])):
  if v['courseId'] in ids and 'mouthCellKey' in v and (v['courseId'],v['mouthCellKey']) not in mouthrefs:cleaned.append({'cellule':k,'index':i,'courseId':v['courseId'],'ancienneValeur':v.pop('mouthCellKey')})
hexes={k:Polygon([(c['x']+g['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+g['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k,c in raw['cells'].items()};keys=list(hexes);tree=STRtree(list(hexes.values()))
def cells(geo,surface=False):return sorted(keys[int(i)] for i in tree.query(geo,predicate='intersects') if (geo.intersection(hexes[keys[int(i)]]).area if surface else geo.intersection(hexes[keys[int(i)]]).length)>1e-6)
def pointcells(z):return sorted(keys[int(i)] for i in tree.query(Point(z.real,z.imag),predicate='intersects'))
def sample(p,step=.05):
 pts=[]
 for seg in p:
  n=max(2,math.ceil(seg.length()/step));pts.extend((seg.point(j/n).real,seg.point(j/n).imag) for j in range(n))
 pts.append((p.end.real,p.end.imag));return LineString(pts)
objects=[];curves={};groups=defaultdict(list);surfaces={}
from shapely.ops import unary_union
from shapely import make_valid
maskdata=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))['bounds'];mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in maskdata.values()])
for e in ET.fromstring(sources['svg']).iter():
 cid=e.get('data-course-id')
 if cid not in ids|{'tispe','almaria'}:continue
 surface=e.get('data-navigation-geometry')=='surface';p=None
 if e.get('d'):
  p=parse_path(e.get('d'));line=sample(p);geom=Polygon(line.coords) if surface else line
  if not surface:curves[cid]=p
 else:
  vals=[float(v) for v in e.get('points').replace(',',' ').split()];geom=Polygon(list(zip(vals[::2],vals[1::2])))
 if surface:geom=make_valid(geom).intersection(mask);surfaces[cid]=geom
 groups[cid].append(geom)
 objects.append({'svgId':e.get('id'),'courseId':cid,'surface':surface,'geometry':mapping(geom),'cellules':cells(geom,surface),'origine':[p.start.real,p.start.imag] if p is not None and not surface else None,'terminal':[p.end.real,p.end.imag] if p is not None and not surface else None})
geo={cid:unary_union(v) for cid,v in groups.items()}
coverage={};details=[]
for cid in sorted(ids):
 assigned={k for k,c in g['cells'].items() if any(v['courseId']==cid for v in c.get('fluvialCurrents',[]))};hits={k for o in objects if o['courseId']==cid for k in o['cellules']};coverage[cid]={'attribuees':sorted(assigned),'sansGeometrie':sorted(assigned-hits),'sansCourant':sorted(hits-assigned)}
 for k in assigned^hits:
  details.append({'courseId':cid,'cellule':k,'type':'sansGeometrie' if k in assigned else 'sansCourant','distancePx':geo[cid].distance(hexes[k]),'longueurPx':geo[cid].intersection(hexes[k]).length})
relations=[]
for c in g['fluvialConnections']:
 if c['fromCourseId'] not in ids and c['toCourseId'] not in ids:continue
 src=c['fromCourseId'];tgt=c['toCourseId'];p=curves[src]
 relations.append({**c,'gapTerminalPx':Point(p.end.real,p.end.imag).distance(geo[tgt]) if c['type']=='junction' else None,'gapGeometriesPx':geo[src].distance(geo[tgt]),'finAxeSourceCellules':pointcells(p.end),'courantSourcePresent':any(v['courseId']==src for v in g['cells'][c['fromCellKey']].get('fluvialCurrents',[])),'courantCiblePresent':any(v['courseId']==tgt for v in g['cells'][c['toCellKey']].get('fluvialCurrents',[]))})
for row in relations:
 if row['fromCourseId']=='panuco-b':
  row['distanceFinAxeSeulePx']=row['gapTerminalPx'];row['gapTerminalPx']=None;row['note']='Cours composé de deux surfaces et un axe : distance du seul terminal axial non pertinente ; contact du cours complet nul.'
mouths=[]
for v in g['fluvialMouths']:
 cid=v['courseId'];k=v['cellKey']
 if cid not in ids:continue
 mouths.append({**v,'courantPresent':any(x['courseId']==cid for x in g['cells'][k].get('fluvialCurrents',[])),'terminalDansCellule':k in pointcells(curves[cid].end),'politique':g['fluvialCourses'][cid]['terminalPolicy'],'geometriePresente':geo[cid].intersects(hexes[k])})
angles=[]
for cid,p in curves.items():
 if cid not in ids:continue
 totals=defaultdict(lambda:[0.,0.,0.]);line=sample(p,.1)
 for a,b in zip(line.coords,list(line.coords)[1:]):
  for i in tree.query(Point((a[0]+b[0])/2,(a[1]+b[1])/2),predicate='intersects'):
   v=totals[keys[int(i)]];v[0]+=b[0]-a[0];v[1]+=b[1]-a[1];v[2]+=math.dist(a,b)
 for k,(x,y,length) in totals.items():
  for v in g['cells'].get(k,{}).get('fluvialCurrents',[]):
   if v['courseId']!=cid:continue
   angle=math.degrees(math.atan2(y,x))%360;gap=abs((v['dirToDeg']-angle+180)%360-180)
   if gap>60:angles.append({'courseId':cid,'cellule':k,'directionExport':v['dirToDeg'],'angleAxialMoyen':angle,'ecartDeg':gap,'longueurPx':length})
assert all(v['courantPresent'] and v['geometriePresente'] for v in mouths);assert all(v['courantSourcePresent'] and v['courantCiblePresent'] for v in relations)
expected=copy.deepcopy(raw);expected['fluvialIdentityMigration']['svgSha256']=hashes['svg']
for k in removed:del expected['cells'][k]
for row in cleaned:assert expected['cells'][row['cellule']]['fluvialCurrents'][row['index']].pop('mouthCellKey')==row['ancienneValeur']
assert g==expected
interfaces=json.loads((base/'Audit-OCEAN/proposition-panuco-tamesi-san-pedro.json').read_text(encoding='utf-8'))['interfacesSurfaciques']
report={'interfacesSurfaciques':interfaces,'exportNonIntegre':True,'secteur':sorted(ids),'cellulesModifiees':changed,'cellulesVidesSupprimeesCopie':sorted(removed),'ancragesObsoletesNettoyesCopie':cleaned,'courantsHorsSecteurModifies':outside,'cellulesApresNettoyage':len(g['cells']),'courantsExport':sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values()),'couverture':coverage,'ecartsDetails':details,'embouchures':mouths,'relations':relations,'relationsAjoutees':[v for v in raw['fluvialConnections'] if v not in old['fluvialConnections']],'relationsRetirees':[v for v in old['fluvialConnections'] if v not in raw['fluvialConnections']],'directionsAExaminer':angles,'coupesCandidates':[],'coupesPreparees':[],'sourcesSha256':hashes}
s=sources['export'];(out/'export-nettoye.js').write_text(s[:s.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+s[s.rfind('}')+1:],encoding='utf-8',newline='\n');(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');(out/'geometries-revue.json').write_text(json.dumps(objects,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
assert all(sha(p)==hashes[k] for k,p in files.items());print(json.dumps({'vides':sorted(removed),'ancragesNettoyes':len(cleaned),'courants':report['courantsExport'],'cellules':len(g['cells']),'ecarts':details,'directions':angles,'raccords':relations},ensure_ascii=False))
