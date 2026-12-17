"""Intégration autorisée de l'export, correction locale d'axe et du masque.

Les formes hors des trois interventions locales sont contrôlées avant écriture.
Le fichier utilisateur et le SVG de corrections ne sont jamais modifiés.
"""
from pathlib import Path
from collections import Counter
import json, gzip, math, re, hashlib, difflib, xml.etree.ElementTree as ET
from xml.sax.saxutils import quoteattr
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import make_valid
from svgpathtools import parse_path

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out=base/'Audit-OCEAN/Integration-Tabasco-32';out.mkdir(exist_ok=True)
proof_file=out/'integration-32.json'
assert not proof_file.exists(),'Intégration déjà effectuée : utiliser le suivi, ne pas rejouer.'
sha=lambda b:hashlib.sha256(b).hexdigest()
ocean_file=repo/'js/ocean-hex-grid.js';zones_file=repo/'js/zones-data.js'
svg_file=base/'pavillon-noir-reference-fluviale.svg'
asset_file=repo/'tools/assets/oceanbounds-mask.svg'
export_file=base/'ocean-hex-grid→Tabasco.js'
source={k:p.read_text(encoding='utf-8-sig') for k,p in {'oceanSource':ocean_file,'zonesSource':zones_file,'svgSource':svg_file,'assetSource':asset_file,'exportSource':export_file}.items()}
protected={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=svg_file}
export_hash=sha(export_file.read_bytes())
def jsobject(s):return json.loads(s[s.index('{'):s.rfind('}')+1])
oldgrid=jsobject(source['oceanSource']);grid=jsobject(source['exportSource'])
diagnostic=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
oldbounds=diagnostic['bounds'];bounds=json.loads(json.dumps(oldbounds))
root=ET.fromstring(source['svgSource']);elements={e.get('id'):e for e in root.iter() if e.get('id')}
assert len(grid['cells'])==len(oldgrid['cells'])==14744
assert grid['fluvialSchemaVersion']==3 and len(grid['fluvialCourses'])==213
assert 'tabasco-r-main' not in grid['fluvialCourses']
for key,cell in grid['cells'].items():
    cs=cell.get('fluvialCurrents',[]);ids=[c.get('courseId') for c in cs]
    assert len(ids)==len(set(ids)) and all(cid in grid['fluvialCourses'] for cid in ids)
    assert all('riverId' not in c for c in cs)
    for c in cs:
        assert c['speedKnot']>=0
        assert abs(math.hypot(c['xKnot'],c['yKnot'])-c['speedKnot'])<.015
        if c['speedKnot']>.02:
            angle=math.degrees(math.atan2(c['yKnot'],c['xKnot']))%360
            assert abs((angle-c['dirToDeg']+180)%360-180)<1
for key in ['70_37','71_36']:
    c=next(c for c in grid['cells'][key]['fluvialCurrents'] if c['courseId']=='tabasco-c')
    assert c['speedKnot']==.8
assert grid['fluvialCourses']['tabasco-c']['terminalPolicy']['type']=='junction'
assert any(c['type']=='junction' and c['fromCourseId']=='tabasco-c' and c['toCourseId']=='tabasco' and c['fromCellKey']==c['toCellKey']=='70_37' for c in grid['fluvialConnections'])
assert {c['courseId']:c['dirToDeg'] for c in grid['cells']['68_39']['fluvialCurrents']}=={'usumacinta-b':240,'usumacinta':290}
curves={e.get('data-course-id'):parse_path(e.get('d')) for e in root.iter() if e.get('data-course-id') in ['tabasco','tabasco-b','tabasco-c','usumacinta','usumacinta-b','usumacinta-c','san-pedro-y-san-pablo','candelaria']}
def line(curve,step=.1):
    pts=[]
    for seg in curve:
        n=max(2,math.ceil(seg.length()/step));pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
    pts.append((curve.end.real,curve.end.imag));return LineString(pts)
def hexagon(key):
    c=grid['cells'][key];rad=grid['radiusPx']
    return Polygon([(c['x']+rad*math.cos(math.radians(30+i*60)),c['y']+rad*math.sin(math.radians(30+i*60))) for i in range(6)])
# Ajustement demandé : seuls deux points de contrôle de la courbe 40 bougent.
old_d=elements['tabasco--axe'].get('d')
assert old_d.count('c1.5-1,2.5-2.5,2.9-4.2')==1
new_d=old_d.replace('c1.5-1,2.5-2.5,2.9-4.2','c2.1-0.6,3.1-2.1,2.9-4.2')
newcurve=parse_path(new_d);oldcurve=curves['tabasco']
assert len(newcurve)==len(oldcurve)
for i,(a,b) in enumerate(zip(oldcurve,newcurve)):
    if i!=40:assert a==b
