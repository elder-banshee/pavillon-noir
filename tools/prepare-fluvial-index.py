"""Prépare l'identité SVG et ses familles explicites ; ne déplace aucune géométrie."""
from pathlib import Path
from collections import defaultdict
from xml.sax.saxutils import quoteattr
import json, re, hashlib, xml.etree.ElementTree as ET

repo = Path(__file__).resolve().parents[1]
base = repo.parent / 'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out = base / 'Audit-OCEAN/Migration-index'
out.mkdir(exist_ok=True)
svg = base / 'pavillon-noir-reference-fluviale.svg'
before = svg.read_bytes()
root = ET.fromstring(before)
groups = defaultdict(list)
for e in root.iter():
    if e.get('data-course-id'): groups[e.get('data-course-id')].append(e)
families_file = repo / 'tools/fluvial-research/familles-watercourse-id.json'
if families_file.exists():
    families = json.loads(families_file.read_text(encoding='utf-8'))
else:
    # Liste close de bras connus : aucun retrait aveugle d'un suffixe toponymique.
    branches = {
        'balsas': ['a'], 'barania': ['b','c'], 'bariquicometo': ['b','c'],
        'boccades': ['b'], 'cesar-pompatao': ['b'], 'chagre': ['b','c'],
        'chepo': ['b'], 'colorado': ['bras-1','bras-2'], 'coqueto': ['b'],
        'corretine': ['b','c'], 'coyrama': ['b'], 'de-carare': ['b'],
        'grande-de-la-madalena': ['b','c','d','e'], 'grande-de-santa-martha': ['b'],
        'marateka': ['b','d'], 'marrawini': ['b'], 'maryowapaneko': ['b'],
        'mississippi': ['b'], 'n-segovia': ['b'], 'ochio': ['b'],
        'orenoque': ['b','c','d'], 'panuco': ['b','c'], 'pato': ['b'],
        'pech': ['b'], 'sablomuere': ['b','c'], 'sal': ['b'],
        'san-pedro': ['b'], 'tabasco': ['b','c'], 'usumacinta': ['b','c'],
        'xagua': ['b'], 'yayrepo': ['b'],
    }
    mapping = {cid: cid for cid in sorted(groups)}
    for family, suffixes in branches.items():
        assert family in groups
        for suffix in suffixes:
            cid = family + '-' + suffix
            assert cid in groups, cid
            mapping[cid] = family
    families = {'date': '2026-12-17', 'courseFamilies': mapping,
        'regles': [
            'Table exhaustive explicite ; une famille ne déclare aucune connexion.',
            'Les bras alphabétiques recensés partagent le radical de leur principal.',
            'Colorado bras 1 et 2 appartiennent à colorado ; Yayrepo, Boccades et Trigu gardent leurs propres familles.',
            'dulce-1 à dulce-5 sont des affluents distincts, chacun sa famille.',
            'lac-nicaragua-bras-1 à -5 sont des affluents distincts, chacun sa famille.',
            'Les portions Izabal/Golfete partagent dulce ; Amuitan partage michataya.',
            'Les variantes historiques des radicaux sont conservées : corretine, essequebe, ochio, etc.'
        ]}
    families_file.write_text(json.dumps(families, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
assert set(families['courseFamilies']) == set(groups)
assert all(v in groups for v in families['courseFamilies'].values())
changes, prepared = [], {}
after = before
for cid, elements in sorted(groups.items()):
    family = families['courseFamilies'][cid]
    axes = [e for e in elements if e.get('data-navigation-geometry') != 'surface']
    names = [e.get('data-river-name') for e in axes + elements if e.get('data-river-name')]
    name = next(iter(names), None) or next(e.get('data-feature-name') for e in elements if e.get('data-feature-name'))
    refs = []
    for e in elements:
        for side in ['start', 'end']:
            target = e.get('data-'+side+'-connection-course')
            if target:
                refs.append({'sourceSvgId': e.get('id'), 'extremite': side,
                    'targetCourseId': target, 'targetSvgId': e.get('data-'+side+'-connection-object') or e.get('data-'+side+'-connection-svg'),
                    'status': e.get('data-'+side+'-connection-status', 'declaree')})
        if e.get('data-origin-course-id') and not e.get('data-start-connection-course'):
            refs.append({'sourceSvgId': e.get('id'), 'extremite': 'start',
                'targetCourseId': e.get('data-origin-course-id'), 'targetSvgId': None,
                'status': 'origine-declaree-sans-interface-geometrique'})
        old = e.get('data-watercourse-id')
        if old != family:
            pattern = rb'<(?:path|polygon)\b[^>]*\sid="' + re.escape(e.get('id').encode()) + rb'"[^>]*>'
            def replace(match):
                fragment = match.group()
                attr = ('data-watercourse-id='+quoteattr(family)).encode()
                if old is not None:
                    return re.sub(rb'data-watercourse-id="[^"]*"', lambda m: attr, fragment, count=1)
                return fragment.replace(b' id=', b' '+attr+b' id=', 1)
            after, n = re.subn(pattern, replace, after)
            assert n == 1, e.get('id')
            changes.append({'id': e.get('id'), 'avant': old, 'apres': family})
    prepared[cid] = {'riverId': name, 'watercourseId': family,
        'branch': next((e.get('data-branch') for e in axes + elements if e.get('data-branch')), 'main'),
        'svgObjects': [{'id': e.get('id'), 'geometry': 'surface' if e.get('data-navigation-geometry') == 'surface' else 'axe',
            **({'featureName': e.get('data-feature-name')} if e.get('data-feature-name') else {})} for e in elements],
        'svgConnections': refs,
        'modernNames': sorted({e.get('data-modern-river-name') for e in elements if e.get('data-modern-river-name')})}
newroot = ET.fromstring(after)
oldmap = {e.get('id'): e for e in root.iter() if e.get('id')}
for e in newroot.iter():
    if not e.get('id'): continue
    expected = dict(oldmap[e.get('id')].attrib)
    if e.get('data-course-id'): expected['data-watercourse-id'] = families['courseFamilies'][e.get('data-course-id')]
    assert e.attrib == expected
svg.write_bytes(after)
(out/'identites-svg.json').write_text(json.dumps({'courses': prepared, 'sourceSha256': hashlib.sha256(after).hexdigest()}, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
proof = {'date': '2026-12-17', 'objetsWatercourseIdActualises': changes, 'geometriesMetadonneesHorsWatercourseIdInchangees': True,
    'svgSha256Avant': hashlib.sha256(before).hexdigest(), 'svgSha256Apres': hashlib.sha256(after).hexdigest(),
    'courses': len(groups), 'familles': len(set(families['courseFamilies'].values()))}
proof_file = out/'familles-svg-suivi.json'
if changes or not proof_file.exists(): proof_file.write_text(json.dumps(proof, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
print(json.dumps({'courses': len(groups), 'familles': proof['familles'], 'objetsActualises': len(changes)}))
