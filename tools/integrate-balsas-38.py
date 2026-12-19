"""Intègre l'export Balsas validé, retire 61_9 et les ancrages obsolètes autorisés."""
from pathlib import Path
import json, gzip, hashlib, copy

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Balsas-38';out.mkdir(exist_ok=True)
proofpath=out/'integration-38.json'
assert not proofpath.exists(),'Intégration déjà effectuée.'
sha=lambda b:hashlib.sha256(b).hexdigest()
files={'oceanSource':repo/'js/ocean-hex-grid.js','exportSource':base/'ocean-hex-grid→Balsas.js',
       'svgSource':base/'pavillon-noir-reference-fluviale.svg','zonesSource':repo/'js/zones-data.js'}
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg')}
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
before=load(source['oceanSource']);export=load(source['exportSource']);grid=copy.deepcopy(export)
sector={'balsas','balsas-b','atoyac','zacatula','zacatula-harbor'}
review=json.loads((base/'Audit-OCEAN/Revue-export-Balsas/revue-export.json').read_text(encoding='utf-8'))
assert set(export)==set(before) and len(export['cells'])==len(before['cells'])==14744
assert set(export['cells'])==set(before['cells'])
for key in set(export)-{'cells','fluvialCourses','fluvialConnections','fluvialMouths'}:assert export[key]==before[key],key
assert set(export['fluvialCourses'])==set(before['fluvialCourses'])
assert len(export['fluvialCourses'])==214
for cid,entry in export['fluvialCourses'].items():
    if cid not in sector:assert entry==before['fluvialCourses'][cid],cid
    else:assert {k:v for k,v in entry.items() if k!='terminalPolicy'}=={k:v for k,v in before['fluvialCourses'][cid].items() if k!='terminalPolicy'},cid
assert all(export['fluvialCourses'][cid]['terminalPolicy']=={'type':'junction'} for cid in sector-{'zacatula-harbor'})
assert export['fluvialCourses']['zacatula-harbor']['terminalPolicy']=={'type':'sea','mouthMode':'single'}
assert export['cells']['53_10']['natureNav']=='fluviale'
assert not export['cells']['61_9'].get('fluvialCurrents')
assert not any(export['cells']['61_9'].get(k) for k in ['speedKnot','xKnot','yKnot','coastalCurrent'])
assert [v['courseId'] for v in export['cells']['57_7']['fluvialCurrents']]==['balsas-b']
# Comparer aussi les affinements de directions du nouvel export utilisateur.
expected_cells=copy.deepcopy(before['cells'])
for row in review['cellulesModifiees']:expected_cells[row['cellule']]=row['apres']
assert export['cells']['53_10']=={**expected_cells['53_10'],'natureNav':'fluviale','natureNavSource':'manual'}
additional=[]
for key,c in export['cells'].items():
    if key in ['53_10','61_9']:continue
    if c!=expected_cells[key]:
        assert key in ['60_10','60_11','61_10'],key
        assert {k:v for k,v in c.items() if k!='fluvialCurrents'}=={k:v for k,v in expected_cells[key].items() if k!='fluvialCurrents'}
        assert [v['courseId'] for v in c['fluvialCurrents']]==[v['courseId'] for v in expected_cells[key]['fluvialCurrents']]
        for old,new in zip(expected_cells[key]['fluvialCurrents'],c['fluvialCurrents']):
            assert {k:v for k,v in old.items() if k not in ['xKnot','yKnot','dirToDeg','mouthCellKey']}=={k:v for k,v in new.items() if k not in ['xKnot','yKnot','dirToDeg','mouthCellKey']}
        additional.append({'cellule':key,'avantRevue':expected_cells[key]['fluvialCurrents'],'nouvelExport':c['fluvialCurrents']})
