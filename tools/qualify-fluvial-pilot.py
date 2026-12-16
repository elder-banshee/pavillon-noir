"""Qualification ciblée dans l'unique SVG de travail, sans modifier les données du site."""
from pathlib import Path
import json, re, hashlib, xml.etree.ElementTree as ET
from scipy.optimize import minimize_scalar
from svgpathtools import parse_path, Path as SvgPath

BASE = Path(__file__).resolve().parents[2] / 'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE = BASE / 'pavillon-noir-reference-fluviale.svg'
text = FILE.read_text(encoding='utf-8')
before_sha = hashlib.sha256(FILE.read_bytes()).hexdigest()
before = ET.fromstring(text)
paths = {e.get('id'):e for e in before.iter() if e.tag.endswith('}path')}
changes = []
jobs = [
    (168,170,'riviere-aux-vaches-main','riviere-aux-vaches','Rivière aux Vaches','35_24'),
    (167,169,'brave-north-river-main','brave-north','Brave (North) River','38_23'),
]
for number, marker_number, course, watercourse, name, mouth in jobs:
    source_id = f'axe-a-identifier-{number:03d}'
    marker_id = f'axe-a-identifier-{marker_number:03d}'
    if source_id not in paths or marker_id not in paths or course in paths:
        raise ValueError(f'État inattendu pour {source_id} : pas de modification')
    a = parse_path(paths[source_id].get('d'))
    marker = parse_path(paths[marker_id].get('d'))
    # L'extrémité aval du fragment côtier est le repère retenu ; aucune
    # généralisation aux autres chemins ni création automatique de connexion.
    z = marker.end
    candidates=[]
    for i, seg in enumerate(a):
        result=minimize_scalar(lambda t:abs(seg.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
        candidates.append((float(result.fun**.5),i,float(result.x)))
    distance,index,t=min(candidates)
    if distance > 1 or t <= 0 or t >= 1:
        raise ValueError(f'Repère de coupe non fiable : {distance}')
    kept = SvgPath(*list(a[:index]), a[index].cropped(0,t))
    point = kept.end
    assert abs(kept.start-a.start)<1e-9
    assert all(kept[i]==a[i] for i in range(index))
    new = (f'<path id="{course}" inkscape:label="{name}" data-course-id="{course}" '
           f'data-watercourse-id="{watercourse}" data-river-name="{name}" data-branch="main" '
           f'data-source-id="{source_id}" data-status="identifie" '
           f'data-mouth-cell="{mouth}" data-direction="amont-aval" '
           f'd="{kept.d()}" fill="none" stroke="#168046" stroke-width="2.5" stroke-miterlimit="10"/>')
    text,n=re.subn(r'<path\b(?=[^>]*\bid="'+source_id+r'")[^>]*/>',lambda _:new,text)
    assert n==1
    text,n=re.subn(r'<path\b(?=[^>]*\bid="'+marker_id+r'")[^>]*/>','',text)
    assert n==1
    changes.append({'sourceId':source_id,'id':course,'courseId':course,'watercourseId':watercourse,'name':name,'branch':'main','mouthCell':mouth,'cutPoint':[point.real,point.imag],'markerRemoved':marker_id,'markerDistancePx':distance,'sourceLengthPx':a.length(),'retainedLengthPx':kept.length(),'removedCoastalLengthPx':a.length()-kept.length(),'method':'projection de la fin du repère côtier ; courbe Bézier scindée sans rééchantillonnage','validation':'Ronan pour 168 ; recoupement cellules et même configuration graphique pour 167'})
text=text.replace('03 — Axes du prototype — À IDENTIFIER','03 — Axes identifiés (vert) et chemins à qualifier (orange)')
text=text.replace('Orange : tracés à qualifier.','Vert : axes identifiés ; orange : tracés à qualifier.')
text=text.replace('Axes du prototype conservés sans identification hydrologique, fusion, inversion ou connexion automatique.','Axes du prototype en cours de qualification ; découpes et identifications consignées dans suivi-qualification.json. Aucune connexion automatique.')
after=ET.fromstring(text)
newpaths={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
changed={f'axe-a-identifier-{n:03d}' for n in (167,168,169,170)}
for id,el in paths.items():
    if id not in changed:
        assert ET.tostring(el)==ET.tostring(newpaths[id]),id
assert len(newpaths)==len(paths)-2
ids=[e.get('id') for e in after.iter() if e.get('id')]
assert len(ids)==len(set(ids))
assert [e.attrib for e in before.iter() if e.tag.endswith('}image')]==[e.attrib for e in after.iter() if e.tag.endswith('}image')]
FILE.write_text(text,encoding='utf-8',newline='\n')
(BASE/'suivi-qualification.json').write_text(json.dumps({'date':'2026-12-14','workingSvg':FILE.name,'beforeSha256':before_sha,'afterSha256':hashlib.sha256(FILE.read_bytes()).hexdigest(),'changes':changes,'remainingUnqualifiedPaths':237,'identifiedAxes':2,'notes':['Pánuco/Tamesí différé','021 à 029 : îles Orénoque signalées par Ronan ; classification restant à appliquer','Aucune modification de la grille ni du masque']},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(changes,ensure_ascii=False,indent=2))
