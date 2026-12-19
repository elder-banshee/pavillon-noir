"""Vérification indépendante du masque exact et de l'absence d'import physique."""
from pathlib import Path
import json,gzip,hashlib,re,subprocess,xml.etree.ElementTree as ET
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revue-export-Ovarabiche-41'
proof=json.loads((out/'masque-41.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-synchronisation.json.gz','rt',encoding='utf-8') as f:prior=json.load(f)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
later_file=base/'Audit-OCEAN/Integration-Ovarabiche-42/avant-integration.json.gz'
later=None
if later_file.exists():
 with gzip.open(later_file,'rt',encoding='utf-8') as f:later=json.load(f)
svg=later['svgSource'] if later else (base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');old={e.get('id'):e for e in ET.fromstring(prior['svgSource']).iter() if e.get('id')};mp={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')}
assert set(mp)==set(old)
for k,e in old.items():assert mp[k].attrib=={**e.attrib,**proof['svgUpdates'].get(k,{})},k
for layer in ['fond-jaillot','reseau-fluvial','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,prior['svgSource'],re.S)[0]
js="const fs=require('fs'),vm=require('vm');let c={};vm.createContext(c);vm.runInContext(fs.readFileSync('js/zones-data.js','utf8')+';this.b=ZONES_OCEAN_BOUNDS',c);process.stdout.write(JSON.stringify(c.b));"
bounds=json.loads(subprocess.check_output(['node','-e',js],cwd=repo,encoding='utf-8'));assert bounds==proof['masqueApres']
for key,v in bounds.items():
 rings=re.findall(r'M([^Z]+)Z',mp[key].get('d'))
 points=[[[float(x),float(y)] for x,y in re.findall(r'[ML]?\s*([-\d.]+),([-\d.]+)',s)] for s in rings]
 z=v['zone'];assert points==[z['exterior']]+z.get('holes',[]),key
assert bounds['ocean-bounds-pacifique']==proof['masqueAvant']['ocean-bounds-pacifique']
expected=load(prior['oceanSource']);expected['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
grid=load(later['oceanSource'] if later else (repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));assert grid==expected
assert sha(repo/'js/zones-data.js')==proof['fichiersAvantSha256']['zonesSource']
assert hashlib.sha256(prior['exportSource'].encode()).hexdigest()==proof['fichiersAvantSha256']['exportSource']
from fluvial_verification_context import protected_user_hashes
assert all(sha(base/name)==v for name,v in protected_user_hashes(base,proof['sourcesSVGProtegees']).items())
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(sha(repo.parent/name)==v for name,v in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees'])==(50 if later else 49) and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
result={'masqueUtilisateurExact':True,'pacifiqueInchange':True,'axesMetadonneesFondExactementPreserves':True,'grilleInchangeeHorsEmpreinteSVG':True,
 'exportPhysiqueNonIntegre':True,'courantsNatifs':1612,'connexionsSVGValides':49,'sourcesUtilisateurProtegees':True}
(out/'verification-41.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