assert oldcurve.start==newcurve.start and oldcurve.end==newcurve.end
assert line(newcurve).intersection(hexagon('69_38')).length>.2
max_shift=max(abs(newcurve[40].point(t/1000)-oldcurve[40].point(t/1000)) for t in range(1001))
assert max_shift<.55
# Un chenal de 3 px suit C, sans modifier son axe. Simplification locale du
# seul corridor ajouté (0,1 px), jamais de la géométrie globale existante.
zone=bounds['ocean-bounds-atlantique']['zone'];outer=Polygon(zone['exterior'])
c_line=line(curves['tabasco-c'])
corridor=c_line.buffer(1.5,quad_segs=8).simplify(.1,preserve_topology=True)
newouter=outer.union(corridor)
assert newouter.geom_type=='Polygon' and not newouter.interiors
coords=[list(p) for p in list(newouter.exterior.coords)[:-1]]
# Rétablir exactement le point de départ et le sens des anciens contours.
start=zone['exterior'][0];pos=coords.index(start);coords=coords[pos:]+coords[:pos]
oldarea=Polygon(zone['exterior']).exterior.is_ccw
if Polygon(coords).exterior.is_ccw!=oldarea:coords=[coords[0]]+list(reversed(coords[1:]))
matcher=difflib.SequenceMatcher(a=[tuple(p) for p in zone['exterior']],b=[tuple(p) for p in coords],autojunk=False)
exterior_edits=[]
for tag,a,z,c,v in matcher.get_opcodes():
    if tag=='equal':continue
    oldpts=zone['exterior'][a:z];newpts=coords[c:v]
    assert all(box(1833,3030,1857,3084).covers(Point(*p)) for p in oldpts+newpts)
    exterior_edits.append({'operation':tag,'indicesAvant':[a,z],'pointsAvant':oldpts,'pointsApres':newpts})
zone['exterior']=coords
islands=[
    [[2056,2859],[2060,2856],[2064,2857],[2069,2859],[2074,2859],[2076,2861],[2074,2864],[2069,2865],[2064,2867],[2059,2868],[2056,2867],[2054,2864]],
    [[2080,2860],[2084,2859],[2087,2858],[2090,2860],[2093,2860],[2096,2858],[2099,2861],[2100,2865],[2099,2870],[2095,2872],[2090,2872],[2086,2870],[2083,2869],[2079,2867],[2078,2864]]
]
for ring in islands:
    island=Polygon(ring);assert island.is_valid and outer.contains(island)
    assert all(island.intersection(Polygon(h)).area<1e-8 for h in zone['holes'])
zone['holes'].extend(islands)
assert Polygon(islands[0]).distance(Polygon(islands[1]))>2
def mask(bs):return unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in bs.values()])
oldmask=mask(oldbounds);newmask=mask(bounds)
assert oldmask.symmetric_difference(newmask).difference(unary_union([box(1833,3030,1857,3084),box(2050,2850,2105,2877)])).area<1e-6
assert c_line.difference(newmask).length<1e-6
assert bounds['ocean-bounds-pacifique']==oldbounds['ocean-bounds-pacifique']
assert zone['holes'][:-2]==oldbounds['ocean-bounds-atlantique']['zone']['holes']
# Réécriture locale des tableaux natifs, pas de réexport des autres zones.
def array_end(s,start):
    depth=0
    for i in range(start,len(s)):
        if s[i]=='[':depth+=1
        elif s[i]==']':
            depth-=1
            if depth==0:return i+1
    raise ValueError('Tableau incomplet')
def ringtext(ring):return '[\n'+''.join('    '+', '.join(json.dumps(p,separators=(',',':')) for p in ring[i:i+6])+',\n' for i in range(0,len(ring),6))+'      ]'
zones=source['zonesSource'];startzone=zones.index("'ocean-bounds-atlantique'")
startarray=zones.index('[',zones.index('exterior:',startzone));endarray=array_end(zones,startarray)
zones=zones[:startarray]+ringtext(coords)+zones[endarray:]
startholes=zones.index('[',zones.index('holes:',startzone));endholes=array_end(zones,startholes)
zones=zones[:endholes-1]+''.join('      '+ringtext(ring)+',\n' for ring in islands)+zones[endholes-1:]
def pathtext(z):
    return ' '.join(' '.join(('M' if i==0 else 'L')+str(p[0])+','+str(p[1]) for i,p in enumerate(ring))+' Z' for ring in [z['exterior']]+z.get('holes',[]))
mask_d=pathtext(zone)
def patch_attribute(text,svgid,key,value):
    pattern=r'<(?:path|polygon)\b[^>]*\sid="'+re.escape(svgid)+r'"[^>]*>'
    def replace(m):
        fragment,n=re.subn(r'(?<=\s)'+re.escape(key)+r'=(?:"[^"]*"|\x27[^\x27]*\x27)',lambda _:key+'='+quoteattr(value),m.group(),count=1)
        assert n==1;return fragment
    text,n=re.subn(pattern,replace,text);assert n==1;return text
