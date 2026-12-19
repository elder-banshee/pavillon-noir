"""Vérifie le sous-ensemble Mississippi intégré, trois ID et protections."""
from pathlib import Path
import json,gzip,copy,hashlib,xml.etree.ElementTree as ET,re
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point
from shapely import make_valid
from shapely.ops import unary_union
from scipy.optimize import minimize_scalar
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Mississippi-49'
r=json.loads((out/'integration-49.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:prior=json.load(f)
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
native=load(prior['oceanSource']);expected=copy.deepcopy(native)
for row in r['reaffectationsAppliquees']:
 v=expected['cells'][row['cellule']]['fluvialCurrents'][row['index']];assert v==row['avant']
 v['courseId']='mississippi-b';assert v==row['apres']
 assert {k:v for k,v in row['avant'].items() if k!='courseId'}=={k:v for k,v in row['apres'].items() if k!='courseId'}
assert {c['cellule'] for c in r['reaffectationsAppliquees']}=={'8_23','9_21','9_22'}
for row in r['ancragesObsoletesNettoyes']:
 v=expected['cells'][row['cellule']]['fluvialCurrents'][row['index']]
 assert v['courseId']==row['courseId'] and v.pop('mouthCellKey')==row['ancienneValeur']
assert len(r['ancragesObsoletesNettoyes'])==113
for cid,metadata in r['registreMetadataDerivees'].items():expected['fluvialCourses'][cid].update(metadata)
svg=(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');expected['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
grid=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));assert grid==expected
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1600
assert set(grid['cells'])==set(native['cells'])
for k,c in grid['cells'].items():
 ids=[v['courseId'] for v in c.get('fluvialCurrents',[])];assert len(ids)==len(set(ids)) and all(cid in grid['fluvialCourses'] for cid in ids)
old={e.get('id'):e for e in ET.fromstring(prior['svgSource']).iter() if e.get('id')};mp={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')}
assert set(mp)-set(old)==set(r['nouveauxObjets']) and not set(old)-set(mp)
for key,e in old.items():
 attrs={k:v for k,v in e.attrib.items() if k not in r['svgAttributsRetires'].get(key,[])};attrs.update(r['svgUpdates'].get(key,{}));assert mp[key].attrib==attrs,key
user={e.get('id'):e for e in ET.fromstring(prior['correctionsSource']).iter() if e.get('id')}
for key,attrs in r['nouveauxObjets'].items():
 assert mp[key].attrib==attrs
 assert mp[key].get('points')==user[key].get('points')
assert len([e for e in mp.values() if e.get('data-course-id')])==241
assert sum(e.get('data-navigation-geometry')=='surface' for e in mp.values() if e.get('data-course-id'))==32
assert 'connexions-a-declarer' not in mp
for layer in ['fond-jaillot','masque-navigable']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,prior['svgSource'],re.S)[0]
for c in r['coupesPreparees']:
 p=parse_path(c['dAvant']);q=parse_path(mp[c['svgId']].get('d'));assert q.start==p.start
 assert all(a==b for a,b in zip(p[:len(q)-1],q[:len(q)-1]))
 seg=p[len(q)-1];j=min(range(1001),key=lambda j:abs(seg.point(j/1000)-q.end));sol=minimize_scalar(lambda t:abs(seg.point(t)-q.end)**2,bounds=(max(0,(j-2)/1000),min(1,(j+2)/1000)),method='bounded',options={'xatol':1e-14})
 assert max(abs(q[-1].point(t)-seg.point(sol.x*t)) for t in [0,.25,.5,.75,1])<1e-5,c['svgId']
 assert abs(p.length()-q.length()-c['longueurRetireePx'])<1e-7
assert len(r['coupesPreparees'])==6 and not r['coupesEcarteesPourPreserverCourants']
diag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'));mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diag['bounds'].values()])
for key in r['nouveauxObjets']:
 vals=[float(v) for v in mp[key].get('points').replace(',',' ').split()];poly=Polygon(list(zip(vals[::2],vals[1::2])))
 assert poly.is_valid and abs(poly.area-poly.intersection(mask).area)<1e-6
for c in r['coupesPreparees']:
 vals=[float(v) for v in mp[c['surface']].get('points').replace(',',' ').split()];target=Polygon(list(zip(vals[::2],vals[1::2])));assert target.distance(Point(*c['terminal']))<1e-7
assert len(r['anciennesAffectationsMississippiLegitimees'])==10
paths={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg','zonesSource':repo/'js/zones-data.js'}
assert all(hashlib.sha256(path.read_bytes()).hexdigest()==r['fichiersApresSha256'][key] for key,path in paths.items())
assert all(hashlib.sha256((base/name).read_bytes()).hexdigest()==value for name,value in r['sourcesSVGProtegees'].items())
for key in ['7_23','7_24','8_24','10_22']:
 assert [{k:v for k,v in c.items() if k!='mouthCellKey'} for c in grid['cells'][key]['fluvialCurrents']]==[{k:v for k,v in c.items() if k!='mouthCellKey'} for c in native['cells'][key]['fluvialCurrents']]
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(hashlib.sha256((repo.parent/name).read_bytes()).hexdigest()==value for name,value in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees'])==75 and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
proof={'valide':True,'appliqueAuNatif':True,'reaffectationsId':3,'ancragesObsoletesNettoyes':113,'coupesExactes':6,'surfacesUtilisateur':2,'anciennesAffectationsLegitimees':10,'courantsInchanges':1600,'valeursPhysiquesExactementPreservees':True,'aucuneCelluleCreeeOuSupprimee':True,'sourcesProtegees':True,'7_23EtCellulesPartageesPreservees':True,'declarationsSVGValides':75}
(out/'verification-49.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(proof,ensure_ascii=False))
