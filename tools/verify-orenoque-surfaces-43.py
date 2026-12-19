"""Contrôle indépendant des surfaces exactes, alias modernes et données protégées."""
from pathlib import Path
import json,gzip,hashlib,re,math,xml.etree.ElementTree as ET
from shapely.geometry import Polygon
from shapely import make_valid
from shapely.ops import unary_union
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revision-Orenoque-43'
proof=json.loads((out/'revision-43.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-revision.json.gz','rt',encoding='utf-8') as f:prior=json.load(f)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
svg=(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');root=ET.fromstring(svg)
mp={e.get('id'):e for e in root.iter() if e.get('id')};old={e.get('id'):e for e in ET.fromstring(prior['svgSource']).iter() if e.get('id')}
user={e.get('id'):e for e in ET.fromstring(prior['correctionsSource']).iter() if e.get('id')}
assert set(mp)-set(old)==set(proof['nouveauxObjets']) and not set(old)-set(mp)
assert len(mp)==len([e for e in root.iter() if e.get('id')])
for key,e in old.items():assert mp[key].attrib=={**e.attrib,**proof['svgUpdates'].get(key,{})},key
for key,attrs in proof['nouveauxObjets'].items():
 assert mp[key].tag.endswith('}polygon') and mp[key].attrib==attrs
 assert mp[key].get('points')==user[key].get('points')
 assert mp[key].get('data-navigation-geometry')=='surface'
for layer in ['fond-jaillot','masque-navigable','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,prior['svgSource'],re.S)[0]
assert [e.get('id') for e in mp['reseau-fluvial']]==sorted(e.get('id') for e in mp['reseau-fluvial'])
expected=load(prior['oceanSource']);grid=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'))
for cid,name in proof['modernNames'].items():expected['fluvialCourses'][cid]['modernNames']=sorted(set(expected['fluvialCourses'][cid].get('modernNames',[]))|{name})
for cid in ['orenoque','bariquicometo']:
 expected['fluvialCourses'][cid]['svgObjects']=[{'id':e.get('id'),'geometry':'surface' if e.get('data-navigation-geometry')=='surface' else 'axe',
  **({'featureName':e.get('data-feature-name')} if e.get('data-feature-name') else {})} for e in root.iter() if e.get('data-course-id')==cid]
expected['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
assert grid==expected,'Écart hors alias modernes et références des nouvelles surfaces.'
assert len([e for e in root.iter() if e.get('data-course-id')])==238
assert sum(e.get('data-navigation-geometry')=='surface' for e in root.iter() if e.get('data-course-id'))==29
assert len(grid['fluvialCourses'])==214 and len({e['watercourseId'] for e in grid['fluvialCourses'].values()})==168
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1613
diag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diag['bounds'].values()])
surfaces={}
for key in proof['nouveauxObjets']:
 vals=[float(v) for v in mp[key].get('points').replace(',',' ').split()];poly=Polygon(list(zip(vals[::2],vals[1::2])));assert poly.is_valid
 surfaces[key]=poly.intersection(mask)
areas={}
for k in proof['cellulesOrenoqueConfirmees']:
 c=grid['cells'][k];h=Polygon([(c['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)])
 areas[k]=sum(s.intersection(h).area for key,s in surfaces.items() if key.startswith('orenoque--'));assert areas[k]>1e-6
assert sha(base/'pavillon-noir-reference-fluviale-corrections.svg')==proof['fichiersAvantSha256']['correctionsSource']
assert sha(repo/'js/zones-data.js')==proof['fichiersAvantSha256']['zonesSource']
assert all(sha(base/name)==v for name,v in proof['sourcesSVGProtegees'].items())
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(sha(repo.parent/name)==v for name,v in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees'])==50 and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
assert not any(c['type']=='cellule_du_cours_sans_geometrie_correspondante' and c['courseId']=='orenoque' and c['cellule'] in areas for c in audit['conflits'])
result={'objets':238,'axes':209,'surfaces':29,'cours':214,'familles':168,'courantsInchanges':1613,'connexionsSVGValides':50,
 'sixCellulesLegitimementCouvertesPx2':areas,'pointsUtilisateurExacts':True,'axesEtAutresObjetsPreserves':True,'modernNames':proof['modernNames'],
 'grillePhysiqueFondMasqueEtSourcesUtilisateurPreserves':True}
(out/'verification-43.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
