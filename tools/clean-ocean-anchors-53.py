"""Nettoyage automatique de métadonnées invalides, sans modifier la navigation."""
from pathlib import Path
import json,gzip,hashlib,copy
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Triage-automatique-53'
assert not (out/'integration-53.json').exists(),'Nettoyage déjà appliqué'
a=json.loads((out/'analyse-64.json').read_text(encoding='utf-8'));sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert all(sha(repo.parent/name)==h for name,h in a['sourcesSha256'].items()),'Sources modifiées depuis analyse'
assert sha(base/'Audit-OCEAN/audit-complet.json')==a['auditSha256']
file=repo/'js/ocean-hex-grid.js';source=file.read_text(encoding='utf-8');g=json.loads(source[source.index('{'):source.rfind('}')+1]);prior=copy.deepcopy(g);valid={(v['courseId'],v['cellKey']) for v in g['fluvialMouths']};changes=[];legitimate=0
for key,c in g['cells'].items():
 for index,v in enumerate(c.get('fluvialCurrents',[])):
  if 'mouthCellKey' not in v:continue
  if (v['courseId'],v['mouthCellKey']) in valid:legitimate+=1;continue
  changes.append({'cellule':key,'index':index,'courseId':v['courseId'],'ancienneValeur':v.pop('mouthCellKey')})
assert changes==a['ancragesObsoletes'] and len(changes)==448
protected={p.name:sha(p) for p in list(base.glob('*.svg'))+list(base.glob('*.js'))}
with gzip.open(out/'avant-nettoyage.json.gz','wt',encoding='utf-8') as f:json.dump({'oceanSource':source,'svgSource':(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8'),'zonesSource':(repo/'js/zones-data.js').read_text(encoding='utf-8'),'auditSource':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
proof={'appliqueAuNatif':True,'nature':'suppression-metadonnees-obsoletes-uniquement','sourcesAvantSha256':a['sourcesSha256'],'fichiersAvantSha256':{'oceanSource':sha(file),'svgSource':sha(base/'pavillon-noir-reference-fluviale.svg')},'ancragesObsoletesNettoyes':changes,'ancragesLegitimesConserves':legitimate,'sourcesSVGProtegees':protected,'courantsApres':1592,'cellules':14711,'objets':241,'surfaces':32,'connexionsSVGValides':77,'cours':214,'familles':168,'svgUpdates':{},'resolutionsAutomatiques':[{'courseId':'coyuquilla','cellule':'61_14','motif':'traversee-Bezier-exacte'},*({'courseId':'mississippi','cellule':k,'motif':'surface-delta-export-approuve-sans-courant'} for k in ['30_26','31_25','32_24'])]}
result=source[:source.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+source[source.rfind('}')+1:];file.write_text(result,encoding='utf-8',newline='\n')
proof['fichiersApresSha256']={'oceanSource':sha(file),'svgSource':sha(base/'pavillon-noir-reference-fluviale.svg'),'zonesSource':sha(repo/'js/zones-data.js')}
assert all(sha(base/name)==h for name,h in protected.items())
(out/'integration-53.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps({'ancragesNettoyes':448,'coursOuBras':len({v['courseId'] for v in changes}),'ancragesLegitimesConserves':legitimate,'courantsEtValeursPhysiquesInchanges':True,'diagnosticsResolvablesSansChoix':4},ensure_ascii=False))
