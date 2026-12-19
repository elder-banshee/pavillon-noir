"""Vérifie la révision Floride sans intégration de l’export."""
from pathlib import Path
import gzip,json,hashlib,re,xml.etree.ElementTree as ET
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=b/'Audit-OCEAN/Revue-export-Floride-57';r=json.loads((out/'revision-57.json').read_text(encoding='utf-8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
with gzip.open(out/'avant-revision.json.gz','rt',encoding='utf-8') as f:a=json.load(f)
s=(b/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');old=a['svgSource'];user={e.get('id'):e for e in ET.fromstring(a['correctionsSource']).iter() if e.get('id')}
for key,target in r['objetsUtilisateurVersNatif'].items():
 pat=r'<path\b[^>]*\sid="'+key+r'"[^>]*>';tag=re.search(pat,s)[0];e=next(v for v in ET.fromstring((b/'pavillon-noir-reference-fluviale.svg').read_bytes()).iter() if v.get('id')==key);assert e.get('d')==user[target].get('d');s=s.replace(tag,re.search(pat,old)[0],1)
assert s==old
prior=load(a['oceanSource']);g=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));prior['fluvialIdentityMigration']['svgSha256']=sha(b/'pavillon-noir-reference-fluviale.svg');assert g==prior
assert all(sha(b/name)==h for name,h in r['sourcesSVGProtegees'].items()) and sha(repo/'js/zones-data.js')==r['fichiersApresSha256']['zonesSource']
review=json.loads((out/'revue-export.json').read_text(encoding='utf-8'));assert all(sha(p)==v for k,v in review['sourcesSha256'].items() for p in [{'natif':repo/'js/ocean-hex-grid.js','svg':b/'pavillon-noir-reference-fluviale.svg','zones':repo/'js/zones-data.js','export':b/'ocean-hex-grid→Florida.js'}[k]])
result={'valide':True,'axesUtilisateurIntegres':2,'fondMasqueMetadonneesAutresSecteursPreserves':True,'donneesPhysiquesNativesInchangees':True,'exportNonIntegre':True}
(out/'verification-57.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(result)
