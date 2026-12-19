"""Contrôle indépendant de la préparation ou de l'intégration Madalena48."""
from pathlib import Path
import json,gzip,hashlib,copy,re,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point
from shapely import make_valid
from shapely.ops import unary_union
from scipy.optimize import minimize_scalar
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Madalena-48';integrated=(out/'integration-48.json').exists()
p=json.loads((out/('integration-48.json' if integrated else 'preparation-48.json')).read_text(encoding='utf-8'))
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
sha=lambda b:hashlib.sha256(b).hexdigest()
if integrated:
 with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:prior=json.load(f)
 svg=(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8');grid=load((repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'))
else:
 prior={'svgSource':(base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8'),'oceanSource':(repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'),'exportSource':(base/'ocean-hex-grid→Magdalena.js').read_text(encoding='utf-8-sig'),'correctionsSource':(base/'pavillon-noir-reference-fluviale-corrections.svg').read_text(encoding='utf-8')}
 svg=(out/'svg-prepare.svg').read_text(encoding='utf-8');grid=load((out/'export-prepare.js').read_text(encoding='utf-8'))
root=ET.fromstring(svg);mp={e.get('id'):e for e in root.iter() if e.get('id')};old={e.get('id'):e for e in ET.fromstring(prior['svgSource']).iter() if e.get('id')}
user={e.get('id'):e for e in ET.fromstring(prior['correctionsSource']).iter() if e.get('id')}
assert set(old)-set(mp)==set(p['idsRetires']) and set(mp)-set(old)==set(p['nouveauxObjets'])
assert set(p['idsRetires'])=={'connexions-a-declarer','dulce--repere-entree-izabal','dulce--repere-sortie-izabal','dulce--repere-entree-golfete','dulce--repere-sortie-golfete'}
assert all(not old[key].get('data-course-id') for key in p['idsRetires'])
for key,e in old.items():
 if key in p['idsRetires']:continue
 attrs={k:v for k,v in e.attrib.items() if k not in p['svgAttributsRetires'].get(key,[])};attrs.update(p['svgUpdates'].get(key,{}));assert mp[key].attrib==attrs,key
for key,attrs in p['nouveauxObjets'].items():
 assert mp[key].attrib==attrs and mp[key].tag.endswith('}polygon')
 assert mp[key].get('points')==user[key].get('points')
cutmap={c['svgId']:c for c in p['coupesAppliquees']};assert len(cutmap)==4
for key,uk in p['geometriesUtilisateurImportees'].items():
 actual=parse_path(cutmap[key]['dAvant'] if key in cutmap else mp[key].get('d'));expected=parse_path(user[uk].get('d'));assert actual==expected,key
for key,c in cutmap.items():
 before=parse_path(c['dAvant']);after=parse_path(mp[key].get('d'));assert after.start==before.start
 assert all(a==b for a,b in zip(before[:len(after)-1],after[:len(after)-1]))
 seg=before[len(after)-1];j=min(range(1001),key=lambda j:abs(seg.point(j/1000)-after.end));sol=minimize_scalar(lambda t:abs(seg.point(t)-after.end)**2,bounds=(max(0,(j-2)/1000),min(1,(j+2)/1000)),method='bounded',options={'xatol':1e-14})
 assert max(abs(after[-1].point(t)-seg.point(sol.x*t)) for t in [0,.25,.5,.75,1])<1e-5,key
 assert abs(before.length()-after.length()-c['longueurRetireePx'])<1e-7
for layer in ['fond-jaillot','masque-navigable']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,prior['svgSource'],re.S)[0]
assert [e.get('id') for e in mp['reseau-fluvial']]==sorted(e.get('id') for e in mp['reseau-fluvial'])
expected=load(prior['exportSource']);refs={c[k] for c in expected['fluvialConnections'] for k in ['fromCellKey','toCellKey']}|{m['cellKey'] for m in expected['fluvialMouths']}
for key,c in p['cellulesSupprimees'].items():
 assert expected['cells'].pop(key)==c and key not in refs
 assert not any(c.get(k) for k in ['natureNav','domain','fluvialCurrents','speedKnot','xKnot','yKnot','calmeRenseigne'])
