"""Masque utilisateur, retrait des cellules natives vides et revue non intégrée."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json,gzip,hashlib,copy,re,subprocess,math,xml.etree.ElementTree as ET
from collections import defaultdict
from svgpathtools import parse_path
from shapely.geometry import Polygon,LineString,Point,mapping
from shapely import make_valid
from shapely.ops import unary_union
from shapely.strtree import STRtree

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revue-export-Madalena-47';out.mkdir(exist_ok=True)
proofpath=out/'masque-nettoyage-47.json'
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
files={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','zonesSource':repo/'js/zones-data.js','exportSource':base/'ocean-hex-grid→Magdalena.js'}
allowed={'q','r','x','y','xKnot','yKnot','speedKnot','dirToDeg','maxSpeedKnot','source','calme'}
def empty(c):
 return set(c)<=allowed and not any(c.get(k) for k in ['xKnot','yKnot','speedKnot','maxSpeedKnot']) and c.get('dirToDeg') is None and c.get('source') in [None,'calm']
def refs(g):
 return {v[k] for v in g['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in g['fluvialMouths']}

if not proofpath.exists():
 source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};native=load(source['oceanSource'])
 olddiag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
 script="let fs=require('fs'),vm=require('vm'),c={};vm.createContext(c);vm.runInContext(fs.readFileSync('js/zones-data.js','utf8')+';this.b=ZONES_OCEAN_BOUNDS',c);process.stdout.write(JSON.stringify(c.b));"
 bounds=json.loads(subprocess.check_output(['node','-e',script],cwd=repo,encoding='utf-8'))
 changed=[key for key in bounds if bounds[key]!=olddiag['bounds'][key]];assert changed==['ocean-bounds-atlantique']
 geom=lambda b:unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in b.values()])
 delta=geom(bounds).symmetric_difference(geom(olddiag['bounds']));assert delta.bounds==(4740.,4572.,5560.,5030.)
 protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
 svg=source['svgSource'];updates={}
 for key in changed:
  z=bounds[key]['zone'];d=' '.join(' '.join(('M' if i==0 else 'L')+str(p[0])+','+str(p[1]) for i,p in enumerate(r))+' Z' for r in [z['exterior']]+z.get('holes',[]))
  def patch(m):return re.sub(r'(?<=\s)d="[^"]*"',lambda _:'d='+quoteattr(d),m.group(),count=1)
  svg,n=re.subn(r'<path\b[^>]*\sid="'+re.escape(key)+r'"[^>]*>',patch,svg);assert n==1;updates[key]={'d':d}
 old={e.get('id'):e for e in ET.fromstring(source['svgSource']).iter() if e.get('id')};new={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')}
 assert set(old)==set(new)
 for key,e in old.items():assert new[key].attrib=={**e.attrib,**updates.get(key,{})},key
 for layer in ['fond-jaillot','reseau-fluvial','connexions-a-declarer']:
  pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,source['svgSource'],re.S)[0]
 removed={k:c for k,c in native['cells'].items() if empty(c) and k not in refs(native)};assert len(removed)==7
 for key in removed:del native['cells'][key]
 native['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
 text=source['oceanSource'];text=text[:text.index('{')]+json.dumps(native,ensure_ascii=False,separators=(',',':'))+text[text.rfind('}')+1:]
 with gzip.open(out/'avant-synchronisation.json.gz','wt',encoding='utf-8') as f:json.dump({**source,'diagnosticSource':olddiag,'auditSource':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
 proof={'date':'2026-12-18','masqueAvant':olddiag['bounds'],'masqueApres':bounds,'deltaEmprise':list(delta.bounds),'deltaAirePx2':delta.area,'svgUpdates':updates,'cellulesNativesSupprimees':removed,'sourcesSVGProtegees':protected,'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},'exportNonIntegre':True,'courantsNatifsInchanges':1612,'cellulesNativesApres':len(native['cells'])}
 files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(text,encoding='utf-8',newline='\n')
 for key in ['zonesSource','exportSource']:assert sha(files[key].read_bytes())==proof['fichiersAvantSha256'][key]
 assert all(sha((base/name).read_bytes())==value for name,value in protected.items())
 proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
 proofpath.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
else:
 proof=json.loads(proofpath.read_text(encoding='utf-8'))
 assert all(sha(files[key].read_bytes())==value for key,value in proof['fichiersApresSha256'].items()),'Sources modifiées depuis47.'
 with gzip.open(out/'avant-synchronisation.json.gz','rt',encoding='utf-8') as f:source=json.load(f)
 bounds=proof['masqueApres']

before=load(source['oceanSource']);export=load(source['exportSource']);grid=copy.deepcopy(export)
ids=set(json.loads((base/'Audit-OCEAN/proposition-madalena-elargie.json').read_text(encoding='utf-8'))['identites'])
removed_export={k:c for k,c in grid['cells'].items() if empty(c) and k not in refs(grid)};assert len(removed_export)==20
for key in removed_export:del grid['cells'][key]
grid['fluvialIdentityMigration']['svgSha256']=proof['fichiersApresSha256']['svgSource']
candidate=source['exportSource'];candidate=candidate[:candidate.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+candidate[candidate.rfind('}')+1:]
(out/'ocean-hex-grid-Magdalena-nettoye-lot-47.js').write_text(candidate,encoding='utf-8',newline='\n')
changed=[k for k in before['cells'] if before['cells'][k]!=export['cells'].get(k)]
outside=[k for k in changed if [v for v in before['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]!=[v for v in export['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]]
assert not outside
assert all(export[k]==before[k] for k in export if k not in ['cells','fluvialCourses','fluvialConnections'])
assert all(export['fluvialCourses'][cid]==before['fluvialCourses'][cid] for cid in export['fluvialCourses'] if cid not in ids)
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in bounds.values()])
keys=list(grid['cells']);hexes=[Polygon([(grid['cells'][k]['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),grid['cells'][k]['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k in keys];tree=STRtree(hexes)
objects=[];curves={};groups=defaultdict(list)
for e in ET.parse(files['svgSource']).getroot().iter():
 cid=e.get('data-course-id')
 if cid not in ids:continue
 surface=e.get('data-navigation-geometry')=='surface';p=None
 if e.get('d'):
  p=parse_path(e.get('d'));pts=[]
  for seg in p:
   n=max(2,math.ceil(seg.length()/.1));pts.extend((seg.point(j/n).real,seg.point(j/n).imag) for j in range(n))
  pts.append((p.end.real,p.end.imag));g=Polygon(pts) if surface else LineString(pts)
 else:
  nums=[float(x) for x in e.get('points').replace(',',' ').split()];g=Polygon(list(zip(nums[::2],nums[1::2])))
 if surface:g=make_valid(g).intersection(mask)
 else:curves[e.get('id')]=(cid,p)
 groups[cid].append(g);hits=[keys[int(i)] for i in tree.query(g,predicate='intersects') if (g.intersection(hexes[int(i)]).area if surface else g.intersection(hexes[int(i)]).length)>1e-6]
 objects.append({'svgId':e.get('id'),'courseId':cid,'surface':surface,'geometry':mapping(g),'cellules':hits,'terminal':[p.end.real,p.end.imag] if p is not None and not surface else None,'origine':[p.start.real,p.start.imag] if p is not None and not surface else None})
coverage={}
for cid in sorted(ids):
 assigned={k for k,c in grid['cells'].items() if any(v['courseId']==cid for v in c.get('fluvialCurrents',[]))};hits={k for o in objects if o['courseId']==cid for k in o['cellules']}
 coverage[cid]={'attribuees':sorted(assigned),'traversees':sorted(hits),'sansGeometrie':sorted(assigned-hits),'sansCourant':sorted(hits-assigned)}
angles=[]
for key,(cid,p) in curves.items():
 totals=defaultdict(lambda:[0.,0.,0.])
 for seg in p:
  n=max(2,math.ceil(seg.length()/.15))
  for j in range(n):
   a,b=seg.point(j/n),seg.point((j+1)/n);z=(a+b)/2
   for idx in tree.query(Point(z.real,z.imag),predicate='intersects'):
    k=keys[int(idx)]
    if k not in coverage[cid]['attribuees']:continue
    v=totals[k];v[0]+=b.real-a.real;v[1]+=b.imag-a.imag;v[2]+=abs(b-a)
 for k,(x,y,w) in totals.items():
  angle=math.degrees(math.atan2(y,x))%360;v=next(v for v in grid['cells'][k]['fluvialCurrents'] if v['courseId']==cid);gap=abs((v['dirToDeg']-angle+180)%360-180)
  if gap>60:angles.append({'courseId':cid,'cellule':k,'directionExport':v['dirToDeg'],'angleAxialMoyen':angle,'ecartDeg':gap,'longueurPx':w})
report={'exportNonIntegre':True,'cellulesModifieesUtilisateur':changed,'cellulesVidesExportSupprimees':removed_export,'cellulesDejaNettoyeesDuNatif':sorted(proof['cellulesNativesSupprimees']),'cellulesVidesSupplementairesExport':sorted(set(removed_export)-set(proof['cellulesNativesSupprimees'])),'cellulesExportApresNettoyage':len(grid['cells']),'courantsExport':sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values()),'courantsHorsSecteurModifies':outside,'couverture':coverage,'directionsAExaminer':angles,'relationsAjoutees':[v for v in export['fluvialConnections'] if v not in before['fluvialConnections']],'relationsRetirees':[v for v in before['fluvialConnections'] if v not in export['fluvialConnections']],'cellulesFluvialesSansCourant':[k for k,c in grid['cells'].items() if k in changed and c.get('natureNav')=='fluviale' and not c.get('fluvialCurrents')],'secteur':sorted(ids),'sourcesSha256':{str(p.relative_to(repo.parent)):sha(p.read_bytes()) for p in files.values()}}
oldmask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in proof['masqueAvant'].values()])
effects=[]
for obj in objects:
 if obj['surface']:continue
 from shapely.geometry import shape
 geo=shape(obj['geometry']);old_length=geo.difference(oldmask).length;outside_geom=geo.difference(mask)
 if abs(outside_geom.length-old_length)<.01:continue
 parts=[outside_geom] if outside_geom.geom_type=='LineString' else list(outside_geom.geoms)
 effects.append({'svgId':obj['svgId'],'horsMasqueAvantPx':old_length,'horsMasqueApresPx':outside_geom.length,
  'cellulesHorsMasque':sorted(keys[int(i)] for i in tree.query(outside_geom,predicate='intersects') if outside_geom.intersection(hexes[int(i)]).length>1e-6),
  'ecartMaximalApproxPx':max((mask.distance(Point(x,y)) for part in parts if hasattr(part,'coords') for x,y in part.coords),default=0)})
report['effetsMasqueSurAxes']=effects
(out/'revue-export.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
(out/'geometries-revue.json').write_text(json.dumps(objects,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:report[k] for k in ['courantsExport','cellulesExportApresNettoyage','cellulesVidesSupplementairesExport','directionsAExaminer','cellulesFluvialesSansCourant']},ensure_ascii=False))
for cid,c in coverage.items():
 if c['sansGeometrie'] or c['sansCourant']:print(cid,c['sansGeometrie'],c['sansCourant'])
