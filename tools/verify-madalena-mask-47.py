"""Vérifie le masque exact et le nettoyage, sans intégrer la première passe."""
from pathlib import Path
import json,gzip,hashlib,re,xml.etree.ElementTree as ET,subprocess
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revue-export-Madalena-47'
proof=json.loads((out/'masque-nettoyage-47.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-synchronisation.json.gz','rt',encoding='utf-8') as f:prior=json.load(f)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
svg=(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8')
mp={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')};old={e.get('id'):e for e in ET.fromstring(prior['svgSource']).iter() if e.get('id')}
assert set(mp)==set(old)
for key,e in old.items():assert mp[key].attrib=={**e.attrib,**proof['svgUpdates'].get(key,{})},key
for layer in ['fond-jaillot','reseau-fluvial','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,prior['svgSource'],re.S)[0]
for key,z in proof['masqueApres'].items():
 zone=z['zone'];expected=' '.join(' '.join(('M' if i==0 else 'L')+str(p[0])+','+str(p[1]) for i,p in enumerate(r))+' Z' for r in [zone['exterior']]+zone.get('holes',[]))
 assert mp[key].get('d')==expected,key
script="let fs=require('fs'),vm=require('vm'),c={};vm.createContext(c);vm.runInContext(fs.readFileSync('js/zones-data.js','utf8')+';this.b=ZONES_OCEAN_BOUNDS',c);process.stdout.write(JSON.stringify(c.b));"
assert json.loads(subprocess.check_output(['node','-e',script],cwd=repo,encoding='utf-8'))==proof['masqueApres']
expected=load(prior['oceanSource'])
for key,c in proof['cellulesNativesSupprimees'].items():
 assert expected['cells'].pop(key)==c
 assert not any(c.get(k) for k in ['speedKnot','xKnot','yKnot','fluvialCurrents','natureNav','domain','calmeRenseigne'])
expected['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
grid=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));assert grid==expected
assert len(grid['cells'])==14736 and sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1612
report=json.loads((out/'revue-export.json').read_text(encoding='utf-8'))
candidate=load((out/'ocean-hex-grid-Magdalena-nettoye-lot-47.js').read_text(encoding='utf-8'));export=load(prior['exportSource'])
for key,c in report['cellulesVidesExportSupprimees'].items():assert export['cells'].pop(key)==c
export['fluvialIdentityMigration']['svgSha256']=expected['fluvialIdentityMigration']['svgSha256'];assert candidate==export
assert len(candidate['cells'])==14723 and sum(len(c.get('fluvialCurrents',[])) for c in candidate['cells'].values())==1600
assert len(report['cellulesVidesExportSupprimees'])==20 and len(report['cellulesVidesSupplementairesExport'])==13
assert '103_108' in candidate['cells'] and candidate['cells']['103_108']['natureNav']=='fluviale'
assert not report['courantsHorsSecteurModifies']
for key,c in candidate['cells'].items():
 ids=[v['courseId'] for v in c.get('fluvialCurrents',[])];assert len(ids)==len(set(ids)) and all(cid in candidate['fluvialCourses'] for cid in ids)
for key in ['zonesSource','exportSource']:assert sha(repo/'js/zones-data.js' if key=='zonesSource' else base/'ocean-hex-grid→Magdalena.js')==proof['fichiersAvantSha256'][key]
assert all(sha(base/name)==value for name,value in proof['sourcesSVGProtegees'].items())
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(sha(repo.parent/name)==value for name,value in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees'])==66 and all(c['valide'] for c in audit['connexionsSVGDeclarees'])
result={'valide':True,'exportNonIntegre':True,'cellulesNatives':14736,'courantsNatifsInchanges':1612,'cellulesVidesNativesSupprimees':7,'cellulesVidesExportSupprimees':20,'cellulesCandidate':14723,'courantsCandidate':1600,'masqueExactUtilisateur':True,'reseauFondReperesEtSourcesProteges':True,'connexionsSVGValides':66}
(out/'verification-47.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
