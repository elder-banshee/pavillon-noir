"""Intègre l'export Charleston corrigé et retire le débordement de la baie."""
from pathlib import Path
from xml.sax.saxutils import quoteattr
import json,gzip,math,re,hashlib,xml.etree.ElementTree as ET
from scipy.optimize import minimize_scalar
from svgpathtools import parse_path
from shapely.geometry import Polygon,LineString,Point
from shapely import make_valid
from shapely.ops import unary_union

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Charleston-35';out.mkdir(exist_ok=True)
proof_file=out/'integration-35.json';assert not proof_file.exists(),'Intégration déjà effectuée.'
sha=lambda v:hashlib.sha256(v).hexdigest()
files={'oceanSource':repo/'js/ocean-hex-grid.js','zonesSource':repo/'js/zones-data.js','svgSource':base/'pavillon-noir-reference-fluviale.svg','exportSource':base/'ocean-hex-grid→Charleston.js'}
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
source_hash=sha(files['exportSource'].read_bytes())
def load(s):return json.loads(s[s.index('{'):s.rfind('}')+1])
grid=load(source['exportSource']);before=load(source['oceanSource'])
sector=['stono','cooper','ashley','five-fathom-creek','wando','folly','green-creek','rat-island-creek','charleston-harbor']
assert grid['fluvialCourses']['folly']['terminalPolicy']=={'type':'sea','mouthMode':'single'}
assert {'courseId':'folly','cellKey':'12_88'} in grid['fluvialMouths']
assert not grid['cells']['8_88'].get('fluvialCurrents')
assert len(grid['cells'])==len(before['cells'])==14744
changes=[k for k in grid['cells'] if grid['cells'][k]!=before['cells'][k]]
assert len(changes)==14
for key in changes:
    c=grid['cells'][key];assert 4280<c['x']<4530 and 335<c['y']<585
    assert {k:v for k,v in c.items() if k!='fluvialCurrents'}=={k:v for k,v in before['cells'][key].items() if k!='fluvialCurrents'}
for key,cell in grid['cells'].items():
    ids=[v.get('courseId') for v in cell.get('fluvialCurrents',[])]
    assert len(ids)==len(set(ids)) and all(cid in grid['fluvialCourses'] for cid in ids)
assert sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1607
root=ET.fromstring(source['svgSource']);mp={e.get('id'):e for e in root.iter() if e.get('id')}
diagnostic=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone']['holes'])) for v in diagnostic['bounds'].values()])
def poly(curve):
    pts=[]
    for seg in curve:
        n=max(2,math.ceil(seg.length()/.05));pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
    pts.append((curve.end.real,curve.end.imag));return Polygon(pts)
def hexagon(key):
    c=grid['cells'][key];rad=grid['radiusPx']
    return Polygon([(c['x']+rad*math.cos(math.radians(30+i*60)),c['y']+rad*math.sin(math.radians(30+i*60))) for i in range(6)])
old_d=mp['charleston-harbor--surface'].get('d');oldcurve=parse_path(old_d);raw=poly(oldcurve)
assert raw.is_valid
h=hexagon('11_89');cut=h.buffer(.02,join_style=2)
edge=LineString([(oldcurve[5].start.real,oldcurve[5].start.imag),(oldcurve[5].end.real,oldcurve[5].end.imag)])
cross=edge.intersection(cut);assert cross.geom_type=='LineString'
ends=sorted(list(cross.coords),key=lambda p:edge.project(Point(*p)))
corners=[p for p in list(cut.exterior.coords)[:-1] if raw.covers(Point(*p))];assert len(corners)==1
new_points=[ends[0],corners[0],ends[1]]
replacement=''.join('L'+format(x,'.9f')+','+format(y,'.9f') for x,y in new_points)+'L4436,484'
assert old_d.count('L4436,484')==1
new_d=old_d.replace('L4436,484',replacement)
trimmed=poly(parse_path(new_d));assert trimmed.is_valid and trimmed.intersection(h).area<1e-9
assert trimmed.symmetric_difference(raw.difference(cut)).area<1e-6
assert raw.difference(trimmed).area<2
effective=trimmed.intersection(mask)
updates={'charleston-harbor--surface':{'d':new_d}}
declarations=[]
relations=[('ashley','end','charleston-harbor'),('cooper','end','charleston-harbor'),('wando','end','charleston-harbor'),('folly','start','charleston-harbor'),('green-creek','start','stono'),('green-creek','end','folly'),('rat-island-creek','start','folly')]
for cid,side,target in relations:
    sid=cid+'--axe';targetid=target+('--surface' if target=='charleston-harbor' else '--axe')
    curve=parse_path(mp[sid].get('d'));point=curve.start if side=='start' else curve.end
    if target=='charleston-harbor':
        assert effective.covers(Point(point.real,point.imag));projected=point;gap=0;segment=None;t=None;method='contact-reel-surface-masque'
    else:
        targetcurve=parse_path(mp[targetid].get('d'));best=None
        for i,seg in enumerate(targetcurve):
            sol=minimize_scalar(lambda t:abs(seg.point(t)-point)**2,bounds=(0,1),method='bounded',options={'xatol':1e-14})
            for value in [0.,1.,float(sol.x)]:
                candidate=(abs(seg.point(value)-point),i,value,seg.point(value))
                if best is None or candidate[0]<best[0]:best=candidate
        gap,segment,t,projected=best;assert gap<.5;method='projection-courbe-exacte'
    prefix='data-'+side+'-connection-'
    attrs={prefix+'course':target,prefix+'object':targetid,prefix+'point':format(projected.real,'.9f')+','+format(projected.imag,'.9f'),
        prefix+'gap-px':format(gap,'.9f'),prefix+'tolerance-px':'0.5',prefix+'status':'declaree-verifiee',prefix+'reviewed':'2026-12-18',prefix+'method':method}
    if segment is not None:attrs.update({prefix+'target-segment':str(segment),prefix+'target-t':format(t,'.15f')})
    updates.setdefault(sid,{}).update(attrs)
    declarations.append({'sourceSvgId':sid,'sourceCourseId':cid,'extremite':side,'targetCourseId':target,'targetSvgId':targetid,'gapPx':gap,'point':[projected.real,projected.imag]})
