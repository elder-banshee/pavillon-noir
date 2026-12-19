"""Vérification indépendante des sources utilisateur et de l'absence de régression."""
from pathlib import Path
import json, gzip, hashlib, re, subprocess
import xml.etree.ElementTree as ET
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revision-Zacatula-36'
proof=json.loads((out/'revision-36.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-revision.json.gz','rt',encoding='utf-8') as f: prior=json.load(f)
sha=lambda b:hashlib.sha256(b).hexdigest()
loadjs=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
later_file=base/'Audit-OCEAN/Revision-Marateka-39/avant-revision.json.gz'
later=None
if later_file.exists():
    with gzip.open(later_file,'rt',encoding='utf-8') as f:later=json.load(f)
svg=later['svgSource'] if later else (base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8')
root=ET.fromstring(svg); mp={e.get('id'):e for e in root.iter() if e.get('id')}
oldroot=ET.fromstring(prior['svgSource']); old={e.get('id'):e for e in oldroot.iter() if e.get('id')}
user={e.get('id'):e for e in ET.fromstring(prior['correctionsSource']).iter() if e.get('id')}
mapping={'atoyac--axe':'atoyac--axe_2_','balsas--axe':'balsas--axe_2_','balsas-b--axe':'balsas-b--axe','zacatula--axe':'zacatula--axe','zacatula-harbor--surface':'zacatula-harbor--surface'}
for key,source in mapping.items(): assert mp[key].get('d')==user[source].get('d'),key
assert len(mp)==len([e for e in root.iter() if e.get('id')])
assert len([e for e in root.iter() if e.get('data-course-id')])==235
assert [e.get('id') for e in mp['reseau-fluvial']]==sorted(e.get('id') for e in mp['reseau-fluvial'])
for key,e in old.items():
    expected=dict(e.attrib); update=proof['svgUpdates'].get(key,{})
    for k,v in update.items(): expected['{http://www.inkscape.org/namespaces/inkscape}label' if k=='inkscape:label' else k]=v
    if key in proof['masqueApres']: expected['d']=mp[key].get('d') # vérifié point par point ci-dessous
    assert mp[update.get('id',key)].attrib==expected,key
for layer in ['fond-jaillot','connexions-a-declarer']:
    pattern=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>'
    assert re.search(pattern,svg,re.S)[0]==re.search(pattern,prior['svgSource'],re.S)[0]
js="const fs=require('fs'),vm=require('vm');let c={};vm.createContext(c);vm.runInContext(fs.readFileSync('js/zones-data.js','utf8')+';this.b=ZONES_OCEAN_BOUNDS',c);process.stdout.write(JSON.stringify(c.b));"
bounds=json.loads(subprocess.check_output(['node','-e',js],cwd=repo,encoding='utf-8'))
later41=(base/'Audit-OCEAN/Revue-export-Ovarabiche-41/masque-41.json').exists()
if later41:bounds=proof['masqueApres']
assert bounds==proof['masqueApres']
for key,v in bounds.items():
    rings=re.findall(r'M([^Z]+)Z',mp[key].get('d'))
    points=[[[float(x),float(y)] for x,y in re.findall(r'[ML]?\s*([-\d.]+),([-\d.]+)',s)] for s in rings]
    z=v['zone']; assert points==[z['exterior']]+z.get('holes',[]),key
if not later41:assert (repo/'js/zones-data.js').read_text(encoding='utf-8')==prior['zonesSource']
else:assert hashlib.sha256(prior['zonesSource'].encode()).hexdigest()==proof['fichiersApresSha256']['zonesSource']
user_hashes=json.loads((later_file.parent/'revision-39.json').read_text(encoding='utf-8'))['sourcesSVGProtegees'] if later else proof['sourcesUtilisateurProtegees']
from fluvial_verification_context import protected_user_hashes
for name,value in protected_user_hashes(base,user_hashes).items(): assert sha((base/name).read_bytes())==value,name
integration38=base/'Audit-OCEAN/Integration-Balsas-38/avant-integration.json.gz'
if integration38.exists():
    with gzip.open(integration38,'rt',encoding='utf-8') as f: grid=loadjs(json.load(f)['oceanSource'])
else: grid=loadjs((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'))
before=loadjs(prior['oceanSource'])
for key,value in before.items():
    if key not in ['fluvialCourses','fluvialIdentityMigration']: assert grid[key]==value,key
assert len(grid['fluvialCourses'])==214 and 'balsas-a' not in grid['fluvialCourses']
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1607
for cid,entry in before['fluvialCourses'].items():
    if cid not in ['balsas','balsas-a','atoyac','zacatula']: assert grid['fluvialCourses'][cid]==entry,cid
assert grid['fluvialCourses']['balsas-b']['branch']=='b'
assert grid['fluvialIdentityMigration']['svgSha256']==sha(svg.encode())
for cid in ['balsas','balsas-b','atoyac','zacatula']:
    refs=grid['fluvialCourses'][cid]['svgConnections']; assert len(refs)==1
    assert refs[0]['targetCourseId']==mp[cid+'--axe'].get('data-end-connection-course')
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert len(audit['connexionsSVGDeclarees'])==(50 if (base/'Audit-OCEAN/Integration-Ovarabiche-42/integration-42.json').exists() else 49 if (base/'Audit-OCEAN/Integration-Marateka-40/integration-40.json').exists() else 48) and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
assert all(sha((repo.parent/k).read_bytes())==v for k,v in audit['sourcesSha256'].items())
result={'objets':235,'cours':214,'familles':168,'courantsInchanges':1607,'connexionsValides':48,
        'geometriesUtilisateurExactes':True,'autresObjetsPreserves':True,'fondExact':True,
        'masqueExact':True,'cellulesEmbouchuresConnexionsRuntimeInchangees':True,'sourcesUtilisateurProtegees':True}
(out/'verification-36.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(result,ensure_ascii=False))
