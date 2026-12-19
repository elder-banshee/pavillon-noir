"""Vérification indépendante des corrections utilisateur après la revue 44."""
from pathlib import Path
import json,gzip,hashlib,xml.etree.ElementTree as ET,math
from svgpathtools import parse_path
from shapely.geometry import shape,Polygon,Point

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Revue-export-Orenoque-45'
def loadtext(s):return json.loads(s[s.index('{'):s.rfind('}')+1])
report=json.loads((out/'revue-export.json').read_text(encoding='utf-8'))
with gzip.open(base/'Audit-OCEAN/Revue-export-Orenoque-44/sources-revue.json.gz','rt',encoding='utf-8') as f:archive44=json.load(f)
old=loadtext(next(s for k,s in archive44.items() if k.endswith('Orenoque.js.js')))
grid=loadtext((base/'ocean-hex-grid→Orenoque.js.js').read_text(encoding='utf-8-sig'))
changed=sorted(k for k in set(old['cells'])|set(grid['cells']) if old['cells'].get(k)!=grid['cells'].get(k))
assert changed==['102_142','108_133','112_134'],changed
def flow(key,cid):return next(v for v in grid['cells'][key].get('fluvialCurrents',[]) if v['courseId']==cid)
for key,angle in [('108_133',90),('112_134',55)]:
 v=flow(key,'bariquicometo');assert v['dirToDeg']==angle
 assert v['speedKnot']==next(v for v in old['cells'][key]['fluvialCurrents'] if v['courseId']=='bariquicometo')['speedKnot']
 assert abs(v['xKnot']-v['speedKnot']*math.cos(math.radians(angle)))<.00051
 assert abs(v['yKnot']-v['speedKnot']*math.sin(math.radians(angle)))<.00051
assert not grid['cells']['102_142'].get('fluvialCurrents')
added=[c for c in grid['fluvialConnections'] if c not in old['fluvialConnections']]
removed=[c for c in old['fluvialConnections'] if c not in grid['fluvialConnections']]
expected={'type':'junction','fromCourseId':'uracoa','fromCellKey':'101_143','toCourseId':'europa','toCellKey':'101_144'}
assert added==[expected] and removed==[dict(expected,toCellKey='101_143')]
assert all(grid.get(k)==old.get(k) for k in set(grid)|set(old) if k not in ['cells','fluvialConnections'])
assert not report['modificationsCourantsHorsSecteur'] and not report['registresHorsSecteurModifies']
assert report['connexionsHorsSecteurIdentiques'] and report['embouchuresHorsSecteurIdentiques']
assert not report['directionsAExaminer']
for key,c in grid['cells'].items():
 cids=[v.get('courseId') for v in c.get('fluvialCurrents',[])]
 assert len(cids)==len(set(cids)) and all(cid in grid['fluvialCourses'] for cid in cids),key

user=ET.parse(base/'pavillon-noir-reference-fluviale-corrections-01.svg').getroot()
with gzip.open(base/'Audit-OCEAN/Revision-Orenoque-43/avant-revision.json.gz','rt',encoding='utf-8') as f:archive43=json.load(f)
older=ET.fromstring(archive43['correctionsSource'])
um={e.get('id'):e for e in user.iter() if e.get('id')};om={e.get('id'):e for e in older.iter() if e.get('id')}
renamed={'san-juan-monagas--axe_1_':'san-juan-monagas--axe'}
changed_geometry=[];new=[]
for key,e in um.items():
 prev=om.get(renamed.get(key,key))
 if prev is None:new.append(key);continue
 different=False
 if e.get('d') or prev.get('d'):different=parse_path(e.get('d',''))!=parse_path(prev.get('d',''))
 if e.get('points') or prev.get('points'):
  nums=lambda s:[float(x) for x in (s or '').replace(',',' ').split()]
  different=different or nums(e.get('points'))!=nums(prev.get('points'))
 if different:changed_geometry.append(renamed.get(key,key))
assert not new,new
assert sorted(changed_geometry)==['bariquicometo--axe','coyrama--axe','orenoque--axe-amont','orenoque--axe-aval','san-juan-monagas--axe']
assert (set(om)-set(um))=={'san-juan-monagas--axe'}
assert user.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in user.iter())
assert all(um[k].get('d')==om[k].get('d') for k in ['ocean-bounds-atlantique','ocean-bounds-pacifique'])

# The receiving cell may differ from the last cell carrying the tributary current.
obj=json.loads((out/'geometries-revue.json').read_text(encoding='utf-8'))
uracoa=next(o for o in obj if o['courseId']=='uracoa')
hexes={}
for key in ['101_143','101_144']:
 c=grid['cells'][key];hexes[key]=Polygon([(c['x']+grid['radiusPx']*math.cos(math.radians(30+j*60)),c['y']+grid['radiusPx']*math.sin(math.radians(30+j*60))) for j in range(6)])
assert hexes['101_144'].covers(Point(*uracoa['terminal']))
tail=shape(uracoa['geometry']).intersection(hexes['101_144']).length
assert tail<.4
assert any(v['courseId']=='uracoa' for v in grid['cells']['101_143']['fluvialCurrents'])
assert any(v['courseId']=='europa' for v in grid['cells']['101_144']['fluvialCurrents'])
link=next(v for v in report['raccords'] if v['declaration']==expected)
assert link['candidats'][0]['distanceCibleExactePx']<.1
assert all(hashlib.sha256((repo.parent/p).read_bytes()).hexdigest()==v for p,v in report['sourcesSha256'].items())
verification={'valide':True,'cellulesModifieesDepuis44':changed,'raccordCorrige':expected,'geometriesDifferentesDeLaSource43':sorted(changed_geometry),'aucunNouveauChangementGeometriqueHorsSecteur':True,'masquesUtilisateurIdentiquesSource43':True,'longueurTerminaleUracoaDansCelluleEuropaPx':tail,'courantsExport':sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values()),'sourcesInchangees':True,'integrationEffectuee':False}
(out/'verification-45.json').write_text(json.dumps(verification,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(verification,ensure_ascii=False,indent=2))
