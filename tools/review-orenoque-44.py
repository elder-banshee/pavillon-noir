"""Revue de l'export utilisateur, sans intégration des données physiques."""
from pathlib import Path
import json, gzip, math, hashlib, copy, sys, xml.etree.ElementTree as ET
from collections import defaultdict
from svgpathtools import parse_path, Path as SvgPath
from shapely.geometry import Polygon, LineString, Point
from shapely import make_valid
from shapely.ops import unary_union
from shapely.strtree import STRtree
from scipy.optimize import minimize_scalar

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
lot45='--lot45' in sys.argv
lot=45 if lot45 else 44
userpath=base/('pavillon-noir-reference-fluviale-corrections-01.svg' if lot45 else 'pavillon-noir-reference-fluviale-corrections.svg')
out=base/f'Audit-OCEAN/Revue-export-Orenoque-{lot}';out.mkdir(exist_ok=True)
def load(p):
 s=p.read_text(encoding='utf-8-sig');return json.loads(s[s.index('{'):s.rfind('}')+1])
grid=load(base/'ocean-hex-grid→Orenoque.js.js');native=load(repo/'js/ocean-hex-grid.js')
diag=load(base/'diagnostic-reseau-courant.json')
ids=set(load(base/'Audit-OCEAN/proposition-orenoque-elargi.json')['identites'])
principal=ET.parse(base/'pavillon-noir-reference-fluviale.svg').getroot()
user=ET.parse(userpath).getroot()
with gzip.open(base/'Audit-OCEAN/Revision-Orenoque-43/avant-revision.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
olduser=ET.fromstring(archive['correctionsSource'])
um={e.get('id'):e for e in user.iter() if e.get('id')};om={e.get('id'):e for e in olduser.iter() if e.get('id')}
scale=1 if lot45 else 8192/8500;offset=(5320-5320*scale)/2
if lot45:
 assert [float(v) for v in user.get('viewBox').split()]==[0,0,8500,5320]
 assert not any(e.get('transform') for e in user.iter()),'Transformation utilisateur à examiner.'
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diag['bounds'].values()])
hexes={k:Polygon([(c['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k,c in grid['cells'].items()}
keys=list(hexes);tree=STRtree(list(hexes.values()))
def hits(g,area=False):
 return sorted(keys[int(i)] for i in tree.query(g,predicate='intersects') if (g.intersection(hexes[keys[int(i)]]).area if area else g.intersection(hexes[keys[int(i)]]).length)>1e-6)
def line(p,step=.25):
 z=[]
 for seg in p:
  n=max(2,math.ceil(seg.length()/step));z.extend(seg.point(j/n) for j in range(n))
 z.append(p.end);return LineString([(v.real,v.imag) for v in z])
def geometry(e,normalize=False):
 if e.get('d'):
  p=parse_path(e.get('d'))
  if normalize:p=p.scaled(1/scale,origin=0).translated(-offset/scale*1j)
  return p,line(p)
 nums=[float(x) for x in e.get('points').replace(',',' ').split()];pts=list(zip(nums[::2],nums[1::2]))
 if normalize:pts=[(x/scale,(y-offset)/scale) for x,y in pts]
 return None,make_valid(Polygon(pts))
objects=[];changes=[];curves={};groups=defaultdict(list);surfaces={}
for e in principal.iter():
 cid=e.get('data-course-id')
 if not cid:continue
 key=e.get('id');surface=e.get('data-navigation-geometry')=='surface';p,g=geometry(e)
 ukey='san-juan-monagas--axe_1_' if key=='san-juan-monagas--axe' else key
 if cid in ids and ukey in um:
  up,ug=geometry(um[ukey],True)
  old=om.get(key)
  if old is not None:
   _,og=geometry(old)
   # Rounded export coordinates normally differ by less than 0.6 px.
   distance=ug.hausdorff_distance(og)
  else:distance=None
  if distance is None or distance>(1e-8 if lot45 else .6):
   changes.append({'svgId':key,'sourceId':ukey,'ecartRevisionPx':distance,'ecartPrincipalPx':ug.hausdorff_distance(g)})
   p,g=up,ug
 if surface:
  g=g.intersection(mask);surfaces[key]=(cid,g)
 else:curves[key]=(cid,p)
 groups[cid].append(g);objects.append({'svgId':key,'courseId':cid,'surface':surface,'geom':g,'curve':p,'attrs':dict(e.attrib)})
actual={cid:unary_union(gs) for cid,gs in groups.items()}
assigned={cid:{k for k,c in grid['cells'].items() if any(v.get('courseId')==cid for v in c.get('fluvialCurrents',[]))} for cid in ids}
accepted={'bariquicometo':{'110_132','113_142'},'capuri':{'110_141','111_140'},'coyrama':{'102_149'},'maryowapaneko':{'104_150'}}
coverage={}
for cid in sorted(ids):
 touched=set(k for o in objects if o['courseId']==cid for k in hits(o['geom'],o['surface']))
 coverage[cid]={'attribuees':sorted(assigned[cid]),'traversees':sorted(touched),'sansGeometrie':[{'cellule':k,'distancePx':actual[cid].distance(hexes[k]),'accepteeUtilisateur':k in accepted.get(cid,set())} for k in sorted(assigned[cid]-touched)],'sansCourant':sorted(touched-assigned[cid])}

# Identify exact curve entries into complementary surfaces, without altering the source.
cuts=[]
for o in objects:
 if o['surface'] or o['courseId'] not in ids:continue
 cid=o['courseId'];p=o['curve'];end=Point(p.end.real,p.end.imag)
 candidates=[(key,g) for key,(target,g) in surfaces.items() if key in ['orenoque--surface-amont','orenoque--surface-aval','orenoque--surface','bariquicometo--surface'] and (target==cid or any(c['fromCourseId']==cid and c['toCourseId']==target for c in grid['fluvialConnections'])) and g.covers(end)]
 for sk,g in candidates:
  if g.covers(Point(p.start.real,p.start.imag)):continue
  # Last entry ensures no earlier navigable stretch outside the surface is lost.
  last=None
  for i,seg in enumerate(p):
   n=max(2,math.ceil(seg.length()/.05));prev=g.covers(Point(seg.start.real,seg.start.imag))
   for j in range(1,n+1):
    t=j/n;z=seg.point(t);inside=g.covers(Point(z.real,z.imag))
    if inside and not prev:
     lo=(j-1)/n;hi=t
     for _ in range(45):
      mid=(lo+hi)/2;z=seg.point(mid)
      if g.covers(Point(z.real,z.imag)):hi=mid
      else:lo=mid
     last=(i,hi)
    prev=inside
  if last:
   i,t=last;q=SvgPath(*list(p[:i]),p[i].cropped(0,t)) if t>1e-12 else SvgPath(*p[:i])
   removed=p.length()-q.length();cells=hits(line(p).difference(line(q)))
   cuts.append({'svgId':o['svgId'],'surface':sk,'longueurRetireePx':removed,'terminal':[q.end.real,q.end.imag],'cellulesTerminal':[keys[int(j)] for j in tree.query(Point(q.end.real,q.end.imag),predicate='intersects')],'cellulesRetirees':cells,'cellulesSansCourantRetirees':sorted(set(cells)-assigned[cid]),'dPropose':q.d()})

def nearest(cid,z):
 pt=Point(z.real,z.imag);return actual[cid].distance(pt)
links=[]
for c in grid['fluvialConnections']:
 if c['fromCourseId'] not in ids and c['toCourseId'] not in ids:continue
 source=c['toCourseId'] if c['type']=='fork' else c['fromCourseId'];target=c['fromCourseId'] if c['type']=='fork' else c['toCourseId'];side='start' if c['type']=='fork' else 'end'
 candidates=[(key,p) for key,(cid,p) in curves.items() if cid==source]
 points=[]
 for key,p in candidates:
  z=p.start if side=='start' else p.end
  points.append({'svgId':key,'point':[z.real,z.imag],'cellulesTerminal':[keys[int(i)] for i in tree.query(Point(z.real,z.imag),predicate='intersects')],'distanceCiblePx':nearest(target,z)})
 links.append({'declaration':c,'extremite':side,'candidats':points,'courantSourcePresent':any(v.get('courseId')==c['fromCourseId'] for v in grid['cells'].get(c['fromCellKey'],{}).get('fluvialCurrents',[])),'courantCiblePresent':any(v.get('courseId')==c['toCourseId'] for v in grid['cells'].get(c['toCellKey'],{}).get('fluvialCurrents',[]))})
mouths=[]
for m in grid['fluvialMouths']:
 if m['courseId'] not in ids:continue
 cid=m['courseId'];h=hexes.get(m['cellKey']);mouths.append({'declaration':m,'courantPresent':m['cellKey'] in assigned[cid],'surfaceAirePx2':sum(g.intersection(h).area for sc,g in surfaces.values() if sc==cid),'terminaux':[{'svgId':key,'dansCellule':h.covers(Point(p.end.real,p.end.imag)),'distancePx':h.distance(Point(p.end.real,p.end.imag))} for key,(sc,p) in curves.items() if sc==cid]})
changed=[k for k in set(native['cells'])|set(grid['cells']) if native['cells'].get(k)!=grid['cells'].get(k)]
outside=[]
for k in changed:
 a=copy.deepcopy(native['cells'].get(k));b=copy.deepcopy(grid['cells'].get(k))
 if a is None or b is None:outside.append(k);continue
 for c in [a,b]:c['fluvialCurrents']=[v for v in c.get('fluvialCurrents',[]) if v.get('courseId') not in ids]
 if a!=b:outside.append(k)
report={'normalisation':{'scale':scale,'offsetY':offset,'raison':('Repère utilisateur restauré 8500 × 5320, sans transformation.' if lot45 else 'Repère export 8192, fond source 8500 ; inverse du changement global, sans modifier le SVG principal.')},'integrationEffectuee':False,'geometriesRevisees':changes,'couverture':coverage,'coupesCandidates':cuts,'embouchures':mouths,'raccords':links,'cellulesModifiees':sorted(changed),'cellulesAvecAutresModifications':sorted(outside),'registresHorsSecteurModifies':[cid for cid in set(native['fluvialCourses'])|set(grid['fluvialCourses']) if cid not in ids and native['fluvialCourses'].get(cid)!=grid['fluvialCourses'].get(cid)],'registresSecteurModifies':[cid for cid in ids if native['fluvialCourses'].get(cid)!=grid['fluvialCourses'].get(cid)],'mouthCellKeyResiduels':[{'cellule':k,'courseId':v['courseId'],'mouthCellKey':v['mouthCellKey']} for k,c in grid['cells'].items() for v in c.get('fluvialCurrents',[]) if v.get('courseId') in ids and 'mouthCellKey' in v],'sourcesSha256':{str(p.relative_to(repo.parent)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [base/'ocean-hex-grid→Orenoque.js.js',userpath,base/'pavillon-noir-reference-fluviale.svg',repo/'js/ocean-hex-grid.js']}}
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:report[k] for k in ['geometriesRevisees','cellulesAvecAutresModifications','registresHorsSecteurModifies']},ensure_ascii=False))
for cid,c in coverage.items():
 if c['sansGeometrie'] or c['sansCourant']:print(cid,'SANS GEOM',c['sansGeometrie'],'SANS COURANT',c['sansCourant'])
print('COUPES',json.dumps([{k:v for k,v in c.items() if k!='dPropose'} for c in cuts],ensure_ascii=False))

# A review candidate only: physical grid and principal SVG remain untouched.
selected=[c for c in cuts if c['cellulesSansCourantRetirees']]
for c in selected:
 o=next(o for o in objects if o['svgId']==c['svgId']);o['curve']=parse_path(c['dPropose']);o['geom']=line(o['curve'])
post={}
for cid in sorted(ids):
 touched=set(k for o in objects if o['courseId']==cid for k in hits(o['geom'],o['surface']))
 post[cid]={'sansGeometrie':sorted(assigned[cid]-touched),'sansCourant':sorted(touched-assigned[cid])}
report['coupesPreparees']=[c['svgId'] for c in selected];report['couvertureApresCoupes']=post
interfaces=[]
for c in grid['fluvialConnections']:
 a,b=c['fromCourseId'],c['toCourseId']
 if a not in ids and b not in ids:continue
 sa=unary_union([g for cid,g in surfaces.values() if cid==a]);sb=unary_union([g for cid,g in surfaces.values() if cid==b])
 if not sa.is_empty and not sb.is_empty:
  inter=sa.intersection(sb);interfaces.append({'declaration':c,'aireInterfacePx2':inter.area,'longueurInterfacePx':inter.length,'aireDansCellulesDeclarees':{k:inter.intersection(hexes[k]).area for k in {c['fromCellKey'],c['toCellKey']}}})
report['interfacesSurfaciques']=interfaces
angles=[];checked_angles=[]
for o in objects:
 if o['surface'] or o['courseId'] not in ids:continue
 cid=o['courseId'];p=o['curve'];sums=defaultdict(lambda:[0.,0.,0.])
 for seg in p:
  n=max(2,math.ceil(seg.length()/.25))
  for j in range(n):
   a,b=seg.point(j/n),seg.point((j+1)/n);z=(a+b)/2
   for idx in tree.query(Point(z.real,z.imag),predicate='intersects'):
    k=keys[int(idx)]
    if k not in assigned[cid]:continue
    v=sums[k];v[0]+=b.real-a.real;v[1]+=b.imag-a.imag;v[2]+=abs(b-a)
 for k,(x,y,w) in sums.items():
  if math.hypot(x,y)<1e-6:continue
  angle=math.degrees(math.atan2(y,x))%360;v=next(v for v in grid['cells'][k]['fluvialCurrents'] if v.get('courseId')==cid)
  gap=abs((v['dirToDeg']-angle+180)%360-180)
  row={'courseId':cid,'cellule':k,'directionExport':v['dirToDeg'],'angleAxialMoyen':angle,'ecartDeg':gap,'longueurAnalyseePx':w}
  checked_angles.append(row)
  if gap>60:angles.append(row)
report['directionsAExaminer']=angles
report['directionsControlees']=checked_angles
# Natures removed together with the last sector current are local edits, not regressions.
report['modificationsCourantsHorsSecteur']=[]
for k in changed:
 a=[v for v in native['cells'].get(k,{}).get('fluvialCurrents',[]) if v.get('courseId') not in ids]
 b=[v for v in grid['cells'].get(k,{}).get('fluvialCurrents',[]) if v.get('courseId') not in ids]
 if a!=b:report['modificationsCourantsHorsSecteur'].append(k)
report['autresProprietesGlobalesModifiees']=[k for k in set(native)|set(grid) if k not in ['cells','fluvialCourses','fluvialConnections','fluvialMouths','fluvialIdentityMigration'] and native.get(k)!=grid.get(k)]
report['connexionsHorsSecteurIdentiques']=[c for c in native['fluvialConnections'] if c['fromCourseId'] not in ids and c['toCourseId'] not in ids]==[c for c in grid['fluvialConnections'] if c['fromCourseId'] not in ids and c['toCourseId'] not in ids]
report['embouchuresHorsSecteurIdentiques']=[c for c in native['fluvialMouths'] if c['courseId'] not in ids]==[c for c in grid['fluvialMouths'] if c['courseId'] not in ids]
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
from shapely.geometry import mapping
(out/'geometries-revue.json').write_text(json.dumps([{'svgId':o['svgId'],'courseId':o['courseId'],'surface':o['surface'],'geometry':mapping(o['geom']),'terminal':[o['curve'].end.real,o['curve'].end.imag] if o['curve'] is not None else None,'origine':[o['curve'].start.real,o['curve'].start.imag] if o['curve'] is not None else None} for o in objects if o['courseId'] in ids],ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
assert all(hashlib.sha256((repo.parent/p).read_bytes()).hexdigest()==v for p,v in report['sourcesSha256'].items())
print('POST COUPES',json.dumps(post,ensure_ascii=False));print('ANGLES',json.dumps(angles,ensure_ascii=False));print('INTERFACES',json.dumps(interfaces,ensure_ascii=False))

# Preserve the exact inputs used for this review; never overwrite a prior capture.
snapshot=out/'sources-revue.json.gz'
if not snapshot.exists():
 with gzip.open(snapshot,'wt',encoding='utf-8') as f:json.dump({p:(repo.parent/p).read_text(encoding='utf-8-sig') for p in report['sourcesSha256']},f,ensure_ascii=False)
for row in report['raccords']:
 c=row['declaration'];target=c['fromCourseId'] if c['type']=='fork' else c['toCourseId']
 for point in row['candidats']:
  z=complex(*point['point']);best=actual[target].distance(Point(z.real,z.imag))
  for _,(cid,p) in curves.items():
   if cid!=target:continue
   for seg in p:
    if min(abs(seg.start-z),abs(seg.end-z))>seg.length()+best:continue
    opt=minimize_scalar(lambda t:abs(seg.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
    best=min(best,abs(seg.point(opt.x)-z),abs(seg.start-z),abs(seg.end-z))
  point['distanceCibleExactePx']=best
for row in report['interfacesSurfaciques']:
 c=row['declaration'];sa=unary_union([g for cid,g in surfaces.values() if cid==c['fromCourseId']]);sb=unary_union([g for cid,g in surfaces.values() if cid==c['toCourseId']]);inter=sa.intersection(sb)
 row['longueurDansCellulesDeclarees']={k:inter.intersection(hexes[k]).length for k in {c['fromCellKey'],c['toCellKey']}}
report['terminauxDeBordApresCoupe']=[]
for cid,key in [('orenoque-b','102_147'),('maryowapaneko','101_149')]:
 report['terminauxDeBordApresCoupe'].append({'courseId':cid,'cellule':key,'longueurResiduellePx':sum(o['geom'].intersection(hexes[key]).length for o in objects if o['courseId']==cid and not o['surface']),'interpretation':'Très court tronçon avant entrée effective dans la surface ; ne pas déplacer la géométrie ni créer automatiquement un courant.'})
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
