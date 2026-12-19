"""Intègre Florida, surface terminale utilisateur et masque courant."""
from pathlib import Path
from datetime import date
from xml.sax.saxutils import quoteattr
import json,gzip,copy,hashlib,re,subprocess,xml.etree.ElementTree as ET
from shapely.geometry import Polygon,shape
from shapely.ops import unary_union
from shapely import make_valid
repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';review=b/'Audit-OCEAN/Revue-export-Floride-57';out=b/'Audit-OCEAN/Integration-Floride-57';out.mkdir(exist_ok=True);assert not (out/'integration-57.json').exists()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1]);r=json.loads((review/'revue-export.json').read_text(encoding='utf-8'));ids=set(r['secteur'])
files={'natif':repo/'js/ocean-hex-grid.js','export':b/'ocean-hex-grid→Florida.js','svg':b/'pavillon-noir-reference-fluviale.svg','zones':repo/'js/zones-data.js','corrections':b/'pavillon-noir-reference-fluviale-corrections.svg'};src={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
assert all(sha(files[k])==r['sourcesSha256'][k] for k in ['natif','svg','export'])
raw=load(src['export']);g=copy.deepcopy(raw);prior=load(src['natif'])
with gzip.open(review/'avant-revue.json.gz','rt',encoding='utf-8') as f:assert raw==load(json.load(f)['export'])
for k in prior['cells']:
 assert [v for v in prior['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]==[v for v in raw['cells'][k].get('fluvialCurrents',[]) if v['courseId'] not in ids]
before=json.loads((b/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))['bounds'];js="const fs=require('fs'),vm=require('vm');let c={};vm.createContext(c);vm.runInContext(fs.readFileSync('js/zones-data.js','utf8')+';this.b=ZONES_OCEAN_BOUNDS',c);process.stdout.write(JSON.stringify(c.b));";after=json.loads(subprocess.check_output(['node','-e',js],cwd=repo,encoding='utf-8'));changed=[k for k in after if after[k]!=before[k]];assert changed==['ocean-bounds-atlantique']
geom=lambda a:unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in a.values()]);mask=geom(after);delta=mask.symmetric_difference(geom(before));assert delta.bounds==(3104.,380.,4071.,1698.)
svg=src['svg'];updates={}
for key in changed:
 z=after[key]['zone'];d=' '.join(' '.join(('M' if i==0 else 'L')+str(p[0])+','+str(p[1]) for i,p in enumerate(ring))+' Z' for ring in [z['exterior']]+z.get('holes',[]))
 def replace(m):
  t,n=re.subn(r'(?<=\s)d="[^"]*"',lambda _:'d='+quoteattr(d),m[0],count=1);assert n==1;return t
 svg,n=re.subn(r'<path\b[^>]*\sid="'+key+r'"[^>]*>',replace,svg);assert n==1;updates[key]={'d':d}
user=ET.fromstring(src['corrections']);assert user.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in user.iter());u=next(e for e in user.iter() if e.get('id')=='del-spirito-sancto--surface');assert u.tag.endswith('polygon')
attrs={'id':'del-spirito-sancto--surface','inkscape:label':'Rio del Spirito Sancto — surface terminale','data-course-id':'del-spirito-sancto','data-watercourse-id':'del-spirito-sancto','data-river-name':'Rio del Spirito Sancto','data-branch':'main','data-status':'identifie','data-navigation-geometry':'surface','data-feature-type':'surface-fluviale','data-feature-name':'Rio del Spirito Sancto — partie terminale','data-geometry-mask-policy':'intersection-masque-navigable-existant','data-routing-support':'a-implementer','data-user-revision-source':u.get('id'),'data-user-geometry-confirmed':date.today().isoformat(),'data-zone-editor-status':'mise-a-jour-differee','data-batch':'57-import-utilisateur','points':u.get('points'),'fill':'none','stroke':'#7a39a4','stroke-width':'2.5'}
tag='<polygon '+' '.join(k+'='+quoteattr(v) for k,v in attrs.items())+' />';m=re.search(r'<path\b[^>]*\sid="del-spirito-sancto--axe"[^>]*>',svg);assert m and m[0].endswith('/>');svg=svg[:m.end()]+'\n  '+tag+svg[m.end():]
refs={v[k] for v in g['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{v['cellKey'] for v in g['fluvialMouths']};removed=r['cellulesVidesSupprimeesCopie'];assert set(removed)=={'11_54','11_60','12_46'}
for k in removed:
 c=g['cells'].pop(k);assert k not in refs and not c.get('fluvialCurrents') and not c.get('natureNav') and not c.get('domain') and c['source']=='calm' and c['dirToDeg'] is None
 assert all(c[n]==0 for n in ['xKnot','yKnot','speedKnot','maxSpeedKnot'])
assert not r['ancragesObsoletesNettoyesCopie'];status={cid:{'cellReconciliation':'valide-utilisateur-'+date.today().isoformat()} for cid in sorted(ids)}
status['del-spirito-sancto']['svgObjects']=copy.deepcopy(g['fluvialCourses']['del-spirito-sancto']['svgObjects'])+[{'id':attrs['id'],'geometry':'surface','featureName':attrs['data-feature-name']}]
for cid,v in status.items():g['fluvialCourses'][cid].update(v)
g['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest();assert len(g['cells'])==14695 and sum(len(c.get('fluvialCurrents',[])) for c in g['cells'].values())==1580
protected={p.name:sha(p) for p in b.glob('*.svg') if p!=files['svg']};protected[files['export'].name]=sha(files['export'])
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump({**src,'boundsAvant':before,'boundsApres':after,'audit':(b/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
ocean=src['natif'];ocean=ocean[:ocean.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
proof={'date':date.today().isoformat(),'appliqueAuNatif':True,'secteur':sorted(ids),'cellulesSupprimees':removed,'ancragesObsoletesNettoyes':[],'registreMetadataDerivees':status,'svgUpdates':updates,'objetsAjoutes':[attrs['id']],'attributsObjetAjoute':attrs,'sourcesSVGProtegees':protected,'fichiersAvantSha256':{'oceanSource':sha(files['natif']),'svgSource':sha(files['svg'])},'masqueApres':after,'deltaEmprise':list(delta.bounds),'deltaAirePx2':delta.area,'courantsApres':1580,'cellules':14695,'objets':243,'surfaces':33,'connexionsSVGValides':79,'cours':214,'familles':168,'coupesAppliquees':[]}
files['svg'].write_text(svg,encoding='utf-8',newline='\n');files['natif'].write_text(ocean,encoding='utf-8',newline='\n');proof['fichiersApresSha256']={'oceanSource':sha(files['natif']),'svgSource':sha(files['svg']),'zonesSource':sha(files['zones'])};assert all(sha(b/name)==h for name,h in protected.items())
(out/'integration-57.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');(out/'ocean-hex-grid-Florida-base-integree-57.js').write_text(ocean,encoding='utf-8',newline='\n');print({'integre':True,'cellules':14695,'courants':1580,'surfaceAjoutee':attrs['id']})
