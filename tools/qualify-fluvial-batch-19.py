"""Derniers fragments : classification prudente, aucune identité déduite des cellules seules."""
from pathlib import Path
import json, re, hashlib, xml.etree.ElementTree as ET
from svgpathtools import parse_path
from shapely.geometry import Polygon, LineString

repo = Path(__file__).resolve().parents[1]
base = repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f = base/'pavillon-noir-reference-fluviale.svg'
before = f.read_text(encoding='utf-8'); text = before
root = ET.fromstring(before)
zones = json.loads((base/'diagnostic-zones-lot19.json').read_text(encoding='utf-8'))
grid = json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
sources = {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in base.glob('*corrections*.svg')}
records = []
for e in root.iter():
    if e.get('data-status') != 'a-identifier': continue
    k = e.get('id'); n = k.replace('axe-a-identifier-', '')
    assert n in ['135','138','166','201_3_','226_3_','240','241']
    a = {key.replace('{http://www.inkscape.org/namespaces/inkscape}', 'inkscape:'):v for key,v in e.attrib.items()}
    coast = n in ['135','138']; frame = n == '166'
    a.update({'data-batch':'19','data-source-id':a.get('data-source-id',k),'data-navigable':'false'})
    if coast or frame:
        a.update({'data-status':'classe-non-axial','data-feature-type':'repere-cotier' if coast else 'repere-cadre','data-feature-name':('Rive ' if coast else 'Cadre ')+n,'stroke':'#777777'})
        note = 'Contour côtier, pas un axe fluvial.' if coast else 'Trait vertical du cadre Jaillot, pas un cours.'
    else:
        label = 'Cours '+n.replace('_3_','')+' ?' if n not in ['240','241'] else 'Branche '+('A [240]' if n=='240' else 'B [241]')+' ?'
        a.update({'data-status':'a-identifier','data-feature-type':'candidat-a-confirmer','data-feature-name':label,'data-review-required':'toponyme-et-role-a-confirmer','stroke':'#b77a00'})
        note = 'Secteur Términos : indice cellulaire Logwood Creek, identité non démontrée ; sens non fixé, aucun raccord ajouté.'
    a['inkscape:label'] = a['data-feature-name']
    curve = parse_path(a['d']); line = LineString([(curve.point(i/200).real,curve.point(i/200).imag) for i in range(201)])
    overlaps = []
    for zone, contours in zones.items():
        if not isinstance(contours,list): continue
        for i,coords in enumerate(contours):
            try: p = Polygon(coords).buffer(0)
            except (ValueError,TypeError): continue
            if line.distance(p)<3: overlaps.append({'zone':zone,'contour':i,'lengthInsideLandPx':round(line.intersection(p).length,2),'distanceBoundaryPx':round(line.distance(p.boundary),2)})
    cells = []
    for key,c in grid['cells'].items():
        if any(abs(z.real-c['x'])<=3**.5*grid['radius']/2 and abs(z.imag-c['y'])<=grid['radius']-abs(z.real-c['x'])/3**.5 for z in [curve.point(i/40) for i in range(41)]):
            cells.append({'cell':key,'courseIds':sorted({v['courseId'] for v in c.get('fluvialCurrents',[])})})
    tag = '<path '+' '.join(key+'="'+v.replace('&','&amp;').replace('"','&quot;')+'"' for key,v in a.items())+'/>'
    text,count = re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(k)+r'")[^>]*/>',lambda _:tag,text); assert count==1
    records.append({'svgId':k,'status':a['data-status'],'note':note,'cellsIndicative':cells,'maskCrosscheck':overlaps})
assert len(records)==7
after = ET.fromstring(text); changed={r['svgId'] for r in records}; mp={e.get('id'):e for e in after.iter() if e.get('id')}
for e in root.iter():
    if e.get('id') in changed: assert mp[e.get('id')].get('d')==e.get('d')
    elif e.get('id'): assert mp[e.get('id')].attrib==e.attrib
ids=[e.get('id') for e in after.iter() if e.get('id')]; assert len(ids)==len(set(ids))
assert sources=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in base.glob('*corrections*.svg')}
f.write_text(text,encoding='utf-8',newline='\n')
report={'batch':19,'date':'2026-12-15','objects':records,'geometryUnchanged':True,'maskAndBackgroundUnchanged':True,'zoneEditorUnchanged':True,'sourceHashes':sources,'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest()}
(base/'lot-19-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('7 objets examinés : 2 rives, 1 cadre, 4 candidats ocre à confirmer.')
