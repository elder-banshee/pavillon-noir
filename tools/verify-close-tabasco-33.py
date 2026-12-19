"""Vérification indépendante des ultimes corrections et de l'instruction 66_43."""
from pathlib import Path
from xml.parsers import expat
import json,gzip,hashlib,xml.etree.ElementTree as ET
from svgpathtools import parse_path

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Cloture-Tabasco-33'
proof=json.loads((out/'cloture-33.json').read_text(encoding='utf-8'))
with gzip.open(out/'avant-cloture.json.gz','rt',encoding='utf-8') as f:archive=json.load(f)
sha=lambda v:hashlib.sha256(v).hexdigest()
files={'oceanSource':repo/'js/ocean-hex-grid.js','zonesSource':repo/'js/zones-data.js','svgSource':base/'pavillon-noir-reference-fluviale.svg','assetSource':repo/'tools/assets/oceanbounds-mask.svg'}
for key,path in files.items():assert sha(path.read_bytes())==proof['fichiersApresSha256'][key]
def load(s):return json.loads(s[s.index('{'):s.rfind('}')+1])
expected=load(archive['exportSource']);actual=load(files['oceanSource'].read_text(encoding='utf-8'))
expected['cells']['66_43']=proof['cellule66_43Retablie']
expected['fluvialMouths']=[m for m in expected['fluvialMouths'] if not(m['courseId']=='laguna-termina' and m['cellKey']=='66_43')]
expected['fluvialIdentityMigration']['pendingCourseIds']=[]
expected['fluvialIdentityMigration']['svgSha256']=sha(files['svgSource'].read_bytes())
assert actual==expected,'Écart non autorisé à l’export et à la correction explicite de 66_43.'
c=actual['cells']['66_43']
assert c['natureNav']=='cotiere' and c['calme'] and c['speedKnot']==c['xKnot']==c['yKnot']==0
assert not c.get('fluvialCurrents') and not any(m['cellKey']=='66_43' and m['courseId']=='laguna-termina' for m in actual['fluvialMouths'])
assert sum(len(c.get('fluvialCurrents',[])) for c in actual['cells'].values())==1602
assert len(actual['fluvialCourses'])==213 and not actual['fluvialIdentityMigration']['pendingCourseIds']
assert sha(files['zonesSource'].read_bytes())==proof['fichiersAvantSha256']['zonesSource'],'Masque utilisateur modifié pendant intégration.'
d=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
assert d['bounds']==proof['masqueApres'] and d['cells']==actual['cells']
before=ET.fromstring(archive['svgSource']);root=ET.parse(files['svgSource']).getroot()
oldmp={e.get('id'):e for e in before.iter() if e.get('id')};mp={e.get('id'):e for e in root.iter() if e.get('id')}
assert set(oldmp)==set(mp) and root.attrib==before.attrib
for key,e in oldmp.items():
    expected_attrs=dict(e.attrib)
    if key=='ocean-bounds-atlantique':expected_attrs['d']=mp[key].get('d')
    assert mp[key].attrib==expected_attrs,key
for key,record in d['bounds'].items():
    parts=parse_path(mp[key].get('d')).continuous_subpaths();rings=[record['zone']['exterior']]+record['zone']['holes']
    assert len(parts)==len(rings)
    for path,ring in zip(parts,rings):
        points=[[seg.start.real,seg.start.imag] for seg in path]
        if points[-1]==points[0]:points.pop()
        assert points==(ring[:-1] if ring[-1]==ring[0] else ring)
def fragment(text,svgid):
    raw=text.encode('utf-8');p=expat.ParserCreate();stack=[];result=[]
    def start(name,attrs):stack.append((attrs.get('id'),p.CurrentByteIndex))
    def end(name):
        key,pos=stack.pop()
        if key==svgid:result.append(raw[pos:raw.index(b'>',p.CurrentByteIndex)+1])
    p.StartElementHandler,p.EndElementHandler=start,end;p.Parse(raw,True);return result[0]
assert fragment(archive['svgSource'],'fond-jaillot')==fragment(files['svgSource'].read_text(encoding='utf-8'),'fond-jaillot')
oldasset=ET.fromstring(archive['assetSource']);asset=ET.parse(files['assetSource']).getroot()
oldpaths=[e for e in oldasset.iter() if e.tag.endswith('}path')];newpaths=[e for e in asset.iter() if e.tag.endswith('}path')]
assert len(oldpaths)==len(newpaths)
for a,b in zip(oldpaths,newpaths):
    attrs=dict(a.attrib)
    if a.get('fill')=='black':attrs['d']=b.get('d')
    assert b.attrib==attrs
for name,value in proof['sourcesSVGUtilisateurProtegees'].items():assert sha((base/name).read_bytes())==value
assert sha((base/proof['sourceUtilisateur']).read_bytes())==proof['sourceSha256']
result={'cours':213,'courants':1602,'transitoires':0,'66_43':'cotiere-calme-sans-fluvial-ni-embouchure',
    'cellules67_40Et67_42ConformesExport':True,'masqueSVGIdentiqueAuxBornesUtilisateur':True,
    'axesEtMetadonneesInchanges':True,'fondIncorporeEtExportsUtilisateurPreserves':True}
(out/'verification-33.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(result,ensure_ascii=True))
