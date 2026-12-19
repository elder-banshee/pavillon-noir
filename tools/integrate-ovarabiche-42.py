"""Intègre le secteur validé et sa connexion exacte, sans changement de forme."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json,gzip,copy,re,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path
repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Ovarabiche-42';out.mkdir(exist_ok=True)
proofpath=out/'integration-42.json';assert not proofpath.exists(),'Intégration déjà effectuée.'
sha=lambda b:hashlib.sha256(b).hexdigest()
files={'oceanSource':repo/'js/ocean-hex-grid.js','svgSource':base/'pavillon-noir-reference-fluviale.svg','zonesSource':repo/'js/zones-data.js','exportSource':base/'ocean-hex-grid→Ovarabiche.js'}
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1])
before=load(source['oceanSource']);grid=load(source['exportSource']);sector={'ovarabiche','cano-bariquen'}
protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
review=json.loads((base/'Audit-OCEAN/Revue-export-Ovarabiche-41/revue-export.json').read_text(encoding='utf-8'))
assert set(grid)==set(before) and set(grid['cells'])==set(before['cells']) and len(grid['cells'])==14743
expected=copy.deepcopy(before['cells'])
for row in review['cellulesModifiees']:expected[row['cellule']]=row['apres']
assert grid['cells']==expected
assert len(review['cellulesModifiees'])==6
for k in set(grid)-{'cells','fluvialMouths','fluvialCourses','fluvialConnections','fluvialIdentityMigration'}:assert grid[k]==before[k],k
assert set(grid['fluvialCourses'])==set(before['fluvialCourses'])
for cid,entry in grid['fluvialCourses'].items():
 if cid not in sector:assert entry==before['fluvialCourses'][cid],cid
 else:
  assert {k:v for k,v in entry.items() if k!='terminalPolicy'}=={k:v for k,v in before['fluvialCourses'][cid].items() if k!='terminalPolicy'}
  assert entry['terminalPolicy']=={'type':'sea','mouthMode':'single'}
fork={'type':'fork','fromCourseId':'ovarabiche','fromCellKey':'97_142','toCourseId':'cano-bariquen','toCellKey':'97_142'}
assert [c for c in grid['fluvialConnections'] if c not in before['fluvialConnections']]==[fork]
assert all(c in grid['fluvialConnections'] for c in before['fluvialConnections'])
assert [m for m in grid['fluvialMouths'] if m['courseId'] in sector]==[{'courseId':'ovarabiche','cellKey':'96_145'},{'courseId':'cano-bariquen','cellKey':'95_144'}]
assert [m for m in grid['fluvialMouths'] if m['courseId'] not in sector]==[m for m in before['fluvialMouths'] if m['courseId'] not in sector]
root=ET.fromstring(source['svgSource']);mp={e.get('id'):e for e in root.iter() if e.get('id')}
p=parse_path(mp['cano-bariquen--axe'].get('d')).start;target=parse_path(mp['ovarabiche--axe'].get('d'))
assert target[24].point(0)==p==complex(7067.2,4183.7)
attrs={'data-start-connection-course':'ovarabiche','data-start-connection-object':'ovarabiche--axe',
 'data-start-connection-point':f'{p.real:.9f},{p.imag:.9f}','data-start-connection-gap-px':'0','data-start-connection-tolerance-px':'0.5',
 'data-start-connection-status':'declaree-verifiee','data-start-connection-reviewed':'2026-12-18','data-start-connection-method':'contact-axe-exact',
 'data-start-connection-target-segment':'24','data-start-connection-target-t':'0'}
def replace(m):
 frag=m.group()
 for k,v in attrs.items():
  pat=r'(?<=\s)'+re.escape(k)+r'="[^"]*"'
  if re.search(pat,frag):frag=re.sub(pat,lambda _:k+'='+quoteattr(v),frag,count=1)
  else:frag=frag[:-2]+' '+k+'='+quoteattr(v)+'/>'
 return frag
svg,n=re.subn(r'<path\b[^>]*\sid="cano-bariquen--axe"[^>]*>',replace,source['svgSource']);assert n==1
nm={e.get('id'):e for e in ET.fromstring(svg).iter() if e.get('id')};assert set(nm)==set(mp)
for key,e in mp.items():assert nm[key].attrib=={**e.attrib,**(attrs if key=='cano-bariquen--axe' else {})},key
for layer in ['fond-jaillot','masque-navigable','connexions-a-declarer']:
 pat=r'<g\b[^>]*\sid="'+layer+r'"[^>]*>.*?</g>';assert re.search(pat,svg,re.S)[0]==re.search(pat,source['svgSource'],re.S)[0]
cleaned=[]
for key,c in grid['cells'].items():
 for j,v in enumerate(c.get('fluvialCurrents',[])):
  if v['courseId'] in sector and 'mouthCellKey' in v:
   cleaned.append({'cellule':key,'index':j,'courseId':v['courseId'],'ancienneValeur':v.pop('mouthCellKey')})
assert len(cleaned)==9 and all(v['courseId']=='ovarabiche' and v['ancienneValeur']=='95_144' for v in cleaned)
metadata={}
for cid in sector:
 refs=[]
 for e in nm.values():
  if e.get('data-course-id')!=cid:continue
  for side in ['start','end']:
   if e.get('data-'+side+'-connection-course'):refs.append({'sourceSvgId':e.get('id'),'extremite':side,'targetCourseId':e.get('data-'+side+'-connection-course'),'targetSvgId':e.get('data-'+side+'-connection-object'),'status':e.get('data-'+side+'-connection-status','declaree')})
 grid['fluvialCourses'][cid].update({'svgConnections':refs,'cellReconciliation':'valide-utilisateur-2026-12-18'})
 metadata[cid]={'svgConnections':refs,'cellReconciliation':'valide-utilisateur-2026-12-18'}
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode())
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1613
text=source['oceanSource'];text=text[:text.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+text[text.rfind('}')+1:]
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump(source,f,ensure_ascii=False)
proof={'date':'2026-12-18','sourceUtilisateur':files['exportSource'].name,'sourceSha256':sha(files['exportSource'].read_bytes()),
 'fichiersAvantSha256':{k:sha(p.read_bytes()) for k,p in files.items()},'sourcesSVGProtegees':protected,
 'svgUpdates':{'cano-bariquen--axe':attrs},'registreMetadataDerivees':metadata,'ancragesNettoyes':cleaned,'forkIntegre':fork,
 'secteur':sorted(sector),'cours':214,'familles':168,'courantsApres':1613,'cellules':14743,'connexionsSVGValides':50,
 'valeursPhysiquesExportExactes':True,'geometriesFondMasqueInchanges':True}
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(text,encoding='utf-8',newline='\n')
for k in ['zonesSource','exportSource']:assert sha(files[k].read_bytes())==proof['fichiersAvantSha256'][k]
assert all(sha((base/name).read_bytes())==v for name,v in protected.items())
proof['fichiersApresSha256']={k:sha(p.read_bytes()) for k,p in files.items()}
proofpath.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'courants':1613,'ancragesNettoyes':9,'connexionsSVGValides':50,'exportIntegre':True}))
