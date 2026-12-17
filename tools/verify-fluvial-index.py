"""Contrôle SVG/provenance après mise à jour des familles, puis suivi lisible."""
from pathlib import Path
from collections import defaultdict
from xml.parsers import expat
import csv, hashlib, json, gzip, xml.etree.ElementTree as ET

repo = Path(__file__).resolve().parents[1]
base = repo.parent / 'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out = base / 'Audit-OCEAN/Migration-index'
read = lambda p: json.loads(p.read_text(encoding='utf-8'))
sha = lambda v: hashlib.sha256(v).hexdigest()
historical = read(base/'Audit-OCEAN/Harmonisation/migration-identifiants.json')
families = read(repo/'tools/fluvial-research/familles-watercourse-id.json')['courseFamilies']
integration_file=base/'Audit-OCEAN/Integration-Tabasco-32/integration-32.json'
integration=read(integration_file) if integration_file.exists() else None
data = (base/'pavillon-noir-reference-fluviale.svg').read_bytes()
root = ET.fromstring(data)
mp = {e.get('id'): e for e in root.iter() if e.get('id')}
objects = [e for e in root.iter() if e.get('data-course-id')]
assert len(objects) == 234 and len({e.get('data-course-id') for e in objects}) == 213
assert len({e.get('id') for e in root.iter() if e.get('id')}) == len(mp)
assert [e.get('id') for e in mp['reseau-fluvial']] == sorted(e.get('id') for e in objects)
for key, attrs in historical['attributsApres'].items():
    expected = dict(attrs)
    e = mp[key]
    if e.get('data-course-id'): expected['data-watercourse-id'] = families[e.get('data-course-id')]
    if integration and key=='tabasco--axe':expected['d']=integration['ajustementTabasco']['dApres']
    assert dict(e.attrib) == expected, key
for name,value in historical['fichiersProtegesSha256'].items():
    if Path(name).name == 'ocean-hex-grid.js': continue
    if integration and Path(name).name=='zones-data.js':
        assert sha(Path(name).read_bytes())==integration['fichiersApresSha256']['zonesSource'];continue
    assert sha(Path(name).read_bytes()) == value, name
p = expat.ParserCreate()
stack, protected = [], {}
def start(name, attrs):
    stack.append((name,attrs.get('id'),p.CurrentByteIndex))
def end(name):
    tag,key,pos = stack.pop()
    if key in historical['couchesProtegeesSha256']:
        protected[key] = sha(data[pos:data.index(b'>',p.CurrentByteIndex)+1])
p.StartElementHandler, p.EndElementHandler = start, end
p.Parse(data, True)
assert protected['fond-jaillot']==historical['couchesProtegeesSha256']['fond-jaillot']
if not integration:assert protected == historical['couchesProtegeesSha256']
else:assert sha(data)==integration['fichiersApresSha256']['svgSource']
identities = read(out/'identites-svg.json')
assert identities['sourceSha256'] == sha(data)
audit = read(base/'Audit-OCEAN/audit-complet.json')
assert all(sha((repo.parent/filename).read_bytes()) == value for filename,value in audit['sourcesSha256'].items())
assert len(audit['connexionsSVGDeclarees']) == 37 and all(c['valide'] for c in audit['connexionsSVGDeclarees'])
migration = read(out/'migration-index-suivi.json')
sector_file=base/'Audit-OCEAN/Reconciliation-Tabasco/repartition-20-courants.json'
sector=read(sector_file) if sector_file.exists() else None
current_sha=sha((repo/'js/ocean-hex-grid.js').read_bytes())
if sector and sector.get('appliquee'):
    assert sector['sha256OceanAvant']==migration['sha256After']
    if integration:
        assert sector['sha256OceanApres']==integration['fichiersAvantSha256']['oceanSource']
        assert integration['fichiersApresSha256']['oceanSource']==current_sha
    else:assert sector['sha256OceanApres']==current_sha
