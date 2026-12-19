"""Vérifie les deux révisions SVG et la protection des cellules/sources utilisateur."""
from pathlib import Path
import json,gzip,copy,hashlib,re,xml.etree.ElementTree as ET
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Revue-export-Guyanes-54';r=json.loads((out/'revision-54.json').read_text(encoding='utf-8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
with gzip.open(out/'avant-revision.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
svg=(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');old={e.get('id'):e for e in ET.fromstring(archive['svgSource']).iter() if e.get('id')};mp={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')};user={e.get('id'):e for e in ET.fromstring(archive['correctionsSource']).iter() if e.get('id')}
assert set(mp)-set(old)=={'commewijne--axe'} and not set(old)-set(mp);assert set(r['svgUpdates'])=={'corretine-b--axe','suriname--axe','suriname--surface'}
for key,e in old.items():
 attrs=dict(e.attrib);attrs.update(r['svgUpdates'].get(key,{}));assert mp[key].attrib==attrs,key
for key,target in r['objetsUtilisateurVersNatif'].items():
 assert mp[key].get('d')==user[target].get('d')
# Outside the two path tags, all original bytes, including layers and metadata, must match.
def masked(s):
 for key in r['svgUpdates']:
  s,n=re.subn(r'<path\b[^>]*\bid="'+key+r'"[^>]*>','<PATH-'+key+'>',s);assert n==1
 return s
from xml.sax.saxutils import quoteattr
newpath='<path'+''.join(' '+k+'='+quoteattr(v) for k,v in r['nouveauxObjets']['commewijne--axe'].items())+'/>\n  '
assert svg.count(newpath)==1
assert mp['commewijne--axe'].attrib==r['nouveauxObjets']['commewijne--axe'] and mp['commewijne--axe'].get('d')==user['commewijne--axe'].get('d')
assert masked(svg.replace(newpath,'',1))==masked(archive['svgSource'])
expected=load(archive['oceanSource'])
expected['fluvialCourses']['commewijne'].update(r['registreMetadataDerivees']['commewijne'])
expected['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest();g=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));assert g==expected
assert len(g['cells'])==14711 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1592
assert all(sha(base/name)==h for name,h in r['sourcesSVGProtegees'].items())
paths={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg','exportSource':base/'ocean-hex-grid→Guyanes.js','zonesSource':repo/'js/zones-data.js'}
assert all(sha(p)==r['fichiersApresSha256'][key] for key,p in paths.items())
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'));assert all(sha(repo.parent/name)==h for name,h in audit['sourcesSha256'].items());assert len(audit['connexionsSVGDeclarees'])==79 and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
result={'valide':True,'geometriesUtilisateurIntegrees':3,'nouvelAxeCommewijne':True,'objetsIdsMetadonneesPreserves':True,'fondMasqueAutresSecteursPreserves':True,'cellulesCourantsValeursPhysiquesInchanges':True,'registreCommewijneDeriveActualise':True,'exportOceanNonIntegre':True,'sourcesUtilisateurProtegees':True,'declarationsSVGValides':79}
(out/'verification-54.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