svg=patch_attribute(source['svgSource'],'tabasco--axe','d',new_d)
svg=patch_attribute(svg,'ocean-bounds-atlantique','d',mask_d)
# L'aperçu natif de Zone Editor a un fond historique différent : appliquer
# seulement les mêmes retraits/ajouts locaux, sans réécrire Barania/Pacifique.
asset=source['assetSource'];root_end=asset.index('>')+1
if asset.startswith('<?xml'):root_end=asset.index('>',asset.index('<svg'))+1
assert 'tabasco-32-local-mask' not in asset
island_d=' '.join(pathtext({'exterior':ring,'holes':[]}) for ring in islands)
addition=newmask.difference(oldmask)
assert addition.geom_type=='Polygon'
channel_d=pathtext({'exterior':list(addition.exterior.coords)[:-1],'holes':[]})
defs='<defs><mask id="tabasco-32-local-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="8500" height="5320"><rect width="8500" height="5320" fill="white"/><path d='+quoteattr(island_d)+' fill="black"/></mask></defs>'
asset=asset[:root_end]+defs+'<g mask="url(#tabasco-32-local-mask)">'+asset[root_end:asset.rfind('</svg>')]+'<path id="tabasco-c-mask-32" d='+quoteattr(channel_d)+' fill="#55c3ec"/></g></svg>\n'
ET.fromstring(asset)
newroot=ET.fromstring(svg);newels={e.get('id'):e for e in newroot.iter() if e.get('id')}
for key,e in elements.items():
    expected=dict(e.attrib)
    if key=='tabasco--axe':expected['d']=new_d
    if key=='ocean-bounds-atlantique':expected['d']=mask_d
    assert newels[key].attrib==expected,key
assert root.attrib==newroot.attrib
assert len([e for e in newroot.iter() if e.get('data-course-id')])==234
grid['fluvialIdentityMigration']['pendingCourseIds']=[]
grid['fluvialIdentityMigration']['svgSha256']=sha(svg.encode('utf-8'))
# Les seules différences par rapport à l'export validé sont ces métadonnées.
ocean=source['oceanSource']
ocean=ocean[:ocean.index('{')]+json.dumps(grid,ensure_ascii=False,separators=(',',':'))+ocean[ocean.rfind('}')+1:]
archive=out/'avant-integration.json.gz';assert not archive.exists()
with gzip.open(archive,'wt',encoding='utf-8') as f:json.dump(source,f,ensure_ascii=False)
proof={'date':'2026-12-17','sourceUtilisateur':export_file.name,'sourceSha256':export_hash,
    'fichiersAvantSha256':{k:sha(v.encode('utf-8')) for k,v in source.items()},
    'fichiersApresSha256':{k:sha(v.encode('utf-8')) for k,v in {'oceanSource':ocean,'zonesSource':zones,'svgSource':svg,'assetSource':asset}.items()},
    'svgAttributsAvant':{k:dict(e.attrib) for k,e in elements.items() if e.get('data-course-id')},
    'ajustementTabasco':{'id':'tabasco--axe','segment':40,'dAvant':old_d,'dApres':new_d,'deplacementMaxPx':max_shift,'longueurDans69_38Px':line(newcurve).intersection(hexagon('69_38')).length},
    'masqueAvant':oldbounds,'masqueApres':bounds,'chenalLargeurPx':3,
    'modificationsExterieur':exterior_edits,'ilesAjoutees':islands,
    'surfaceOuvertePx2':newmask.difference(oldmask).area,'surfaceFermeePx2':oldmask.difference(newmask).area,
    'sourcesSVGUtilisateurProtegees':protected,
    'cellulesModifieesUtilisateur':[k for k in grid['cells'] if grid['cells'][k]!=oldgrid['cells'].get(k)],
    'courantsApres':sum(len(c.get('fluvialCurrents',[])) for c in grid['cells'].values()),
    'nettoyageMetadata':['fluvialIdentityMigration.pendingCourseIds','fluvialIdentityMigration.svgSha256'],
    'assetPolitique':'Corrections locales seulement ; fond historique, Barania et Pacifique préservés.',
    'schemaEtVecteursExportConserves':True}
for p,value in [(zones_file,zones),(svg_file,svg),(asset_file,asset),(ocean_file,ocean)]:p.write_text(value,encoding='utf-8',newline='\n')
assert sha(export_file.read_bytes())==export_hash
assert protected=={p.name:sha(p.read_bytes()) for p in base.glob('*.svg') if p!=svg_file}
proof_file.write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'courants':proof['courantsApres'],'modificationsCellulesUtilisateur':len(proof['cellulesModifieesUtilisateur']),'deplacementTabascoMaxPx':max_shift,'longueur69_38':proof['ajustementTabasco']['longueurDans69_38Px'],'chenalAjoutePx2':proof['surfaceOuvertePx2'],'ilesRetireesPx2':proof['surfaceFermeePx2']},ensure_ascii=True))
