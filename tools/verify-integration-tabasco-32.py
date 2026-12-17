"""Contrôle indépendant de l'export intégré et des trois retouches locales."""
from pathlib import Path
from xml.parsers import expat
import json,gzip,hashlib,math,xml.etree.ElementTree as ET
from shapely.geometry import Polygon,LineString,Point,box
from shapely import make_valid
from shapely.ops import unary_union
from svgpathtools import parse_path

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Tabasco-32'
proof=json.loads((out/'integration-32.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-integration.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
sha=lambda v:hashlib.sha256(v).hexdigest()
files={'oceanSource':repo/'js/ocean-hex-grid.js','zonesSource':repo/'js/zones-data.js','svgSource':base/'pavillon-noir-reference-fluviale.svg','assetSource':repo/'tools/assets/oceanbounds-mask.svg'}
for key,path in files.items():assert sha(path.read_bytes())==proof['fichiersApresSha256'][key]
for key,value in archive.items():assert sha(value.encode('utf-8'))==proof['fichiersAvantSha256'][key]
def loadjs(s):return json.loads(s[s.index('{'):s.rfind('}')+1])
expected=loadjs(archive['exportSource']);actual=loadjs(files['oceanSource'].read_text(encoding='utf-8'))
expected['fluvialIdentityMigration']['pendingCourseIds']=[]
expected['fluvialIdentityMigration']['svgSha256']=sha(files['svgSource'].read_bytes())
assert actual==expected,'Écart non autorisé par rapport à l’export utilisateur validé.'
assert len(actual['fluvialCourses'])==213 and not actual['fluvialIdentityMigration']['pendingCourseIds']
assert sum(len(c.get('fluvialCurrents',[])) for c in actual['cells'].values())==1600
diagnostic=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
assert diagnostic['bounds']==proof['masqueApres']
assert diagnostic['cells']==actual['cells']
def shape(bounds):return unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone']['holes'])) for v in bounds.values()])
oldmask=shape(proof['masqueAvant']);mask=shape(proof['masqueApres'])
delta=oldmask.symmetric_difference(mask)
assert delta.difference(unary_union([box(1833,3030,1857,3084),box(2050,2850,2105,2877)])).area<1e-6
assert proof['masqueAvant']['ocean-bounds-pacifique']==proof['masqueApres']['ocean-bounds-pacifique']
def pathline(d,step=.1):
    curve=parse_path(d);pts=[]
    for seg in curve:
        n=max(2,math.ceil(seg.length()/step));pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
    pts.append((curve.end.real,curve.end.imag));return LineString(pts)
root=ET.parse(files['svgSource']).getroot();mp={e.get('id'):e for e in root.iter() if e.get('id')}
oldroot=ET.fromstring(archive['svgSource']);oldmp={e.get('id'):e for e in oldroot.iter() if e.get('id')}
assert root.attrib==oldroot.attrib
assert set(mp)==set(oldmp)
for key,e in oldmp.items():
    attrs=dict(e.attrib)
    if key=='tabasco--axe':attrs['d']=proof['ajustementTabasco']['dApres']
    if key=='ocean-bounds-atlantique':attrs['d']=mp[key].get('d')
    assert mp[key].attrib==attrs,key
for key,value in proof['masqueApres'].items():
    parts=parse_path(mp[key].get('d')).continuous_subpaths()
    rings=[value['zone']['exterior']]+value['zone']['holes']
    assert len(parts)==len(rings)
    for path,ring in zip(parts,rings):
        points=[[seg.start.real,seg.start.imag] for seg in path]
        if points[-1]==points[0]:points.pop()
        expected_ring=ring[:-1] if ring[-1]==ring[0] else ring
        assert points==expected_ring,(key,len(points),len(expected_ring))
assert pathline(mp['tabasco-c--axe'].get('d')).difference(mask).length<1e-6
c=actual['cells']['69_38'];rad=actual['radiusPx']
h=Polygon([(c['x']+rad*math.cos(math.radians(30+i*60)),c['y']+rad*math.sin(math.radians(30+i*60))) for i in range(6)])
length=pathline(mp['tabasco--axe'].get('d')).intersection(h).length
assert length>.9 and proof['ajustementTabasco']['deplacementMaxPx']<.55
for ring in proof['ilesAjoutees']:assert mask.intersection(Polygon(ring)).area<1e-6
# Fond incorporé copié octet pour octet ; aucun export SVG utilisateur modifié.
def fragment(text,svgid):
    raw=text.encode('utf-8');parser=expat.ParserCreate();stack=[];result=[]
    def start(name,attrs):stack.append((name,attrs.get('id'),parser.CurrentByteIndex))
    def end(name):
        tag,key,pos=stack.pop()
        if key==svgid:result.append(raw[pos:raw.index(b'>',parser.CurrentByteIndex)+1])
    parser.StartElementHandler,parser.EndElementHandler=start,end;parser.Parse(raw,True)
    return result[0]
assert fragment(archive['svgSource'],'fond-jaillot')==fragment(files['svgSource'].read_text(encoding='utf-8'),'fond-jaillot')
for name,value in proof['sourcesSVGUtilisateurProtegees'].items():assert sha((base/name).read_bytes())==value
assert sha((base/proof['sourceUtilisateur']).read_bytes())==proof['sourceSha256']
asset=files['assetSource'].read_text(encoding='utf-8')
oldasset=archive['assetSource'];start=oldasset.index('>',oldasset.index('<svg'))+1
assert oldasset[start:oldasset.rfind('</svg>')] in asset
ET.fromstring(asset)
result={'cours':213,'courants':1600,'transitoires':0,'conformiteExportUtilisateur':True,'masqueSVGIdentiqueAuxBornesJS':True,
    'retouchesMasqueLocalesSeulement':True,'TabascoCEntierementDansMasque':True,'Tabasco69_38LongueurPx':length,
    'fondEtMetadonneesPreserves':True,'exportsUtilisateurInchanges':True,'aperçuNatifHorsSecteurPreserve':True}
(out/'verification-32.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(result,ensure_ascii=True))
