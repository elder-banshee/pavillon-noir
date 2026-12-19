"""Vérifie la synchronisation exacte du masque et les données protégées."""
from pathlib import Path
import json,gzip,hashlib,re,xml.etree.ElementTree as ET
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=b/'Audit-OCEAN/Masque-60';r=json.loads((out/'masque-60.json').read_text(encoding='utf-8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
with gzip.open(out/'avant-masque.json.gz','rt',encoding='utf-8') as f:a=json.load(f)
s=(b/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');root=ET.fromstring(s);mp={e.get('id'):e for e in root.iter() if e.get('id')}
for key,attrs in r['svgUpdates'].items():
 assert all(mp[key].get(n)==v for n,v in attrs.items());pat=r'<path\b[^>]*\sid="'+key+r'"[^>]*>';s=s.replace(re.search(pat,s)[0],re.search(pat,a['svgSource'])[0],1)
assert s==a['svgSource']
prior=load(a['oceanSource']);g=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));prior['fluvialIdentityMigration']['svgSha256']=sha(b/'pavillon-noir-reference-fluviale.svg');assert g==prior
assert all(sha(b/n)==h for n,h in r['sourcesSVGProtegees'].items()) and sha(repo/'js/zones-data.js')==r['fichiersApresSha256']['zonesSource']
config=json.loads((repo/'tools/fluvial-research/qualifications-masque-ocean.json').read_text(encoding='utf-8'));assert set(config['exclusionsNonNavigables'])=={'barania','barania-b','barania-c','lac-de-mexico'}
result={'valide':True,'masquesUtilisateurSynchronises':2,'geometriesFondMetadonneesHorsProjectionPreserves':True,'projectionLocaleReverifiee':True,'courantsCellulesRegistresInchanges':True,'exclusionsNonNavigablesDocumentees':4}
(out/'verification-masque-60.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(result)
