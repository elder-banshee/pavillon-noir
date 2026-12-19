"""Vérifie les deux révisions SVG et la protection des cellules/sources utilisateur."""
from pathlib import Path
import json,gzip,copy,hashlib,re,xml.etree.ElementTree as ET
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Revue-export-Dulce-56';r=json.loads((out/'revision-56.json').read_text(encoding='utf-8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
with gzip.open(out/'avant-revision.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
svg=(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');old={e.get('id'):e for e in ET.fromstring(archive['svgSource']).iter() if e.get('id')};mp={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')};user={e.get('id'):e for e in ET.fromstring(archive['correctionsSource']).iter() if e.get('id')}
assert set(mp)==set(old);assert set(r['svgUpdates'])=={'xagua--axe','xagua-b--axe','granda--axe','guaiapo--axe'}
for key,e in old.items():
 attrs=dict(e.attrib);attrs.update(r['svgUpdates'].get(key,{}));assert mp[key].attrib==attrs,key
for key,target in r['objetsUtilisateurVersNatif'].items():
 assert mp[key].get('d')==user[target].get('d')
# Outside the four path tags, all original bytes, including layers and metadata, must match.
def masked(s):
 for key in r['svgUpdates']:
  s,n=re.subn(r'<path\b[^>]*\bid="'+key+r'"[^>]*>','<PATH-'+key+'>',s);assert n==1
 return s
assert masked(svg)==masked(archive['svgSource'])
expected=load(archive['oceanSource']);expected['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest();g=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));assert g==expected
assert len(g['cells'])==14703 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1587
assert all(sha(base/name)==h for name,h in r['sourcesSVGProtegees'].items())
paths={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg','exportSource':base/'ocean-hex-grid→Dulce.js','zonesSource':repo/'js/zones-data.js'}
assert all(sha(p)==r['fichiersApresSha256'][key] for key,p in paths.items())
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'));assert all(sha(repo.parent/name)==h for name,h in audit['sourcesSha256'].items());assert len(audit['connexionsSVGDeclarees'])==79 and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
p=parse_path(mp['xagua-b--axe'].get('d'));q=parse_path(mp['xagua--axe'].get('d'));attrs=mp['xagua-b--axe'].attrib;i=int(attrs['data-end-connection-target-segment']);t=float(attrs['data-end-connection-target-t']);z=q[i].point(t);point=complex(*[float(v) for v in attrs['data-end-connection-point'].split(',')]);assert abs(point-z)<1e-8
assert abs(abs(z-p.end)-float(attrs['data-end-connection-gap-px']))<1e-8 and abs(z-p.end)<.5
assert attrs['data-end-connection-tolerance-px']==old['xagua-b--axe'].get('data-end-connection-tolerance-px')=='0.5'
result={'valide':True,'projectionXaguaBReverifiee':True,'geometriesUtilisateurIntegrees':4,'objetsIdsMetadonneesPreserves':True,'fondMasqueAutresSecteursPreserves':True,'cellulesCourantsValeursPhysiquesInchanges':True,'exportOceanNonIntegre':True,'sourcesUtilisateurProtegees':True,'declarationsSVGValides':79}
(out/'verification-56.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
