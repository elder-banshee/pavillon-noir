"""Vérifie exhaustivement le nettoyage et les quatre qualifications sans choix physique."""
from pathlib import Path
import json,gzip,copy,hashlib,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point,LineString
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Triage-automatique-53';r=json.loads((out/'integration-53.json').read_text(encoding='utf-8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
with gzip.open(out/'avant-nettoyage.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
prior=load(archive['oceanSource']);g=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));expected=copy.deepcopy(prior);mouths={(v['courseId'],v['cellKey']) for v in prior['fluvialMouths']}
for row in r['ancragesObsoletesNettoyes']:
 c=expected['cells'][row['cellule']]['fluvialCurrents'][row['index']];assert c['courseId']==row['courseId'] and (c['courseId'],c['mouthCellKey']) not in mouths
 assert c.pop('mouthCellKey')==row['ancienneValeur']
assert g==expected and len(r['ancragesObsoletesNettoyes'])==448
assert len(g['cells'])==14711 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1592
legitimate=0
for c in g['cells'].values():
 for v in c.get('fluvialCurrents',[]):
  if 'mouthCellKey' in v:assert (v['courseId'],v['mouthCellKey']) in mouths;legitimate+=1
assert legitimate==r['ancragesLegitimesConserves']==305
assert (base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8')==archive['svgSource']
assert (repo/'js/zones-data.js').read_text(encoding='utf-8')==archive['zonesSource']
assert all(sha(base/name)==h for name,h in r['sourcesSVGProtegees'].items())
for key,p in [('oceanSource',repo/'js/ocean-hex-grid.js'),('svgSource',base/'pavillon-noir-reference-fluviale.svg'),('zonesSource',repo/'js/zones-data.js')]:assert sha(p)==r['fichiersApresSha256'][key]
# Independent witness on the unmodified original Bézier, no tolerance buffer.
v=json.loads((out/'preuve-coyuquilla.json').read_text(encoding='utf-8'));e=next(e for e in ET.fromstring(archive['svgSource']).iter() if e.get('id')=='coyuquilla--axe');curve=parse_path(e.get('d'));c=g['cells']['61_14'];h=Polygon([(c['x']+g['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+g['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)])
length=0
for row in v['intervalles']:
 seg=curve[row['segment']];a=row['tEntree'];b=row['tSortie'];z=seg.point(row['tTemoin']);pt=Point(z.real,z.imag)
 assert 0<a<row['tTemoin']<b<1 and h.contains(pt) and h.boundary.distance(pt)>1e-5
 assert abs(seg.length(a,b)-row['longueurExactePx'])<1e-9
 for t in [a+(b-a)*j/20 for j in range(1,20)]:
  q=seg.point(t);assert h.contains(Point(q.real,q.imag))
 for t in [a,b]:
  q=seg.point(t);assert h.boundary.distance(Point(q.real,q.imag))<1e-8
 length+=seg.length(a,b)
assert length>1e-6 and any(c['courseId']=='coyuquilla' for c in g['cells']['61_14']['fluvialCurrents'])
old_audit=json.loads(archive['auditSource']);assert any(v['courseId']=='coyuquilla' and v['cellule']=='61_14' and v['type']=='cellule_du_cours_sans_geometrie_correspondante' for v in old_audit['conflits'])
# Absence of Mississippi current was already in the explicitly accepted export50.
with gzip.open(base/'Audit-OCEAN/Integration-Mississippi-50/avant-integration.json.gz','rt',encoding='utf-8') as f:approved=load(json.load(f)['export'])
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
for key in ['30_26','31_25','32_24']:
 assert not any(v['courseId']=='mississippi' for v in approved['cells'][key].get('fluvialCurrents',[]))
 assert not any(v['courseId']=='mississippi' for v in g['cells'][key].get('fluvialCurrents',[]))
 hits=[o for o in audit['objets'] if o['courseId']=='mississippi' and key in o['cellulesGeometriques']]
 assert hits and all(o['geometrie']=='surface' for o in hits)
assert all(sha(repo.parent/name)==h for name,h in audit['sourcesSha256'].items());assert len(audit['connexionsSVGDeclarees'])==77 and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
result={'valide':True,'ancragesObsoletesSupprimes':448,'ancragesLegitimesConserves':305,'cellulesCourantsValeursPhysiquesBouchesRelationsInchanges':True,'svgMasqueEtSourcesUtilisateurInchanges':True,'coyuquillaLongueurExacteDans61_14Px':length,'diagnosticsQualifies':4}
(out/'verification-53.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
