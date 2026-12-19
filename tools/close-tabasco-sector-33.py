"""Ultimes corrections utilisateur ; 66_43 rétablie côtière calme sur instruction."""
from pathlib import Path
import json,gzip,hashlib,re,xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Cloture-Tabasco-33';out.mkdir(exist_ok=True)
proof_file=out/'cloture-33.json';assert not proof_file.exists(),'Clôture déjà appliquée.'
sha=lambda v:hashlib.sha256(v).hexdigest()
files={'oceanSource':repo/'js/ocean-hex-grid.js','zonesSource':repo/'js/zones-data.js','svgSource':base/'pavillon-noir-reference-fluviale.svg','assetSource':repo/'tools/assets/oceanbounds-mask.svg','exportSource':base/'ocean-hex-grid→Tabasco.js'}
source={k:p.read_text(encoding='utf-8-sig') for k,p in files.items()}
source_hashes={k:sha(p.read_bytes()) for k,p in files.items()}
def loadjs(s):return json.loads(s[s.index('{'):s.rfind('}')+1])
before=loadjs(source['oceanSource']);export=loadjs(source['exportSource']);grid=json.loads(json.dumps(export))
prior=json.loads((base/'Audit-OCEAN/Integration-Tabasco-32/integration-32.json').read_text(encoding='utf-8'))
diagnostic=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
bounds=diagnostic['bounds'];oldbounds=prior['masqueApres']
assert bounds['ocean-bounds-pacifique']==oldbounds['ocean-bounds-pacifique']
oldzone=oldbounds['ocean-bounds-atlantique']['zone'];zone=bounds['ocean-bounds-atlantique']['zone']
assert zone['exterior']==oldzone['exterior']
removed=[h for h in oldzone['holes'] if h not in zone['holes']]
added=[h for h in zone['holes'] if h not in oldzone['holes']]
assert removed==prior['ilesAjoutees'] and len(added)==1
assert [h for h in oldzone['holes'] if h not in removed]==[h for h in zone['holes'] if h not in added]
# Instruction explicite : pas de courant ni d'embouchure de lagune en 66_43.
grid['cells']['66_43']=json.loads(json.dumps(before['cells']['66_43']))
cell=grid['cells']['66_43']
assert cell['natureNav']=='cotiere' and cell['calme'] and cell['speedKnot']==0 and not cell.get('fluvialCurrents')
grid['fluvialMouths']=[m for m in grid['fluvialMouths'] if not(m['courseId']=='laguna-termina' and m['cellKey']=='66_43')]
changed=[k for k in grid['cells'] if grid['cells'][k]!=before['cells'][k]]
assert set(changed)=={'67_40','67_42'}
assert grid['cells']['67_40']['fluvialCurrents']==export['cells']['67_40']['fluvialCurrents']
assert {c['courseId'] for c in grid['cells']['67_42']['fluvialCurrents']}=={'laguna-termina','candelaria'}
for key,c in grid['cells'].items():
    ids=[v.get('courseId') for v in c.get('fluvialCurrents',[])]
    assert len(ids)==len(set(ids)) and all(cid in grid['fluvialCourses'] for cid in ids)
assert len(grid['fluvialCourses'])==213 and grid['fluvialConnections']==before['fluvialConnections']
assert grid['fluvialMouths']==before['fluvialMouths']
def pathtext(z):
    return ' '.join(' '.join(('M' if i==0 else 'L')+str(p[0])+','+str(p[1]) for i,p in enumerate(ring))+' Z' for ring in [z['exterior']]+z.get('holes',[]))
def patch(text,svgid,key,value):
    pattern=r'<path\b[^>]*\sid="'+re.escape(svgid)+r'"[^>]*>'
    def replace(m):
        value2,n=re.subn(r'(?<=\s)'+key+r'="[^"]*"',lambda _:key+'='+quoteattr(value),m.group(),count=1)
        assert n==1;return value2
    result,n=re.subn(pattern,replace,text);assert n==1;return result
svg=patch(source['svgSource'],'ocean-bounds-atlantique','d',pathtext(zone))
oldroot=ET.fromstring(source['svgSource']);newroot=ET.fromstring(svg)
oldmp={e.get('id'):e for e in oldroot.iter() if e.get('id')};newmp={e.get('id'):e for e in newroot.iter() if e.get('id')}
assert set(oldmp)==set(newmp) and oldroot.attrib==newroot.attrib
for key,e in oldmp.items():
    expected=dict(e.attrib)
    if key=='ocean-bounds-atlantique':expected['d']=pathtext(zone)
    assert expected==newmp[key].attrib,key
# Mettre l'aperçu natif à jour sans reprendre ses anciens fonds hors secteur.
asset=source['assetSource'];pattern=r'(<mask\b[^>]*id="tabasco-32-local-mask"[^>]*>)(.*?)(</mask>)'
def change_mask(m):
    body,n=re.subn(r'<path\b[^>]*fill="black"[^>]*/>',lambda _: '<path d='+quoteattr(pathtext({'exterior':added[0],'holes':[]}))+' fill="black"/>',m.group(2),count=1)
    assert n==1;return m.group(1)+body+m.group(3)
asset,n=re.subn(pattern,change_mask,asset,flags=re.S);assert n==1;ET.fromstring(asset)
grid['fluvialIdentityMigration']['pendingCourseIds']=[]
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode('utf-8'))
ocean=source['oceanSource'];ocean=ocean[:ocean.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
with gzip.open(out/'avant-cloture.json.gz','wt',encoding='utf-8') as f:json.dump(source,f,ensure_ascii=False)
proof={'date':'2026-12-18','sourceUtilisateur':files['exportSource'].name,'sourceSha256':source_hashes['exportSource'],
    'fichiersAvantSha256':source_hashes,'fichiersApresSha256':{k:sha(v.encode('utf-8')) for k,v in {'oceanSource':ocean,'zonesSource':source['zonesSource'],'svgSource':svg,'assetSource':asset}.items()},
    'masqueAvant':oldbounds,'masqueApres':bounds,'ilesAjoutees':added,'ilesRemplacees':removed,
    'ajustementTabasco':prior['ajustementTabasco'],'courantsApres':sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values()),
    'cellulesModifiees':changed,'cellule66_43Retablie':cell,'embouchure66_43Retiree':True,
    'sourcesSVGUtilisateurProtegees':prior['sourcesSVGUtilisateurProtegees'],
    'traceCandelaria67_42DistanceHexagonePx':.291,
    'statut':'secteur-cloture-avec-courants-utilisateur-et-precision-de-grille-documentee',
    'note':'66_43 côtière calme sans courant fluvial. Le bord du tracé axial Candelaria reste à environ 0,29 px de 67_42, mais son chenal dans le masque recoupe cette cellule : courant confirmé par l’utilisateur, aucune déformation de l’axe.'}
assert proof['courantsApres']==1602
for key,value in [('oceanSource',ocean),('svgSource',svg),('assetSource',asset)]:files[key].write_text(value,encoding='utf-8',newline='\n')
assert sha(files['zonesSource'].read_bytes())==source_hashes['zonesSource']
assert sha(files['exportSource'].read_bytes())==source_hashes['exportSource']
for name,value in proof['sourcesSVGUtilisateurProtegees'].items():assert sha((base/name).read_bytes())==value
proof_file.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'courants':proof['courantsApres'],'cellulesIntegrees':changed,'66_43':'cotiere-calme-sans-fluvial','masqueUtilisateurPreserve':True}))