def patch(text,svgid,attrs):
    pattern=r'<path\b[^>]*\sid="'+re.escape(svgid)+r'"[^>]*>'
    def replace(m):
        fragment=m.group()
        for key,value in attrs.items():
            if re.search(r'(?<=\s)'+re.escape(key)+r'=',fragment):fragment,n=re.subn(r'(?<=\s)'+re.escape(key)+r'="[^"]*"',lambda _:key+'='+quoteattr(value),fragment,count=1);assert n==1
            else:
                assert fragment.endswith('/>');fragment=fragment[:-2]+' '+key+'='+quoteattr(value)+'/>'
        return fragment
    text,n=re.subn(pattern,replace,text);assert n==1;return text
svg=source['svgSource']
for svgid,attrs in updates.items():svg=patch(svg,svgid,attrs)
newroot=ET.fromstring(svg);newmp={e.get('id'):e for e in newroot.iter() if e.get('id')}
assert root.attrib==newroot.attrib and set(mp)==set(newmp)
for key,e in mp.items():assert newmp[key].attrib=={**e.attrib,**updates.get(key,{})},key
assert len([e for e in newroot.iter() if e.get('data-course-id')])==234
derived={}
for cid in sector:
    refs=[]
    for e in newroot.iter():
        if e.get('data-course-id')!=cid:continue
        for side in ['start','end']:
            target=e.get('data-'+side+'-connection-course')
            if target:refs.append({'sourceSvgId':e.get('id'),'extremite':side,'targetCourseId':target,'targetSvgId':e.get('data-'+side+'-connection-object') or e.get('data-'+side+'-connection-svg'),'status':e.get('data-'+side+'-connection-status','declaree')})
    grid['fluvialCourses'][cid]['svgConnections']=refs
    grid['fluvialCourses'][cid]['cellReconciliation']='valide-utilisateur-2026-12-18'
    derived[cid]={'svgConnections':refs,'cellReconciliation':'valide-utilisateur-2026-12-18'}
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode('utf-8'))
with gzip.open(out/'avant-integration.json.gz','wt',encoding='utf-8') as f:json.dump(source,f,ensure_ascii=False)
ocean=source['oceanSource'];ocean=ocean[:ocean.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
proof={'date':'2026-12-18','sourceUtilisateur':files['exportSource'].name,'sourceSha256':source_hash,
    'fichiersAvantSha256':{k:sha(v.encode('utf-8')) for k,v in source.items()},
    'fichiersApresSha256':{k:sha(v.encode('utf-8')) for k,v in {'oceanSource':ocean,'svgSource':svg,'zonesSource':source['zonesSource']}.items()},
    'svgUpdates':updates,'declarationsAjoutees':declarations,'registreMetadataDerivees':derived,
    'rognageBaie':{'dAvant':old_d,'dApres':new_d,'pointsAjoutes':new_points,'margeHexagonePx':.02,'aireRetireePx2':raw.difference(trimmed).area,'airePraticableRetireePx2':raw.intersection(mask).difference(effective).area,'aireResiduelle11_89Px2':effective.intersection(h).area},
    'cellulesModifieesUtilisateur':changes,'courantsApres':1607,'sourcesSVGUtilisateurProtegees':protected,
    'masqueInchange':True,'valeursPhysiquesExportConservees':True,'secteur':sector}
files['svgSource'].write_text(svg,encoding='utf-8',newline='\n');files['oceanSource'].write_text(ocean,encoding='utf-8',newline='\n')
assert sha(files['exportSource'].read_bytes())==source_hash
assert sha(files['zonesSource'].read_bytes())==proof['fichiersAvantSha256']['zonesSource']
assert protected=={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=files['svgSource']}
proof_file.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'courants':1607,'cellulesIntegrees':len(changes),'aireBaieRetireePx2':proof['rognageBaie']['aireRetireePx2'],'surface11_89':proof['rognageBaie']['aireResiduelle11_89Px2'],'connexionsDeclareesSVG':len(declarations)},ensure_ascii=True))
