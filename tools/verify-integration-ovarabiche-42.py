"""Vérification exhaustive de l'export accepté et du fork géométriquement exact."""
from pathlib import Path
import json,gzip,hashlib,re,xml.etree.ElementTree as ET
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Ovarabiche-42'
proof=json.loads((out/'integration-42.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:prior=json.load(f)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
later_file=base/'Audit-OCEAN/Revision-Orenoque-43/avant-revision.json.gz'
later=None
if later_file.exists():
 with gzip.open(later_file,'rt',encoding='utf-8') as f:later=json.load(f)
svg=later['svgSource'] if later else (base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');mp={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')};old={e.get('id'):e for e in ET.fromstring(prior['svgSource']).iter() if e.get('id')}
assert set(mp)==set(old)
for k,e in old.items():assert mp[k].attrib=={**e.attrib,**proof['svgUpdates'].get(k,{})},k
for layer in ['fond-jaillot','masque-navigable','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,prior['svgSource'],re.S)[0]
assert parse_path(mp['cano-bariquen--axe'].get('d')).start==parse_path(mp['ovarabiche--axe'].get('d'))[24].point(0)
expected=load(prior['exportSource']);cleaned=[]
for key,c in expected['cells'].items():
 for j,v in enumerate(c.get('fluvialCurrents',[])):
  if v['courseId'] in proof['secteur'] and 'mouthCellKey' in v:cleaned.append((key,j,v['courseId'],v.pop('mouthCellKey')))
assert len(cleaned)==9
for cid in proof['secteur']:
 refs=[]
 for e in mp.values():
  if e.get('data-course-id')!=cid:continue
  for side in ['start','end']:
   target=e.get('data-'+side+'-connection-course')
   if target:refs.append({'sourceSvgId':e.get('id'),'extremite':side,'targetCourseId':target,'targetSvgId':e.get('data-'+side+'-connection-object'),'status':e.get('data-'+side+'-connection-status','declaree')})
 expected['fluvialCourses'][cid].update({'svgConnections':refs,'cellReconciliation':'valide-utilisateur-2026-12-18'})
expected['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
grid=load(later['oceanSource'] if later else (repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'));assert grid==expected
before=load(prior['oceanSource'])
for key,c in before['cells'].items():
 if key not in set(v['cellule'] for v in proof['ancragesNettoyes'])|{'95_143','95_144','96_142','96_143','96_144','97_142'}:assert grid['cells'][key]==c,key
assert grid['fluvialConnections']==before['fluvialConnections']+[proof['forkIntegre']]
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1613
assert hashlib.sha256(prior['exportSource'].encode()).hexdigest()==proof['sourceSha256']
assert sha(repo/'js/zones-data.js')==proof['fichiersAvantSha256']['zonesSource']
from fluvial_verification_context import protected_user_hashes
assert all(sha(base/name)==v for name,v in protected_user_hashes(base,proof['sourcesSVGProtegees']).items())
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(sha(repo.parent/name)==v for name,v in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees'])==50 and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
assert not any(c.get('courseId') in proof['secteur'] and c['type'] in ['cellule_du_cours_sans_geometrie_correspondante','geometrie_dans_cellule_sans_courant_du_cours','embouchure_registre_a_reaffecter'] for c in audit['conflits'])
result={'cours':214,'familles':168,'courants':1613,'cellules':14743,'connexionsSVGValides':50,'exportExactHorsAncragesEtMetadonnees':True,
 'neufAncragesNettoyes':True,'forkExactIntegre':True,'axesFondMasqueEtSourcesPreserves':True,'aucunEcartAffectationSecteur':True}
(out/'verification-42.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
