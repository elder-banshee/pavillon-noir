"""Contrôle indépendant : export exact, formes ciblées, coupes et protections."""
from pathlib import Path
import json,gzip,hashlib,re,copy,xml.etree.ElementTree as ET
from svgpathtools import parse_path,Path as SvgPath
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Orenoque-46'
proof=json.loads((out/'integration-46.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:prior=json.load(f)
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
sha=lambda b:hashlib.sha256(b).hexdigest()
svg=(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8')
mp={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')}
old={e.get('id'):e for e in ET.fromstring(prior['svgSource']).iter() if e.get('id')}
user={e.get('id'):e for e in ET.fromstring(prior['correctionsSource']).iter() if e.get('id')}
assert set(mp)==set(old)
for key,e in old.items():
 attrs={k:v for k,v in e.attrib.items() if k not in proof['svgAttributsRetires'].get(key,[])}
 attrs.update(proof['svgUpdates'].get(key,{}));assert mp[key].attrib==attrs,key
assert all(mp[key].get('d')==user[source].get('d') for key,source in proof['geometriesUtilisateurImportees'].items())
assert len(proof['coupesAppliquees'])==4
for cut in proof['coupesAppliquees']:
 key=cut['svgId'];p=parse_path(old[key].get('d'));q=parse_path(mp[key].get('d'))
 assert len(q)<=len(p) and q.start==p.start
 assert all(a==b for a,b in zip(p[:len(q)-1],q[:len(q)-1]))
 # Every retained segment is original; only the terminal Bézier is cropped.
 tail=p[len(q)-1];best=min(range(1001),key=lambda j:abs(tail.point(j/1000)-q.end))
 from scipy.optimize import minimize_scalar
 opt=minimize_scalar(lambda t:abs(tail.point(t)-q.end)**2,bounds=(max(0,(best-2)/1000),min(1,(best+2)/1000)),method='bounded',options={'xatol':1e-14})
 t=float(opt.x)
 assert max(abs(q[-1].point(v)-tail.point(t*v)) for v in [0,.25,.5,.75,1])<1e-5,key
 assert abs((p.length()-q.length())-cut['longueurRetireePx'])<1e-7,key
 assert abs(q.end-complex(*cut['terminal']))<1e-8
for layer in ['fond-jaillot','masque-navigable','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,prior['svgSource'],re.S)[0]
assert [e.get('id') for e in mp['reseau-fluvial']]==sorted(e.get('id') for e in mp['reseau-fluvial'])
export=load(prior['exportSource']);expected=copy.deepcopy(export)
for row in proof['ancragesNettoyes']:
 v=expected['cells'][row['cellule']]['fluvialCurrents'][row['index']]
 assert v['courseId']==row['courseId'] and v.pop('mouthCellKey')==row['ancienneValeur']
assert len(proof['ancragesNettoyes'])==99
for cid,metadata in proof['registreMetadataDerivees'].items():expected['fluvialCourses'][cid].update(metadata)
expected['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
grid=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'))
assert grid==expected,'La grille doit être exactement l’export accepté, sauf nettoyages et métadonnées dérivées.'
mouths={(v['courseId'],v['cellKey']) for v in grid['fluvialMouths']}
remaining=[(v['courseId'],v['mouthCellKey']) for c in grid['cells'].values() for v in c.get('fluvialCurrents',[]) if v['courseId'] in proof['secteur'] and 'mouthCellKey' in v]
assert len(remaining)==8 and all(v in mouths for v in remaining)
before=load(prior['oceanSource'])
for key,c in grid['cells'].items():
 assert [v for v in c.get('fluvialCurrents',[]) if v['courseId'] not in proof['secteur']]==[v for v in before['cells'][key].get('fluvialCurrents',[]) if v['courseId'] not in proof['secteur']],key
assert len(grid['cells'])==14743 and len(grid['fluvialCourses'])==214
assert len({v['watercourseId'] for v in grid['fluvialCourses'].values()})==168
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1612
assert all(sha((base/name).read_bytes())==value for name,value in proof['sourcesSVGProtegees'].items())
assert sha((repo/'js/zones-data.js').read_bytes())==proof['fichiersAvantSha256']['zonesSource']
assert sha((base/'ocean-hex-grid→Orenoque.js.js').read_bytes())==proof['fichiersAvantSha256']['exportSource']
assert sha((base/'pavillon-noir-reference-fluviale-corrections-01.svg').read_bytes())==proof['fichiersAvantSha256']['correctionsSource']
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(sha((repo.parent/name).read_bytes())==value for name,value in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees'])==66 and all(c['valide'] for c in audit['connexionsSVGDeclarees'])
assert not any(c['type'].startswith(('embouchure_','declaration_connexion_invalide','connexion_')) for c in audit['conflits'])
result={'valide':True,'cours':214,'familles':168,'objets':238,'cellules':14743,'courants':1612,'connexionsSVGValides':66,'coupesExactes':4,'ancragesObsoletesNettoyes':99,'ancragesPropresConserves':8,'grilleConformeExport':True,'valeursPhysiquesPreservees':True,'autresObjetsFondMasqueEtSourcesUtilisateurPreserves':True}
(out/'verification-46.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(result,ensure_ascii=False))
