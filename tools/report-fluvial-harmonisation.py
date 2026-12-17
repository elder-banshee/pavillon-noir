"""Vérifie la migration contre son manifeste et produit le dossier de liaison Claude."""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, xml.etree.ElementTree as ET
from xml.parsers import expat

repo = Path(__file__).resolve().parents[1]
base = repo.parent / 'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
out = base / 'Audit-OCEAN/Harmonisation'
m = json.loads((out / 'migration-identifiants.json').read_text(encoding='utf-8'))
svg = base / 'pavillon-noir-reference-fluviale.svg'
data = svg.read_bytes()
sha = lambda v: hashlib.sha256(v).hexdigest()
assert sha(data) == m['sha256Apres']
assert all(sha(Path(p).read_bytes()) == value for p, value in m['fichiersProtegesSha256'].items())
root = ET.fromstring(data)
objects = [e for e in root.iter() if e.get('data-course-id')]
ids = [e.get('id') for e in root.iter() if e.get('id')]
byid = {e.get('id'): e for e in root.iter() if e.get('id')}
assert len(ids) == len(set(ids))
assert len(objects) == 234 and len({e.get('data-course-id') for e in objects}) == 213
assert Counter('surface' if e.get('data-navigation-geometry') == 'surface' else 'axe' for e in objects) == {'axe': 209, 'surface': 25}
assert [e.get('id') for e in byid['reseau-fluvial']] == sorted(e.get('id') for e in objects)
assert len([e for e in root if e.tag.endswith('}g')]) == 4
for old, attrs in m['attributsAvant'].items():
    actual = byid[m['objetsSVG'][old]]
    assert dict(actual.attrib) == m['attributsApres'][actual.get('id')]
    allowed = {'id'} | set(m['champsReferencesCours']) | set(m['champsReferencesObjets']) | set(m['champsTexteActualises'])
    for key in set(attrs) | set(actual.attrib):
        if key not in allowed: assert attrs.get(key) == actual.get(key), (old, key)
    for key in ['d', 'points', 'cx', 'cy', 'r', 'transform', 'data-navigation-geometry', 'data-direction']:
        assert attrs.get(key) == actual.get(key), (old, key)
for e in root.iter():
    for key in m['champsReferencesObjets']:
        if e.get(key): assert e.get(key) in byid, (e.get('id'), key, e.get(key))
    for key in set(m['champsReferencesCours']) - {'data-course-id'}:
        if e.get(key): assert e.get(key) in m['courseIds'].values()

# Vérification indépendante des fragments incorporés, sans sérialisation XML.
p = expat.ParserCreate()
starts, hashes = {}, {}
def start(name, attrs):
    key = attrs.get('id')
    if key in m['couchesProtegeesSha256']: starts[key] = (p.CurrentByteIndex, name)
def end(name):
    for key, (pos, tag) in list(starts.items()):
        if name == tag:
            z = data.index(b'>', p.CurrentByteIndex) + 1
            hashes[key] = sha(data[pos:z])
            del starts[key]
