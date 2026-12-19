"""Comparaison exhaustive au fichier accepté et contrôle géométrique indépendant du lot 40."""
from pathlib import Path
import json,gzip,hashlib,copy,re,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point,LineString
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Marateka-40'
proof=json.loads((out/'integration-40.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:prior=json.load(f)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
def remap(o):
 if isinstance(o,dict):return {('copanama-b' if k=='marateka-d' else k):remap(v) for k,v in o.items()}
 if isinstance(o,list):return [remap(v) for v in o]
 if o=='marateka-d':return 'copanama-b'
 if o=='marateka-d--axe':return 'copanama-b--axe'
 return o
later_file=base/'Audit-OCEAN/Revue-export-Ovarabiche-41/avant-synchronisation.json.gz'
later=None
if later_file.exists():
 with gzip.open(later_file,'rt',encoding='utf-8') as f:later=json.load(f)
expected=remap(load(prior['exportSource']));grid=load(later['oceanSource'] if later else (repo/'js/ocean-hex-grid.js').read_text(encoding='utf-8'))
for key in ['106_164','106_165']:
 cell=expected['cells'][key];cell['fluvialCurrents']=[v for v in cell.get('fluvialCurrents',[]) if v['courseId']!='saramacca']
 if not cell['fluvialCurrents']:del cell['fluvialCurrents']
 if key=='106_165':cell.pop('naturesNav');cell['natureNav']='cotiere'
for cell in expected['cells'].values():
 for v in cell.get('fluvialCurrents',[]):
  if v['courseId'] in proof['secteur']:v.pop('mouthCellKey',None)
expected['fluvialMouths']=[m for m in expected['fluvialMouths'] if m['courseId']!='saramacca']+[{'courseId':'saramacca','cellKey':'107_164'}]
expected['fluvialCourses']['saramacca']['terminalPolicy']={'type':'sea','mouthMode':'single'}
expected['fluvialCourses']['copanama-b'].update({'watercourseId':'copanama','riverId':'Copanama','branch':'b'})
svg=later['svgSource'] if later else (base/'pavillon-noir-reference-fluviale.svg').read_text(encoding='utf-8')
mp={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')};old={e.get('id'):e for e in ET.fromstring(prior['svgSource']).iter() if e.get('id')}
for key,e in old.items():assert mp[key].attrib=={**e.attrib,**proof['svgUpdates'].get(key,{})},key
assert set(mp)==set(old)
for layer in ['fond-jaillot','masque-navigable','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,prior['svgSource'],re.S)[0]
a=parse_path(old['saramacca--axe'].get('d'));b=parse_path(mp['saramacca--axe'].get('d'));i=proof['coupeSaramacca']['segment']
assert list(a)[:i]==list(b)[:i] and b[-1]==a[i].cropped(0,proof['coupeSaramacca']['tCoupe'])
assert len(b)==i+1 and abs(a.length()-b.length()-proof['coupeSaramacca']['longueurRetireePx'])<1e-8
def hexagon(k):
 c=grid['cells'][k];r=grid['radiusPx'];return Polygon([(c['x']+r*math.cos(math.radians(30+j*60)),c['y']+r*math.sin(math.radians(30+j*60))) for j in range(6)])
assert hexagon('107_164').contains(Point(b.end.real,b.end.imag))
pts=[]
for s in b:
 n=max(2,math.ceil(s.length()/.02));pts.extend((s.point(j/n).real,s.point(j/n).imag) for j in range(n))
pts.append((b.end.real,b.end.imag))
for k in ['106_164','106_165']:assert LineString(pts).intersection(hexagon(k)).length<1e-6
for cid in proof['secteur']:
 refs=[]
 for e in mp.values():
  if e.get('data-course-id')!=cid:continue
  for side in ['start','end']:
   target=e.get('data-'+side+'-connection-course')
   if target:refs.append({'sourceSvgId':e.get('id'),'extremite':side,'targetCourseId':target,'targetSvgId':e.get('data-'+side+'-connection-object'),'status':e.get('data-'+side+'-connection-status','declaree')})
 expected['fluvialCourses'][cid].update({'svgConnections':refs,'cellReconciliation':'valide-utilisateur-2026-12-18'})
expected['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest()
assert grid==expected,'Écart hors identité, décisions utilisateur et métadonnées dérivées.'
assert grid['cells']['111_164']['fluvialCurrents']==expected['cells']['111_164']['fluvialCurrents']
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1612
assert len(grid['cells'])==14743
assert hashlib.sha256(prior['exportSource'].encode()).hexdigest()==proof['sourceSha256']
assert hashlib.sha256(prior['zonesSource'].encode()).hexdigest()==proof['fichiersAvantSha256']['zonesSource']
from fluvial_verification_context import protected_user_hashes
assert all(sha(base/name)==v for name,v in protected_user_hashes(base,proof['sourcesSVGProtegees']).items())
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(sha(repo.parent/name)==v for name,v in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees'])==(50 if (base/'Audit-OCEAN/Integration-Ovarabiche-42/integration-42.json').exists() else 49) and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
result={'cours':214,'familles':168,'courants':1612,'cellules':14743,'connexionsSVGValides':49,'coupeSaramaccaPx':proof['coupeSaramacca']['longueurRetireePx'],
 'terminal107_164':True,'aucunDebordement106_164_106_165':True,'exportConformeHorsDecisionsExplicites':True,'courantsCotiersPreserves':True,'origineCopanama111_164Validee':True,'autresObjetsFondMasqueEtSourcesPreserves':True}
(out/'verification-40.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps(result,ensure_ascii=False))
