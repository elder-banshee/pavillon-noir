"""Migration typée et vérifiée des identifiants ; aucune mutation géométrique/OCEAN.

Exécution unique : le manifeste constitue aussi le garde-fou contre une seconde
migration et conserve les attributs avant/après, sans dupliquer le SVG incorporé.
"""
from pathlib import Path
from collections import Counter, defaultdict
from xml.parsers import expat
from xml.sax.saxutils import quoteattr
import csv, hashlib, json, re, xml.etree.ElementTree as ET

REPO = Path(__file__).resolve().parents[1]
BASE = REPO.parent / 'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
OUT = BASE / 'Audit-OCEAN/Harmonisation'
SVG = BASE / 'pavillon-noir-reference-fluviale.svg'
MANIFEST = OUT / 'migration-identifiants.json'
assert not MANIFEST.exists(), 'Migration déjà exécutée : utiliser le manifeste, ne pas rejouer.'
before = SVG.read_bytes()
root = ET.fromstring(before)
sha = lambda data: hashlib.sha256(data).hexdigest()
protected_files = [p for p in BASE.glob('*.svg') if p != SVG] + [REPO / 'js/zones-data.js', REPO / 'js/ocean-hex-grid.js']
protected_hashes = {str(p): sha(p.read_bytes()) for p in protected_files}
objects = [e for e in root.iter() if e.get('data-course-id')]
assert len(objects) == 234
old_courses = sorted({e.get('data-course-id') for e in objects})
assert len(old_courses) == 213
overrides = {
    'f-66-32-a-main': 'sarstun', 'r-coyuquilla-m': 'coyuquilla',
    'r-st_marks-main': 'st-marks', 'r-st-pedro-main': 'san-pedro',
    'r-st-pedro-b': 'san-pedro-b', 's-maria-river-main': 'santa-maria',
    'r-marrawani-b': 'marrawini-b', 'cheapo-r-main': 'chepo',
    'cheapo-r-b': 'chepo-b', 'r-colorado-delta--bras-1': 'colorado-bras-1',
    'r-colorado-delta--bras-2': 'colorado-bras-2',
}

def canonical(old):
    if old in overrides:
        return overrides[old]
    value = re.sub(r'^(?:r|rio)-', '', old)
    value = re.sub(r'-main$', '', value)
    value = re.sub(r'-(?:r|river)(?=-[a-z]$|$)', '', value)
    return value.replace('_', '-')