changed=[k for k in before['cells'] if export['cells'][k]!=before['cells'][k]]
assert len(changed)==31
for key in changed:
    assert 320<export['cells'][key]['x']<810 and 2260<export['cells'][key]['y']<2780
    assert all(v['courseId'] in sector for v in before['cells'][key].get('fluvialCurrents',[])+export['cells'][key].get('fluvialCurrents',[]))
newconnections=[c for c in export['fluvialConnections'] if c not in before['fluvialConnections']]
assert not [c for c in before['fluvialConnections'] if c not in export['fluvialConnections']]
assert len(newconnections)==4
assert {(c['fromCourseId'],c['toCourseId'],c['fromCellKey'],c['toCellKey'],c['type']) for c in newconnections}=={
    ('balsas','zacatula-harbor','62_11','62_11','junction'),('balsas-b','zacatula-harbor','62_10','62_10','junction'),
    ('atoyac','zacatula-harbor','62_11','62_11','junction'),('zacatula','atoyac','62_11','62_11','junction')}
assert [m for m in export['fluvialMouths'] if m['courseId'] in sector]==[{'courseId':'zacatula-harbor','cellKey':'63_10'}]
assert [m for m in export['fluvialMouths'] if m['courseId'] not in sector]==[m for m in before['fluvialMouths'] if m['courseId'] not in sector]
cleaned=[]
for key,c in grid['cells'].items():
    for i,v in enumerate(c.get('fluvialCurrents',[])):
        if v.get('courseId') in {'balsas','atoyac'} and v.get('mouthCellKey')=='62_10':
            cleaned.append({'cellule':key,'indexCourant':i,'courseId':v['courseId'],'valeurRetiree':'62_10'})
            del v['mouthCellKey']
assert len(cleaned)==14,len(cleaned)
removed=grid['cells'].pop('61_9')
for c in grid['fluvialConnections']:assert c['fromCellKey']!='61_9' and c['toCellKey']!='61_9'
assert not any(m['cellKey']=='61_9' for m in grid['fluvialMouths'])
metadata={}
for cid in sorted(sector):
    grid['fluvialCourses'][cid]['cellReconciliation']='valide-utilisateur-2026-12-18'
    metadata[cid]={'cellReconciliation':'valide-utilisateur-2026-12-18'}
for key,c in grid['cells'].items():
    ids=[v['courseId'] for v in c.get('fluvialCurrents',[])]
    assert len(ids)==len(set(ids)) and all(cid in grid['fluvialCourses'] for cid in ids)
assert len(grid['cells'])==14743
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1611
text=source['oceanSource'];text=text[:text.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+text[text.rfind('}')+1:]
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump(source,f,ensure_ascii=False)
proof={'date':'2026-12-18','sourceUtilisateur':files['exportSource'].name,'sourceSha256':sha(files['exportSource'].read_bytes()),
    'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},'sourcesSVGProtegees':protected,
    'cellulesModifieesUtilisateur':changed,'cellulesSupprimees':['61_9'],'celluleExportSupprimee':removed,
    'ancragesNettoyes':cleaned,'registreMetadataDerivees':metadata,'connexionsAjoutees':newconnections,'affinementsUtilisateurDepuisRevue':additional,
    'precision57_7':{'courseId':'balsas-b','distanceAxialePx':0.37402003002258566,'statut':'confirme-utilisateur','geometrieInchangee':True},
    'cours':214,'familles':168,'courantsApres':1611,'cellulesApres':14743,'connexionsSVGValides':48,
    'secteur':sorted(sector),'valeursPhysiquesExportConservees':True}
files['oceanSource'].write_text(text,encoding='utf-8',newline='\n')
for key in ['exportSource','svgSource','zonesSource']:assert sha(files[key].read_bytes())==proof['fichiersAvantSha256'][key]
assert all(sha((base/n).read_bytes())==v for n,v in protected.items())
proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
proofpath.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'courants':1611,'cellules':14743,'ancragesNettoyes':len(cleaned),'celluleSupprimee':'61_9','connexionsAjoutees':len(newconnections)}))
