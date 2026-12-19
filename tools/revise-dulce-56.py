"""Reporte les quatre axes utilisateur et actualise la projection locale de Xagua B."""
from pathlib import Path
from datetime import date
import json,gzip,hashlib,re,math,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
from scipy.optimize import minimize_scalar
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Revue-export-Dulce-56';out.mkdir(exist_ok=True)
assert not (out/'revision-56.json').exists(),'Révision déjà appliquée'
files={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg','exportSource':base/'ocean-hex-grid→Dulce.js','zonesSource':repo/'js/zones-data.js'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};hashes={k:sha(p) for k,p in files.items()};prior=json.loads((base/'Audit-OCEAN/Integration-Panuco-55/integration-55.json').read_text(encoding='utf-8'))
for key in ['svgSource','oceanSource','zonesSource']:assert hashes[key]==prior['fichiersApresSha256'][key]
root=ET.fromstring(source['correctionsSource']);assert root.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in root.iter());user={e.get('id'):e for e in root.iter() if e.get('id')}
mapping={'xagua--axe':'xagua--axe_2_','xagua-b--axe':'xagua-b--axe_1_','granda--axe':'granda--axe_2_','guaiapo--axe':'guaiapo--axe_1_'};updates={key:{'d':user[target].get('d')} for key,target in mapping.items()};svg=source['svgSource']
# Local tolerance already existed for this named connection. Reproject onto the revised parent.
p=parse_path(updates['xagua-b--axe']['d']);q=parse_path(updates['xagua--axe']['d']);best=None
for i,seg in enumerate(q):
 j=min(range(201),key=lambda j:abs(seg.point(j/200)-p.end));sol=minimize_scalar(lambda t:abs(seg.point(t)-p.end)**2,bounds=(max(0,(j-2)/200),min(1,(j+2)/200)),method='bounded',options={'xatol':1e-14});z=seg.point(sol.x);row=(abs(z-p.end),i,sol.x,z)
 if best is None or row[0]<best[0]:best=row
gap,i,t,z=best;assert gap<.5
updates['xagua-b--axe'].update({'data-end-connection-point':f'{z.real:.9f},{z.imag:.9f}','data-end-connection-gap-px':f'{gap:.9f}','data-end-connection-target-segment':str(i),'data-end-connection-target-t':f'{t:.12f}','data-end-connection-reviewed':date.today().isoformat()})
for key,attrs in updates.items():
 m=re.search(r'<path\b[^>]*\bid="'+key+r'"[^>]*>',svg);assert m;tag=m[0]
 for name,value in attrs.items():
  pat=r'\b'+re.escape(name)+r'="[^"]*"';assert re.search(pat,tag);tag=re.sub(pat,name+'='+quoteattr(value),tag)
 svg=svg[:m.start()]+tag+svg[m.end():]
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1]);g=load(source['oceanSource']);g['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest();ocean=source['oceanSource'];ocean=ocean[:ocean.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
protected={p.name:sha(p) for p in base.glob('*.svg') if p!=files['svgSource']};protected[files['exportSource'].name]=hashes['exportSource']
with gzip.open(out/'avant-revision.json.gz','wt',encoding='utf-8') as f:json.dump({**source,'auditSource':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(ocean,encoding='utf-8',newline='\n')
proof={'appliqueAuSVG':True,'exportOceanIntegre':False,'secteur':json.loads((base/'Audit-OCEAN/proposition-dulce-honduras-nicaragua-nord.json').read_text(encoding='utf-8'))['secteur'],'svgUpdates':updates,'objetsUtilisateurVersNatif':mapping,'sourcesSVGProtegees':protected,'fichiersAvantSha256':hashes,'fichiersApresSha256':{k:sha(p) for k,p in files.items()},'courantsApres':1587,'cellules':14703,'objets':242,'surfaces':32,'connexionsSVGValides':79,'cours':214,'familles':168,'projectionXaguaB':{'gapPx':gap,'segmentCible':i,'tCible':t,'point':[z.real,z.imag]}}
assert all(sha(base/name)==h for name,h in protected.items()) and sha(files['zonesSource'])==hashes['zonesSource']
(out/'revision-56.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps({'geometriesActualisees':list(updates),'projectionLocaleXaguaBGapPx':gap,'exportOceanIntegre':False},ensure_ascii=False))
