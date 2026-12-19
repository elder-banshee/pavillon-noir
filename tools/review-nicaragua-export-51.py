"""Revue locale Nicaragua : aucune intégration native, valeurs utilisateur conservées."""
from pathlib import Path
import json,gzip,copy,hashlib,math,xml.etree.ElementTree as ET
from collections import defaultdict
from svgpathtools import parse_path,Path as SvgPath
from shapely.geometry import Polygon,LineString,Point,mapping
from shapely import make_valid
from shapely.ops import unary_union
from shapely.strtree import STRtree
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Revue-export-Nicaragua-51';out.mkdir(exist_ok=True)
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1]);sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files={'natif':repo/'js/ocean-hex-grid.js','export':base/'ocean-hex-grid→Nicaragua.js','svg':base/'pavillon-noir-reference-fluviale.svg','zones':repo/'js/zones-data.js'}
sources={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};hashes={k:sha(p) for k,p in files.items()}
prior50=json.loads((base/'Audit-OCEAN/Integration-Mississippi-50/integration-50.json').read_text(encoding='utf-8'))
for k,key in [('natif','oceanSource'),('svg','svgSource'),('zones','zonesSource')]:assert hashes[k]==prior50['fichiersApresSha256'][key],'Source native changée depuis lot50'
proposal=json.loads((base/'Audit-OCEAN/proposition-nicaragua-san-juan-elargi.json').read_text(encoding='utf-8'));ids=set(proposal['secteur'])
archive=out/'avant-revue.json.gz'
if archive.exists():
 with gzip.open(archive,'rt',encoding='utf-8') as f:assert json.load(f)==sources
else:
 with gzip.open(archive,'wt',encoding='utf-8') as f:json.dump(sources,f,ensure_ascii=False)
old=load(sources['natif']);raw=load(sources['export']);g=copy.deepcopy(raw)
assert set(old['cells'])==set(raw['cells'])
changed=sorted(k for k in old['cells'] if old['cells'][k]!=raw['cells'][k])
for key in old:
 if key not in ['cells','fluvialCourses','fluvialMouths','fluvialConnections']:assert old[key]==raw[key],key
