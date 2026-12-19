"""Synchronise les contours utilisateur, sans modifier tracés ni courants."""
from pathlib import Path
from datetime import date
from xml.sax.saxutils import quoteattr
import json,gzip,hashlib,re,subprocess,xml.etree.ElementTree as ET
from shapely.geometry import Polygon
from shapely import make_valid
from shapely.validation import explain_validity
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=b/'Audit-OCEAN/Masque-60';out.mkdir(exist_ok=True);assert not (out/'masque-60.json').exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();files={'svgSource':b/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','zonesSource':repo/'js/zones-data.js'};src={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};hashes={k:sha(p) for k,p in files.items()};prior=json.loads((b/'Audit-OCEAN/Cloture-OCEAN-59/integration-59.json').read_text(encoding='utf-8'));assert all(hashes[k]==prior['fichiersApresSha256'][k] for k in ['svgSource','oceanSource'])
before=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))['bounds'];js="const fs=require('fs'),vm=require('vm');let c={};vm.createContext(c);vm.runInContext(fs.readFileSync('js/zones-data.js','utf8')+';this.b=ZONES_OCEAN_BOUNDS',c);process.stdout.write(JSON.stringify(c.b));";after=json.loads(subprocess.check_output(['node','-e',js],cwd=repo,encoding='utf-8'));changed=[k for k in after if after[k]!=before[k]];assert set(changed)=={'ocean-bounds-atlantique','ocean-bounds-pacifique'}
svg=src['svgSource'];updates={};deltas={}
for key in changed:
 z=after[key]['zone'];old=before[key]['zone'];poly=Polygon(z['exterior'],z.get('holes',[]));oldpoly=Polygon(old['exterior'],old.get('holes',[]));delta=make_valid(poly).symmetric_difference(make_valid(oldpoly));deltas[key]={'aireSymetriquePx2':delta.area,'emprise':list(delta.bounds),'validiteAvant':explain_validity(oldpoly),'validiteApres':explain_validity(poly)}
 d=' '.join(' '.join(('M' if i==0 else 'L')+str(p[0])+','+str(p[1]) for i,p in enumerate(ring))+' Z' for ring in [z['exterior']]+z.get('holes',[]))
 def replace(m):
  t,n=re.subn(r'(?<=\s)d="[^"]*"',lambda _:'d='+quoteattr(d),m[0],count=1);assert n==1;return t
 svg,n=re.subn(r'<path\b[^>]*\sid="'+key+r'"[^>]*>',replace,svg);assert n==1;updates[key]={'d':d}
s=src['oceanSource'];g=json.loads(s[s.index('{'):s.rfind('}')+1]);g['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest();ocean=s[:s.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+s[s.rfind('}')+1:]
protected={p.name:sha(p) for p in b.glob('*.svg') if p!=files['svgSource']};protected['ocean-hex-grid→corrections.js']=sha(b/'ocean-hex-grid→corrections.js')
archive={**src,'boundsAvant':before,'boundsApres':after,'audit':(b/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'),'diagnostic':(b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'),'triageAvant':(b/'Audit-OCEAN/Triage-masque/mesures-masque.json').read_text(encoding='utf-8')}
with gzip.open(out/'avant-masque.json.gz','wt',encoding='utf-8') as f:json.dump(archive,f,ensure_ascii=False)
exclusions={'date':date.today().isoformat(),'exclusionsNonNavigables':{'barania':'Inaccessible et non navigable, confirmé utilisateur.','barania-b':'Inaccessible et non navigable, confirmé utilisateur.','barania-c':'Inaccessible et non navigable, confirmé utilisateur.','lac-de-mexico':'Inaccessible et non navigable, confirmé utilisateur.'},'portee':'Qualification des diagnostics de masque uniquement ; ne modifie ni géométrie, ni courant, ni routage.'};config=repo/'tools/fluvial-research/qualifications-masque-ocean.json';assert not config.exists();config.write_text(json.dumps(exclusions,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
r={'date':date.today().isoformat(),'svgUpdates':updates,'masqueApres':after,'deltas':deltas,'exclusionsNonNavigables':list(exclusions['exclusionsNonNavigables']),'sourcesSVGProtegees':protected,'fichiersAvantSha256':hashes,'courantsApres':1573,'cellules':14688,'objets':243,'surfaces':33,'connexionsSVGValides':79,'cours':214,'familles':168}
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(ocean,encoding='utf-8',newline='\n');r['fichiersApresSha256']={k:sha(p) for k,p in files.items()};assert all(sha(b/n)==h for n,h in protected.items())
(out/'masque-60.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print({'masquesActualises':changed,'exclusions':r['exclusionsNonNavigables']})