course_map = {old: canonical(old) for old in old_courses}
assert len(set(course_map.values())) == 213, 'Collision de courseId'
assert all(re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*', x) for x in course_map.values())
special_objects = {
    'r-dulce-main': 'dulce--axe-aval-golfete',
    'r-dulce-main--amont-izabal': 'dulce--axe-amont-izabal',
    'r-dulce-main--izabal-golfete': 'dulce--axe-izabal-golfete',
    'lago-de-izabal': 'dulce--surface-izabal', 'el-golfete': 'dulce--surface-el-golfete',
    'lac-amuitan': 'michataya--surface-amuitan',
    'orenoque-main': 'orenoque--axe-amont', 'orenoque-main--aval': 'orenoque--axe-aval',
    'varacoyari-river-main': 'varacoyari--axe-amont',
    'varacoyari-river-main--aval': 'varacoyari--axe-aval',
    'r-panuco-b--surface-1': 'panuco-b--surface-1',
    'r-panuco-b--surface-2': 'panuco-b--surface-2',
}
object_map = {}
for e in objects:
    old = e.get('id')
    kind = 'surface' if e.get('data-navigation-geometry') == 'surface' else 'axe'
    object_map[old] = special_objects.get(old, course_map[e.get('data-course-id')] + '--' + kind)
markers = [e for e in root.iter() if e.tag.endswith('}circle')]
assert len(markers) == 4
for e in markers:
    object_map[e.get('id')] = e.get('id').replace('dulce-', 'dulce--repere-', 1)
assert len(set(object_map.values())) == 238, 'Collision d’objet'
course_fields = {'data-course-id', 'data-start-connection-course', 'data-end-connection-course', 'data-origin-course-id'}
object_fields = {'data-start-connection-object', 'data-end-connection-object', 'data-start-connection-svg', 'data-end-connection-svg', 'data-feature-id', 'data-start-feature', 'data-end-feature', 'data-upstream-feature', 'data-start-node', 'data-end-node', 'data-terminal-feature'}
reference_map = dict(object_map)
reference_map['axe-a-identifier-236__x2192__St_Ann_Bay'] = 'st-anns--surface'
text_fields = {'data-direction-evidence'}

# Positions UTF-8 : les couches incorporées restent des fragments bruts exacts.
parser = expat.ParserCreate()
stack, nodes = [], []
def tag_end(pos):
    quote = None
    for i in range(pos, len(before)):
        char = before[i]
        if quote:
            if char == quote: quote = None
        elif char in (34, 39): quote = char
        elif char == 62: return i + 1
    raise ValueError('Balise incomplète')
def start(name, attrs):
    pos = parser.CurrentByteIndex
    end = tag_end(pos)
    node = {'tag': name, 'attrs': attrs, 'start': pos, 'openEnd': end,
            'selfClosing': before[pos:end].rstrip().endswith(b'/>'), 'parent': stack[-1] if stack else None}
    nodes.append(node)
    stack.append(node)
def end(name):
    n = stack.pop()
    n['end'] = n['openEnd'] if n['selfClosing'] else tag_end(parser.CurrentByteIndex)
parser.StartElementHandler, parser.EndElementHandler = start, end
parser.Parse(before, True)
byid = {n['attrs']['id']: n for n in nodes if n['attrs'].get('id')}
raw = lambda n: before[n['start']:n['end']]
preserved_layers = {k: raw(byid[k]) for k in ['fond-jaillot', 'masque-navigable']}
old_attributes = {e.get('id'): dict(e.attrib) for e in objects + markers}
changes = []

def map_text(value):
    pattern = r'(?<![a-z0-9_-])(' + '|'.join(re.escape(k) for k in sorted(course_map, key=len, reverse=True)) + r')(?![a-z0-9_-])'
    return re.sub(pattern, lambda m: course_map[m.group()], value)

def transformed(n):
    attrs = n['attrs']
    fragment = raw(n)
    for key, value in attrs.items():
        new = value
        if key == 'id': new = object_map.get(value, value)
        elif key in course_fields: new = course_map.get(value, value)
        elif key in object_fields: new = reference_map.get(value, value)
        elif key in text_fields: new = map_text(value)
        if new != value:
            pattern = rb'(?<=\s)' + re.escape(key.encode()) + rb'=(?:"[^"]*"|\x27[^\x27]*\x27)'
            replacement = (key + '=' + quoteattr(new)).encode('utf-8')
            fragment, count = re.subn(pattern, lambda m: replacement, fragment, count=1)
            assert count == 1, (attrs.get('id'), key)
            changes.append({'objetAvant': attrs.get('id'), 'attribut': key, 'avant': value, 'apres': new})
    return fragment

network = byid['reseau-fluvial']
children = [n for n in nodes if n['parent'] is network]
assert len(children) == 234
fragments = sorted((object_map[n['attrs']['id']], transformed(n)) for n in children)
network_after = before[network['start']:network['openEnd']] + b'\n' + b'\n'.join(x for _, x in fragments) + b'\n</g>'
patches = [(network['start'], network['end'], network_after)]
for e in markers:
    n = byid[e.get('id')]
    patches.append((n['start'], n['end'], transformed(n)))
after = before
for a, z, fragment in sorted(patches, reverse=True):
    after = after[:a] + fragment + after[z:]
newroot = ET.fromstring(after)
newbyid = {e.get('id'): e for e in newroot.iter() if e.get('id')}
ids = [e.get('id') for e in newroot.iter() if e.get('id')]
assert len(ids) == len(set(ids))
assert root.attrib == newroot.attrib
assert all(fragment in after for fragment in preserved_layers.values())
assert [e.get('id') for e in newbyid['reseau-fluvial']] == sorted(object_map[e.get('id')] for e in objects)
new_attributes = {}
for old, attrs in old_attributes.items():
    actual = newbyid[object_map[old]]
    expected = dict(attrs)
    for key, value in attrs.items():
        if key == 'id': expected[key] = object_map[value]
        elif key in course_fields: expected[key] = course_map.get(value, value)
        elif key in object_fields: expected[key] = reference_map.get(value, value)
        elif key in text_fields: expected[key] = map_text(value)
    assert actual.attrib == expected, old
    new_attributes[object_map[old]] = dict(actual.attrib)
for e in newroot.iter():
    for key in course_fields - {'data-course-id'}:
        if e.get(key): assert e.get(key) in course_map.values(), (e.get('id'), key, e.get(key))
    for key in object_fields:
        if e.get(key): assert e.get(key) in newbyid, (e.get('id'), key, e.get(key))
assert protected_hashes == {str(p): sha(p.read_bytes()) for p in protected_files}

config_path = REPO / 'tools/fluvial-research/correspondance-courseids-svg-ocean.json'
config_before = json.loads(config_path.read_text(encoding='utf-8'))
config = json.loads(json.dumps(config_before))
config['aliases'] = {k: course_map.get(v, v) for k, v in config['aliases'].items()}
for old, new in course_map.items():
    if old in config['aliases']: assert config['aliases'][old] == new
    config['aliases'][old] = new
config['renommagesObjetsSVG'] = {k: object_map.get(v, v) for k, v in config['renommagesObjetsSVG'].items()}
config['renommagesObjetsSVG'].update(object_map)
config['validationsBalsasZacatula'] = {course_map.get(k, k): v for k, v in config['validationsBalsasZacatula'].items()}
for split in config.get('repartitionsCourseIds', {}).values():
    split['objetsSVGActuels'] = {k: object_map.get(v, v) for k, v in split['objetsReattribues'].items()}
    split['objetsReattribues'] = {k: course_map.get(v, v) for k, v in split['objetsReattribues'].items()}
    split['destinationPrincipale'] = course_map.get(split['destinationPrincipale'], split['destinationPrincipale'])
    split['destinations'] = [course_map.get(v, v) for v in split['destinations']]
    split['embouchures'] = {k: course_map.get(v, v) for k, v in split['embouchures'].items()}
config['harmonisation'] = {'date': '2026-12-17', 'manifeste': 'Audit-OCEAN/Harmonisation/migration-identifiants.json',
    'convention': 'courseId toponymique sans -main ; objet courseId--axe ou --surface ; bras distincts préservés',
    'attention': 'Clés aliases et répartitions = identifiants historiques ; valeurs = identifiants canoniques actuels. Aucun remplacement global de cellules.'}
plan_path = REPO / 'tools/fluvial-research/corrections-donnees-ocean.json'
plan_before = json.loads(plan_path.read_text(encoding='utf-8'))
def remap_tree(value):
    if isinstance(value, dict): return {course_map.get(k, k): remap_tree(v) for k, v in value.items()}
    if isinstance(value, list): return [remap_tree(v) for v in value]
    if isinstance(value, str): return course_map.get(value, value)
    return value
plan = remap_tree(plan_before)
# Les clés de mappingRegistre sont historiques et doivent le rester.
plan['balsasZacatula']['mappingRegistre'] = {k: course_map.get(v, v) for k, v in plan_before['balsasZacatula']['mappingRegistre'].items()}

OUT.mkdir(parents=True, exist_ok=True)
def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
manifest = {'date': '2026-12-17', 'statut': 'applique-au-SVG-seulement',
    'courseIds': course_map, 'objetsSVG': object_map, 'referencesObjetsHistoriques': reference_map, 'changementsAttributs': changes,
    'attributsAvant': old_attributes, 'attributsApres': new_attributes,
    'configurationCorrespondanceAvant': config_before, 'correctionsOceanAvant': plan_before,
    'sha256Avant': sha(before), 'sha256Apres': sha(after), 'fichiersProtegesSha256': protected_hashes,
    'couchesProtegeesSha256': {k: sha(v) for k, v in preserved_layers.items()},
    'controles': {'cours': 213, 'objetsReseau': 234, 'axes': 209, 'surfaces': 25,
        'reperes': 4, 'collisions': 0, 'geometriesInchangees': True, 'metadonneesHorsReferencesInchangees': True,
        'fondMasqueOctetsIdentiques': True, 'oceanIndexEtSourcesUtilisateurInchanges': True},
    'champsReferencesCours': sorted(course_fields), 'champsReferencesObjets': sorted(object_fields),
    'champsTexteActualises': sorted(text_fields),
    'champsHistoriquesConserves': ['data-source-id', 'data-user-revision-source', 'data-legacy-course-id',
        'data-legacy-svg-id', 'data-watercourse-id', 'data-registry-target-course-id'],
    'note': 'Les rapports et importeurs antérieurs sont des instantanés historiques, pas des références actives à remplacer.'}
write_json(MANIFEST, manifest)
SVG.write_bytes(after)
write_json(config_path, config)
write_json(plan_path, plan)
def csvfile(name, rows):
    with (OUT / name).open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter=';', lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
grouped = defaultdict(list)
for e in objects: grouped[e.get('data-course-id')].append(e)
course_rows = [{'ancienCourseId': old, 'nouveauCourseId': new,
    'nomsConserves': '; '.join(sorted({e.get('data-river-name') or e.get('data-feature-name', '') for e in grouped[old]})),
    'watercourseIdsConserves': '; '.join(sorted({e.get('data-watercourse-id', '') for e in grouped[old]})),
    'nombreObjets': len(grouped[old]), 'objetsSVGActuels': '; '.join(object_map[e.get('id')] for e in grouped[old])}
    for old, new in sorted(course_map.items())]
csvfile('correspondance-courseids.csv', course_rows)
object_rows = [{'ancienIdSVG': e.get('id'), 'nouvelIdSVG': object_map[e.get('id')],
    'ancienCourseId': e.get('data-course-id', ''), 'nouveauCourseId': course_map.get(e.get('data-course-id'), ''),
    'role': ('surface' if e.get('data-navigation-geometry') == 'surface' else 'axe') if e.get('data-course-id') else 'repere',
    'nomConserve': e.get('data-river-name') or e.get('data-feature-name', ''),
    'sha256Geometrie': sha((e.get('d', '') + '\n' + e.get('points', '') + '\n' + e.get('cx', '') + ',' + e.get('cy', '')).encode())}
    for e in objects + markers]
csvfile('correspondance-objets-svg.csv', object_rows)
print(json.dumps({'cours': len(course_map), 'coursRenommes': sum(k != v for k,v in course_map.items()),
    'objetsRenommes': sum(k != v for k,v in object_map.items()), 'controle': manifest['controles']}, ensure_ascii=True))
