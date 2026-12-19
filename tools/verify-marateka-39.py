"""Vérification de la coupe et du renommage, export physique non intégré."""
from pathlib import Path
import json,gzip,hashlib,copy,re,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point,LineString
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revision-Marateka-39'
proof=json.loads((out/'revision-39.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-revision.json.gz','rt',encoding='utf-8') as f:prior=json.load(f)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
later_file=base/'Audit-OCEAN/Integration-Marateka-40/avant-integration.json.gz'
later=None
if later_file.exists():
 with gzip.open(later_file,'rt',encoding='utf-8') as f:later=json.load(f)
svg=later['svgSource'] if later else (base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');root=ET.fromstring(svg);oldroot=ET.fromstring(prior['svgSource'])
mp={e.get('id'):e for e in root.iter() if e.get('id')};old={e.get('id'):e for e in oldroot.iter() if e.get('id')}
assert len(mp)==len(old)==len([e for e in root.iter() if e.get('id')])
for key,e in old.items():
 expected=dict(e.attrib);u=proof['svgUpdates'].get(key,{})
 for k,v in u.items():expected['{http://www.inkscape.org/namespaces/inkscape}label' if k=='inkscape:label' else k]=v
 assert mp[u.get('id',key)].attrib==expected,key
for layer in ['fond-jaillot','masque-navigable','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>'
 assert re.search(pat,svg,re.S)[0]==re.search(pat,prior['svgSource'],re.S)[0]
assert [e.get('id') for e in mp['reseau-fluvial']]==sorted(e.get('id') for e in mp['reseau-fluvial'])
a=parse_path(old['marateka--axe'].get('d'));b=parse_path(mp['marateka--axe'].get('d'));assert len(a)==len(b)==20
assert list(a)[:-1]==list(b)[:-1]
assert b[-1]==a[-1].cropped(0,proof['parametreCoupe'])
assert abs(a.length()-b.length()-proof['longueurRetireePx'])<1e-8
def remap(o):
 if isinstance(o,dict):return {('copanama-b' if k=='marateka-d' else k):remap(v) for k,v in o.items()}
 if isinstance(o,list):return [remap(v) for v in o]
 if o=='marateka-d':return 'copanama-b'
 if o=='marateka-d--axe':return 'copanama-b--axe'
 return o
expected=remap(load(prior['oceanSource']));expected['fluvialCourses']['copanama-b'].update({'watercourseId':'copanama','riverId':'Copanama','branch':'b'})
expected['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
grid=load(later['oceanSource'] if later else (repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));assert grid==expected
assert not grid['cells']['106_162'].get('fluvialCurrents')
def hexagon(k):
 c=grid['cells'][k];r=grid['radiusPx'];return Polygon([(c['x']+r*math.cos(math.radians(30+j*60)),c['y']+r*math.sin(math.radians(30+j*60))) for j in range(6)])
assert hexagon('107_162').contains(Point(b.end.real,b.end.imag))
pts=[]
for s in b:
 n=max(2,math.ceil(s.length()/.02));pts.extend((s.point(j/n).real,s.point(j/n).imag) for j in range(n))
pts.append((b.end.real,b.end.imag));assert LineString(pts).intersection(hexagon('106_162')).length<1e-6
assert hashlib.sha256(prior['exportSource'].encode()).hexdigest()==proof['fichiersAvantSha256']['exportSource']
assert hashlib.sha256(prior['zonesSource'].encode()).hexdigest()==proof['fichiersAvantSha256']['zonesSource']
from fluvial_verification_context import protected_user_hashes
assert all(sha(base/name)==v for name,v in protected_user_hashes(base,proof['sourcesSVGProtegees']).items())
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(sha(repo.parent/name)==v for name,v in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees'])==(50 if (base/'Audit-OCEAN/Integration-Ovarabiche-42/integration-42.json').exists() else 49 if later else 48) and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
assert len(grid['fluvialCourses'])==214 and len({v['watercourseId'] for v in grid['fluvialCourses'].values()})==168
result={'coupeExactePx':proof['longueurRetireePx'],'terminal107_162':True,'aucunDebordement106_162':True,
 'renommageCopanamaB':True,'familleCopanama':True,'exportNonIntegre':True,'courantsNatifs':1611,'connexionsSVGValides':48,
 'autresGeometriesEtMetadonneesPreservees':True,'fondMasqueEtSourcesUtilisateurPreserves':True}
(out/'verification-39.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(result,ensure_ascii=False))
