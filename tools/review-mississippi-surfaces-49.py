"""Prépare des réattributions démontrées et coupes, sans toucher au natif."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json,gzip,hashlib,copy,re,math,xml.etree.ElementTree as ET
from collections import defaultdict
from svgpathtools import parse_path,Path as SvgPath
from shapely.geometry import Polygon,Point,LineString,mapping
from shapely import make_valid
from shapely.ops import unary_union
from shapely.strtree import STRtree

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revue-surfaces-Mississippi-49';out.mkdir(exist_ok=True)
files={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg','zonesSource':repo/'js/zones-data.js'}
sha=lambda b:hashlib.sha256(b).hexdigest()
hashes={key:sha(p.read_bytes()) for key,p in files.items()}
source={key:p.read_text(encoding='utf-8-sig') for key,p in files.items()}
if not (out/'avant-revue.json.gz').exists():
 with gzip.open(out/'avant-revue.json.gz','wt',encoding='utf-8') as f:json.dump(source,f,ensure_ascii=False)
else:
 with gzip.open(out/'avant-revue.json.gz','rt',encoding='utf-8') as f:assert json.load(f)==source,'Sources modifiées depuis cette revue.'
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
grid=load(source['oceanSource']);before=copy.deepcopy(grid)
diag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(sha((repo.parent/name).read_bytes())==value for name,value in audit['sourcesSha256'].items())
ids={'mississippi','mississippi-b','ochio','ochio-b','ouachita','sablomuere','sablomuere-b','sablomuere-c'}
root=ET.fromstring(source['svgSource']);mp={e.get('id'):e for e in root.iter() if e.get('id')}
user=ET.fromstring(source['correctionsSource']);um={e.get('id'):e for e in user.iter() if e.get('id')}
assert user.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in user.iter())
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diag['bounds'].values()])
hexes={k:Polygon([(c['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)]) for k,c in grid['cells'].items()}
keys=list(hexes);tree=STRtree(list(hexes.values()))
def cells(g,area=False):
 return sorted(keys[int(i)] for i in tree.query(g,predicate='intersects') if (g.intersection(hexes[keys[int(i)]]).area if area else g.intersection(hexes[keys[int(i)]]).length)>1e-6)
def pointcells(z):return sorted(keys[int(i)] for i in tree.query(Point(z.real,z.imag),predicate='intersects'))
def sampled(p,step=.1):
 pts=[]
 for seg in p:
  n=max(2,math.ceil(seg.length()/step));pts.extend((seg.point(j/n).real,seg.point(j/n).imag) for j in range(n))
 pts.append((p.end.real,p.end.imag));return LineString(pts)
newattrs={};newgeometry={}
for key,cid,branch in [('mississippi--surface-2','mississippi','main'),('mississippi-b--surface','mississippi-b','b')]:
 assert key not in mp and um[key].tag.endswith('}polygon')
 vals=[float(v) for v in um[key].get('points').replace(',',' ').split()];poly=Polygon(list(zip(vals[::2],vals[1::2])))
 assert poly.is_valid and poly.area>0 and abs(poly.area-poly.intersection(mask).area)<1e-6
 attrs={'id':key,'points':um[key].get('points'),'data-course-id':cid,'data-watercourse-id':'mississippi','data-river-name':'Mississippi','data-feature-name':'Mississippi — largeur' if cid=='mississippi' else 'Mississippi B — largeur','data-branch':branch,'data-navigation-geometry':'surface','data-feature-type':'surface-fluviale','data-status':'identifie','data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer','data-user-revision-source':key,'fill':'#7a39a4','fill-opacity':'0.18','stroke':'#7a39a4','stroke-width':'2.5'}
 mp[key]=ET.Element('{http://www.w3.org/2000/svg}polygon',attrs);newattrs[key]=attrs;newgeometry[key]={'aireBrutePx2':poly.area,'aireUtilisablePx2':poly.intersection(mask).area,'sommets':len(vals)//2}
curves={};surfaces={};geoms={}
for key,e in mp.items():
 cid=e.get('data-course-id')
 if cid not in ids:continue
 surface=e.get('data-navigation-geometry')=='surface'
 if e.get('d'):
  p=parse_path(e.get('d'));g=sampled(p)
  if surface:g=Polygon(g.coords)
  else:curves[key]=p
 else:
  vals=[float(v) for v in e.get('points').replace(',',' ').split()];g=Polygon(list(zip(vals[::2],vals[1::2])))
 if surface:g=make_valid(g).intersection(mask);surfaces[key]=g
 geoms[key]=g
actual=lambda cid:unary_union([g for key,g in geoms.items() if mp[key].get('data-course-id')==cid])
old_missing={v['cellule'] for v in audit['conflits'] if v['courseId']=='mississippi' and v['type']=='cellule_du_cours_sans_geometrie_correspondante'}
legitimate=sorted(k for k in old_missing if actual('mississippi').intersection(hexes[k]).area>1e-6)
transfers=[]
for key,c in grid['cells'].items():
 currents=c.get('fluvialCurrents',[])
 for i,v in enumerate(currents):
  if v['courseId']!='mississippi' or key not in old_missing:continue
  if actual('mississippi').intersects(hexes[key]) and (actual('mississippi').intersection(hexes[key]).area>1e-6 or actual('mississippi').intersection(hexes[key]).length>1e-6):continue
  # A single alternative in the same explicitly known family, no duplicate merge.
  candidates=[cid for cid in ids-{'mississippi'} if actual(cid).intersection(hexes[key]).area>1e-6 or actual(cid).intersection(hexes[key]).length>1e-6]
  if candidates!=['mississippi-b'] and set(candidates)!={'mississippi-b'}:continue
  assert not any(w['courseId']=='mississippi-b' for w in currents)
  old=copy.deepcopy(v);v['courseId']='mississippi-b'
  assert {k:w for k,w in v.items() if k!='courseId'}=={k:w for k,w in old.items() if k!='courseId'}
  transfers.append({'cellule':key,'index':i,'avant':old,'apres':copy.deepcopy(v),'aireSurfaceCiblePx2':surfaces['mississippi-b--surface'].intersection(hexes[key]).area,'longueurAxeCiblePx':sampled(curves['mississippi-b--axe']).intersection(hexes[key]).length})
assert {v['cellule'] for v in transfers}=={'7_23','8_23','9_21','9_22'}
cleaned=[];registered_mouths={(m['courseId'],m['cellKey']) for m in grid['fluvialMouths']}
for key,c in grid['cells'].items():
 for i,v in enumerate(c.get('fluvialCurrents',[])):
  if v['courseId'] in ids and 'mouthCellKey' in v and (v['courseId'],v['mouthCellKey']) not in registered_mouths:
   cleaned.append({'cellule':key,'index':i,'courseId':v['courseId'],'ancienneValeur':v.pop('mouthCellKey')})
assert len(cleaned)==113
updates={};removals={};cuts=[];rejected=[]
for c in grid['fluvialConnections']:
 if c['type']!='junction' or c['toCourseId']!='mississippi' or c['fromCourseId'] not in ids:continue
 key=c['fromCourseId']+'--axe';p=curves[key];target=surfaces['mississippi--surface-2']
 if not target.covers(Point(p.end.real,p.end.imag)) or target.covers(Point(p.start.real,p.start.imag)):continue
 last=None
 for i,seg in enumerate(p):
  n=max(2,math.ceil(seg.length()/.03));prev=target.covers(Point(seg.start.real,seg.start.imag))
  for j in range(1,n+1):
   t=j/n;z=seg.point(t);inside=target.covers(Point(z.real,z.imag))
   if inside and not prev:
    lo=(j-1)/n;hi=t
    for _ in range(45):
     mid=(lo+hi)/2;z=seg.point(mid)
     if target.covers(Point(z.real,z.imag)):hi=mid
     else:lo=mid
    last=(i,hi)
   prev=inside
 if last is None:continue
 i,t=last;q=SvgPath(*p[:i],p[i].cropped(0,t));line=sampled(q)
 assigned=[k for k,v in grid['cells'].items() if any(w['courseId']==c['fromCourseId'] for w in v.get('fluvialCurrents',[]))]
 lost=[k for k in assigned if geoms[key].intersection(hexes[k]).length>1e-6 and line.intersection(hexes[k]).length<=1e-6]
 if lost:rejected.append({'svgId':key,'cellulesAvecCourantQuiSeraientPerdues':lost});continue
 z=q.end;pre='data-end-connection-';attrs={'d':q.d(),pre+'course':'mississippi',pre+'object':'mississippi--surface-2',pre+'point':f'{z.real:.9f},{z.imag:.9f}',pre+'gap-px':'0',pre+'tolerance-px':'0.5',pre+'status':'declaree-verifiee',pre+'method':'entree-surface-verifiee'}
 updates[key]=attrs;removals[key]=[pre+'target-segment',pre+'target-t']
 for attr in removals[key]:mp[key].attrib.pop(attr,None)
 mp[key].attrib.update(attrs);curves[key]=q;geoms[key]=line
 cuts.append({'svgId':key,'courseId':c['fromCourseId'],'surface':'mississippi--surface-2','dAvant':p.d(),'dPropose':q.d(),'longueurRetireePx':p.length()-q.length(),'terminal':[z.real,z.imag],'cellulesTerminal':pointcells(z),'ancrageExistant':c})
svg=source['svgSource'];network=next(e for e in root.iter() if e.get('id')=='reseau-fluvial')
for key,attrs in sorted(newattrs.items()):
 nextid=next(e.get('id') for e in network if e.get('id')>key);match=re.search(r'<(?:path|polygon)\b[^>]*\sid="'+re.escape(nextid)+r'"[^>]*>',svg);assert match
 fragment='<polygon '+' '.join(k+'='+quoteattr(v) for k,v in attrs.items())+'/>'
 svg=svg[:match.start()]+fragment+'\n'+svg[match.start():]
for key,attrs in updates.items():
 def replace(m):
  frag=m.group()
  for name in removals[key]:frag=re.sub(r'\s'+re.escape(name)+r'="[^"]*"','',frag)
  for name,value in attrs.items():
   pat=r'(?<=\s)'+re.escape(name)+r'="[^"]*"'
   if re.search(pat,frag):frag=re.sub(pat,lambda _:name+'='+quoteattr(value),frag,count=1)
   else:frag=frag[:-2]+' '+name+'='+quoteattr(value)+'/>'
  return frag
 svg,n=re.subn(r'<path\b[^>]*\sid="'+re.escape(key)+r'"[^>]*>',replace,svg);assert n==1
nr=ET.fromstring(svg);nm={e.get('id'):e for e in nr.iter() if e.get('id')}
assert [e.get('id') for e in nm['reseau-fluvial']]==sorted(e.get('id') for e in nm['reseau-fluvial'])
for key,e in mp.items():assert nm[key].attrib==e.attrib,key
for cid in ['mississippi','mississippi-b']:
 grid['fluvialCourses'][cid]['svgObjects']=[{'id':e.get('id'),'geometry':'surface' if e.get('data-navigation-geometry')=='surface' else 'axe',**({'featureName':e.get('data-feature-name')} if e.get('data-feature-name') else {})} for e in nr.iter() if e.get('data-course-id')==cid]
metadata={}
for cid in ids:
 refs=[]
 for e in nr.iter():
  if e.get('data-course-id')!=cid:continue
  for side in ['start','end']:
   if e.get('data-'+side+'-connection-course'):refs.append({'sourceSvgId':e.get('id'),'extremite':side,'targetCourseId':e.get('data-'+side+'-connection-course'),'targetSvgId':e.get('data-'+side+'-connection-object'),'status':e.get('data-'+side+'-connection-status','declaree')})
 metadata[cid]={'svgConnections':refs}
 if cid in ['mississippi','mississippi-b']:metadata[cid]['svgObjects']=grid['fluvialCourses'][cid]['svgObjects']
 grid['fluvialCourses'][cid].update(metadata[cid])
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
s=source['oceanSource'];candidate=s[:s.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+s[s.rfind('}')+1:]
(out/'svg-prepare.svg').write_text(svg,encoding='utf-8',newline='\n');(out/'ocean-hex-grid-Mississippi-preaffectations-49.js').write_text(candidate,encoding='utf-8',newline='\n')
coverage={}
for cid in sorted(ids):
 assigned={k for k,v in grid['cells'].items() if any(w['courseId']==cid for w in v.get('fluvialCurrents',[]))};hit={k for key,g in geoms.items() if mp[key].get('data-course-id')==cid for k in cells(g,key in surfaces)}
 coverage[cid]={'sansGeometrie':sorted(assigned-hit),'sansCourant':sorted(hit-assigned)}
overlap=surfaces['mississippi--surface-2'].intersection(surfaces['mississippi-b--surface'])
report={'appliqueAuNatif':False,'secteur':sorted(ids),'nouveauxObjets':newattrs,'geometries':newgeometry,'registreMetadataDerivees':metadata,'anciennesAffectationsMississippiLegitimees':legitimate,'reaffectationsPreparees':transfers,'ancragesObsoletesNettoyes':cleaned,'coupesPreparees':cuts,'coupesEcarteesPourPreserverCourants':rejected,'svgUpdates':updates,'svgAttributsRetires':removals,'couvertureApresPreparation':coverage,'interfaceSurfaces':{'airePx2':overlap.area,'longueurFrontierePx':overlap.length,'cellules':cells(overlap,overlap.area>1e-6)},'sourcesAvantSha256':hashes,'courantsInchanges':sum(len(v.get('fluvialCurrents',[])) for v in grid['cells'].values()),'objetsPrepares':241,'surfacesPreparees':32}
for row in transfers:row['qualification']='Axe et surface B présents, aucune géométrie du principal.' if row['longueurAxeCiblePx']>1e-6 else 'Surface B seule ; petit recouvrement local, validation visuelle particulièrement utile.'
(out/'revue-49.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
(out/'geometries-controle.json').write_text(json.dumps([{'svgId':key,'courseId':mp[key].get('data-course-id'),'surface':key in surfaces,'geometry':mapping(g),'terminal':[curves[key].end.real,curves[key].end.imag] if key in curves else None,'origine':[curves[key].start.real,curves[key].start.imag] if key in curves else None} for key,g in geoms.items()],ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
assert all(sha(p.read_bytes())==hashes[key] for key,p in files.items())
print(json.dumps({'legitimees':legitimate,'reaffectations':[v['cellule'] for v in transfers],'coupes':[{k:v for k,v in c.items() if k not in ['dAvant','dPropose']} for c in cuts],'coupesRefusees':rejected,'couverture':coverage,'interface':report['interfaceSurfaces']},ensure_ascii=False))