assert all(old['fluvialCourses'][cid]==raw['fluvialCourses'][cid] for cid in old['fluvialCourses'] if cid not in ids)
outside=[k for k in changed if [v for v in old['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]!=[v for v in raw['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]];assert not outside
for name in ['fluvialConnections','fluvialMouths']:
 def relevant(v):return v.get('courseId') in ids or v.get('fromCourseId') in ids or v.get('toCourseId') in ids
 assert [v for v in old[name] if not relevant(v)]==[v for v in raw[name] if not relevant(v)]
refs={v[k] for v in g['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in g['fluvialMouths']}
allowed={'q','r','x','y','xKnot','yKnot','speedKnot','dirToDeg','maxSpeedKnot','source','calme'}
def empty(c):return set(c)<=allowed and not any(c.get(k) for k in ['xKnot','yKnot','speedKnot','maxSpeedKnot']) and c.get('dirToDeg') is None and c.get('source') in [None,'calm']
removed={k:c for k,c in g['cells'].items() if empty(c) and k not in refs};assert set(removed)=={'94_55','94_60','95_64'}
for k in removed:del g['cells'][k]
cleaned=[];mouthrefs={(v['courseId'],v['cellKey']) for v in g['fluvialMouths']}
for k,c in g['cells'].items():
 for i,v in enumerate(c.get('fluvialCurrents',[])):
  if v['courseId'] in ids and 'mouthCellKey' in v and (v['courseId'],v['mouthCellKey']) not in mouthrefs:cleaned.append({'cellule':k,'index':i,'courseId':v['courseId'],'ancienneValeur':v.pop('mouthCellKey')})
diag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'));mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diag['bounds'].values()])
hexes={k:Polygon([(c['x']+g['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+g['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k,c in raw['cells'].items()};keys=list(hexes);tree=STRtree(list(hexes.values()))
def cells(geo,surface=False):return sorted(keys[int(i)] for i in tree.query(geo,predicate='intersects') if (geo.intersection(hexes[keys[int(i)]]).area if surface else geo.intersection(hexes[keys[int(i)]]).length)>1e-6)
def pointcells(z):return sorted(keys[int(i)] for i in tree.query(Point(z.real,z.imag),predicate='intersects'))
def sample(p,step=.05):
 pts=[]
 for seg in p:
  n=max(2,math.ceil(seg.length()/step));pts.extend((seg.point(j/n).real,seg.point(j/n).imag) for j in range(n))
 pts.append((p.end.real,p.end.imag));return LineString(pts)
objects=[];curves={};groups=defaultdict(list);surfaces={}
for e in ET.fromstring(sources['svg']).iter():
 cid=e.get('data-course-id')
 if cid not in ids:continue
 surface=e.get('data-navigation-geometry')=='surface';p=None
 if e.get('d'):
  p=parse_path(e.get('d'));geo=sample(p)
  if surface:geo=Polygon(geo.coords)
  else:curves[cid]=p
 else:
  vals=[float(v) for v in e.get('points').replace(',',' ').split()];geo=Polygon(list(zip(vals[::2],vals[1::2])))
 if surface:geo=make_valid(geo).intersection(mask);surfaces[cid]=geo
 groups[cid].append(geo)
 objects.append({'svgId':e.get('id'),'courseId':cid,'surface':surface,'geometry':mapping(geo),'cellules':cells(geo,surface),'origine':[p.start.real,p.start.imag] if p is not None and not surface else None,'terminal':[p.end.real,p.end.imag] if p is not None and not surface else None})
geo={cid:unary_union(v) for cid,v in groups.items()};coverage={}
for cid in sorted(ids):
 assigned={k for k,c in g['cells'].items() if any(v['courseId']==cid for v in c.get('fluvialCurrents',[]))};hits={k for o in objects if o['courseId']==cid for k in o['cellules']}
 coverage[cid]={'attribuees':sorted(assigned),'sansGeometrie':sorted(assigned-hits),'sansCourant':sorted(hits-assigned)}
ends=[]
for cid,p in curves.items():
 ends.append({'courseId':cid,'origineCellules':pointcells(p.start),'finCellules':pointcells(p.end),'finDansLac':surfaces['lac-nicaragua'].covers(Point(p.end.real,p.end.imag)),'finDansColorado':surfaces['colorado'].covers(Point(p.end.real,p.end.imag)),'origineDansColorado':surfaces['colorado'].covers(Point(p.start.real,p.start.imag))})
relations=[]
for c in g['fluvialConnections']:
 if c['fromCourseId'] not in ids and c['toCourseId'] not in ids:continue
 src=c['fromCourseId'];target=c['toCourseId'];entry={**c,'distanceGeometriesPx':geo[src].distance(geo[target]),'courantSourcePresent':any(v['courseId']==src for v in g['cells'][c['fromCellKey']].get('fluvialCurrents',[])),'courantCiblePresent':any(v['courseId']==target for v in g['cells'][c['toCellKey']].get('fluvialCurrents',[]))}
 if c['type']=='fork' and target in curves:entry['origineAxeCibleCellules']=pointcells(curves[target].start)
 if c['type']=='junction' and src in curves:entry['finAxeSourceCellules']=pointcells(curves[src].end)
 relations.append(entry)
mouths=[]
for v in g['fluvialMouths']:
 cid=v['courseId'];k=v['cellKey']
 if cid not in ids:continue
 mouths.append({**v,'courantPresent':any(x['courseId']==cid for x in g['cells'][k].get('fluvialCurrents',[])),'geometriePresente':geo[cid].intersects(hexes[k]),'terminalDansCellule':k in pointcells(curves[cid].end) if cid in curves else None,'politique':g['fluvialCourses'][cid]['terminalPolicy']})
angles=[]
for cid,p in curves.items():
 totals=defaultdict(lambda:[0.,0.,0.]);line=sample(p,.1)
 for a,b in zip(line.coords,list(line.coords)[1:]):
  for i in tree.query(Point((a[0]+b[0])/2,(a[1]+b[1])/2),predicate='intersects'):
   v=totals[keys[int(i)]];v[0]+=b[0]-a[0];v[1]+=b[1]-a[1];v[2]+=math.dist(a,b)
 for k,(x,y,length) in totals.items():
  for v in g['cells'].get(k,{}).get('fluvialCurrents',[]):
   if v['courseId']!=cid:continue
   angle=math.degrees(math.atan2(y,x))%360;gap=abs((v['dirToDeg']-angle+180)%360-180)
   if gap>60:angles.append({'courseId':cid,'cellule':k,'directionExport':v['dirToDeg'],'angleAxialMoyen':angle,'ecartDeg':gap,'longueurPx':length})
# Measure exact entry candidates, without applying any cut to the SVG or inventing currents.
cuts=[]
for cid in list(curves):
 target='lac-nicaragua' if cid.startswith('lac-nicaragua-bras-') else 'colorado' if cid in ['serapique','de-costaricha'] else None
 if not target:continue
 p=curves[cid];surf=surfaces[target]
 if not surf.covers(Point(p.end.real,p.end.imag)):continue
 entries=[]
 for index,seg in enumerate(p):
  n=max(2,math.ceil(seg.length()/.02));was=surf.covers(Point(seg.start.real,seg.start.imag))
  for j in range(1,n+1):
   t=j/n;z=seg.point(t);inside=surf.covers(Point(z.real,z.imag))
   if inside and not was:
    lo=(j-1)/n;hi=t
    for _ in range(42):
     mid=(lo+hi)/2;pt=seg.point(mid)
     if surf.covers(Point(pt.real,pt.imag)):hi=mid
     else:lo=mid
    entries.append((index,hi))
   was=inside
 if not entries:continue
 index,t=entries[-1];q=SvgPath(*list(p[:index]),p[index].cropped(0,t));z=q.end
 oldcells=set(cells(sample(p)));newcells=set(cells(sample(q)));lost=oldcells-newcells
 cuts.append({'courseId':cid,'svgId':cid+'--axe','surface':target+'--surface','dAvant':p.d(),'dApres':q.d(),'terminal':[z.real,z.imag],'cellulesEntree':pointcells(z),'longueurRetireePx':p.length()-q.length(),'cellulesPerdues':sorted(lost),'cellulesRenseigneesPerdues':sorted(lost&set(coverage[cid]['attribuees'])),'nombreEntreesSurface':len(entries)})
interface=surfaces['lac-nicaragua'].intersection(surfaces['colorado'])
report={'exportNonIntegre':True,'secteur':sorted(ids),'cellulesModifiees':changed,'cellulesVidesSupprimeesCopie':sorted(removed),'ancragesObsoletesNettoyesCopie':cleaned,'courantsHorsSecteurModifies':outside,'cellulesApresNettoyage':len(g['cells']),'courantsExport':sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values()),'couverture':coverage,'terminaux':ends,'embouchures':mouths,'relations':relations,'relationsAjoutees':[v for v in raw['fluvialConnections'] if v not in old['fluvialConnections']],'relationsRetirees':[v for v in old['fluvialConnections'] if v not in raw['fluvialConnections']],'directionsAExaminer':angles,'coupesCandidates':cuts,'coupesPreparees':[],'interfaceSurfaces':{'airePx2':interface.area,'longueurPx':interface.length,'cellules':cells(interface)},'sourcesSha256':hashes}
assert all(v['courantPresent'] and v['geometriePresente'] for v in mouths)
assert all(v['courantSourcePresent'] and v['courantCiblePresent'] for v in relations)
assert all(not v['cellulesRenseigneesPerdues'] for v in cuts if v['courseId']!='lac-nicaragua-bras-4')
# Verify the prepared copy differs only by empty cells and obsolete anchor fields.
expected=copy.deepcopy(raw)
for k in removed:del expected['cells'][k]
for row in cleaned:assert expected['cells'][row['cellule']]['fluvialCurrents'][row['index']].pop('mouthCellKey')==row['ancienneValeur']
assert g==expected
s=sources['export'];(out/'export-nettoye.js').write_text(s[:s.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+s[s.rfind('}')+1:],encoding='utf-8',newline='\n')
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');(out/'geometries-revue.json').write_text(json.dumps(objects,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
assert all(sha(p)==hashes[k] for k,p in files.items())
print(json.dumps({'cellules':len(g['cells']),'courants':report['courantsExport'],'vides':sorted(removed),'ancragesNettoyes':len(cleaned),'directions':angles,'coupes':[{k:v for k,v in c.items() if not k.startswith('dA')} for c in cuts]},ensure_ascii=False))
for cid,v in coverage.items():
 if v['sansGeometrie'] or v['sansCourant']:print(cid,v['sansGeometrie'],v['sansCourant'])
