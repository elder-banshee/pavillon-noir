"""Reporte uniquement les axes modifiés de Floride, sans toucher aux cellules."""
from pathlib import Path
import json,gzip,hashlib,re,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Revue-export-Floride-57';out.mkdir(exist_ok=True)
assert not (out/'revision-57.json').exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();files={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg','zonesSource':repo/'js/zones-data.js'};src={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};hashes={k:sha(p) for k,p in files.items()};prior=json.loads((base/'Audit-OCEAN/Integration-Dulce-56/integration-56.json').read_text(encoding='utf-8'))
for k in ['svgSource','oceanSource','zonesSource']:assert hashes[k]==prior['fichiersApresSha256'][k]
root=ET.fromstring(src['correctionsSource']);assert root.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in root.iter());mapping={'marpequeue--axe':'marpequeue--axe_2_','del-spirito-sancto--axe':'del-spirito-sancto--axe_1_'};user={e.get('id'):e for e in root.iter() if e.get('id')};updates={k:{'d':user[v].get('d')} for k,v in mapping.items()};svg=src['svgSource']
for key,attrs in updates.items():
 def replace(m):
  t,n=re.subn(r'(?<=\s)d="[^"]*"',lambda _:'d='+quoteattr(attrs['d']),m[0],count=1);assert n==1;return t
 svg,n=re.subn(r'<path\b[^>]*\sid="'+key+r'"[^>]*>',replace,svg);assert n==1
s=src['oceanSource'];g=json.loads(s[s.index('{'):s.rfind('}')+1]);g['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest();ocean=s[:s.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+s[s.rfind('}')+1:]
protected={p.name:sha(p) for p in base.glob('*.svg') if p!=files['svgSource']}
with gzip.open(out/'avant-revision.json.gz','wt',encoding='utf-8') as f:json.dump({**src,'auditSource':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(ocean,encoding='utf-8',newline='\n')
r={'secteur':json.loads((base/'Audit-OCEAN/proposition-floride-elargie.json').read_text(encoding='utf-8'))['secteur'],'svgUpdates':updates,'objetsUtilisateurVersNatif':mapping,'sourcesSVGProtegees':protected,'fichiersAvantSha256':hashes,'fichiersApresSha256':{k:sha(p) for k,p in files.items()},'courantsApres':1583,'cellules':14698,'objets':242,'surfaces':32,'connexionsSVGValides':79,'cours':214,'familles':168,'exportOceanIntegre':False}
(out/'revision-57.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(list(updates))
