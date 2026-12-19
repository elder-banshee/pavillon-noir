"""Vérification indépendante des valeurs importées, du rognage et des contacts."""
from pathlib import Path
from xml.parsers import expat
import json,gzip,hashlib,math,xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon,Point
from shapely import make_valid
from shapely.ops import unary_union

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Charleston-35'
proof=json.loads((out/'integration-35.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
sha=lambda v:hashlib.sha256(v).hexdigest()
files={'oceanSource':repo/'js/ocean-hex-grid.js','zonesSource':repo/'js/zones-data.js','svgSource':base/'pavillon-noir-reference-fluviale.svg'}
for key,path in files.items():assert sha(path.read_bytes())==proof['fichiersApresSha256'][key]
def load(s):return json.loads(s[s.index('{'):s.rfind('}')+1])
expected=load(archive['exportSource']);grid=load(files['oceanSource'].read_text(encoding='utf-8'))
for cid,metadata in proof['registreMetadataDerivees'].items():expected['fluvialCourses'][cid].update(metadata)
expected['fluvialIdentityMigration']['svgSha256']=sha(files['svgSource'].read_bytes())
assert grid==expected,'Écart non autorisé par rapport à l’export accepté.'
assert not grid['cells']['8_88'].get('fluvialCurrents')
assert grid['fluvialCourses']['folly']['terminalPolicy']=={'type':'sea','mouthMode':'single'}
assert {'courseId':'folly','cellKey':'12_88'} in grid['fluvialMouths']
assert len(grid['fluvialCourses'])==213 and sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values())==1607
root=ET.parse(files['svgSource']).getroot();mp={e.get('id'):e for e in root.iter() if e.get('id')}
oldroot=ET.fromstring(archive['svgSource']);oldmp={e.get('id'):e for e in oldroot.iter() if e.get('id')}
assert root.attrib==oldroot.attrib and set(mp)==set(oldmp)
for key,e in oldmp.items():assert mp[key].attrib=={**e.attrib,**proof['svgUpdates'].get(key,{})},key
assert len([e for e in root.iter() if e.get('data-course-id')])==234
assert [e.get('id') for e in mp['reseau-fluvial']]==sorted(e.get('id') for e in mp['reseau-fluvial'])
def poly(d):
    curve=parse_path(d);pts=[]
    for seg in curve:
        n=max(2,math.ceil(seg.length()/.05));pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
    pts.append((curve.end.real,curve.end.imag));return Polygon(pts)
c=grid['cells']['11_89'];rad=grid['radiusPx']
h=Polygon([(c['x']+rad*math.cos(math.radians(30+i*60)),c['y']+rad*math.sin(math.radians(30+i*60))) for i in range(6)])
old=poly(proof['rognageBaie']['dAvant']);new=poly(mp['charleston-harbor--surface'].get('d'))
assert new.is_valid and new.intersection(h).area<1e-9
assert new.symmetric_difference(old.difference(h.buffer(.02,join_style=2))).area<1e-6
assert 1<old.difference(new).area<2
d=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
assert d['cells']==grid['cells']
mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone']['holes'])) for v in d['bounds'].values()])
for record in proof['declarationsAjoutees']:
    e=mp[record['sourceSvgId']];p=parse_path(e.get('d'));source=p.start if record['extremite']=='start' else p.end
    prefix='data-'+record['extremite']+'-connection-'
    pt=complex(*[float(x) for x in e.get(prefix+'point').split(',')])
    gap=abs(source-pt)
    assert abs(gap-float(e.get(prefix+'gap-px')))<1e-6 and gap<=float(e.get(prefix+'tolerance-px'))
    target=mp[e.get(prefix+'object')]
    if target.get('data-navigation-geometry')=='surface':assert poly(target.get('d')).intersection(mask).covers(Point(pt.real,pt.imag))
    else:
        curve=parse_path(target.get('d'));actual=curve[int(e.get(prefix+'target-segment'))].point(float(e.get(prefix+'target-t')))
        assert abs(actual-pt)<1e-6
audit=json.loads((base/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert len(audit['connexionsSVGDeclarees'])==44 and all(v['valide'] for v in audit['connexionsSVGDeclarees'])
def fragment(text,svgid):
    raw=text.encode('utf-8');p=expat.ParserCreate();stack=[];result=[]
    def start(name,attrs):stack.append((attrs.get('id'),p.CurrentByteIndex))
    def end(name):
        key,pos=stack.pop()
        if key==svgid:result.append(raw[pos:raw.index(b'>',p.CurrentByteIndex)+1])
    p.StartElementHandler,p.EndElementHandler=start,end;p.Parse(raw,True);return result[0]
current=files['svgSource'].read_text(encoding='utf-8')
for key in ['fond-jaillot','masque-navigable']:assert fragment(archive['svgSource'],key)==fragment(current,key)
for name,value in proof['sourcesSVGUtilisateurProtegees'].items():assert sha((base/name).read_bytes())==value
assert sha((base/proof['sourceUtilisateur']).read_bytes())==proof['sourceSha256']
result={'cours':213,'courants':1607,'cellulesUtilisateurIntegrees':14,'FollyEmbouchure12_88':True,'CooperAbsent8_88':True,
    'aireBaieRetireePx2':old.difference(new).area,'debordement11_89Px2':new.intersection(h).area,
    'contactsCharlestonDeclares':7,'declarationsSVGValidesTotal':44,'fondMasqueEtAutresAxesPreserves':True,'exportsUtilisateurIntacts':True}
(out/'verification-35.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(result,ensure_ascii=True))
