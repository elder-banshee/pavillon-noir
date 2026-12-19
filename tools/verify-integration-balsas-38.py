"""Compare intégralement la grille à l'export accepté et aux exceptions autorisées."""
from pathlib import Path
import json,gzip,hashlib,copy
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Balsas-38'
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
proof=read(out/'integration-38.json')
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
before=load(archive['oceanSource']);export=load(archive['exportSource'])
later_file=base/'Audit-OCEAN/Revision-Marateka-39/avant-revision.json.gz'
later=None
if later_file.exists():
    with gzip.open(later_file,'rt',encoding='utf-8') as f:later=json.load(f)
grid=load(later['oceanSource'] if later else (repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'))
expected=copy.deepcopy(export);deleted=expected['cells'].pop('61_9')
assert not deleted.get('fluvialCurrents')
cleaned=[]
for key,c in expected['cells'].items():
    for i,v in enumerate(c.get('fluvialCurrents',[])):
        if v.get('courseId') in {'balsas','atoyac'} and v.get('mouthCellKey')=='62_10':
            cleaned.append((key,i,v['courseId']));del v['mouthCellKey']
assert len(cleaned)==14
for cid in proof['secteur']:expected['fluvialCourses'][cid]['cellReconciliation']='valide-utilisateur-2026-12-18'
assert grid==expected,'Écart hors exceptions : suppression, ancrages ou statut dérivé.'
assert set(before['cells'])-set(grid['cells'])=={'61_9'} and not set(grid['cells'])-set(before['cells'])
changed={k for k in before['cells'] if before['cells'][k]!=grid['cells'].get(k)}
assert changed==set(proof['cellulesModifieesUtilisateur'])
for key in set(before['cells'])-changed:assert grid['cells'][key]==before['cells'][key]
assert grid['cells']['57_7']==export['cells']['57_7']
assert grid['cells']['53_10']['natureNav']=='fluviale'
assert grid['fluvialCourses']['balsas-b']['terminalPolicy']=={'type':'junction'}
assert any(c=={'type':'junction','fromCourseId':'balsas-b','fromCellKey':'62_10','toCourseId':'zacatula-harbor','toCellKey':'62_10'} for c in grid['fluvialConnections'])
assert len(grid['cells'])==14743
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1611
assert len(grid['fluvialCourses'])==214 and len({v['watercourseId'] for v in grid['fluvialCourses'].values()})==168
assert not any(c[k]=='61_9' for c in grid['fluvialConnections'] for k in ['fromCellKey','toCellKey'])
assert not any(m['cellKey']=='61_9' for m in grid['fluvialMouths'])
assert hashlib.sha256(archive['exportSource'].encode('utf-8')).hexdigest()==proof['sourceSha256']
assert (hashlib.sha256(later['svgSource'].encode()).hexdigest() if later else sha(base/'pavillon-noir-reference-fluviale.svg'))==proof['fichiersAvantSha256']['svgSource']
assert hashlib.sha256(archive['zonesSource'].encode()).hexdigest()==proof['fichiersAvantSha256']['zonesSource']
if later:
    user_hashes=read(later_file.parent/'revision-39.json')['sourcesSVGProtegees']
    from fluvial_verification_context import protected_user_hashes
    user_hashes=protected_user_hashes(base,user_hashes)
    assert all(sha(base/name)==value for name,value in user_hashes.items())
else:assert all(sha(base/name)==value for name,value in proof['sourcesSVGProtegees'].items())
audit=read(base/'Audit-OCEAN/audit-complet.json')
assert all(sha(repo.parent/name)==value for name,value in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees'])==(50 if (base/'Audit-OCEAN/Integration-Ovarabiche-42/integration-42.json').exists() else 49 if (base/'Audit-OCEAN/Integration-Marateka-40/integration-40.json').exists() else 48) and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
assert not any(c.get('cellule')=='61_9' for c in audit['conflits'])
result={'cellules':14743,'cours':214,'familles':168,'courants':1611,'connexionsSVGValides':48,
    'exportConformeHorsExceptionsAutorisees':True,'ancragesNettoyes':14,'cellule61_9Supprimee':True,
    'courant57_7ConfirmeExact':True,'valeursPhysiquesExportExactes':True,'autresSecteursPreserves':True,'svgMasqueEtSourcesUtilisateurInchanges':True}
(out/'verification-38.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(result,ensure_ascii=False))
