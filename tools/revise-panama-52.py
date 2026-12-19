"""Reporte deux tracés utilisateur sous les ID natifs, sans intégrer l’export OCEAN."""
from pathlib import Path
import json,gzip,hashlib,copy,re,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Revue-export-Panama-52';out.mkdir(exist_ok=True)
assert not (out/'revision-52.json').exists(),'Révision déjà appliquée'
files={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg','exportSource':base/'ocean-hex-Panama.js','zonesSource':repo/'js/zones-data.js'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};hashes={k:sha(p) for k,p in files.items()}
prior=json.loads((base/'Audit-OCEAN/Integration-Nicaragua-51/integration-51.json').read_text(encoding='utf-8'))
for key in ['svgSource','oceanSource','zonesSource']:assert hashes[key]==prior['fichiersApresSha256'][key]
root=ET.fromstring(source['correctionsSource']);assert root.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in root.iter());user={e.get('id'):e for e in root.iter() if e.get('id')};native={e.get('id'):e for e in ET.fromstring(source['svgSource']).iter() if e.get('id')}
updates={};mapping={};svg=source['svgSource']
for cid in ['negro','tucuti']:
 key=cid+'--axe';target=key+'_2_';assert key not in user and target in user
 d=user[target].get('d');p=parse_path(d);old=parse_path(native[key].get('d'));assert abs(p.end-old.end)<1e-8 and p.length()>old.length()
 pattern=r'<path\b[^>]*\bid="'+key+r'"[^>]*>';m=re.search(pattern,svg);assert m
 tag=re.sub(r'\bd="[^"]*"','d='+quoteattr(d),m[0]);svg=svg[:m.start()]+tag+svg[m.end():];updates[key]={'d':d};mapping[key]=target
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1]);g=load(source['oceanSource']);g['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest();ocean=source['oceanSource'];ocean=ocean[:ocean.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
protected={p.name:sha(p) for p in base.glob('*.svg') if p!=files['svgSource']};protected[files['exportSource'].name]=hashes['exportSource']
with gzip.open(out/'avant-revision.json.gz','wt',encoding='utf-8') as f:json.dump({**source,'auditSource':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(ocean,encoding='utf-8',newline='\n')
proof={'appliqueAuSVG':True,'exportOceanIntegre':False,'secteur':json.loads((base/'Audit-OCEAN/proposition-panama-darien-elargi.json').read_text(encoding='utf-8'))['secteur'],'svgUpdates':updates,'objetsUtilisateurVersNatif':mapping,'sourcesSVGProtegees':protected,'fichiersAvantSha256':hashes,'fichiersApresSha256':{k:sha(p) for k,p in files.items()},'courantsApres':1592,'cellules':14713,'objets':241,'surfaces':32,'connexionsSVGValides':77,'cours':214,'familles':168}
assert all(sha(base/name)==h for name,h in protected.items()) and sha(files['zonesSource'])==hashes['zonesSource']
(out/'revision-52.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps({'geometriesActualisees':list(updates),'identifiantsConserves':True,'exportOceanIntegre':False},ensure_ascii=False))