else:assert migration['sha256After']==current_sha
assert migration['canonicalCourses'] == 213 and len(migration['pendingCells']) == 20
assert audit['statistiques']['coursRegistre'] == (213 if integration else 214)
assert audit['comptages'].get('courseId_SVG_absent_registre',0) == 0
assert audit['comptages'].get('nomenclature_distincte',0) == 0
grouped = defaultdict(list)
for cid, family in sorted(families.items()): grouped[family].append(cid)
rows = [{'courseId':cid,'watercourseId':family,'nomSVG':identities['courses'][cid]['riverId'],
    'codeBranche':identities['courses'][cid]['branch'],
    'objetsSVG':'; '.join(e['id'] for e in identities['courses'][cid]['svgObjects'])} for cid,family in sorted(families.items())]
with (out/'familles-watercourse-id.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter=';',lineterminator='\n');w.writeheader();w.writerows(rows)
proof = {'date':'2026-12-17','coursCanoniques':213,'famillesExplicites':len(grouped),'objetsSVG':234,
    'coursTransitoires':0 if integration else 1,'courantsTransitoires':0 if integration else sector['arbitrages'] if sector and sector.get('appliquee') else 20,'courantsTotaux':integration['courantsApres'] if integration else 1594,
    'declarationsSVGValides':37,'geometriesSensFondMasqueEtExportUtilisateurInchanges':not bool(integration),
    'seulsWatercourseIdsSVGActualises':not bool(integration),'svgSha256':sha(data),'couchesProtegees':protected}
(out/'verification-index.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
lines = ['# Migration de l’index fluvial — 17 décembre 2026','',
    '## Résultat appliqué','',
    '**213 identités canoniques enregistrées, 167 familles watercourseId explicites.** Les 21 identités absentes de l’ancien registre sont créées. Une entrée technique transitoire supplémentaire tabasco-r-main garde vingt courants composites à répartir ; elle ne représente pas un nouveau cours du réseau. Le registre comporte donc 214 entrées, dont 213 canoniques.','',
    'Noms affichés tirés du SVG courant, sans retour aux anciens noms de recherche. Les 1 594 riverId recopiés dans les courants ont été supprimés ; chaque courant référence son courseId. Le champ riverId du **registre** est conservé comme champ de nom, ce qui distingue cette opération de la suppression d’une identité de cours. Aucun nom de courant n’est désormais une clé de jointure.','',
    'Aucune cellule déplacée/créée/supprimée, aucun changement de vecteur, vitesse, direction, nature de navigation ou domaine. Les anciennes embouchures, ancrages, types de connexion et indices mouthCellKey sont conservés, avec seulement les renommages d’identité non ambigus. Les relations héritées ne sont pas déclarées validées par cette migration.','',
    '## Familles explicites','',
    '- [Table exhaustive courseId → watercourseId](familles-watercourse-id.csv), 213 lignes, noms SVG, codes de bras et objets associés.',
    '- Source versionnée : pavillon-noir/tools/fluvial-research/familles-watercourse-id.json. Pas de découpe automatique du dernier mot d’un toponyme.',
    '- Les bras alphabétiques recensés partagent le radical du principal : ochio-b → ochio, corretine-b/c → corretine, balsas-a → balsas, etc.',
    '- colorado-bras-1 et colorado-bras-2 partagent colorado. Yayrepo, Boccades et Trigu conservent leurs familles propres : appartenir au même delta ne fusionne pas leurs identités.',
    '- dulce-1 à dulce-5 et lac-nicaragua-bras-1 à -5 sont des affluents distincts : chaque courseId conserve sa propre famille. Ils ne sont pas transformés en portions du Dulce ou du lac.',
    '- Les axes/surfaces successifs d’un même cours conservent un seul courseId et une famille commune : Dulce/Izabal/Golfete, Michataya/Amuitan, Orénoque, Varacoyari, Pánuco B, etc.',
    '- San Juan/Colorado (colorado), San Juan de Monagas et San Pedro y San Pablo restent distincts. Zacatula ne devient pas un bras Balsas. Les radicaux historiques sont conservés.', '',
    'Dans le SVG, 87 objets ont reçu un watercourseId complété ou normalisé, dont les 61 qui en étaient dépourvus. Aucun autre attribut ni aucune géométrie n’a changé depuis l’harmonisation du lot 29. Les quatre calques et le tri alphabétique restent en place. Fond et masque conservés octet pour octet ; export utilisateur et backup inchangés. Le manifeste d’harmonisation reste l’instantané historique précédent, complété par familles-svg-suivi.json, sans réécriture rétroactive.','',
    '## Adaptation de Zone Editor','',
    '- Schéma fluvial version 3 : le nom est résolu via courseId dans fluvialCourses. Lecture des anciens exports conservée, sans reconstruire ni écraser un registre version 3.',
    '- Formulaires, libellés, état initial et diagnostics lisent le nom dans le registre. Le diagnostic ne réclame plus de riverId dans chaque courant.',
    '- Ajout, modification, réaffectation et renommage technique ne réintroduisent pas les noms dans les courants. Un renommage lisible modifie le cours sélectionné, sans renommer silencieusement les autres bras de sa famille.',
    '- Une famille peut contenir des bras aux noms SVG différents : ce n’est plus un avertissement automatique de nomenclature.',
    '- Une identité issue du SVG est conservée par l’élagage même sans cellule affectée. Les 21 nouvelles entrées sont sélectionnables immédiatement.',
    '- La création manuelle produit une clé à tirets (sans préfixe manual:), avec détection des collisions. Les groupes restent explicitement éditables.',
    '- Les vingt courants transitoires sont signalés dans les diagnostics. Leurs conditions physiques restent inchangées.','',
    '## Index léger fleuves-data.js','',
    'Fichier conservé et régénéré : 167 familles et 213 cours/bras. Son générateur lit le SVG actuel via prepare-fluvial-index.py et le registre migré ; il n’utilise plus fluvial-research-inventory.json de juillet. Chaque branche expose son nom, son code, ses objets, ses types axe/surface et le nombre actuel de cellules, encore indicatif.','',
    'La topologie déclarée vient des références du SVG ; elle conserve les objets cibles et les extrémités, sans recopier aveuglément les trois relations héritées fausses. Les anciennes embouchures OCEAN exposées sont marquées ocean-a-reconcilier et les politiques terminales héritées oceanTopologyPending. Une relation déclarée n’implémente pas le passage navigable. Aucune connexion n’est inférée du seul partage de famille, d’identité ou de cellule. Le fichier léger n’est pas chargé dans une page joueur par cette opération.','',
    '**La navigation surfacique reste à implémenter dans l’import et le routage.** Les interfaces surface–surface restent des portions de frontière ou des recouvrements navigables, jamais un point fixe ou un centre. Le masque et les courants OCEAN restent leurs sources respectives.','',
    '## Exception Tabasco–Usumacinta','',
    'Les anciennes indications sont contradictoires : vingt courants partagent tabasco-r-main, dont douze portant mouthCellKey=66_40, sept portant 66_35 et un sans indication. Même la cellule 66_39, validée pour Tabasco, porte encore l’ancien 66_40. Ces valeurs ne permettent aucun renommage automatique fiable.','',
    'Le registre contient déjà tabasco, usumacinta et usumacinta-c. L’entrée transitoire garde les trois destinations et les règles validées : 66_39 → tabasco, 66_40 → usumacinta, 66_41 → usumacinta-c. Aucun des vingt courants amont ou terminaux n’a été attribué arbitrairement à l’un des trois pendant cette étape. Les anciennes embouchures et relations pointant vers cette entrée restent explicitement héritées.','',
    'Cellules à répartir : '+', '.join(migration['pendingCells'])+'.','',
    'Cette entrée disparaîtra après réconciliation sectorielle, lorsque toutes ses occurrences et ancrages auront une destination validée. Elle est exclue de fleuves-data.js et de la table des 167 familles canoniques.','',
    '## Suite géographique','',
    '1. Tabasco/Usumacinta : répartir les vingt courants et les ancrages ; corriger San Pedro y San Pablo → Usumacinta et Usumacinta B du principal Usumacinta vers Tabasco.',
    '2. Charleston : réconcilier les affectations et embouchures avec les noms SVG, sans déplacer les dessins.',
    '3. Marateka : remplacer la relation héritée D → principal par Copanama → D → B, avec les cellules appropriées.',
    '4. Ovarabiche/Bariquen : 96_145 exclusivement pour ovarabiche ; 95_144 pour cano-bariquen, sans transfert aveugle des anciens courants.',
    '5. Balsas/Zacatula, puis les autres écarts listés dans l’audit. Les cellules sans tracé ne sont pas un nombre de cours manquants.','',
    'L’audit courant utilise bien les noms du registre, et maintient l’exception transitoire sans alias vers Tabasco. Les comparaisons par identité changent pour ce groupe : cela n’indique aucune dégradation de géométrie. [Bilan actualisé](../BILAN-RECONCILIATION.md).','',
    '## Sources, reproduction et contrôles','',
    '- [Suivi de migration](migration-index-suivi.json), [contrôle SVG](verification-index.json), [attributs de famille modifiés](familles-svg-suivi.json).',
    '- [Archive du registre et de la grille de départ](avant-migration-ocean.json.gz), créée avant toute mutation. La migration refuse d’écraser ce point de départ ou de se rejouer sur une version 3.',
    '- La table historique de 192 correspondances est conservée et marquée comme appliquée. Les 21 anciennes absences y restent documentées comme entrées ajoutées ; aucune identité SVG n’est actuellement absente du registre.',
    '- Régénération du fichier léger : node tools/fluvial-research/generate-fleuves-data.js. Ce générateur vérifie les noms et familles contre le SVG et le registre ; il ne valide pas les courants géographiquement.',
    '- Actualisation audit : node tools/export-fluvial-review-current.js, puis python tools/audit-fluvial-ocean.py et python tools/build-fluvial-index-correspondence.py.',
    '- Vérifications : node tools/test-fluvial-index-migration.js et python tools/verify-fluvial-index.py. Les tests comparent toutes les cellules au départ, ainsi que les embouchures/ancrages, et exécutent les fonctions réelles du formulaire et de sauvegarde dans un DOM minimal en mémoire.',
    '- Tests Zone Editor : lecture/édition du nom, conservation des vecteurs, création d’un cours, renommage technique, absence de nom dans les courants, conservation des identités SVG sans cellule. Aucun essai visuel du navigateur n’est revendiqué.',
    '- Vérification SVG : attributs comparés au manifeste du lot 29 hors watercourseId, 234 objets/213 identités, quatre calques triés, couches fond/masque exactes, 37 déclarations locales toujours valides, sources utilisateur inchangées.',
    '- Archives de recherche et anciens scripts de noms non relancés. Aucun commit ni déploiement. Aucun envoi automatique à Claude.','',
    '## Liste des familles comprenant plusieurs cours ou bras','',
    '| watercourseId | courseId membres |','| --- | --- |']
lines += ['| '+family+' | '+', '.join(cids)+' |' for family,cids in sorted(grouped.items()) if len(cids)>1]
if sector and sector.get('appliquee'):
    lines[2:2]=['> État postérieur : lot 30, treize des vingt courants composites initiaux ont été répartis ; sept restent à arbitrer. Les paragraphes ci-dessous décrivent la migration initiale. Voir [le suivi sectoriel](../Reconciliation-Tabasco/RECONCILIATION-TABASCO.md).','']
if integration:
    lines[2:2]=['> État courant après lot 32 : export utilisateur intégré, vingt transitoires répartis et ancienne entrée supprimée ; 213 entrées canoniques, 1600 courants. Masque et axe Tabasco localement corrigés sur autorisation. Les sections initiales ci-dessous sont historiques. Voir [le suivi lot 32](../Integration-Tabasco-32/INTEGRATION-TABASCO.md).','']
(out/'MIGRATION-INDEX.md').write_text('\n'.join(lines)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(proof,ensure_ascii=True))