p.StartElementHandler, p.EndElementHandler = start, end
p.Parse(data, True)
assert hashes == m['couchesProtegeesSha256'], hashes
audit = json.loads((base / 'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
assert all(sha((repo.parent / filename).read_bytes()) == value for filename,value in audit['sourcesSha256'].items()), 'Audit à régénérer'
decl = audit['connexionsSVGDeclarees']
assert len(decl) == 37
assert all(row['valide'] for row in decl)
index = json.loads((base / 'Audit-OCEAN/correspondance-index.json').read_text(encoding='utf-8'))
assert len(index['table']) == 192 and index['statistiques']['arbitrage_requis'] == 0
assert index['statistiques']['repartition_par_objet_et_cellule'] == 1

def csvrows(name):
    with (out / name).open(encoding='utf-8', newline='') as f: return list(csv.DictReader(f, delimiter=';'))
courses = csvrows('correspondance-courseids.csv')
graphics = csvrows('correspondance-objets-svg.csv')
assert len(courses) == 213 and len(graphics) == 238
changed_courses = sum(k != v for k,v in m['courseIds'].items())
changed_objects = sum(k != v for k,v in m['objetsSVG'].items())
fields = Counter(row['attribut'] for row in m['changementsAttributs'])
lines = [
    '# Rapport de liaison — réseau fluvial Pavillon Noir', '',
    'État du 17 décembre 2026. Destinataire : projet de documentation historique Claude. Ce dossier est autonome : les tables complètes et le manifeste permettent de répercuter chaque changement sans reprendre la conversation.', '',
    '## Résultat et périmètre', '',
    f'Harmonisation appliquée au même SVG principal : **{changed_courses} courseId renommés sur 213 identités**, **{changed_objects} ID graphiques renommés sur 238 objets**, dont 234 éléments du réseau et quatre repères de connexion. Dix courseId et l’ID graphique charleston-harbor--surface étaient déjà conformes. Aucune fusion ou suppression de cours pendant cette harmonisation. Aucun tracé redessiné, tronqué, prolongé ou inversé.', '',
    'Le réseau comprend 209 axes et 25 surfaces. Quatre calques seulement : fond-jaillot, masque-navigable, reseau-fluvial et connexions-a-declarer. Le réseau est trié alphabétiquement par ID graphique. Fond incorporé et masque ont été conservés octet pour octet ; géométries, styles, noms historiques/modernes, identifiants de provenance et sens sont conservés. Les sources SVG utilisateur et les données runtime OCEAN sont inchangées.', '',
    '**La navigation surfacique reste à implémenter dans l’import et le routage.** Ce travail d’identité ne la rend pas opérationnelle.', '',
    '## Convention à répercuter', '',
    '- courseId : identité du cours ou du bras, ASCII minuscule avec tirets, sans suffixe -main. Les préfixes techniques r-/rio- et suffixes génériques -r/-river ont été retirés. Les noms historiques retenus ne sont pas remplacés par leurs équivalents modernes.',
    '- Les suffixes -b, -c, -d, etc. distinguent toujours des bras réellement distincts. Les bras Colorado conservent leurs identités colorado-bras-1 et colorado-bras-2. Les cinq cours numérotés du système Dulce et les cinq affluents lac-nicaragua-bras-1 à -5 restent distincts : la numérotation n’est pas une preuve de rôle hydrologique.',
    '- ID SVG : <courseId>--axe ou <courseId>--surface. Des suffixes descriptifs supplémentaires distinguent plusieurs objets de même rôle : --axe-amont, --axe-aval, --surface-1, etc. Les quatre marqueurs Dulce deviennent dulce--repere-… .',
    '- Plusieurs objets peuvent partager le même courseId. L’identité commune ne crée aucune connexion à elle seule. Ne pas fusionner les fiches de bras distincts.',
    '- data-watercourse-id conserve son catalogue historique : cet attribut n’a pas été harmonisé et ne doit pas être confondu avec data-course-id. data-branch=main reste un rôle descriptif valide, indépendant de la disparition de -main dans l’identifiant.',
    '- Les noms lisibles, dont Lago de Izabal et El Golfete, restent dans les attributs de nom et les étiquettes Illustrator. L’ID graphique exprime maintenant le cours et la portion géométrique.', '',
    '## Cas particuliers de normalisation', '',
    '| Ancien courseId | Nouveau courseId | Motif |', '| --- | --- | --- |',
    '| f-66-32-a-main | sarstun | Dernier code de travail remplacé par le nom déjà identifié Rio Sarstún. |',
    '| cheapo-r-main / cheapo-r-b | chepo / chepo-b | Alignement de la clé avec le nom lisible Rio Chepo déjà présent. |',
    '| r-marrawani-b | marrawini-b | Alignement du radical sur la famille Marrawini, sans déplacement ni réidentification. |',
    '| r-st-pedro-main / r-st-pedro-b | san-pedro / san-pedro-b | Développement conforme au nom Rio San Pedro déjà enregistré. |',
    '| s-maria-river-main | santa-maria | Développement du nom Santa Maria déjà identifié. |',
    '| r-st_marks-main | st-marks | Suppression de l’underscore ; toponyme conservé. |',
    '| r-coyuquilla-m | coyuquilla | Suppression de l’ancienne abréviation technique du principal. |',
    '| laguna-termina-main | laguna-termina | Nom utilisateur Laguna Termina conservé, sans correction moderne imposée. |', '',
    'Les variantes historiques Corretine, Essequebe, Ochio, N. Segovia, Guazacoalco ou Guashigwalp, Suere ou Blewfield, etc. restent reconnaissables dans les clés. Les particules de-/del- sont conservées lorsqu’elles faisaient partie de la clé historique. Aucun rapprochement nouveau avec un cours moderne n’est décidé ici.', '',
    '## Cours représentés par plusieurs objets', '',
    '| courseId actuel | Objets graphiques actuels |', '| --- | --- |',
]
lines += ['| ' + row['nouveauCourseId'] + ' | ' + row['objetsSVGActuels'] + ' |' for row in courses if int(row['nombreObjets']) > 1]
lines += ['', 'Pour Dulce, les surfaces Izabal et El Golfete partagent dulce avec trois portions axiales ; les cinq affluents numérotés restent indépendants. La surface Amuitan partage michataya avec son axe. Pánuco B garde ses deux surfaces numérotées : surface-1 au sud, surface-2 au nord, sens B1 vers B2 confirmé. Orénoque et Varacoyari conservent chacun leurs portions amont/aval et leur surface terminale.', '',
    '## Références et provenance', '',
    'Les références actives de cours et d’objets ont été mises à jour séparément, sans remplacement aveugle des chaînes. Cela comprend les connexions start/end, les origines de bras, les entrées/sorties de lacs et les quatre repères Dulce. Une ancienne référence terminale St Ann, déjà obsolète avant cette migration, a été réparée vers st-anns--surface. Les champs data-direction-evidence contenant des identifiants ont été actualisés, sans changer le sens.', '',
    'Attributs modifiés, comptage exact :', '', '| Attribut | Modifications |', '| --- | --- |']
lines += [f'| {key} | {count} |' for key,count in sorted(fields.items())]
lines += ['', 'Conservés volontairement : data-source-id, data-user-revision-source, data-legacy-course-id/data-legacy-svg-id lorsqu’ils existent, data-watercourse-id et data-registry-target-course-id. Ce dernier continue à désigner l’ancien registre pour les cinq affluents du lac Nicaragua. Les quatre étiquettes de marqueurs Dulce restent leur texte historique ; leur véritable attribut id et leurs références sont harmonisés. La présence d’un ancien ID dans ces champs n’est pas une référence active cassée.', '',
    'Les anciens rapports, archives, importeurs ponctuels et PNG restent des instantanés historiques. Ils ne doivent pas être réécrits rétroactivement ni rejoués sur la base de leurs anciens identifiants. Le renderer traduit désormais les ID de son arbre en mémoire pour réutiliser les anciens placements d’étiquettes, sans modifier le SVG principal.', '',
    '## Décisions historiques importantes à conserver dans Claude', '',
    '- Laguna Termina remplace Logwood Creeks : ancien courseId logwood-creek-main, objet logwood-creek--surface, désormais laguna-termina et laguna-termina--surface. Ne pas revenir au nom de travail.',
    '- Charleston : les anciennes identités du registre sont à revoir. Les clés f-8-87-a/b/c/d-main correspondent respectivement à cooper, ashley, stono et five-fathom-creek. North Edisto a été remplacé par Five Fathom Creek sur confirmation utilisateur. La baie est charleston-harbor--surface. Green Creek sort du Stono, ce n’est pas un affluent entrant.',
    '- Caño Mánamo de l’ancien registre correspond désormais à san-juan-monagas ; ne pas le confondre avec le système San Juan/Colorado du Nicaragua. Rio Chiquito moderne correspond à testa (Rio Testa sur Jaillot). Waymy est identifié séparément sous waymy.',
    '- Balsas/Zacatula : ancien candidat r-balsas-a validé → balsas-a ; r-balsas-b devenu principal → balsas ; r-balsas-c → zacatula. L’ancien registre f-42-14-d-d1 doit être rapproché de balsas. Les trois dessins sont validés malgré les incohérences Jaillot/OCEAN ; aucune déformation pour les résoudre.',
    '- Tabasco/Grijalva : nom historique Rio Tabasco, nom moderne Rio Grijalva. Ancien tabasco-r-main se répartit en tabasco (embouchure 66_39), usumacinta (66_40) et usumacinta-c (66_41). Ce cas impose une répartition par objet/cellule et interdit un renommage global des courants.',
    '- Ancien Tabasco B → tabasco-b ; ancien F → tabasco-c ; ancien C → san-pedro-y-san-pablo, qui rejoint usumacinta ; ancien D → usumacinta-b, liaison du principal Usumacinta vers le principal Tabasco. Usumacinta C sort du principal et possède son propre débouché.',
    '- Ovarabiche : débouché exclusivement en 96_145 ; bras nord cano-bariquen en 95_144. Ce sont deux identités distinctes. Les affectations anciennes de cellules restent à réconcilier.',
    '- Mississippi : orthographe du registre rétablie ; mississippi et mississippi-b. Ochio River, avec ochio-b issu de ochio et débouchant dans mississippi ; nom Rivière Ouachita conservé. Ne pas réintroduire les étiquettes Rio Ochio/Rio Ouachita ou la graphie Mississipi.',
    '- Marateka D : Copanama → marateka-d → marateka-b. Costaricha débouche dans la surface colorado. Pánuco B va de sa surface sud B1 à sa surface nord B2. Les corrections de sens validées ne doivent pas être écrasées par l’ancien registre.',
    '- Yayrepo, Boccades, Boccades B, Trigu et les deux bras Colorado sortent du système San Juan/Colorado. Ils ne s’y jettent pas. Le polygone colorado est une surface du réseau, pas un plan d’eau exclu du réseau.',
    '- Les embouchures validées (notamment Santa Maria et la confluence Tuquesa) ne doivent pas être prolongées vers le large pour satisfaire artificiellement les cellules. Les dessins utilisateur sont prioritaires en cas de conflit avec les anciennes cellules.', '',
    'La table OCEAN complète de 192 entrées conserve aussi tous les autres anciens codes, y compris les renommages Chama, Turbo, Indio, Carrizal, Grande de Coclé, Caimito, Jiboa, Ochlockonee et Sarstún : elle fait autorité pour retrouver un ancien identifiant. Les détails géométriques des lots antérieurs restent dans REPRISE_87.md et les suivis sectoriels, pas dans une reconstruction approximative des anciens exports.', '',
    '## Géométries et connexions : contrat commun', '',
    'Sans attribut data-navigation-geometry, la géométrie est un axe. Une surface porte explicitement data-navigation-geometry="surface" ; son espace praticable est l’intersection du polygone avec le masque navigable. Rives, îles et obstacles sont portés par ce masque. Le seul partage de courseId ou de cellule OCEAN ne crée aucune continuité.', '',
    '| Contact | Géométrie du passage |', '| --- | --- |',
    '| Axe–axe | Point d’intersection, ou raccord local explicitement déclaré et contrôlé. |',
    '| Axe–surface | Point d’entrée/sortie de l’axe dans l’espace navigable. |',
    '| Surface–surface | Toute la portion navigable de frontière commune ou toute la zone de recouvrement utilisable. Aucun point central imposé. |', '',
    'Un simple contact ponctuel entre polygones ne crée pas une ouverture de largeur nulle. Le calculateur pourra échantillonner une interface, sans la réduire à un passage fixe. Exemple : lac-nicaragua ⇄ colorado ⇄ mer des Caraïbes. Les cellules OCEAN conservent vitesses et directions des courants ; le SVG définit les passages et ne transmet pas de courant.', '',
    'La passe technique antérieure a synchronisé le masque avec ZONES_OCEAN_BOUNDS : Atlantique 778 contours / 22809 points, Pacifique 93 / 3307. Elle a revu 88 sens axiaux (82 conservés, six inversés : Barania B, Marateka B et D, Maryowapaneko B, N. Segovia, Costaricha). Les 25 jonctions initialement proches et les ajouts validés constituent désormais 37 déclarations locales. Leurs coordonnées, segments, paramètres et tolérances restent identiques après renommage.', '',
    '## État de la préparation OCEAN et travail suivant', '',
    'Aucune modification de l’index, de Zone-Editor, des cellules, courants ou relations runtime. La configuration préparatoire compose les anciens alias directement vers les nouvelles clés, sans chaîne intermédiaire à interpréter. Ses clés restent historiques ; ses valeurs sont canoniques.', '',
    f"Table du registre : {index['statistiques']['renommage_valide']} renommages simples, {index['statistiques']['identite_conservee']} identités conservées, une répartition obligatoire Tabasco et zéro arbitrage d’identité. Les 21 identités SVG sans entrée ancienne correspondante restent à traiter séparément, dont deux issues du partage Tabasco/Usumacinta.", '',
    'L’audit géométrique garde les mêmes écarts de fond : 106 cellules fluviales sans aucun tracé, 188 associations cours/cellule sans géométrie correspondante, 148 associations géométrie/cellule sans courant du cours, 22 géométries hors de toutes les cellules ; huit écarts d’embouchure et trois anciennes jonctions sans contact relèvent des corrections OCEAN déjà suivies. Ces catégories se recoupent : ne pas les additionner comme un nombre de cours manquants. Les 114 axes partiellement hors masque ne sont pas automatiquement erronés : l’obligation d’intersection concerne les surfaces.', '',
    'Étapes suivantes : migrer l’index avec les correspondances typées ; traiter explicitement les répartitions et corrections de nomenclature ; réconcilier les cellules et courants secteur par secteur ; prendre en charge axes/surfaces et interfaces dans l’import et le routage ; tester ensuite des trajets réels. Ne pas utiliser cette table comme un script global de remplacement des données OCEAN.', '',
    '## Transmission et coordination avec Claude', '',
    'Aucun connecteur Claude/Anthropic n’est disponible dans les outils de cette session ; la recherche du catalogue de plugins pour « Claude Anthropic » n’a retourné aucun résultat. Aucun échange, envoi ni synchronisation avec Claude n’a été effectué.', '',
    'MCP permet à des applications de consulter des ressources et outils partagés. Claude prend en charge les connecteurs MCP, mais cela ne suffit pas à établir une concertation directe ou une synchronisation entre deux projets de conversation. Il faudrait choisir et configurer un espace documentaire commun accessible aux deux environnements. Références officielles consultées : [connecteurs MCP de Claude](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp), [architecture MCP](https://github.com/modelcontextprotocol/docs/blob/main/docs/concepts/architecture.mdx).', '',
    'Protocole documentaire proposé, non activé : transmettre ce dossier à Claude, lui faire appliquer les tables aux références techniques de sa documentation sans réécrire les noms historiques ; conserver les anciens identifiants comme alias sourcés ; consigner son accusé de répercussion et ses éventuels désaccords dans un fichier de suivi distinct. Un dossier ou dépôt partagé pourra ensuite devenir la source commune, avec une seule autorité d’édition du SVG pour éviter les intégrations concurrentes.', '',
    'Texte de transmission : « Mettre à jour les références techniques de la documentation à partir de correspondance-courseids.csv et correspondance-objets-svg.csv. Pour les anciens identifiants OCEAN, utiliser ../correspondance-index.json, avec une exception de répartition obligatoire tabasco-r-main. Préserver les toponymes historiques, les équivalences modernes sourcées et les anciennes clés en provenance. Ne pas déduire une continuité de la seule identité. Ne pas considérer la navigation surfacique comme déjà implémentée. Signaler les désaccords documentaires sans modifier le SVG ni les cellules. »', '',
    '## Pièces jointes et vérifications', '',
    '- [213 correspondances de courseId](correspondance-courseids.csv), avec noms conservés, watercourseId et objets associés.',
    '- [238 correspondances d’objets](correspondance-objets-svg.csv), dont quatre repères ; rôle et empreinte de géométrie.',
    '- [Manifeste complet](migration-identifiants.json) : chaque attribut avant/après, toutes les mutations, anciennes configurations, SHA-256 du SVG et fichiers protégés. Les domaines courseId et ID graphique y sont séparés.',
    '- [Correspondance ancienne index/OCEAN](../correspondance-index.json), [CSV](../correspondance-index.csv), [lecture commentée](../CORRESPONDANCE-INDEX.md).',
    '- [Audit actualisé](../audit-complet.json), [bilan](../BILAN-RECONCILIATION.md), [37 raccords déclarés](../connexions-SVG-declarees.csv).',
    '- [Contrôle visuel lot 29](../../Controles/controle-lot-29.png) : secteurs Tabasco, Dulce, Pánuco et Charleston, ouvert et inspecté. Les détails restent également disponibles dans Controles.',
    '- [SVG principal harmonisé](../../pavillon-noir-reference-fluviale.svg).', '',
    'Contrôles structurels réussis : IDs uniques, 213 identités injectives, 234 objets réseau, 209 axes/25 surfaces, quatre repères/quatre calques, tri alphabétique, toutes les références actives résolues, 37 déclarations conservées, géométries/sens/métadonnées hors références inchangés, deux couches protégées identiques octet pour octet, empreintes OCEAN et exports utilisateur inchangées.', '',
    'Empreintes du SVG :', '', f"- Avant : `{m['sha256Avant']}`", f"- Après : `{m['sha256Apres']}`", '',
    '## Table exhaustive des identités du SVG', '', '| Ancien courseId | Nouveau courseId | Nom conservé | Objets |', '| --- | --- | --- | --- |',
]
lines += ['| '+' | '.join([r['ancienCourseId'],r['nouveauCourseId'],r['nomsConserves'].replace('|','/'),r['nombreObjets']])+' |' for r in courses]
(out / 'RAPPORT-TRANSMISSION-CLAUDE.md').write_text('\n'.join(lines)+'\n', encoding='utf-8', newline='\n')
proof = {'date': '2026-12-17', 'sha256SVG': sha(data), 'cours': 213, 'objetsReseau': 234,
    'reperes': 4, 'referencesActivesResolues': True, 'geometriesSensMetadonneesProteges': True,
    'couchesIncorporeesOctetsIdentiques': hashes, 'fichiersOCEANEtUtilisateurInchanges': True,
    'declarationsSVG': len(decl), 'correspondancesRegistre': len(index['table']),
    'repartitionObligatoire': 'tabasco-r-main', 'collisions': 0}
(out / 'verification.json').write_text(json.dumps(proof, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
print(json.dumps(proof, ensure_ascii=True))