for row in p['ancragesNettoyes']:
 v=expected['cells'][row['cellule']]['fluvialCurrents'][row['index']];assert v['courseId']==row['courseId'] and v.pop('mouthCellKey')==row['ancienneValeur']
for cid,metadata in p['registreMetadataDerivees'].items():expected['fluvialCourses'][cid].update(metadata)
expected['fluvialIdentityMigration']['svgSha256']=sha(svg.encode());assert grid==expected
assert grid['cells']['102_100']['fluvialCurrents'][0]['dirToDeg']==235
assert len(grid['cells'])==14722 and len(p['cellulesSupprimees'])==21 and len(p['ancragesNettoyes'])==85
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1600
assert len(grid['fluvialCourses'])==214 and len({c['watercourseId'] for c in grid['fluvialCourses'].values()})==168
assert len([e for e in mp.values() if e.get('data-course-id')])==239
assert sum(e.get('data-navigation-geometry')=='surface' for e in mp.values() if e.get('data-course-id'))==30
before=load(prior['oceanSource'])
for key,c in before['cells'].items():assert [v for v in c.get('fluvialCurrents',[]) if v['courseId'] not in p['secteur']]==[v for v in grid['cells'].get(key,{}).get('fluvialCurrents',[]) if v['courseId'] not in p['secteur']],key
assert all(sha((base/name).read_bytes())==v for name,v in p['sourcesSVGProtegees'].items())
assert sha((repo/'js/zones-data.js').read_bytes())==p['fichiersAvantSha256']['zonesSource']
diag=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'));mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in diag['bounds'].values()]);curves={};surfaces={}
for key,e in mp.items():
 if not e.get('data-course-id'):continue
 if e.get('data-navigation-geometry')!='surface':curves[key]=parse_path(e.get('d'));continue
 if e.get('points'):
  vals=[float(x) for x in e.get('points').replace(',',' ').split()];poly=Polygon(list(zip(vals[::2],vals[1::2])))
 else:
  pts=[]
  for s in parse_path(e.get('d')):
   n=max(2,math.ceil(s.length()/.1));pts.extend((s.point(j/n).real,s.point(j/n).imag) for j in range(n))
  poly=Polygon(pts)
 surfaces[key]=make_valid(poly).intersection(mask)
count=0
for key,path in curves.items():
 for side in ['start','end']:
  pre='data-'+side+'-connection-';e=mp[key]
  if e.get(pre+'status')!='declaree-verifiee':continue
  count+=1;target=e.get(pre+'object');point=complex(*[float(x) for x in e.get(pre+'point').split(',')]);origin=path.start if side=='start' else path.end;gap=abs(origin-point)
  assert mp[target].get('data-course-id')==e.get(pre+'course')
  assert gap<=float(e.get(pre+'tolerance-px'))+1e-8 and abs(gap-float(e.get(pre+'gap-px')))<1e-6,key
  if target in surfaces:assert surfaces[target].distance(Point(point.real,point.imag))<.001
  else:assert abs(curves[target][int(e.get(pre+'target-segment'))].point(float(e.get(pre+'target-t')))-point)<1e-6,key
assert count==71
result={'valide':True,'integrationEffectuee':integrated,'cours':214,'familles':168,'objets':239,'axes':209,'surfaces':30,'cellules':14722,'courants':1600,'cellulesVidesSupprimeesExport':21,'cellulesSupprimeesEnPlusDuNatif47':14,'ancragesNettoyes':len(p['ancragesNettoyes']),'coupesExactes':4,'declarationsSVGValides':count,'calqueVisuelRetire':True,'geometriesUtilisateurEtSourcesProtegees':True,'direction102_100':grid['cells']['102_100']['fluvialCurrents'][0]['dirToDeg']}
(out/('verification-48.json' if integrated else 'verification-preparation-48.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
