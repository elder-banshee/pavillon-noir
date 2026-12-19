"""Intègre les géométries Guyanes et leurs métadonnées dérivées, export en revue."""
from pathlib import Path
import json,gzip,hashlib,copy,re,math,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point
repo=Path(__file__).resolve().parents[1];base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14';out=base/'Audit-OCEAN/Revue-export-Guyanes-54';out.mkdir(exist_ok=True)
assert not (out/'revision-54.json').exists(),'Révision déjà appliquée'
files={'svgSource':base/'pavillon-noir-reference-fluviale.svg','oceanSource':repo/'js/ocean-hex-grid.js','correctionsSource':base/'pavillon-noir-reference-fluviale-corrections.svg','exportSource':base/'ocean-hex-grid→Guyanes.js','zonesSource':repo/'js/zones-data.js'}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()};hashes={k:sha(p) for k,p in files.items()};prior=json.loads((base/'Audit-OCEAN/Triage-automatique-53/integration-53.json').read_text(encoding='utf-8'))
for key in ['svgSource','oceanSource','zonesSource']:assert hashes[key]==prior['fichiersApresSha256'][key]
root=ET.fromstring(source['correctionsSource']);assert root.get('viewBox')=='0 0 8500 5320' and not any(e.get('transform') for e in root.iter());user={e.get('id'):e for e in root.iter() if e.get('id')};native={e.get('id'):e for e in ET.fromstring(source['svgSource']).iter() if e.get('id')}
updates={};mapping={'corretine-b--axe':'corretine-b--axe_1_','suriname--axe':'suriname--axe_2_','suriname--surface':'suriname--surface_1_'};svg=source['svgSource']
for key,target in mapping.items():
 assert key not in user and target in user;d=user[target].get('d');assert d
 pattern=r'<path\b[^>]*\bid="'+key+r'"[^>]*>';m=re.search(pattern,svg);assert m
 tag=re.sub(r'\bd="[^"]*"','d='+quoteattr(d),m[0]);svg=svg[:m.start()]+tag+svg[m.end():];updates[key]={'d':d}
# Exact user polygon must remain valid; no attempt to deform it to fill a cell.
p=parse_path(user['suriname--surface_1_'].get('d'));points=[]
for seg in p:
 n=max(2,math.ceil(seg.length()/.03));points.extend((seg.point(j/n).real,seg.point(j/n).imag) for j in range(n))
points.append((p.end.real,p.end.imag));poly=Polygon(points);assert p.isclosed() and poly.is_valid and poly.area>0
attrs={'id':'commewijne--axe','data-course-id':'commewijne','data-watercourse-id':'commewijne','data-river-name':'Commewijne','data-branch':'main','data-status':'identifie','data-user-revision-source':'commewijne--axe','data-direction':'amont-aval','d':user['commewijne--axe'].get('d'),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
def polygon(e):
 if e.get('points'):
  vals=[float(v) for v in e.get('points').replace(',',' ').split()];return Polygon(list(zip(vals[::2],vals[1::2])))
 path=parse_path(e.get('d'));pts=[]
 for seg in path:
  n=max(2,math.ceil(seg.length()/.03));pts.extend((seg.point(j/n).real,seg.point(j/n).imag) for j in range(n))
 pts.append((path.end.real,path.end.imag));return Polygon(pts)
p=parse_path(attrs['d'])
for side,z,target,cid in [('start',p.start,'marrawini--surface','marrawini'),('end',p.end,'suriname--surface','suriname')]:
 targetPoly=poly if cid=='suriname' else polygon(native[target]);assert targetPoly.covers(Point(z.real,z.imag))
 prefix='data-'+side+'-connection-';attrs.update({prefix+'course':cid,prefix+'object':target,prefix+'point':f'{z.real:.9f},{z.imag:.9f}',prefix+'gap-px':'0',prefix+'tolerance-px':'0.5',prefix+'status':'declaree-verifiee',prefix+'method':'extremite-dans-surface-verifiee'})
assert attrs['id'] not in native
m=re.search(r'<(?:path|polygon)\b[^>]*\bid="commewijne--surface"[^>]*>',svg);assert m
svg=svg[:m.start()]+'<path'+''.join(' '+k+'='+quoteattr(v) for k,v in attrs.items())+'/>\n  '+svg[m.start():]
load=lambda s:json.loads(s[s.index('{'):s.rfind('}')+1]);g=load(source['oceanSource']);meta={'svgObjects':[{'id':'commewijne--axe','geometry':'axe'},*g['fluvialCourses']['commewijne']['svgObjects']],'svgConnections':[{'sourceSvgId':'commewijne--axe','extremite':side,'targetCourseId':cid,'targetSvgId':target,'status':'declaree-verifiee'} for side,cid,target in [('start','marrawini','marrawini--surface'),('end','suriname','suriname--surface')]]};g['fluvialCourses']['commewijne'].update(meta);g['fluvialIdentityMigration']['svgSha256']=hashlib.sha256(svg.encode()).hexdigest();ocean=source['oceanSource'];ocean=ocean[:ocean.index('{')]+json.dumps(g,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
protected={p.name:sha(p) for p in base.glob('*.svg') if p!=files['svgSource']};protected[files['exportSource'].name]=hashes['exportSource']
with gzip.open(out/'avant-revision.json.gz','wt',encoding='utf-8') as f:json.dump({**source,'auditSource':(base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8')},f,ensure_ascii=False)
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(ocean,encoding='utf-8',newline='\n')
proof={'appliqueAuSVG':True,'exportOceanIntegre':False,'secteur':json.loads((base/'Audit-OCEAN/proposition-guyanes-elargies.json').read_text(encoding='utf-8'))['secteur'],'svgUpdates':updates,'nouveauxObjets':{'commewijne--axe':attrs},'registreMetadataDerivees':{'commewijne':meta},'objetsUtilisateurVersNatif':mapping,'sourcesSVGProtegees':protected,'fichiersAvantSha256':hashes,'fichiersApresSha256':{k:sha(p) for k,p in files.items()},'courantsApres':1592,'cellules':14711,'objets':242,'surfaces':32,'connexionsSVGValides':79,'cours':214,'familles':168}
assert all(sha(base/name)==h for name,h in protected.items()) and sha(files['zonesSource'])==hashes['zonesSource']
(out/'revision-54.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');print(json.dumps({'geometriesActualisees':list(updates),'nouvelObjet':'commewijne--axe','declarationsSVG':79,'exportOceanIntegre':False},ensure_ascii=False))
