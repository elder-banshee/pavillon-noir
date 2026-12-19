# REPRISE_87 — État des lieux et plan de retour au projet

Session du 14 décembre 2026. Reprise après une interruption de plusieurs mois.
Cette session porte sur le diagnostic et la planification, sans modification
fonctionnelle, commit, fusion ni publication.

## Règles prioritaires pour la suite des qualifications SVG

- Respecter les limites fluviales validées par Ronan. Un contrôle rectiligne
  de 80 px vers le large est un diagnostic maritime, jamais une raison de
  prolonger un axe fluvial déjà arrivé à son embouchure dans le masque et
  dans sa cellule. La route après ce point relève de la navigation maritime.
- Préserver les portions de rive encore utiles dans le calque des repères
  temporaires non navigables ; supprimer seulement quand leur utilité est
  épuisée ou sur instruction explicite.
- Les affectations des cellules sont des indices de localisation, pas une
  preuve d’identité hydrologique : la décision de Ronan sur l’affluent F
  prime l’ancienne affectation au principal.
- Reprendre le SVG principal courant et fusionner les exports de corrections
  en conservant ses IDs stables, ses métadonnées et son masque exact.

## Point d’arrêt confirmé

La dernière reprise est `REPRISE_86.md`, datée du 14 août 2026. Le dernier
commit local de `dev` est `41eda85`, daté du 16 août 2026 : co-implémentation
des grilles macro carrée et OCEAN pour le pilote automatique.

Le code conserve une comparaison de moteurs et la grille carrée reste son
réglage par défaut. Ce constat technique ne reflète pas la décision du projet :
Ronan confirme le 14 décembre que la grille hexagonale OCEAN avait été retenue
définitivement et que la grille carrée est obsolète. Il faut donc achever
l’alignement du code sur cette décision, sans rouvrir le choix du moteur. Les deux
moteurs partagent les règles physiques et les contrôles géométriques ; les
approches régionale de 12 px et locale de 8 px restent en place.

Le comparateur existe dans le calculateur, sous « Test MJ > Grille macro »,
avec les API de diagnostic décrites dans REPRISE_86. Les premiers résultats
illustrent les différences historiques : sur Nassau → Charles Town, OCEAN donnait une
route de 734 milles contre 1 369 pour la grille carrée, et un calcul plus
rapide ; sur deux autres routes, la grille carrée restait légèrement plus
rapide. Ces mesures sont historiques et n’ont pas été répétées cette session.

### Correction du point de reprise après échange avec Ronan

Le plan est validé, avec deux corrections faisant autorité : OCEAN est le
choix définitif ; la dernière séance portait sur l’ajout manuel des tracés
fluviaux en format graphique, dans le travail SVG Ocean Bounds, pour lever
les ambiguïtés entre cours proches ou partageant les mêmes cellules.

Un fichier pertinent a été retrouvé hors dépôt :
`Accessoires site pavillon noir/Sources SVG/jaillot-1708 - Fleuves-centerlines.svg`,
modifié le 15 août 2026 à 03:22 (heure locale du fichier), contenant 241 éléments
`path`. Ce nombre ne constitue pas un décompte de fleuves validés.
Le fichier voisin `oceanBounds.svg`, modifié le 19 juillet, contient trois
chemins identifiés (`fleuve-bariana`, Atlantique et Pacifique). Le fichier de
centerlines est donc le candidat concret à examiner pour reprendre le dernier
travail graphique. Son achèvement, ses conventions et son éventuelle ingestion
dans le moteur restent à vérifier ; sa seule présence ne prouve pas cette
intégration. La reprise 86 et le dernier commit ne retraçaient pas à eux seuls
ce travail manuel hors dépôt.

## État du dépôt et précautions de reprise

- Branche courante : `dev`, au commit `41eda85`.
- Référence locale `origin/dev` au même commit ; cela ne prouve pas l’état
  distant actuel, faute de synchronisation.
- `main` et la référence locale `origin/main` pointent sur `dd049b0`, daté
  du 19 juillet 2026. Le décompte local donne 24 commits dans `main..dev`.
- L’interrogation directe du distant par `git ls-remote` a échoué à cause
  de la connexion réseau. Aucun constat de déploiement actuel n’en découle.
- Deux fichiers étaient déjà modifiés au démarrage :
  `tools/fluvial-research/preidentification-branches.md` et
  `tools/fluvial-research/table-codes-secteur.md`. Ils ont été préservés.
- `js/carte.js` contient toujours `FORCER_MODE_MJ = true`. Revenir à `false`
  avant une publication destinée aux joueurs, puis vérifier le parcours MJ.

Les notes locales consignent notamment Tamacuil pour l’ancien Panuco_B,
le rattachement de Panuco_C au Tamesí et la requalification du Chairel,
ainsi que le rejet de l’identification Meta/Guaviare/Arauca pour les branches
de l’Orénoque. Elles déclarent certaines éditions réalisées dans Zone Editor.
Leur application complète et leur cohérence entre grille, base historique et
documents n’ont pas été démontrées ici : les contrôler avant toute génération
ou normalisation des noms. Ne pas traiter ces changements comme des déchets.

## Carte des chantiers

| Chantier | Acquis | Travail restant ou statut |
| --- | --- | --- |
| Site de campagne | Accueil, registre PNJ, équipage, chroniques et carte présents ; site statique | Vérification fonctionnelle générale à refaire ; aucun chantier éditorial récent confirmé dans les dernières reprises |
| Pilote automatique | Recherche hiérarchique, physique vent/courant, restrictions ; OCEAN définitivement retenu | Aligner le réglage du code sur OCEAN et valider les routes ; grille carrée obsolète |
| Grille OCEAN | Renommage du code actif achevé en reprise 85 ; outil et scripts adaptés | Contrôle visuel complet du renommage et des panneaux encore recommandé |
| Masque navigable | Bascule vers Ocean Bounds et synchronisation conservant les éditions existantes | Préserver le masque et les exceptions ; ne pas relancer une ancienne migration |
| Réseau fluvial | Schéma v2 et travail graphique manuel des centerlines retrouvé hors dépôt | Examiner d’abord le SVG, son état de complétude et son intégration pour désambiguïser les cours ; puis réconcilier les identifications et restrictions |
| Zone Editor | Découpage en modules, contexte et rafraîchissement centralisés, édition locale/globale des tracés | Révision générale des filtres Océanographie laissée ouverte en reprise 84 |
| Navigation côtière | Bande automatique et cellules multi-natures introduites en reprise 81 | Raccords particuliers et bassin des Bahamas à valider avec les hauts-fonds |
| Bathymétrie | Acquisition et traitements GEBCO/TID, prototype puis traitement global, transposition et sorties de contrôle | Choisir et intégrer les enveloppes utiles au jeu ; règles par navire et exceptions historiques ; pas de clôture attestée |
| Vent | Physique de navigation existante | Modèle spatial régional, éventuellement saisonnier, encore prévu |
| Déventement | Fonctions et paramètres préparés, audit d’architecture disponible | Dépend du vent retenu ; arbitrer le précalcul par cellule avant d’ajouter des calculs coûteux |
| Marée et houle | Périmètre défini dans la feuille de route | Exceptions locales de passes, bancs et chenaux ; pas de champ général de marée prévu |
| Audio | Module présent, `AUDIO_ENABLED = false` | Chantier dormant ; activation et contenus à réévaluer séparément |
| Dette technique | Plusieurs nettoyages et extractions déjà réalisés | Socle commun desktop/mobile, découpage du moteur, poids et chargement des données : pistes à réévaluer, pas des urgences démontrées |

## Documents anciens : ce qu’il ne faut pas recommencer

- `Prompts/chantier_oscar_grille.md` décrit une architecture antérieure. Il
  ne constitue plus une procédure d’exécution pour la grille actuelle.
- `Prompts/PLAN Zone Editor.md` ne doit pas être appliqué tel quel : le code
  actuel possède déjà `refreshCtx()` et `refresh()` et plusieurs modules.
- Les mentions OSCAR dans les journaux, archives et documents de recherche
  ont été conservées volontairement lors du renommage, ce n’est pas à lui
  seul un défaut à corriger.
- Les nombres et opérations des reprises 82/83 sont parfois supersédés par
  les consolidations et corrections des reprises suivantes. Le validateur
  actuel prévaut pour l’état structurel de la grille.
- Les anciens polygones de hauts-fonds ne sont pas une référence fiable pour
  reconstruire la bathymétrie.

La fin de REPRISE_80 recentre le traitement bathymétrique sur les cinq seuils
absolus de navigation (1,8 / 3,6 / 6 / 8,4 / 12 m). Les plateaux 0–50 m
servent à des exceptions documentées, notamment Pedro Bank : ne pas reprendre
une classification exhaustive des plateaux comme préalable obligatoire.
Les sorties lissées WGS84/Jaillot et les gros artefacts sont documentés dans
les Accessoires, hors dépôt. Leur présence exhaustive et leur reproductibilité
n’ont pas été contrôlées pendant cette session.

## Contrôles effectués le 14 décembre

- `node --check js/carte.js` : OK.
- `node --check js/navigation-jaillot.js` : OK.
- `node --check js/carte-mobile.js` : OK.
- `node tools/audit-text-integrity.js` : zéro erreur ; avertissement connu
  pour l’absence de fin de ligne de `tools/fluvial-research/staging/_master_table.txt`.
- `node tools/fluvial-research/validate-fluvial-schema-v2.js` : valide,
  zéro erreur et zéro avertissement ; 192 tracés, 145 cours, 1 594 vecteurs,
  122 embouchures, 99 ancrages pour 96 connexions logiques, dont trois
  événements multicellulaires ; 80 jonctions et 16 fourches.
- `git diff --check` avant création de cette reprise : OK.

Le validateur réécrit son rapport JSON. Ce fichier était propre au démarrage ;
il a été remis exactement à son contenu HEAD après lecture du résultat pour
ne pas mélanger diagnostic et mise à jour des artefacts. Son ancien résumé
mentionne 97 ancrages et un événement multicellulaire : il est donc en retard
sur la grille actuelle, dont la validation reste correcte.

Pas de test navigateur, de parcours mobile réel, de mesure de performance,
de contrôle du classeur équipage ni de vérification du site publié cette
session. La syntaxe et la topologie valides ne constituent pas une recette
fonctionnelle de l’ensemble du site.

## Plan proposé pour les prochaines sessions

### 1. Retrouver une référence fonctionnelle et documentaire fiable

Comparer les têtes distantes et locales quand l’accès réseau est disponible,
puis faire une visite de recette sur desktop et mobile : accueil, PNJ,
chroniques et rapports, équipage et source CSV, carte, calculateur, outils.
Relever les défauts observés. Contrôler les deux notes fluviales locales
contre la grille et la base historique, conserver les décisions confirmées.

Livrable : tableau court des défauts reproductibles et état exact des branches,
sans fusion automatique de `dev` vers `main`.

### 2. Reprendre les tracés fluviaux et finaliser l’adoption d’OCEAN

Examiner en priorité `jaillot-1708 - Fleuves-centerlines.svg` : conventions
d’identifiants, tracés ouverts, sens et raccordements, cours proches et
partageant une cellule. Identifier la chaîne d’import existante ou manquante
avant de proposer toute conversion. Préserver les tracés manuels ; déterminer
ce qui reste à dessiner et comment leur géométrie contraint les transitions
du pilote. Les centerlines portent la géométrie fine, la grille hexagonale
reste le support environnemental retenu ; les responsabilités exactes de
chaque couche sont à vérifier dans l’intégration.

Aligner ensuite le moteur actif sur la décision OCEAN et planifier le retrait
du moteur carré et de son interface de comparaison après vérification des
dépendances. Cette session documentaire ne modifie pas ces réglages.

Créer un corpus fixe : haute mer, littoral, détroits, accès portuaires,
fleuves et destinations impossibles. Inclure Nassau → Charles Town,
Nassau → Tampico et Nassau → Carthagène, puis les routes témoins de la
feuille de route océanographique. Fixer navire, compétence, vent et courant.
Répéter les mesures, distinguer démarrage à froid et caches chauds et relever
succès, temps de calcul, distance, durée de navigation et cohérence visuelle.

Critère de sortie : OCEAN opérationnel et routes cohérentes, avec anomalies
précisément circonscrites. Le corpus valide ce choix déjà arrêté ; il ne sert
plus à sélectionner un moteur entre carré et hexagonal.

### 3. Consolider le fluvial et l’éditeur

Finaliser les arbitrages de branches utiles, vérifier les identifiants,
embouchures et événements multicellulaires, puis reprendre les filtres.
Vérifier séparément que le pilote respecte réellement la topologie fluviale :
un validateur de données réussi ne prouve pas l’intégration au routage.

### 4. Achever les contraintes de navigation

Reprendre les sorties bathymétriques existantes, valider quelques secteurs
témoins et intégrer les enveloppes retenues avec les règles de navire.
Traiter ensuite les Bahamas et leurs raccords côtiers. Maintenir une
géométrie de calcul suffisamment simple et contrôler le coût du routage.

### 5. Enrichir les conditions environnementales

Définir le vent régional, puis le déventement qui en dépend. Examiner le
précalcul par cellule recommandé dans l’audit du 14 août. Ajouter ensuite
les exceptions locales de marée, houle et passages à risque. Rejouer le même
corpus à chaque ajout pour repérer les régressions.

### 6. Préparer une publication validée

Corriger les défauts avérés, désactiver le forçage MJ, vérifier les parcours
joueur/MJ et mobile, puis envisager la fusion et la publication. Le nettoyage
des gros artefacts et les refontes générales viennent après stabilisation
des chaînes de génération. Aucune date de publication n’est fixée ici.

## Références principales

- `Journal/REPRISE_80.md` : bathymétrie et décision finale sur les seuils.
- `Journal/REPRISE_81.md` : réconciliation Git, côtes et filtres.
- `Journal/REPRISE_83.md` et `REPRISE_84.md` : modèle fluvial v2 et éditeur.
- `Journal/REPRISE_85.md` : renommage OCEAN et contrôles visuels à reprendre.
- `Journal/REPRISE_86.md` : point d’arrêt du pilote et comparateur.
- `Journal/audit-pilote-automatique-14-08-2026.md` : risques et pistes
  d’optimisation ; document d’analyse, pas une liste de changements réalisés.
- `Prompts/feuille-de-route-chantier-oceanographie.md` et
  `Prompts/feuille-de-route-bathymetrie.md` : trajectoire générale, à lire
  avec les décisions plus récentes du Journal.

Mettre à jour cette même reprise si la session se poursuit.

## Méthodologie fluviale précisée avec Ronan

Ronan précise que le SVG centerlines était vraisemblablement un test de
faisabilité. Inspection XML : repère 8500 × 5320 correct, 241 chemins ouverts,
chacun à un seul sous-tracé, regroupés dans 18 groupes géographiques nommés
(et leurs groupes internes). Aucun de ces chemins ne possède d’identifiant
individuel ni de métadonnée de cours ; tous portent le même style noir sans
remplissage. Leur rôle côte/fleuve ne peut donc pas être déduit de la structure.
Le nombre 241 ne justifie pas à lui seul des fusions.

Méthode proposée, à valider sur un secteur pilote avant généralisation :

1. Préserver le fichier test et préparer une source de travail distincte.
   Conserver le repère et un fond Jaillot verrouillé pour le contrôle visuel.
2. Séparer explicitement les rôles : axes fluviaux, contours côtiers de
   référence, éventuelles surfaces de lagune/lac, repères de connexion.
   Réutiliser Ocean Bounds pour le masque ; ne pas retracer toutes les côtes.
3. Raccorder seulement les fragments d’un même bras dont la continuité est
   confirmée. Garder les affluents et distributaires distincts. Un nom commun
   ou une cellule partagée ne justifie aucune fusion ni connexion.
4. Associer chaque axe à un `courseId` existant, ou déclarer explicitement un
   nouveau tracé ; distinguer cet identifiant du nom visible et du watercourseId.
   Décider avant édition de la convention d’export conservant les identifiants.
5. Déclarer embouchures, jonctions, fourches et limites amont explicitement,
   avec rattachement aux axes ; ne pas inférer les connexions par proximité.
   Fixer une convention de sens amont → aval, avec contrôle et inversion
   éventuelle à l’import plutôt que correction manuelle des courbes.
6. Développer un import en mode diagnostic : transformations SVG, approximation
   contrôlée des courbes, inventaire et correspondances, rapport des inconnus,
   trous et désaccords avec le schéma v2 ; aucune réécriture silencieuse.
7. Exploiter les axes comme géométrie d’un graphe fluvial distinct à l’intérieur
   des cellules OCEAN. La cellule conserve les conditions environnementales ;
   un passage entre axes exige une connexion déclarée. Une simple conversion
   en occupation de cellules perdrait la désambiguïsation recherchée.
8. Raccorder ce graphe à la mer uniquement aux embouchures déclarées, avec
   validation du masque et traitement explicite des cas sous la résolution
   des données. Tester les routes positives et les raccourcis interdits.

Pas d’importeur de centerlines identifié dans la recherche ciblée de `tools`
ni de référence aux registres v2 dans la recherche ciblée du moteur actuel.
L’intégration au routage constitue donc un travail à vérifier et implémenter,
pas une simple opération d’export SVG. Aucun SVG ni code fonctionnel modifié.

## Clarification des versions de contours

Le pilote charge `ZONES_OCEAN_BOUNDS` et les géométries terrestres depuis
`js/zones-data.js`, pas les SVG des Accessoires. Le SVG `oceanBounds.svg`
est bien une source historique documentée en reprise 81, mais n’est pas une
copie fidèle du masque de calcul actuel : il contient trois emprises dont
Bariana séparé, tandis que le JS courant contient deux emprises ; l’extérieur
Atlantique compte maintenant 14 316 points, contre 14 179 lors de l’import.
Le masque visuel `tools/assets/oceanbounds-mask.svg` conserve en revanche des
attributs `d` exactement identiques à cette source SVG. Ne pas réimporter ce
SVG sur le JS courant sans réconciliation des modifications postérieures.

Les variantes `before-*`, `parasites`, `earthBounds-01.svg` et le composite
`ContourGlobal+fleuves` peuvent être classées comme sources historiques ;
le composite doit rester récupérable pour le travail graphique fluvial.
`oceanBounds-01.svg` est encore référencé par trois scripts hors dépôt
(`gen_oscar_anchor_warp.py`, `gen_oscar_atlantic_bounded.py`, `gen_oscar_mesh.py`) :
son déplacement doit s’accompagner d’une adaptation des chemins si ces outils
sont conservés comme exécutables. Aucun fichier déplacé pendant cet audit.

Un autre SVG, `medias/cartes/jaillot_1708-tracés/jaillot_1708-contour_global.svg`,
est chargé par la carte desktop pour l’affichage du masque sombre. Ce fichier
du dépôt reste utilisé et ne fait pas partie du rangement des Accessoires.

## Production du SVG de travail

À la demande de Ronan, création dans
`Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/` :

- `pavillon-noir-reference-fluviale.svg`, environ 10,4 Mo, autonome avec fond
  Jaillot incorporé et calques Inkscape nommés ; verrouillage fond/masque à
  vérifier dans Illustrator (métadonnées de verrouillage propres à Inkscape).
- `provenance.json` : empreintes SHA-256 des trois sources et inventaire.
- `LIRE-MOI.txt` : mode d’emploi et limites.
- `apercu-reference-fluviale.jpg` : contrôle visuel réduit, produit séparément.

Le masque est exporté directement des coordonnées actuelles de
`ZONES_OCEAN_BOUNDS`, sans simplification : Atlantique, 14 316 points
extérieurs et 777 exclusions ; Pacifique, 2 605 points et 91 exclusions.
Le remplissage SVG utilise evenodd pour respecter les exclusions.

Les 241 attributs `d` du prototype sont conservés à l’identique, avec leurs
groupes géographiques ; des identifiants graphiques `axe-a-identifier-NNN`
et un style orange sont ajoutés. Ces identifiants ne sont pas des courseId.
Aucune identification, fusion ou connexion n’est inférée. L’aperçu montre
notamment des chemins suivant le littoral : qualification indispensable.
Un quatrième calque vide est réservé aux connexions futures.

Générateur reproductible ajouté : `tools/build-fluvial-reference-svg.js`.
Il refuse d’écraser une sortie déjà présente afin de préserver les éditions.
Contrôles : XML valide, identifiants uniques, 241 géométries d’axes strictement
identiques aux sources, aperçu inspecté, syntaxe Node et audit texte réussis
(avertissement antérieur de fin de ligne inchangé). Pas de contrôle dans
Illustrator lui-même. Les données fonctionnelles du site et tous les anciens
SVG restent inchangés ; aucun archivage, commit ni déploiement.

## Diagnostic du pilote Pánuco–Tamesí

Secteur choisi par Ronan. Ses observations sont conservées : les chemins SVG
021 à 029 représentent des îles de l’Orénoque, pas des axes ; les principaux
fleuves sont incomplets dans le prototype. Aucun de ces objets n’a été modifié.

Rapprochement produit dans `Sources SVG/Reference-fluviale-2026-12-14/Diagnostic-Panuco/` :
deux vues annotées (ensemble/embouchures), rapport `diagnostic-panuco.md`,
extrait JSON des données et recoupement des chemins. Le SVG de travail n’a
pas été modifié depuis sa création. Le registre sur disque contient encore
`panuco-main`, `panuco-b`, `panuco-c` et `f-12-4-a-main` (Tamesí), pas de
courseId Tamacuil/Chairel. Le Tamesí possède encore une embouchure maritime
propre en `44_24`. Le bras C relie le principal au Tamesí ; le bras B rejoint
le principal. Cela ne correspond pas à une application complète des notes
locales de requalification : ne pas les rejouer automatiquement.

Aucun chemin SVG ne suit les cellules des quatre tracés du pilote, au
recoupement échantillonné puis à l’examen des vues. Les axes sont à dessiner
après arbitrage des identités/raccords, pas à attribuer par proximité aux
chemins voisins. Le script `tools/diagnose-panuco-svg.py` génère les vues à
partir de l’extrait JSON enregistré. Aucune source fonctionnelle modifiée.

## Qualification progressive dans un SVG unique

Ronan autorise le découpage, le nommage complet et la poursuite sur les cours
suivants, en mettant à jour le même fichier de travail.

`pavillon-noir-reference-fluviale.svg` est désormais ce fichier unique :
- 168 devient `riviere-aux-vaches-main` (id et data-course-id), watercourseId
  `riviere-aux-vaches`, nom « Rivière aux Vaches », branche main, embouchure
  existante 35_24. Coupe à (1214,584527 ; 1525,659092), projection de la fin de
  170, distante de 0,793 px. Excédent côtier de 32,16 px et objet 170 supprimés.
- 167 devient `brave-north-river-main` (id et data-course-id), watercourseId
  `brave-north`, nom existant « Brave (North) River », branche main, embouchure
  38_23. Correspondance établie par les cellules et le parcours Jaillot ; même
  configuration de terminaison : coupe au repère 169, à 0,792 px, en
  (1162,767210 ; 1677,279717). Excédent côtier de 125,11 px et 169 supprimés.

Les courbes sont scindées en Bézier, sans rééchantillonnage ; les autres chemins,
le fond incorporé et les deux masques sont vérifiés inchangés. Deux axes verts
identifiés, 237 chemins orange à qualifier. Les IDs orange restants ne sont
pas renumérotés. La mention data-mouth-cell documente le registre existant,
pas une connexion géométrique nouvelle ou un changement du routage.

`suivi-qualification.json` consigne les découpes et empreintes avant/après ;
le LIRE-MOI et l’aperçu général sont actualisés. `controle-fleuves.png` montre
les deux axes et leurs terminaisons. Le fichier test original reste intact.
Script ciblé : tools/qualify-fluvial-pilot.py, refus de réapplication si les
IDs sources ont disparu. Contrôles XML, unicité des IDs, conservation des
chemins non concernés et inspection visuelle réussis. Aucun changement des
données fonctionnelles du site. Le prochain candidat local est le Rio Tispe
(211), à examiner avant toute découpe ou attribution.

## Contrôle des embouchures et attente du SVG retouché

Ronan demande de vérifier que les coupes ne s’arrêtent pas avant l’embouchure.
Il signale 229 comme lagune/baie avant l’embouchure et 235 comme île dans cette
baie ; ne pas leur attribuer un courseId. Les chemins composites du Tispe et
plus au sud peuvent contenir plusieurs fleuves séparés par un tronçon côtier.

Contrôle géométrique des deux axes déjà qualifiés contre le masque canonique :
leurs extrémités ne sont PAS encore dans le masque. Distance minimale :
0,736 px pour Rivière aux Vaches ; 1,190 px pour Brave/North River. La proximité
avec le repère côtier et l’appartenance à une cellule d’embouchure n’étaient
pas une validation suffisante. Prévoir un raccord contrôlé à l’eau navigable
et un test de transition vers la mer avant validation finale ; les métadonnées
actuelles data-status=identifie attestent l’identité, pas le raccord effectif.
Aucun de ces axes n’est encore utilisé par le moteur.

Ronan indique avoir retouché le SVG dans le secteur sud. Les chemins encore
numérotés du fichier de travail présent sur disque restent tous identiques
au prototype original ; aucune version SVG plus récente retrouvée dans
Sources SVG. Demande envoyée pour enregistrer ce travail au chemin convenu
ou préciser son emplacement. Aucune découpe ni écriture du SVG pendant cette
attente. Une vue diagnostique non destructive diagnostic-sud.png et un extrait
des données diagnostic-sud-donnees.json ont été produits dans le même dossier.

## Intégration de l’export utilisateur et validation locale des embouchures

Ronan avait enregistré sa version dans le parent du dépôt :
C:\AI\Site Pavillon Noir\pavillon-noir-reference-fluviale.svg.
Il confirme que les prochaines éditions auront lieu dans Sources SVG/
Reference-fluviale-2026-12-14. Sa copie racine reste intacte, mais n’est plus
le fichier courant à éditer. Le SVG unique de ce dernier dossier est actualisé.

L’export Illustrator conserve les IDs mais retire les data-* et remplace le
fond incorporé par une image liée AA9CF73C.jpeg. Les courbes sont arrondies
par l’export. L’intégration a repris les géométries utilisateur des chemins
à qualifier, tout en conservant le masque exact, le fond incorporé et les
métadonnées des deux axes déjà qualifiés. Les principales modifications sont
la réunion 209/210 en 210_1_, l’isolement de 211_2_ (Tispe), la séparation de
203 en 203_2_ et 203_3_, et le retrait des fragments côtiers 220/234. Les
courbes retouchées 229 et 235 sont conservées et classées en contours non
axiaux dans un calque dédié : lagune/baie et île, sans courseId.

Tispe : 211_2_ devient r-tispe-main, watercourseId tispe, nom Rio Tispe,
branche main. Sens inversé vers amont-aval ; extrémité (1182,5 ; 2172),
dans la cellule d’embouchure 50_23 et dans le masque. Continuité contrôlée
à 1, 2 et 5 px dans la direction aval. Aucune nouvelle coupe nécessaire.

Les deux embouchures précédentes ont reçu un raccord linéaire minimal vers
l’est (mer du Golfe sur ce secteur), après recherche de la frontière et marge
intérieure de 0,25 px : Rivière aux Vaches prolongée de 1,193 px ; Brave/North
River de 1,843 px. Les extrémités sont dans le masque et la continuité locale
est vérifiée jusqu’à 20 px vers le large. La projection au point d’eau le plus
proche a été rejetée pour Brave : elle entrait dans une bande étroite sans
continuité vers la mer. Ne pas généraliser l’orientation est à d’autres côtes.

Bilan actuel : 3 axes identifiés, 232 chemins à qualifier et 2 contours
non axiaux. Le San Pedro (210_1_) s’arrête à l’entrée de la baie 229 : il
reste à définir le passage navigable vers la mer en évitant l’île 235.
Les tracés 224 et 203_3_ apparaissent respectivement comme bras du San Pedro
et Almaria, mais ne sont pas encore nommés. Le Sampoval implique encore le
raccord entre 204 et 203_2_ avec excédent côtier à examiner.

Outil ciblé tools/sync-user-fluvial-svg.py ; suivi-import-utilisateur.json
contient empreintes et contrôles. LIRE-MOI, aperçu général et contrôles
rapprochés actualisés. XML valide, masque/fond vérifiés inchangés, source
utilisateur inchangée et vue sud inspectée. Les vérifications locales de
bouche ne prouvent pas la validité de tout l’axe ni son intégration au routage.
Aucun changement des données fonctionnelles, aucun commit ni publication.

## Lot fluvial 01 — quatre cours préparés sur cinq examinés

Ronan autorise les séries de 5 à 10 cours dans le même SVG, avec revue de sa
part ensuite. La baie terminale du San Pedro reste explicitement différée.
Premier lot étudié : Almaria, Sampoval, Cempel, Vera Cruz et Medelin.

Quatre axes sont nommés (id SVG, courseId et watercourseId du registre), verts,
et orientés amont-aval :
- Almaria : almaria-main, source 203_3_, sans coupe supplémentaire.
- Rio Sampoval : sampoval-r-main, réunion 204 + partie fluviale de 203_2_,
  raccord de fragments 0,412 px, retrait du littoral, raccord final dans l’eau
  de 1,5 px pour éviter une sortie interrompue par la berge du masque.
- Rio Cempel : cempel-r-main, source 205 découpée au repère 233 amont,
  écart du repère 1,263 px ; excédent côtier supprimé.
- Rio de Vera Cruz : r-de-vera-cruz-main, source 208 découpée au repère 233
  aval, écart 0,404 px ; excédent côtier supprimé ; petit raccord de 7,71 px
  dans le masque, à relire visuellement, dont 0,5 px initial rejoint l’eau.

233 est supprimé après découpe de ses deux extrémités (fragment exclusivement
côtier). Les Bézier utiles sont conservées ; les raccords ajoutés sont des
polylignes locales calculées sur le masque à pas de 0,5 px, sans franchir de
terre au-delà de la petite tolérance initiale signalée. Chaque extrémité
traitée est dans le masque avec une ligne continue de 80 px vers le large.
Ce contrôle est local et ne vaut pas validation physique ou routage complet.

Medelin (217) reste orange et intact : il faut environ 27,83 px pour rejoindre
un débouché continu selon le masque ; aucun raccord aussi long n’est ajouté
sans arbitrage graphique. La limite de 20 px est une prudence de ce lot,
pas une règle générale du modèle.

Sampoval : l’extrémité exacte est en cellule 57_23 du même cours, voisine de
l’embouchure déclarée 56_23. Conserver cette divergence explicite : attributs
data-mouth-cell=56_23 (registre), data-geometric-mouth-cells=57_23 et
data-mouth-cell-alignment=a-reconcilier. Ne pas déplacer arbitrairement l’axe
pour respecter l’hexagone. Aucune donnée topologique du site modifiée.

Suivi : lot-01-suivi.json et lot-01-compte-rendu.md ; vue à relire
controle-lot-01.png. Le LIRE-MOI, contrôle sud et aperçu général sont actualisés.
Bilan : 7 axes identifiés, 226 chemins à qualifier et 2 contours non axiaux.
Les chemins hors lot, le fond, les masques et la baie du San Pedro sont
vérifiés inchangés. Script ciblé tools/qualify-fluvial-batch-01.py ; aucun
commit, déplacement des sources ni modification fonctionnelle du site.

## Révision utilisateur 02 — Sampoval, Medelin et Aluerado

Ronan confirme l’emprise terminale du Sampoval sur 56_23 et 57_23 et propose
soit correction des cellules, soit prolongement. Il transmet à nouveau ses
retouches via le SVG à la racine, pour préserver le principal lors de l’export.

L’export a changé le repère : viewBox 8192 × 5320 ; réduction uniforme
s=8192/8500 et translation verticale (5320-5320*s)/2=96,385882 px. L’image
liée porte une matrice arrondie compatible. La transformation inverse a été
contrôlée sur 320 extrémités de chemins témoins, erreur maximale 0,615 px
compatible avec l’arrondi de l’export. Ne jamais copier ces coordonnées brutes
sur le référentiel 8500 × 5320.

L’export partait aussi d’un état antérieur au lot 01 ; aucune réintroduction
des vieux 203/204/205/208/211/233. Les quatre axes traités du lot sont conservés.
Fusion ciblée dans le SVG principal avec son masque et son fond exacts :
- 217 renommé par Ronan « → Medelin » devient r-de-medelin-main, watercourseId
  de-medelin, nom Rio de Medelin, branche main. Retouche géométrique conservée
  après recalage ; sens inversé amont-aval ; raccord terminal de 0,5 px dans
  le masque ; bouche en 62_26 avec accès continu vers le large.
- 215_1_ devient rio-de-aluerado-main, watercourseId de-aluerado, nom Rio de
  Aluerado (registre), branche main. Raccord terminal de 5,5 px ; bouche 63_27.
  Le début amont est distant du masque de 3,60 px : à contrôler à l’intégration
  complète, sans raccourcir arbitrairement la retouche utilisateur.
- Le fragment côtier 225_2_ corrigé est repris, sans identification fluviale ;
  le 216 côtier supprimé par Ronan est également retiré du principal.
- Sampoval : ajout de 0,278 px au terminal (dans l’eau), permettant d’entrer
  dans 56_23 après 57_23. data-mouth-cells indique les deux cellules, la
  bouche canonique reste 56_23 et l’alignement est désormais conforme.

Les contrôles d’accès marin utilisent un segment de 80 px vers le large dans
le masque, propre à cette côte. Ils ne valident pas encore la navigabilité
physique ni le routage complet des axes. Aucune cellule, embouchure ou donnée
fonctionnelle du site n’a été modifiée. Pánuco et baie du San Pedro inchangés.

Outil tools/merge-fluvial-revision-02.py ; suivi revision-02-suivi.json avec
empreintes, recalage et contrôles. Source utilisateur intacte. Aperçus
actualisés par tools/render-fluvial-review.py et vue du lot inspectée.
Bilan : 9 axes identifiés, 223 chemins à qualifier, 2 contours non axiaux.

## Lot fluvial 02 — cinq axes supplémentaires

Ronan demande la série suivante. Cinq cours sont préparés dans le même SVG :
- Rio Carrizal, f-66-32-c-main, source 232, sens inversé ; raccord de 0,5 px
  puis prolongement de 7,94 px dans la mer, pour rejoindre l’ancrage déclaré
  65_32 depuis 66_32. Les deux cellules terminales sont documentées.
- Rio Guazacoalco, r-guazacoalco-ou-guashigwalp-main, sources 206 + 207 ;
  écart des fragments 0,721 px comblé ; coupe du littoral sur le 207 au repère
  230 (distance 2,062 px). Les courbes fluviales sont conservées.
- Tondelo, tondelo-main, source 238 inversée, bouche existante conservée.
- Rio Palmas dos Bogas, rio-palmas-dos-bogas-main, tête du composite 218 :
  coupe au minimum x du segment 2, t=0,248239722. Une première position plus
  loin sur le littoral échouait au contrôle et a été abandonnée.
- Chequapeque, chequapeque-main, queue du 218 à partir du segment 8,
  sens inversé ; raccord de 1 px à l’eau navigable.

Le composite 218 est remplacé par deux axes indépendants, la côte
intermédiaire supprimée. Les 5 bouches sont dans le masque et dans leurs
cellules enregistrées, avec un segment continu de 80 px vers le nord marin.
La méthode de contrôle a été orientée pour ce littoral nord, pas appliquée
aveuglément vers l’est. Les petits écarts amont au masque (0,22 à 4,29 px)
restent consignés ; aucune validation de routage complet n’est revendiquée.

St Anns est laissé en attente : petite baie terminale enveloppée par 230 et
236, comparable au cas San Pedro. Ces chemins ne sont pas altérés ; ni le
réseau Tabasco voisin ni les précédentes identifications ne changent.

Bilan : 14 axes identifiés, 218 chemins à qualifier, 2 contours non axiaux.
Suivis lot-02-suivi.json et lot-02-compte-rendu.md ; vue controle-lot-02.png
inspectée, aperçu général actualisé. Outils qualify-fluvial-batch-02.py et
finalize-fluvial-batch-02.py. Contrôles XML, IDs uniques, conservation des
chemins hors lot, masque/fond inchangés, audit texte et diff-check réussis.
Aucune donnée fonctionnelle du site modifiée, aucun commit ni déploiement.

## Corrections utilisateur 01 et lot 03 — St Ann / Tabasco

Fichier effectif retrouvé : Sources SVG/Reference-fluviale-2026-12-14/
pavillon-noir-reference-fluviale-corrections-01.svg (suffixe -01). Le repère
8500 × 5320 est conservé. Fusion de toutes les courbes corrigées en préservant
les métadonnées des 14 axes, le masque exact et le fond incorporé. Les 14
bouches précédentes restent dans le masque ; aucun écrasement par l’export.

La rive simplifiée de la baie de St Ann (nouveau 236) est classée non axiale,
sans fermer artificiellement sa sortie. Le tronc 230_1_ devient st-anns-main,
watercourseId st-anns, nom St Anns, mais statut identifie-raccord-baie-en-attente
et couleur ambre : aucune route à travers la baie n’est inventée.

Le Tabasco est qualifié selon le registre existant :
- tronc 221_2_ → tabasco-r-main ;
- 223_2_ et 231_2_ → deux géométries supplémentaires du même courseId principal,
  avec IDs SVG uniques tabasco-r-main--embouchure-66-40 et --embouchure-66-41 ;
- 214 → tabasco-r-b ;
- 227_2_ + tête de 228_2_ → tabasco-r-c ;
- queue de 228_2_ → tabasco-r-d.

Raccords explicitement fondés sur la topologie enregistrée : B→principal,
C→principal, D→C, fourche C→principal. Écarts raccordés de 0,19 à 1,02 px.
Les trois bouches principales sont dans 66_39, 66_40 et 66_41 et disposent
d’un accès continu de 80 px vers le nord marin. La troisième reçoit un raccord
de 3 px. Les extrémités des bras sont dans les cellules de jonction déclarées.
Leur exploitation par le moteur reste à faire ; pas de données du site modifiées.

Logwood et le petit 239 restent à qualifier. Les corrections de leurs fragments
ont été conservées. Bilan : 19 cours/bras identifiés via 21 segments, dont St Ann
sans raccord marin ; 204 chemins à qualifier et 3 contours non axiaux.

Suivis corrections-01-suivi.json et lot-03-suivi.json ; compte rendu détaillé
lot-03-compte-rendu.md, vue controle-lot-03.png inspectée, autres aperçus et
LIRE-MOI actualisés. Outils merge-fluvial-corrections-01.py et
qualify-fluvial-batch-03.py. Une erreur de sérialisation d’un booléen numpy
après écriture du SVG a été corrigée ; le suivi a été reconstruit et vérifié
contre l’empreinte du SVG final, sans réappliquer les mutations. Le script
sérialise désormais le rapport avant d’écrire. XML, unicité des IDs, conservation
hors lot, bouches et cellules contrôlés ; audit texte et diff-check réussis.
Aucun commit ni déploiement.

## Corrections utilisateur 02 — segment 239 et trois lacs

Source : pavillon-noir-reference-fluviale-corrections.svg dans le dossier
Reference-fluviale-2026-12-14. Elle conserve le repère 8500 × 5320. Toutes les
courbes retouchées sont reprises dans le principal, avec préservation des
métadonnées des axes nommés, du masque exact et du fond incorporé. Les
extrémités ayant une référence de bouche restent dans le masque après import.

Réponse corrigée sur le 239 : il était déjà rattachable au Tabasco principal.
L’ancien comme le nouveau bout amont atteint 71_36, qui ne porte que
 tabasco-r-main ; l’autre bout est dans 70_37, partagée main/B. Le report
antérieur était trop prudent. La version 239_2_ est nommée
 tabasco-r-main--segment-239, courseId tabasco-r-main, watercourseId tabasco.
Elle est inversée amont-aval et raccordée au principal à 0,694 px. Le bras B
est à plus de 13 px de ce raccord. Aucun second raccord amont, nouveau
courseId ou changement des relations du registre n’est déduit.

Lacs identifiés par Ronan : portion 123-a = El Golfete ; 126 = Lago de Izabal ;
portion 136 nommée lac = Lac Amuitan. Ces trois contours fermés sont déplacés
dans le calque non axial, avec type lac et nom, sans courseId. Les portions
123-b, 123-c et 136_2_ restent à qualifier, sans confusion avec les lacs.
Aucune nouvelle règle de traversée lacustre n’est appliquée.

Les suppressions et séparations utilisateur des prochains cours sont conservées.
Bilan : 19 courseId, 22 segments nommés, 199 chemins à qualifier, 6 contours
non axiaux. Source intacte ; aucun fichier fonctionnel du site modifié.

Outil merge-fluvial-corrections-02.py ; suivi corrections-02-suivi.json et
compte rendu corrections-02-compte-rendu.md. Le sélecteur textuel de path a
été rendu strict sur l’attribut id (espacement avant id), afin de ne pas
confondre les attributs data-course-id avec les IDs SVG partagés. Une première
exécution s’est arrêtée avant toute écriture ; la reprise a réussi. XML et
unicité vérifiés, aperçus 239/lacs inspectés, audit texte et diff-check réussis.
Aucun commit ni déploiement.

## Décision autoritaire sur le 239 et lot 04

Ronan corrige explicitement l’identité du 239 : petit affluent non identifié,
ID SVG ET courseId provisoires tabasco-r-f, pas tabasco-r-main. Cette décision
prime l’ancienne affectation des cellules au principal. L’inférence précédente
confondait attribution cellulaire et identité hydrologique. Le raccord au
principal, la géométrie et le groupe de travail tabasco sont conservés ; branche
f, nom Affluent du Tabasco [F], identification provisoire et nouveau courseId
à intégrer au registre sont indiqués dans le SVG. Aucune cellule n’est réécrite.

Lot suivant : cinq cours/bras supplémentaires sont préparés :
- Salinas : salinas-main, 139 coupé au repère 152, excédent côtier supprimé,
  raccord local de 0,5 px, bouche 76_29 vers le Pacifique.
- Rio Sarstún : f-66-32-a-main, 127_2_ inversé ; prolongement marin de 10,17 px
  jusqu’à 72_42 (le dessin initial finissait dans 71_41).
- Rio Pech : r-pech-main, tête de 123-c reliée à la branche occidentale 128_2_.
  Écart de raccord de 0,858 px. Cette branche est le principal selon le registre.
- Rio Pech B : r-pech-b, queue méridionale du 123-c, jonction exacte au principal
  dans 78_44. Les deux identités ne suivent pas la continuité arbitraire du SVG.
- Rio Michataya : r-michataya-main, 136_2_, distinct du lac Amuitan ; aucune
  traversée lacustre inventée, bouche 80_34 vers le Pacifique.

Contrôle des accès marins de 80 px dans leurs directions locales : sud pour
Salinas/Michataya, est pour Sarstún, nord pour Pech. La tentative est au Pech
était mal orientée et a été abandonnée sans détour ajouté. Les quatre bouches
maritimes sont dans leurs cellules et dans le masque. Les autres axes, masques,
lacs et fond sont inchangés. Aucun changement fonctionnel du site.

Bilan : 25 courseId identifiés via 27 segments nommés, 194 chemins à qualifier,
6 contours non axiaux. F reste provisoire ; St Anns reste sans liaison dans
sa baie. Suivis correction-tabasco-f-suivi.json et lot-04-suivi.json ; compte
rendu lot-04-compte-rendu.md ; vue controle-lot-04.png inspectée, autres
aperçus actualisés. Outil qualify-fluvial-batch-04.py et finalisation ciblée
Pech/Sarstún. XML, IDs uniques, masques et cellules terminales contrôlés ;
audit texte et diff-check réussis. Aucun commit ni déploiement.

## Rio Dulce, lacs et suppression côtière 137

Ronan confirme 137 comme côtier : supprimé du SVG unique, sans toucher aux
axes ni aux données du site. Suivi suppression-cote-137-suivi.json. Bilan des
chemins orange : 193. Il indique que 120, 122, 123-b, 124, 125, 129, 130 et 131
forment le système Rio Dulce et ses affluents avec El Golfete et Izabal.
Il envisage de renommer ultérieurement f-66-32-a-main en sarstún-main dans
Zone Editor si l’identification est confirmée : aucun renommage appliqué ici.

Méthode proposée pour répondre à sa question sur les embouchures des lacs :
conserver une embouchure maritime pour le Rio Dulce à la mer ; distinguer des
raccords lacustres aux entrées/sorties de chaque axe. Un affluent se jetant
dans un lac possède une embouchure lacustre au sens géographique, mais elle
ne doit pas être enregistrée comme fluvialMouths maritime du schéma v2 actuel.
Chaque lac doit pouvoir recevoir plusieurs points de raccord, pas un unique
point commun. Le futur transit doit suivre une route dans sa surface navigable,
sans saut ni connexion artificielle de tous les points en un même nœud.
Cette distinction est une proposition de modélisation, pas une fonctionnalité
actuellement implémentée ni une nouvelle politique terminale déjà validée.

## Lot 05 — Rio Dulce, principal et cinq affluents

Après accord de Ronan pour poursuivre, les huit sources qu’il a identifiées
comme système Dulce sont qualifiées : 124 séparé entre affluent 2 et principal
amont ; queue de 124 réunie à 130 pour r-dulce-main--amont-izabal ; 131 devient
r-dulce-main--izabal-golfete ; 123-b devient r-dulce-main (Golfete → mer).
Les trois IDs SVG partagent le courseId r-dulce-main.

Affluents : 125 → r-dulce-1 (arrivée dans Izabal) ; tête de 124 → r-dulce-2 ;
129 → r-dulce-3 ; 120 → r-dulce-4 ; 122 → r-dulce-5. Les 2/3/4 rejoignent
le principal en amont d’Izabal ; le 5 rejoint le canal entre les lacs. Les
jonctions sont dans les cellules du registre et sur les courbes cibles.

Cinq ports lacustres graphiques (cercles avec IDs propres) sont ajoutés au
calque 04 : entrée principal et entrée affluent 1 dans Izabal, sortie Izabal,
entrée Golfete, sortie Golfete. Les attributs des axes associent leurs débuts
ou fins aux ports et aux contours des lacs. Aucun courseId attribué aux lacs,
aucune traversée ou raccourci à travers leur surface. La distinction lacustre
est préparée dans le SVG, pas encore appliquée au schéma v2 ni au moteur.

Raccord principal à Izabal : gap de 8,406 px, chemin de 9,590 px dans l’eau du
masque après correction initiale de 0,5 px au point source. Les autres écarts
aux rives sont de 0,22 à 1,40 px. Les lacs restent inchangés. La bouche unique
maritime est 74_45, contrôlée dans le masque et sur 80 px vers le nord-est.
L’affluent 1 était décrit comme jonction au principal dans une cellule du lac :
son arrivée réelle au lac est distinguée pour la future réconciliation.

Bilan : 31 courseId, 35 segments nommés, 185 chemins à qualifier et 6 contours
non axiaux. Les continuités à travers lacs et baies restent à implémenter.
Suivis lot-05-suivi.json et lot-05-compte-rendu.md ; vue controle-lot-05.png
inspectée, LIRE-MOI et aperçus actualisés. Outil qualify-fluvial-batch-05.py.
XML, IDs, coordonnées des ports, jonctions et cellules vérifiés ; audit texte
et diff-check réussis. Masques, fond, autres axes et données du site inchangés.
Aucun commit ni déploiement.

## Correction du lot 05 — affluent 1, quatre ports lacustres

Ronan corrige la lecture de l’affluent r-dulce-1 : il rejoint r-dulce-main
légèrement en amont d’Izabal, pas le lac lui-même. Cette lecture est retenue.
Le point source du 125 (1997 ; 3217,9) est à seulement 0,15 px du principal
préparé. Le raccord de 1,396 px ajouté à la rive était une surinterprétation
de la proximité du lac. Il est supprimé et remplacé par la jonction au
principal en (1997 ; 3217,75), dans 74_40.

Le nœud dulce-affluent-1-izabal est supprimé du SVG et du suivi. Il reste
exactement quatre ports lacustres, d’ouest en est : entrée du principal dans
Izabal ; sortie d’Izabal vers le canal ; entrée du canal dans Golfete ; sortie
de Golfete vers le tronçon maritime. Aucun transit lacustre n’est dessiné.

Les attributs r-dulce-1 décrivent à nouveau une jonction au principal, sans
feature ou port lacustre. Lot-05-suivi.json, son compte rendu, le générateur
ciblé et les aperçus sont corrigés. Suivi correction-dulce-affluent-1-suivi.json.
Le reste du SVG, les lacs, le masque et les données du site sont inchangés.
Bilan d’identifications inchangé : 31 courseId et 35 segments nommés.
XML, quatre ports, conservation hors correction, audit texte et diff-check
vérifiés. Aucun commit ni déploiement.

## Retouche utilisateur de la confluence amont Izabal

Ronan corrige manuellement r-dulce-main et r-dulce-1 dans le fichier de
corrections courant. Repère 8500 × 5320 inchangé ; l’export a ajouté les
suffixes r-dulce-main--amont-izabal_1_ et r-dulce-1_2_. Import ciblé des deux
courbes, avec restauration des IDs stables et des courseId précédents.

La confluence de 1 est recalée de 0,431 px sur le principal, en
(1988,963260 ; 3218,598550), nettement en amont de l’entrée du lac. Le point
source amont et les Bézier retouchées sont conservés. Le raccord de 2 est
réajusté de 0,033 px à cause de l’arrondi du nouveau principal. Les courbes
des autres affluents ne changent pas.

Le port dulce-entree-izabal suit la nouvelle extrémité du principal en
(1998,4 ; 3217,8), à 0,0017 px de la rive SVG. Sa ligne terminale est entièrement
dans le masque. L’ancien raccord généré de 9,59 px est remplacé par le dessin
manuel de Ronan ; ne pas le réintroduire. Exactement quatre ports lacustres
sont conservés, sans créer de traversée des lacs.

Source de corrections intacte, import principal vérifié hors zone et masques
inchangés. Suivi correction-dulce-amont-suivi.json et lot-05-suivi.json actualisé ;
compte rendu du lot et LIRE-MOI corrigés. Vue controle-izabal-amont.png inspectée.
Outil merge-dulce-upstream-correction.py. XML, IDs uniques, conservation hors
correction, audit texte et diff-check réussis. Aucun changement des données
fonctionnelles du site, commit ou déploiement. Bilan 31 courseId / 35 segments.

## Lot 06 — trois ensembles de deux cours/bras

Ronan demande les suivants. Six tracés préparés : sal-r-main (118_2_) et
sal-r-b (132_1_) ; xagua-r-main (113) et xagua-r-b (111) ; r-granda-main
(partie principale du 110 + 112) et r-guaiapo-main (partie affluente du 110 +
fragment 116). Le 110 est scindé au raccord du 112 ; aucune attribution au
principal par simple continuité du SVG. Les courseId et jonctions reprennent
le registre existant.

Coupes : Xagua au repère 114 (0,182 px), Granda au repère 115 (1,697 px).
Les repères 114/115, exclusivement côtiers, sont supprimés après découpe.
Raccords : Sal B au principal 1,709 px (80_50) ; Xagua B 0,563 px (79_56) ;
Granda entre fragments 0,404 px et Guaiapo amont 2,147 px (jonction 77_61).

Bouches : Sal 76_50, Xagua 76_56, Granda 74_62. Les trois sont dans le masque
et dans les cellules enregistrées ; continuité de 80 px vers le nord marin
contrôlée. Xagua reçoit un prolongement de 6,752 px dans l’eau vers la cellule
canonique. Les trois jonctions affluentes sont géométriquement exactes.
Petit écart amont Xagua B de 1,62 px au masque conservé pour ne pas tronquer
le dessin ; aucune validation physique ou de routage complet n’est revendiquée.

Bilan : 37 courseId, 41 segments nommés, 176 chemins à qualifier et 6 contours
non axiaux. Suivis lot-06-suivi.json et lot-06-compte-rendu.md, vue
controle-lot-06.png inspectée, LIRE-MOI et aperçus actualisés. Outil
qualify-fluvial-batch-06.py. Masques, fond, lacs, axes hors lot et données
fonctionnelles du site inchangés. XML, IDs uniques, conservation hors lot,
points terminaux, audit texte et diff-check réussis. Aucun commit ni déploiement.

## Lot 07 — six cours du littoral caraïbe

Ronan demande la série suivante. Préparés dans le même SVG :
- vergues-main (Rio Vergues), portion fluviale du 087 au repère 070 ;
- r-auzuelos-main (Rio Auzuelos), 088 inversé avec raccord de chenal 14,19 px ;
- suere-ou-blewfield-river-main (Suere), queue fluviale du 082 au repère 079 ;
- r-caranaco-main (Rio Caranaco), queue fluviale du 085 au repère 082 ;
- r-talamanca-main (Rio Talamanca), tête fluviale du 086 au repère 085 ;
- r-quemades-main (Rio Quemades), queue fluviale du 073 au repère 086.

Les repères de coupe sont à 0,33–0,83 px des courbes. Le 079 entièrement
côtier est supprimé après utilisation. Les autres excédents côtiers sont
retirés ; 070 et le système Nicaragua/San Juan restent intacts pour un autre
lot. Les identités suivent les noms et courseId du registre.

Les six bouches sont dans le masque et leurs cellules (93_69 à 96_73). Accès
marin continu de 80 px vérifié dans le quadrant nord-est, nord pour Auzuelos
et Suere. Auzuelos nécessite une polyligne de 14,19 px entièrement dans le
chenal ; point à relire explicitement avec Ronan. Les cinq autres n’ont pas
de prolongement. Écarts amont au masque jusqu’à 2,06 px conservés pour une
validation d’ensemble ultérieure, sans tronquer le dessin. Les seules
vérifications locales de bouche ne valident pas un routage complet.

Bilan : 43 courseId, 47 segments nommés, 169 chemins à qualifier et 6 contours
non axiaux. Suivis lot-07-suivi.json et lot-07-compte-rendu.md ; vue
controle-lot-07.png inspectée, autres aperçus et LIRE-MOI actualisés. Outil
qualify-fluvial-batch-07.py. XML, IDs uniques, conservation hors lot, bouches,
audit texte et diff-check réussis. Masques, lacs, fond et données du site
inchangés. Aucun commit ni déploiement.

## Corrections utilisateur 03 — compléments 075/091 et trois axes nommés

Source courante pavillon-noir-reference-fluviale-corrections.svg, empreinte
389a3ec89ff12159238866859f7b7e0082e1cb5504bd6fbba4ee2fbbfcff8391.
Repère 8500 × 5320, aucune transformation. Fusion de toutes ses courbes dans
le maître en conservant les masques exacts, le fond incorporé, les métadonnées
des cours nommés et les quatre ports lacustres.

Renommages d’export rétablis : vergues-main_1_ → vergues-main ;
r-caranaco-main_1_ → r-caranaco-main ; r-auzuelos-main_1_ → r-auzuelos-main.
Les trois géométries de Ronan sont conservées sans prolongement ajouté.
L’Auzuelos redessiné remplace intégralement le raccord automatique de 14,19 px :
ne pas le réintroduire. Accès marin continu contrôlé sur 80 px vers le nord
pour Auzuelos et le nord-est pour Vergues/Caranaco ; bouches dans le masque
et dans les cellules enregistrées. Début amont Caranaco à 0,65 px du masque,
conservé sans tronquer la retouche.

Les compléments du 075 (075_1_ et 075_2_) et du 091 (091_2_), ainsi que les
redécoupes 069/070/072/074 sont repris avec leurs nouveaux IDs. Les autres
séparations présentes dans l’export (071, 076, 077, 078, 080, 081) sont aussi
conservées ; aucune attribution hydrologique prématurée à ces chemins orange.
Les suppressions utilisateur ne sont pas annulées. Les identifications
restent à faire au prochain lot pertinent, dont le système Nicaragua/San Juan.

Bilan d’identifications inchangé : 43 courseId et 47 segments nommés.
Le nombre de chemins à qualifier passe à 174, du fait des nouvelles séparations,
avec 6 contours non axiaux. Suivis corrections-03-suivi.json et
corrections-03-compte-rendu.md ; vue lot 07 et autres aperçus actualisés et
inspectés. Le compte rendu du lot 07 indique désormais que le raccord
Auzuelos initial est remplacé par le dessin manuel. Outil
merge-fluvial-corrections-03.py. Source utilisateur intacte, XML et unicité
vérifiés, audit texte et diff-check réussis. Aucun fichier fonctionnel du site
modifié, aucun commit ni déploiement.

## Lot 08 et conservation des repères de rive

Ronan rappelle qu’un excédent côtier peut servir de repère à un autre cours.
Nouvelle règle : segmenter et conserver en repère non navigable tant qu’un
usage voisin subsiste ; ne supprimer qu’après contrôle de ses usages. Il
confirme que le 074 redessiné rend inutile de restaurer le 073 supprimé.

Lot suivant : huit cours/bras préparés — veragua-r-main (074_2_), r-belem-main
(078_2_), r-coqueto-main (071_1_), r-coqueto-b (081_2_), chagre-r-main (083 +
queue principale de 080_1_), chagre-r-b (tête de 080_1_), chagre-r-c (084),
f-98-73-c-main (Rio Indio, 076_1_). Le 080 composite est séparé selon les
identités du registre et la confluence du 083.

Les quatre confluences correspondent aux déclarations du registre (99_76,
100_80, 99_80 et 99_78) et sont géométriquement exactes ; raccords de 0,51 à
1,31 px. Quatre bouches contrôlées dans le masque et dans 98_74, 98_75 et
98_78. Coqueto et Chagre partagent 98_78 mais gardent deux embouchures à plus
de 10 px l’une de l’autre, sans connexion fluviale inventée. Accès marin de
80 px vers le nord, nord-ouest pour Chagre. Raccords terminaux : Veragua
7,04 px (à relire, dessin manuel conservé), Belem 0,5 px ; aucun pour les deux
autres. Les contrôles de bouche ne valent pas routage complet.

074-b est déplacé sans modification géométrique dans le calque 06 « Repères
de découpe (non navigables) », type repere-cotier, data-navigable=false et
statut non axial. Aucun cours voisin ne perd ce repère. Pas de restauration
du 073, conformément à l’indication de Ronan.

Bilan : 51 courseId, 55 segments nommés, 165 chemins à qualifier, 7 éléments
non axiaux (dont repère côtier). Suivis lot-08-suivi.json et lot-08-compte-rendu.md,
vue controle-lot-08.png inspectée, autres aperçus et LIRE-MOI actualisés.
Outil qualify-fluvial-batch-08.py. XML, IDs uniques, conservation hors lot,
quatre bouches et confluences vérifiés ; audit texte et diff-check réussis.
Aucun changement des données du site, commit ou déploiement.

## Correction terminale Veragua/Belem — ne pas forcer l’accès rectiligne au large

Ronan juge les prolongements terminaux superflus et redécoupe les deux axes
plus en amont. Vérification du fichier de corrections : Veragua finit en
(3671,1 ; 4242,4), bien dans 98_74 et le masque ; Belem en (3718,9 ; 4226,8),
bien dans 98_75 et le masque. Ses deux géométries sont reprises EXACTEMENT,
sans ajout de segment, avec restauration des IDs/courseId stables à partir
des suffixes d’export _2_ et _3_. Les anciens raccords de 7,04 px et 0,5 px
sont retirés. Aucun autre axe n’est modifié.

Correction de méthode : le test d’une ligne de 80 px vers le large surcontraignait
la limite fluviale. Il ne faut pas allonger un fleuve pour le satisfaire ;
le routage maritime prendra le relais après la véritable embouchure. Cette
règle est placée en tête de cette reprise pour éviter de réintroduire l’erreur.

074-b est supprimé, conformément à Ronan : son rôle de repère est désormais
inutile. Le calque 06 reste vide, disponible pour de futurs fragments utiles.
Masques, fond et ports lacustres inchangés. Suivi corrections-04-suivi.json,
suivi/compte rendu du lot 08 et LIRE-MOI actualisés ; vue lot 08 inspectée.
Outil merge-veragua-belem-mouths.py ; copie exacte des courbes et positions
dans les deux cellules vérifiées. Bilan inchangé 51 courseId / 55 segments,
165 chemins à qualifier ; retour à 6 éléments non axiaux après retrait du repère.
Audit texte et diff-check réussis. Aucun fichier fonctionnel du site modifié,
commit ou déploiement.

## Lot 09 — dix cours de Panama–Darién

Ronan propose des séries d’une dizaine. Préparation de Caimito (tête 053),
Grande de Coclé (060), Chepo (tête 050) et B (055), Congo (queue 051),
Santa Maria (054 coupé à la rencontre du 062), Chico (056), Tuquesa (061),
Tuira et Tucutí (deux parties 052). IDs/courseId du registre conservés.
Trois petits raccords de confluence, 0,71–1,13 px ; aucune extension maritime.
Cinq excédents côtiers 050/051/053/054/060 conservés dans le calque de repères
non navigables du lot, sans courseId. Tous les autres chemins sont préservés.
Tuira et Tucutí ont un point d’estuaire partagé, sans inventer d’arête runtime.

Deux contrôles de cellules ne concordent pas : Santa Maria finit en 107_85
au lieu du 107_84 déclaré, Tuquesa rejoint le principal en 106_87 au lieu de
105_87. Axes en ocre avec métadonnées de vérification ; aucune correction des
cellules imposée ni déformation du dessin pour rentrer dans les cases.
Les sept bouches sont dans le masque ; les huit autres terminaux correspondent
au registre. Caimito est un petit bout du 053 ; le 057 est côtier, pas à
rattacher au cours sur sa longueur. Les coupes restent soumises à relecture.

Bilan : 61 courseId / 65 segments nommés, 156 tracés à qualifier et 11 éléments
non axiaux (dont les cinq nouveaux guides). 132 cours du registre encore
sans axe qualifié. Suivi JSON et compte rendu lot 09, vues générale et Darién.
Outil qualify-fluvial-batch-09.py, rendu actualisé. XML et IDs uniques contrôlés,
masques/fond/ports et géométries hors lot inchangés. Aucun fichier fonctionnel
du site modifié, aucun commit ni déploiement.

## Corrections utilisateur postérieures au lot 09

Intégration de `pavillon-noir-reference-fluviale-corrections.svg` dans le SVG
principal, sans modifier la source utilisateur et sans importer les métadonnées
mojibakées de l’export Illustrator. Les IDs métier et métadonnées du principal
sont préservés ; seules les géométries et décisions explicitement visées sont
reprises. Tucutí est redessiné, le terminal de Tuira remplacé, le 066 fusionné
avec `cheapo-r-b`, le 062 ajouté à `congo-r-main`, l’ancien repère 053 devient
la nouvelle géométrie de `f-98-73-b-main`, et l’ancien repère 050 devient
`sholes-main`. Les chemins Illustrator de Sholes, Chepo B et Caimito ont été
inversés sans altération géométrique afin de respecter le sens amont → aval.

Suppression des résidus 050, 051, 054, 057, 058, 059, 060, 062, 063, 064,
065, 067 et 068 demandés ; le 066 est aussi retiré après fusion. Ronan confirme
les positions dessinées de l’embouchure de Santa Maria et de la confluence du
Tuquesa : elles restent en 107_85 et 106_87 malgré les anciennes cellules
attendues 107_84 et 105_87, avec métadonnées de confirmation et sans déformation.

Tous les terminaux corrigés concordent avec leurs cellules déclarées : Tucutí
et Tuira 108_85, Chepo B 99_83, Caimito 102_80, Congo 107_84 et Sholes 103_84.
Rendu Darién inspecté. État : 62 courseId / 66 segments, 145 tracés à qualifier
et 6 éléments non axiaux. Suivi `corrections-05-suivi.json`; outils
`merge-fluvial-corrections-05.py` et réparation d’orientation traçable associée.
Aucune donnée fonctionnelle du site, aucun commit ni déploiement.

## Lot 10 — Darién oriental, qualification provisoire

Trois cours traités dans ce secteur cohérent : Rio Negro (046), Rio de los
Redes (047), Rio Grande del Darien (045). Coupes aux raccords des repères 048
et 049, conservés orange ; portions côtières conservées grises et non navigables.
Axes en ocre : limites fluviales soumises à confirmation utilisateur. Aucun
prolongement maritime. Image `controle-lot-10.png` produite à échelle 3 et
inspectée après correction du choix des portions 046/047. Même SVG principal,
source utilisateur préservée. Suivi `lot-10-suivi.json`. Ce lot est volontairement
plus petit que dix cours pour soumettre ensemble ces trois coupes liées.

### Validation et correction du lot 10 par Ronan

Negro, de los Redes et Grande del Darien confirmés. Suppression des 048,
049 et repere-cotier-045-lot10. Le repere-cotier-047-lot10 est Rio Turbo,
qualifié sous `f-106-90-main`, sens inversé amont → aval. Cellules du registre
recoupées : Negro 104_90 et Grande del Darien 108_90 conformes ; Turbo
107_90 conforme. De los Redes finit géométriquement en 107_90, contre 106_90
au registre : position confirmée conservée et écart enregistré sans déplacement.
Le précédent classement du fragment 047 comme rive était erroné.

Méthode obligatoire pour les prochains lots : croiser la lecture Jaillot avec
les données courantes de Zone-Editor pour les courseId et cellules terminales,
et avec les géométries de zones-data.js pour distinguer par recouvrement les
axes fluviaux des contours côtiers. La seule carte ou la seule proximité de
cellule ne suffit pas. Le diagnostic JSON est un instantané à vérifier contre
les sources courantes avant réutilisation. Source de corrections préservée.

### Correction 06 — limite de Rio de los Redes rétablie

L'écart précédent de Redes était une erreur de découpe : une portion côtière
avait été conservée dans son axe jusqu'à Turbo. Ronan fournit un nouvel export.
Les quatre géométries Negro, Redes, Grande del Darien et Turbo sont recopiées
exactement depuis cet export, en restaurant les IDs stables et les métadonnées
du principal (Redes exporté sous rio-de-los-redes-main_2_). Suppression du repère
046. Redes finit désormais en (4484 ; 4567), cellule 106_90 conforme au registre,
et reste distinct de Turbo en 107_90. Negro 104_90 et Grande del Darien 108_90
également conformes. L'ancien désaccord est résolu, et ne doit pas être repris
comme anomalie des données. Suivi corrections-06-suivi.json et lot-10-suivi.json
actualisés ; source utilisateur inchangée, autres chemins préservés.

## Lot 11 — Maracaibo et Buchia

Qualification de Meracaybo River (partie fluviale 036, courseId
meracaybo-river-main) et Chama (039 inversé, f-93-119-main) : terminaux
conformes aux jonctions vers lac-maracaibo-main en 99_121 et 98_120.
Buchia (tête 041, r-buchia-main) coupé au raccord du 043 : terminal dessiné
en 91_110, registre 90_110. Ocre, soumis à arbitrage sans déplacement.
Restes des 036/041 conservés comme repères gris non navigables ; 037/038/040
contours du lac et 042/043/044 côtiers conservés gris, IDs inchangés.
Pas d'axe inventé à travers le lac ni d'extension vers le large.

Recoupement effectué depuis les sources courantes : export de ocean-hex-grid.js
(registres et cellules de Zone-Editor) et ZONES_OCEAN_BOUNDS de zones-data.js.
Le suivi contient votes cellulaires et proximité du masque. Un recouvrement
avec la frontière du masque ne distingue pas à lui seul fleuve et côte : les
deux sont dessinés en frontière. Contrôle croisé avec Jaillot indispensable.
Neuf sources examinées, dont trois cours et six contours ; lot inférieur à
la cible d'environ dix cours. Livrable controle-lot-11.png, détails Buchia et
Maracaibo, tous inspectés. Même SVG principal, fichier utilisateur préservé,
fond/masque et géométries hors lot inchangés. Suivi lot-11-suivi.json et compte
rendu associé. Aucun changement fonctionnel du site, commit ou déploiement.

### Corrections 07 — Buchia et Chama prolongés par Ronan

Les deux axes précédents étaient trop courts en amont. Géométries utilisateur
reprises exactement depuis r-buchia-main_2_ et f-93-119-main_1_, IDs/courseId
et métadonnées du principal conservés. Buchia passe de 106,34 à 167,31 px et
son terminal corrigé finit en 90_110, conforme au registre. Chama passe de
41,23 à 195,39 px et conserve son terminal en 98_120, conforme. Deux axes verts,
aucun arbitrage restant. Suppression demandée des huit repères de rive du lot :
restes 036/041 et sources 037/038/040/042/043/044. Fichier utilisateur intact,
autres axes, masque exact et fond incorporé préservés. Suivi corrections-07,
lot-11 et compte rendu mis à jour ; détails PNG élargis aux nouvelles longueurs.

## Lot 12 — dix cours/bras, Guyanes

Essequibo, Berbice, Corentyne/main/B/C, Marateka/main/B/D, Copanama et Suriname :
dix courseId traités dans le même SVG. Recoupements des cellules et registres
courants de ocean-hex-grid.js, masque zones-data.js et Jaillot. Essequibo,
Berbice et Corentyne B/C conformes à leurs terminaux. Berbice affiné après
inspection du PNG : la limite au 011 était trop en amont ; le 010 continue
jusqu'au virage nord, en 107_160, sans ajout de segment maritime.

Ocre : Corentyne (108_162 au lieu de 107_161, terminal à 16,01 px du masque),
Marateka principal (coupe d'estuaire à relire, bouche 107_162 déclarée), B et D
(hypothèses de découpage/topologie non confirmées, décalages importants avec
les jonctions du registre), Copanama (107_164 au lieu de 106_164), Suriname
(107_165 au lieu de 106_166). Ne pas traiter B/D comme connexions runtime
démontrées. Ils nécessitent une relecture utilisateur explicite.

Rives résiduelles 002/003/006/010 conservées grises non navigables. Reste est
du 002 conservé orange pour Commewijne, sans courseId imposé. Cinq petits
raccords de continuité 0,29–1,56 px, documentés, aucune extension vers le large.
Fichier utilisateur, masque exact, fond et éléments hors lot préservés.
Livrables controle-lot-12.png et détails Corentyne/Marateka inspectés ; suivi
lot-12-suivi.json, compte rendu secondaire associé. Aucun changement fonctionnel
du site, aucun commit ni déploiement. Audit texte sans erreur (avertissement
historique de fin de ligne _master_table.txt) et diff-check réussis.

## Corrections 08 — Guyanes et Paria, 15 décembre 2026

Ronan invalide la quasi-totalité de la qualification initiale du lot 12 et
les données cellulaires du secteur. Les nouveaux axes utilisateur sont la
référence ; la remise à jour Zone-Editor est explicitement différée. Ne pas
utiliser les anciens votes cellulaires ni les hypothèses Marateka B/D comme
vérité hydrologique. Aucune donnée fonctionnelle du site modifiée.

Quinze axes repris depuis l'export : Pomeroon, Essequibo, Berbice, Corentyne
main/B/C, Marateka main/B/D, Copanama, Saramacca, Suriname, Commewijne,
Marrawini main/B. Métadonnées stables conservées, anciennes cellules et
connexions invalidées retirées des attributs actifs et archivées au suivi.
Statut data-zone-editor-status=a-reconcilier et topologie à reconstruire.
Nouveaux IDs r-saramacca-main et r-marrawani-b à réconcilier avec le futur
registre ; orthographe du second issue du fichier utilisateur. Commewijne
reprend commewijne-main, ID stable existant, depuis r-commewijne-main exporté.

Export redimensionné en 8192 × 5320, axes réduits et translatés différemment
du fond : calage sur 206 extrémités témoins hors secteur, facteur 8192/8500,
translation (0,95835 ; 98,3088). Résidu médian 0,06 px, percentile 90 0,30 px,
maximum 2,28 px (arrondis cumulés de l'export). Géométries ramenées dans le
repère principal, fond incorporé et masque exact préservés sans réimport.

021–029 supprimés : contours d'îles, pas cours d'eau. Nettoyage Paria repris
sur 030–035 (neuf fragments exportés). Anciens restes Guyanes absents de
l'export retirés. Source utilisateur intacte, empreinte vérifiée, éléments
hors secteur et ports conservés. Images Guyanes/Paria actualisées et inspectées.
Suivi corrections-08-suivi.json, lot-12-suivi.json et compte rendu actualisés.
Outil merge-fluvial-corrections-08.py. Continuer dans cette même reprise pour
la continuité de la session ; aucun commit ni déploiement.

## Corrections 09 — retouches après recalage, 15 décembre

Ronan signale des décalages résiduels du précédent recalage et retouche à
nouveau les axes. Son nouvel export est nativement en 8500 × 5320, sans
transformation : 24 attributs d (quinze axes Guyanes et neuf fragments Paria)
copiés EXACTEMENT, sans mise à l'échelle, translation, raccord ni inversion.
Le recalage de corrections-08 est désormais remplacé par ces géométries natives.
IDs/courseId et métadonnées courantes du principal préservés ; aucune nouvelle
validation par les cellules obsolètes, remise à jour Zone-Editor toujours différée.
Fichier utilisateur inchangé, masque exact, fond et éléments hors périmètre
conservés. Images Guyanes et Paria régénérées et inspectées. Suivi
corrections-09-suivi.json et lot-12-suivi.json ; outil merge-fluvial-corrections-09.py.

## Lot 13 — dix cours examinés au nord du golfe, 15 décembre

Neuf axes proposés : Snelo, Perdido, Escambia, Ostras, Marpequeue, Canaveral,
Flores, Nieves, Ochlockonee. Tous concordent avec leurs cellules terminales
indicatives ; aucun prolongement ajouté. Huit restes côtiers gris conservés.
Le 181 est partagé entre Perdido à l'ouest, rive centrale et Escambia à l'est.
Registres et cellules ocean-hex-grid.js et masque zones-data.js recoupés avec
Jaillot, sans modifier Zone-Editor. Les indices cellulaires ne valent pas
validation hydrologique définitive.

Yellow River est le dixième cours EXAMINÉ, pas un axe qualifié : le 177 suit
la baie alors que le fleuve visible se prolonge au nord-est sans axe SVG.
Après inspection du PNG, retrait de son data-course-id et remplacement par
un candidat ocre NON NAVIGABLE (candidat-yellow-river-lot13), à redessiner.
Ne pas importer ce candidat comme cours fluvial ; arbitrage/dessin utilisateur
nécessaire. Ochlockonee à 0,08 px du masque : précision graphique consignée,
sans extension ni déplacement. Fond, masque, géométries hors lot et source
utilisateur préservés. PNG principal et détails ouest/est inspectés. Suivi
lot-13-suivi.json et compte rendu secondaire ; outils qualify-fluvial-batch-13.py
puis flag-yellow-river-lot13.py. Aucun changement fonctionnel du site, commit
ou déploiement. Mise à jour des cellules toujours différée.

## Corrections 10 — lot 13 porté à douze axes

Source utilisateur désormais nommée pavillon-noir-reference-fluviale-corrections-01.svg
(l'ancien nom sans suffixe est absent), native 8500 × 5320 sans transformation.
Douze géométries intégrées : neuf axes antérieurs corrigés, Yellow River ajouté
depuis un chemin sans ID, St Marks et Rio del Spirito Sancto ajoutés. Yellow
et St Marks inversés sans changer leurs courbes pour le sens amont → aval.
Ancien candidat Yellow supprimé, ainsi que rives et restes du secteur absents
du nouvel export. Source intacte, fond et masque exact préservés.

Nouvel ID Ochlockonee r-ochlockonee-main, ancien courseId f-11-59-main conservé
dans data-legacy-course-id. St Marks : r-st_marks-main, underscore utilisateur
décodé de r-st_x5F_marks-main_2_, ancien f-10-62-main. Ces correspondances
préparent l'harmonisation générale différée ; aucun changement des cellules
ou du registre runtime. Les métadonnées terminales précédentes ne sont pas
revalidées contre les géométries utilisateur : mise à jour Zone-Editor différée.
Suivis corrections-10 et lot-13, compte rendu actualisés. PNG principal et
détail est élargis et inspectés, étiquette Spirito Sancto repositionnée.

## Lot 14 — dix cours/bras du Pacifique mexicain

Cihuatlán, Cuyutlán (identité provisoire), Balsas D1, Atoyac, Subutla,
Coyuquilla, de los Yopes, de la Sabana, Matapec et Galer. Dix courseId repris
du registre, sans harmonisation globale imposée. Recoupements Jaillot,
cellules ocean-hex-grid.js et masque zones-data.js ; données de Zone-Editor
inchangées, mise à jour différée. Les dix terminaux sont dans leurs cellules
indicatives et dans le masque, sans que cela prouve les identités proposées.

Ocre : Cuyutlán (registre « Laguna de Cuyutlán », petit axe 156 près de Guanoa,
identité à revoir), Balsas (limite près du 148, écart de référence 8,09 px),
Sabana (limite près du 158, écart 14,41 px). Ces écarts ne sont PAS des lignes
ajoutées. Aucune extension ni raccord nouveau. Neuf restes de rive conservés
gris non navigables, références et autres chemins hors lot inchangés.

Livrables controle-lot-14.png et détails ouest/est inspectés. Suivi
lot-14-suivi.json, compte rendu secondaire, outil qualify-fluvial-batch-14.py.
Source utilisateur -corrections-01.svg intacte, masque exact, fond incorporé,
ports et géométries hors lot préservés. Aucun changement fonctionnel du site,
aucun commit ni déploiement.

## Corrections 11 — Zacatula et Pacifique mexicain

Ronan prolonge Sabana et fusionne le 202 avec Yopes. Géométries reprises du
fichier -corrections.svg natif, sans transformation. Yopes inversé uniquement
pour le sens amont → aval ; 202 séparé retiré. Sabana renommé r-sabana-main,
terminal (962,4 ; 3063,3) en 71_18 contre ancien 70_19 : conserver exactement
le dessin utilisateur et reporter cet écart à la remise à jour des cellules.

Cuyutlán devient Rio de Cuyutlán / r-cuyutlan-main, ancien f-55-5b-main.
IDs utilisateur r-cihuatlan-main et r-coyuquilla-m également repris, anciens
IDs de registre conservés en correspondances de migration.

Zacatula : trois candidats r-balsas-a/b/c, tous ocre, identification suspendue.
Ces lettres ne constituent pas une topologie de bras validés. Ronan indique
les cellules OCEAN erronées ici ; attribut data-zone-editor-status explicite,
anciennes métadonnées terminales archivées. Aucune correction runtime avant
le futur chantier cellules/topologie. Les courbes A et C inversées sans
déformation pour le sens amont → aval. Nettoyage entre Galer et Salinas et
retrait des autres restes de rive absents de l'export repris, Salinas inchangé.
Suivis corrections-11 et lot-14, compte rendu et PNG actualisés. Fond, masque,
source utilisateur et éléments hors périmètre préservés. Outil
merge-fluvial-corrections-11.py ; aucun commit ni déploiement.

### Sabana — terminal ramené en 70_19 à la demande de Ronan

Le prolongement dépassait légèrement dans 71_18. Retrait de 6,12 px en suivant
exactement la courbe existante, terminal désormais (966,845 ; 3059,087), dans
70_19 avec marge de 0,5 px à la limite hexagonale. Aucun déplacement de courbe
amont, aucune modification des cellules ou du fichier utilisateur. Suivi
correction-sabana-70-19-suivi.json et lot-14 actualisés ; PNG régénérés.

## Lot 15 — Yare–Segovia et chenaux Nicaragua

Dix cours/bras examinés : Yare, Segovia main/B, Yayrepo main/B, Boccades main/B,
Trigu, Colorado (rio-san-juan-main au registre), Serapique. Yare et Segovia
main/B proposés verts. Les sept autres restent ocre : identités, limites et
continuités à relire. Aucun raccord inventé : trous entre segments laissés
visibles (Segovia 0,70 px, Yayrepo 4,88 px, Yayrepo B 7,54 px, Boccades 24,33 px).
Le segment Colorado proposé est incomplet vers la mer. Serapique réorienté
amont → aval vers sa cellule de jonction 92_66, identification restant provisoire.
Yayrepo : rive remontant vers Yare retirée de l'axe au repère 097 après contrôle
visuel, conservée grise. Autres restes gris 091/102. Contours lacustres inchangés,
pas d'axe artificiel à travers le lac. Cellules et runtime inchangés.

Source utilisateur -corrections.svg, masque, fond et éléments hors périmètre
préservés. PNG controle-lot-15.png et détail agrandi inspectés, suivi lot-15 et
compte rendu secondaire. Outils qualify-fluvial-batch-15.py,
orient-serapique-lot15.py et trim-yayrepo-coast-lot15.py. Les indications du
registre sont historiques, pas des connexions SVG démontrées. Aucun commit
ni déploiement.

## Corrections 12 — lot 15 utilisateur et Colorado surfacique

Export retenu par contenu et chronologie : corrections-01-01.svg, natif
8500 × 5320 sans transformation ; les variantes plus anciennes sont préservées.
Dix axes corrigés copiés exactement, Costaricha inclus. Les anciens segments
séparés, restes de rive et qualifications provisoires sont remplacés. Le dessin
utilisateur prime les cellules OCEAN ; indications terminales invalidées
archivées, statut a-reconcilier-dessin-prioritaire. Cellules et runtime inchangés.

San Juan/Colorado : ancien axe rio-san-juan-main retiré. Polygone utilisateur
r-colorado-main conservé comme plan d'eau provisoire NON AXIAL, accompagné
de quinze polygones d'îles classés obstacles. Deux bras de delta conservés
comme repères non axiaux. Aucun courseId axial sur la surface, les îles ou
ces bras ; ancienne référence seulement dans data-legacy-course-id. Ne pas
traiter cette classification graphique comme navigation runtime déjà réglée.
Points des seize polygones exacts. Rendu adapté aux polygones : contour violet,
îles brunes, étiquettes repositionnées. PNG principal/détail inspectés.

Source utilisateur, fond incorporé, masque exact et éléments hors périmètre
préservés. Suivi corrections-12-suivi.json et lot-15, compte rendu actualisés.
Outil merge-fluvial-corrections-12.py. Aucun commit ni déploiement.

### Delta Colorado — six bras sortants, sens confirmés

Ronan précise : Yayrepo, Boccades main/B, Trigu et Colorado bras 1/2 sortent
du delta San Juan/Colorado ; aucun ne s'y jette. Yayrepo et Trigu inversés,
Colorado bras 2 inversé pour son embouchure à l'est ; bras 1 déjà correct.
Colorado bras 1/2 deviennent des axes fluviaux verts, même statut que les autres,
sans rattachement explicite au polygone. Attributs flow-role bras-sortant-delta,
terminal-role embouchure-maritime, direction amont-aval confirmée. Aucune
connexion au polygone, aucun raccord ajouté, courbes préservées. Polygone et
quinze obstacles inchangés. Le classement précédent des deux bras comme repères
non axiaux est annulé. Cellules et runtime inchangés, source utilisateur intacte.
Suivi correction-delta-colorado-sens-suivi.json et lot-15, PNG régénérés.

## Convention axe/surface du réseau fluvial — décision de Ronan

Sans data-navigation-geometry : axe par défaut, pas de réécriture globale des
axes. Avec data-navigation-geometry="surface" : navigation dans le polygone
INTERSECTÉ avec le masque navigable courant, qui porte exclusivement les rives,
îles et obstacles. Préserver trous et composantes séparées. SVG id = objet ;
courseId = cours/bras, partageable entre objets axes/surfaces sans continuité
automatique. Connexions déclarées préférées, mais contact réel axe/axe ou
axe/surface navigable peut les établir. Cellule OCEAN partagée jamais suffisante.
Courants exclusivement portés par OCEAN ; le SVG définit les passages, sans
transmettre de courant entre objets. Cette décision remplace les anciennes
restrictions excluant les surfaces et toute inférence par contact réel.

Premier cas appliqué : polygone r-colorado-main, courseId r-colorado-main,
data-navigation-geometry="surface". Points inchangés. Quinze objets d'îles
redondants retirés ; toute future correction d'obstacle va au masque, qui
reste inchangé cette session. Bras Colorado restent axes distincts sortants.
Workflow : noms/rôles précisés par Ronan dans Illustrator, métadonnées maintenues
au principal lors de l'intégration. Cellules et registre différés.

Convention détaillée et étapes restantes :
tools/fluvial-research/convention-geometries-navigation-svg.md.
Le SVG ne rend PAS la navigation surfacique opérationnelle. Recherche ciblée :
aucun importeur actif du réseau SVG ni consommation de ces métadonnées repérés
dans navigation-jaillot.js ; import, intersection, contacts, routage mixte et
tests d'obstacles/composantes restent à implémenter. Runtime non modifié.
Suivi convention-surfaces-suivi.json et lot-15, outil
adopt-fluvial-surface-geometry.py. PNG adaptés à la nouvelle qualification,
source utilisateur et fond préservés. Aucun commit ni déploiement.

### Précision : interfaces surface–surface, sans point imposé

Décision de Ronan : connexion axe–axe = intersection ponctuelle ; axe–surface
= point d'entrée/sortie de l'axe ; surface–surface = interface navigable.
Cette interface est une portion de frontière commune ou une zone de
recouvrement, restreinte au masque navigable. Tout point de son étendue
navigable peut être franchi ; le routage choisit selon trajet, obstacles et
conditions OCEAN. Aucun centre ni médiane imposé. Le graphe garde la relation,
mais la géométrie reste une ligne ou une surface, éventuellement échantillonnée
pour calculer, jamais remplacée par un seul passage fixe.

Un contact en un point entre polygones ne crée pas un passage de largeur nulle.
Une frontière commune de longueur non nulle peut être valide si le masque
offre une ouverture réellement praticable des deux côtés. Exemple attendu :
Lac Nicaragua ⇄ surface San Juan/Colorado ⇄ mer des Caraïbes, franchissement
libre sur chaque interface. Ce comportement reste à implémenter dans l'import
et le routage. Convention détaillée et critères de vérification mis à jour,
sans modification SVG, masque, cellules ou runtime à cette étape.

## Corrections 13 — surfaces des Guyanes

Source corrections-01.svg native 8500 × 5320 sans transformation. Quatre axes
amont corrigés : Essequibo, Corentyne, Suriname, Marrawini ; cinq surfaces
terminées par --surface ajoutées sous les mêmes courseId, avec
data-navigation-geometry=surface. Commewijne devient entièrement surfacique,
ancien objet axial commewijne-main retiré, courseId conservé sur
commewijne-main--surface. Bras B Marrawini retouché également. Géométries
exactement copiées, suffixes Illustrator retirés des IDs d'objets stables.

Les objets de même courseId restent distincts : aucune connexion supposée du
seul partage d'identité. Interfaces et contacts réels seront calculés dans
le masque à l'import. Import/routage surfaciques non opérationnels à ce stade.
Masque et fond inchangés, source utilisateur et autres objets préservés,
aucune modification des cellules ou du runtime. PNG Guyanes actualisé et
inspecté, vue est supplémentaire controle-guyanes-surfaces-est.png ; rendu
généralisé aux surfaces path fermées et polygon, sans terminal ponctuel fictif
sur les surfaces. Suivis corrections-13 et lot-12, compte rendu actualisés.
Outil merge-fluvial-corrections-13.py. Aucun commit ni déploiement.

### Interface Commewijne–Suriname clarifiée

À la demande de Ronan, retrait du débord de Commewijne dans Suriname :
137,90 px² retranchés uniquement au polygone commewijne-main--surface.
Les bords locaux étant rectilignes, opération géométrique exacte vérifiée
contre la surface Suriname discrétisée ; aucune modification de cette dernière
ni de l'axe Suriname. L'axe traversait 4,18 px du Commewijne, désormais zéro
(aucun contact ponctuel résiduel constaté). Frontière commune de 24,34 px,
entièrement dans le masque courant : interface conservée sans trou ni point
de passage imposé. IDs/courseId et tous les autres objets préservés.
Masque, exports utilisateur, cellules et runtime inchangés. Suivi
correction-commewijne-interface-suivi.json et lot-12 ; PNG régénérés.

## Corrections 14 — St Ann, San Pedro et Tispe

Export -corrections.svg natif 8500 × 5320 sans transformation. St Ann : axe
st-anns-main corrigé et surface st-anns-main--surface, même courseId. San Pedro :
210 qualifié r-st-pedro-main, surface r-st-pedro-main--surface, courseId commun ;
bras alternatif 224 qualifié r-st-pedro-b, identité distincte. Deux axes Pedro
inversés sans changer les courbes pour amont → aval. Tispe corrigé sous ID stable
r-tispe-main. Surfaces fermées, attribut data-navigation-geometry=surface.

Contours antérieurs 236 St Ann et 229 lagune remplacés par les surfaces ;
ancienne île SVG 235 absente de l'export retirée (obstacles exclusivement dans
le masque). Masque inchangé, fond, autres objets et source utilisateur préservés.
Le contact et les interfaces restent à calculer à l'import, aucune connexion
supposée du seul partage de courseId. Cellules et runtime inchangés ; import
et routage surfaciques restent à implémenter.

PNG controle-corrections-14-st-pedro.png et -st-ann.png inspectés. Suivi
corrections-14-suivi.json et compte rendu secondaire, outil
merge-fluvial-corrections-14.py. Aucun commit ni déploiement.

## Identités lacustres Dulce/Michataya validées

Ronan valide : lago-de-izabal et el-golfete portent courseId r-dulce-main,
lac-amuitan porte courseId r-michataya-main ; les trois objets deviennent
surfaces avec data-navigation-geometry=surface, libellés lisibles conservés.
Courbes exactement inchangées. Neuf références mises à jour (axes et quatre
repères lacustres entrée/sortie), sans modifier les tracés ni les positions.
Ces repères ne fixent pas un centre de traversée : contacts axe–surface aux
entrées/sorties uniquement. Affluents distincts inchangés. Identité commune
ne démontre pas à elle seule une connexion. Masque, fond, exports utilisateur,
cellules et runtime inchangés ; import/routage surfaciques restent à implémenter.
Suivi convention-lacs-dulce-michataya-suivi.json ; outil
adopt-dulce-michataya-lake-surfaces.py. Convention et contrôle des lacs actualisés.

## Lot 16 — dix propositions en trois secteurs

Quatre cours Charles Town (Cooper/Ashley/Stono/North Edisto), Barania main/B/C,
lac de Mexico, Jiboa et Lempa : dix courseId, avec un PNG d'ensemble en trois
panneaux et détails. Identités et limites Charles Town en ocre : affectations
cellulaires insuffisantes pour arbitrer cet estuaire, ne pas les traiter comme
définitives. Barania principal en ocre (terminal en bord de carte, aucun exutoire
déclaré identifié). B/C verts, terminaux conformes aux cellules indicatives.

Lac de Mexico séparé de la queue du 164 (bras C) : surface provisoire ocre,
fermeture locale ajoutée de 3,83 px, explicitement soumise à confirmation.
Masque inchangé. Jiboa/Lempa : deux bouts fluviaux du 134, rive centrale grise,
terminaux conformes aux cellules indicatives. Trois restes gris conservés.
Pas de nouvelle connexion runtime, aucune extension maritime. Cellules et
registre différés. Source utilisateur, masque, fond et objets hors lot préservés.

controle-lot-16.png inspecté, détails Barania/Charles Town/Pacifique disponibles,
étiquettes repositionnées pour rester dans les cadrages. Suivi lot-16 et compte
rendu secondaire. Outil qualify-fluvial-batch-16.py. Aucun commit ni déploiement.

## Corrections 15 — Charles Town et Barania validés

Export -corrections.svg natif sans transformation. Ronan confirme Barania et
révise profondément Charles Town : anciennes identités presque inversées est–ouest.
Huit nouveaux IDs topographiques utilisateur : stono-r-main, cooper-r-main,
wando-r-main, ashley-r-main, five-fathom-creek-main, folly-r-main,
green-creek-main, rat-island-creek-main. Courbes exactement copiées, suffixes
Illustrator retirés. Anciennes affectations f-8-87-a/b/c/d invalidées, pas de
migration automatique par la seule position des anciens objets. Cellules à
réconcilier ultérieurement, aucun changement runtime.

Surface anonyme identifiée par Ronan : baie de Charleston, ID restauré
charleston-harbor--surface, courseId distinct charleston-harbor, attribut surface.
Géométrie fermée exacte ; interfaces réelles à déterminer à l'import, sans
rattachement par simple identité. Barania main/B/C validés et retouchés,
lac-de-mexico-main--surface repris exactement, ancien contour provisoire remplacé.
Rives obsolètes absentes de l'export retirées ; Jiboa/Lempa inchangés. Masque,
fond et source utilisateur préservés. PNG principal/détails inspectés,
étiquettes Charles Town repositionnées. Suivis corrections-15 et lot-16,
compte rendu actualisés. Outils merge-fluvial-corrections-15.py puis
integrate-charleston-harbor-surface.py. Aucun commit ni déploiement.

### Green Creek — bras sortant de Stono

À la demande de Ronan, sens Green Creek inversé : départ côté Stono River,
écoulement vers l'est. Courbe conservée exactement par inversion, attributs
data-flow-role=bras-sortant et data-origin-course-id=stono-r-main. Identité
green-creek-main conservée ; aucune modification de cellules ou du masque.
Suivi correction-green-creek-sens-suivi.json et lot-16 actualisés ; PNG régénérés.

## Lot 17 — neuf tracés restants du Nicaragua classés

Cinq affluents du lac qualifiés sous courseId lac-nicaragua-bras-1 à -5 :
077_2_ inversé, 077_1_, 072_1_ inversé, 095_1_, 090_2_ inversé. Terminaux
respectivement en 93_59, 93_58, 93_56, 90_58, 89_59, conformes aux indices
du registre. Affluents distincts, noms individuels non inventés, libellés
de contrôle « Affluent du lac [N] ». Aucun raccord ni prolongement ajouté.

Quatre petits fragments 069-b_2_, 072-b, 095_4_, 096_1_ classés comme rives
grises non navigables, IDs et géométries conservés. Plus aucun tracé de ces
neuf sources n'est a-identifier. Le rôle ne prouve pas une connexion runtime.

Surface du lac Nicaragua ENCORE À DÉFINIR : aucun contour fermé complet dans
les sources restantes. Ne pas inventer une enveloppe ni un axe à travers le
lac. Futur courseId de surface lac-nicaragua-main ; interfaces avec affluents
et surface San Juan/Colorado à calculer dans le masque après définition du
polygone. data-registry-target-course-id reste une indication historique,
pas une connexion géométrique démontrée.

PNG controle-lot-17.png et détail -affluents.png inspectés. Suivi lot-17 et
compte rendu secondaire, outil qualify-fluvial-batch-17.py. Source utilisateur,
masque exact, fond et objets hors lot préservés. Cellules et runtime inchangés,
import/routage surfaciques toujours à implémenter. Aucun commit ni déploiement.

### Corrections 16 — cinq affluents Nicaragua validés par Ronan

Courbes utilisateur -corrections.svg natives reprises exactement pour les bras
1 à 5 ; suffixes Illustrator retirés, IDs/courseId stables conservés. Les quatre
restes de rive absents du nouvel export sont supprimés (069-b_2_, 072-b,
095_4_, 096_1_). Aucune transformation ni déformation pour rejoindre une cellule.
Masque, fond, autres objets, exports et cellules inchangés. Surface du lac
Nicaragua encore à définir. Suivis corrections-16 et lot-17 actualisés, PNG
principal/détail régénérés. Outil merge-fluvial-corrections-16.py.

## Lot 18 — Paria, neuf sources examinées

Ovarabiche : 032_2_ inversé et 032_1_ qualifiés sous même courseId
ovarabiche-r-main, deux objets distincts, deux débouchés. Europa : 030_3_
qualifié europa-river-main. Pas de connexion inventée du seul partage d'identité.
033 reste candidat affluent Europa ocre non navigable, sans courseId axial
actif. 030_2_/031_1_ : très courts fragments dans les cellules attribuées à
Mánamo, candidats ocre seulement, aucun raccord pour reconstituer un cours.
031_4_/034_2_/035_2_ classés comme rives grises non navigables, conservés.
Deux cours identifiés, trois objets axiaux ; trois candidats à arbitrer.

Ne pas transformer ces neuf fragments en dix cours artificiels. Recoupements
Jaillot et cellules OCEAN indicatives, dessin utilisateur prioritaire. Masque,
fond, autres géométries et source utilisateur inchangés. PNG controle-lot-18.png
et détail inspectés ; suivis lot-18 et compte rendu secondaire. Aucune mise à
jour de cellules ou du runtime, aucun commit ni déploiement.

## Corrections 17 — Paria, identités utilisateur révisées

Nouvel export -corrections-01.svg natif 8500 × 5320 sans transformation.
Cinq identités distinctes : r-san-juan-monagas-main, ovarabiche-r-main,
cano-bariquen-main, europa-river-main, r-uracoa-main. 030/031 désormais San Juan
de Monagas, ancienne hypothèse Mánamo invalidée. Ancien « second débouché »
Ovarabiche requalifié Caño Bariquen. Nouvelle séparation Europa/Uracoa reprise,
ancien candidat affluent 033 remplacé. Tous les noms proviennent de la révision
utilisateur, pas d'une réaffectation automatique des cellules.

Courbes exactement conservées, inversion de sens seulement pour San Juan,
Ovarabiche et Europa, amont → aval. Vieux candidats/rives absents du nouvel
export retirés. IDs stables issus des noms utilisateur, suffixes Illustrator
retirés ; harmonisation générale et cellules différées. Source utilisateur,
masque, fond et objets hors lot préservés. PNG Paria principal/détail inspectés,
suivis corrections-17 et lot-18, compte rendu actualisés. Outil
merge-fluvial-corrections-17.py. Aucun changement runtime, commit ou déploiement.


## Lot 19 — sept derniers tracés examinés

135 et 138 : contours côtiers Salvador/Jiboa/Lempa, conservés en gris non navigables. 166 : trait du cadre cartographique près de Barania, conservé en gris comme repère-cadre, non navigable. IDs et géométries conservés.

201_3_, 226_3_, 240 et 241 : candidats ocre du secteur Laguna de Términos. 226 et les petites branches 240/241 dessinent un ensemble possible ; 201 est distinct. Toponymes et rôles à confirmer ; aucun courseId, sens ou raccord artificiel attribué. Les cellules 67_40, 67_41, 68_40, 68_41, 68_42 portent notamment Logwood Creek : indice de localisation seulement, pas identification démontrée ni connexion. Les sept courbes recoupent les terres de zones-data.js ; les fragments côtiers 135/138 rencontrent leur frontière. Aucune correction du masque pour satisfaire ces données.

Outil qualify-fluvial-batch-19.py, suivi lot-19-suivi.json. Renderer complété (--lot19), montage controle-lot-19.png et détails par secteur, contours zones-data en bleu fin et cellules indicatives de Términos. Métadonnées hors lot, masque, fond et exports utilisateur inchangés ; aucune mise à jour Zone-Editor/runtime.

Précision Nicaragua : pas de redessin obligatoire du lac dans le SVG si son espace praticable est fourni par le masque. À l'import, définir une sélection/référence explicite au domaine lacustre du masque sous lac-nicaragua-main et à ses interfaces ; ne pas prendre tout le complément des terres pour le lac ni inventer une enveloppe. L'ancienne mention « surface à dessiner » est remplacée par « domaine lacustre à identifier dans le masque ». Cette sélection et la navigation surfacique restent à implémenter ; aucune géométrie ajoutée ici.

Contrôle final lot 19 : montage PNG ouvert et inspecté, étiquettes lisibles et terminaux visibles. Audit texte : 0 erreur, avertissement préexistant de fin de ligne sur staging/_master_table.txt. git diff --check sans erreur.


### Révision après lot 19 — suppressions et IDs toponymiques

À la demande de Ronan, suppression de axe-a-identifier-135, -138 et -166. Les quatre candidats Términos 201_3_, 226_3_, 240 et 241 restent inchangés, en attente de son prochain export.

Renommages simultanés des IDs SVG et data-course-id : f-93-119-main → r-chama-main ; f-106-90-main → r-turbo-main ; f-98-73-c-main → r-indio-main ; f-66-32-c-main → r-carrizal-main ; f-98-73-a-main → r-grande-de-cocle-main ; f-98-73-b-main → r-caimito-main ; f-82-39-main → r-jiboa-main. Références actives internes actualisées ; attributs de provenance des anciens exports conservés pour permettre leur rapprochement ultérieur. Les anciennes reprises et suivis restent historiques. Le registre et les cellules Zone-Editor gardent les anciens IDs pour le chantier différé de réconciliation : ne pas leur appliquer ces renommages automatiquement.

Outil rename-fluvial-toponyms-19.py ; renommages-lot19-suivi.json et lot-19-suivi.json actualisés. Aucune modification des géométries conservées, du masque, du fond ou des fichiers utilisateur. PNG lot 19 régénéré après suppressions.


### Corrections 18 — surface Logwood Creek

Export utilisateur -corrections-01.svg : polygone fermé logwood-creek--surface_1_ importé exactement, coordonnées natives et absence de transformation vérifiées. ID SVG stable logwood-creek--surface, data-course-id=logwood-creek-main, data-navigation-geometry=surface. Praticabilité future par intersection avec le masque existant ; aucune navigation surfacique implémentée ici.

Suppressions demandées : repere-cotier-134-lot16 et axes 226_3_, 240, 241, remplacés par la surface. Le candidat 201_3_ est conservé : aucune suppression demandée pour lui, même s’il est absent du nouvel export ; identité encore à vérifier. Autres objets, métadonnées, masque, fond et exports utilisateur inchangés. Cellules et registre différés. Outil integrate-logwood-surface.py ; corrections-18-suivi.json et lot-19-suivi.json actualisés. PNG lot 19 régénéré.


### Corrections 19 — Rio Candelaria, ancien 201

Rectification : r-candelaria-main est bien présent dans le fichier utilisateur -corrections.svg (et non dans -corrections-01.svg consulté pour Logwood). L’ID utilisateur fait autorité, malgré l’ancien label « Cours 201 ? » encore présent à l’export. Géométrie retouchée reprise exactement, inversion seule vers l’embouchure nord ; ID SVG et courseId r-candelaria-main, Rio Candelaria identifié en vert. Ancien axe-a-identifier-201_3_ remplacé, plus de candidat du lot 19. Métadonnées de provenance conservées, cellules/registre inchangés. Tous les objets hors périmètre, le masque, le fond et les deux exports restent intacts. Outil integrate-candelaria.py ; corrections-19-suivi.json et lot-19-suivi.json actualisés, PNG régénéré. La mention précédente « 201 encore à vérifier » est donc obsolète.


### Ménage documentaire du dossier SVG

72 fichiers historiques (.md, .json et ancien LIRE-MOI.txt) déplacés sans suppression dans Reference-fluviale-2026-12-14/Archives/2026-12-15-suivis-historiques. Inventaire avec chemins d’origine et SHA-256 dans inventaire-archivage.json ; empreintes des fichiers déplacés vérifiées après transfert. Tous les SVG, exports et images laissés en place et vérifiés inchangés.

À la racine restent provenance.json, les quatre diagnostic-*.json nécessaires aux outils, lot-19-suivi.json, corrections-19-suivi.json et lot-19-compte-rendu.md. Nouveau LIRE-MOI.txt synthétique, bilan courant et emplacement des archives. Les références aux anciens rapports se résolvent désormais dans l’archive ; les anciens scripts de migration ponctuelle ne sont pas à relancer sur le principal, leurs chemins historiques n’ont pas été réécrits. Renderer actif inchangé et diagnostics conservés. Outil d’archivage archive-fluvial-history.ps1 avec chemins absolus vérifiés, refus d’écraser une archive existante et contrôles SHA-256. Aucun changement de réseau, cellules ou runtime.


### Rangement des contrôles PNG

71 PNG déplacés, sans suppression ni modification, avec vérification SHA-256 : contrôles courants dans Controles/ ; diagnostics et vues -avant dans Archives/2026-12-15-images-diagnostic/. Inventaire-rangement.json dans ce dernier dossier conserve les anciens et nouveaux chemins. Les anciens liens directs aux PNG à la racine sont historiques ; utiliser désormais Controles/ pour les contrôles. Renderer render-fluvial-review.py adapté pour écrire et lire ses montages dans les nouveaux emplacements ; prochaines générations sans réencombrer la racine. SVG, exports et JSON inchangés. LIRE-MOI actualisé. Outil organize-fluvial-png.ps1 avec validation des destinations sous le dossier visé.


### Inventaire complet SVG et audit OCEAN

Audit en lecture seule produit dans Reference-fluviale-2026-12-14/Audit-OCEAN/ par tools/audit-fluvial-ocean.py, après réexport des données JS courantes. 163 objets fluviaux (149 axes, 14 surfaces ; trois objets Balsas candidats inclus), 150 courseId SVG ; 192 entrées du registre ; 1450 cellules avec courant fluvial nominatif. 11 alias de renommages explicitement validés résolus uniquement pour l’analyse. Pas d’assimilation automatique Charleston/Paria ou par watercourseId.

624 cellules fluviales sans aucune géométrie SVG correspondante au test de couverture (surfaces intersectées avec le masque) ; 790 paires cours/cellule sans tracé du cours attribué ; 131 paires cours/cellule avec géométrie mais sans courant nominatif de ce cours. 24 identités SVG absentes du registre, 66 identités registre sans correspondance établie. Ces nombres se recoupent, ne désignent pas autant de cours manquants ou corrections à faire. 94 axes partiellement hors masque, une surface sans aire praticable (lac-de-mexico-main), quatre objets partiellement hors de toute cellule. Six écarts nominaux registre/SVG et six noms de courants différents. Six embouchures de cours représentés en désaccord ; 34 embouchures sans objet correspondant. 50 jonctions dont un objet manque, six contacts proches à vérifier, cinq sans contact. Deux références SVG sans cible.

Livrables : BILAN-RECONCILIATION.md, IDENTITES-A-RECONCILIER.md, inventaire-objets.csv, inventaire-cours.csv, inventaire-cellules-fluviales.csv, conflits-cellules-et-identites.csv, connexions-registre.csv, audit-complet.json. CSV UTF-8 sans BOM séparateur point-virgule ; sources SHA-256 dans le JSON. Contrôles de cohérence des décomptes/CSV/JSON et recoupement hexagonal indépendant des terminaux Candelaria réussis.

Courbes échantillonnées à 0,5 px maximum par segment, hexagones exacts ; surfaces intersectées avec le masque, trous conservés. Réparations topologiques signalées et limitées à l’analyse. Identité commune/cellule commune ne crée pas de connexion. Aucun changement de dessin, masque, cellules ou runtime. Les conditions de courant ne sont pas recalculées ; navigation surfacique toujours à implémenter. Objets supprimés documentés par l’historique archivé, non réintroduits. Lac Nicaragua à sélectionner dans le masque, sans obligation de redessin. LIRE-MOI du dossier actualisé.


### 16 décembre 2026 — import Mississippi, Pánuco et Tamesí

17 nouveaux objets du groupe Import dans l’export pavillon-noir-reference-fluviale-corrections.svg, viewBox natif 8500×5320 sans transformation. Géométries exactes intégrées, aucun autre objet modifié, masque/fond/exports et backup utilisateur intacts. Suppression des seuls suffixes Illustrator _1_. IDs conservés selon l’utilisateur : mississipi-main, mississipi-b, r-ochio-main/B, r-sablomuere-main/B/C, r-ouachita-main, r-panuco-main/B/C, r-tamesi-main (suffixes B/C en minuscules dans les IDs). 12 axes et 5 surfaces : Mississippi terminal, Pánuco terminal, deux surfaces du bras B Pánuco et Tamesí terminal. Chaque surface partage le courseId de son axe ; les bras gardent leur identité. Aucun sens validé automatiquement à partir de la grille ; data-direction=dessin-utilisateur-sens-non-revalide sur les nouveaux axes, aucune connexion déclarée inventée.

Outil integrate-mississipi-panuco.py ; suivi Audit-OCEAN/import-mississipi-panuco-suivi.json. Renderer enrichi (--lot20) : controle-lot-20.png, détails Mississippi, Pánuco et détail estuarien, sous Controles/. Images ouvertes et inspectées ; surfaces B1/B2 distinguées. Exports utilisateur inchangés, validés par SHA-256, ainsi que l’ensemble des objets hors import. Aucun changement de cellules, de registre ou du runtime.

Audit OCEAN réexporté depuis les JS puis régénéré, y compris IDENTITES-A-RECONCILIER.md désormais produit automatiquement. 10 correspondances d’anciens IDs ajoutées aux alias d’analyse : Mississippi, Pánuco principal/B/C, Tamesí, Ochio principal/B, Sablomuere principal/B/C. Elles ne changent pas le registre. Nouveau bilan : 180 objets (161 axes, 19 surfaces), 162 courseId SVG ; 485 cellules fluviales sans aucun tracé (contre 624), 649 associations cours/cellule sans trace du cours (790 auparavant), 150 associations géométriques sans attribution au cours (131 auparavant), 56 identités registre sans objet (66 auparavant), 26 identités SVG absentes registre (24 auparavant : ajout Ouachita et Mississippi B). Les catégories se recoupent. Lac de Mexico reste exclu par le masque. Audit daté du 16 décembre ; BILAN, CSV et JSON cohérents avec le principal.

Contrôles syntaxiques carte.js/navigation-jaillot.js/carte-mobile.js réussis ; audit texte 0 erreur et seul avertissement préexistant staging/_master_table.txt ; git diff --check sans erreur. Pas de commit ni de déploiement. Navigation surfacique toujours à implémenter.


### Correction des IDs Mississippi, noms Ochio/Ouachita et sens Ochio B

Demande utilisateur : rétablir l’orthographe Mississippi dans les ID et courseId, noms « Ochio River » et « Rivière Ouachita ». mississipi-main, mississipi-b et mississipi-main--surface renommés respectivement mississippi-main, mississippi-b et mississippi-main--surface. L’ancien alias d’audit qui remappait mississippi-main vers la faute mississipi-main est supprimé ; le principal correspond de nouveau exactement au registre. Attributs de provenance gardant les noms de l’export inchangés.

r-ochio-b inversé sans aucune modification de forme. Sens amont-aval confirmé par l’utilisateur, rôle bras-sortant, origine et connexion de départ r-ochio-main ; connexion terminale mississippi-main. Vérification numérique des points existants : départ côté Ochio à 0,1411 px de l’axe, arrivée côté Mississippi à 0,0125 px. Aucun déplacement pour forcer le contact, relations explicitement déclarées selon la validation utilisateur. Les cours principaux Ochio/Ouachita conservent leur dessin. Import/routage non modifiés.

Outil correct-mississippi-ochio.py, suivi Audit-OCEAN/correction-mississippi-ochio-suivi.json. Masque, fond, objets hors périmètre et exports utilisateur vérifiés inchangés. Renderer régénéré, PNG inspecté ; audit OCEAN régénéré après corrections. Les anciens suivis d’import décrivent l’état avant cette révision et conservent leurs empreintes historiques.


### 16 décembre 2026 — Nouvelle-Grenade intégrée, lot 21

Source : groupe Nouvelle-Grenade de pavillon-noir-reference-fluviale-corrections-01.svg (export du 16 décembre 08:24). 15 objets : 14 axes, 1 surface, 14 courseId dans sept systèmes : Auyamas, Cesar Pompatao principal/B, Carare principal/B, Madalena principal/B/C/D/E + surface terminale, Santa Martha principal/B, San Jorge et Cenu. Seul suffixe technique _1_ du bras B Madalena retiré. Aucun import des autres groupes : anciennes graphies mississipi de l’export ignorées ; corrections Mississippi/Ochio/Ouachita du principal préservées.

ViewBox 8500×5320 natif et absence de transformations vérifiées ; géométries conservées exactement, métadonnées et objets hors lot identiques, SVG utilisateur et backup préservés (SHA-256). IDs et courseId utilisateur conservés. Surface terminale Madalena avec data-navigation-geometry=surface, courseId du principal. Sens des axes conservés mais marqués non revalidés, aucun raccord artificiel ni connexion runtime créée. Analyse des extrémités : rapprochements dessinés vers les autres axes de 0,0355 à 0,4589 px environ ; entrée du principal dans la surface à distance nulle. Ces proximités ne sont pas transformées en intersections exactes et restent visibles dans les diagnostics. Aucun tracé déplacé pour rejoindre une cellule.

Outil integrate-nouvelle-grenade.py ; Audit-OCEAN/import-nouvelle-grenade-suivi.json avec contacts des extrémités. Contrôles Controles/controle-lot-21.png et détails -nord/-sud, renderer --lot21 ; PNG principal ouvert et inspecté, noms et branches lisibles. Quatre correspondances d’ID ajoutées à l’audit uniquement : auyamas-main → rio-auyamas-main, cesar-pompatao-main → rio-cesar-pompatao-main, f-92-100-main → rio-san-jorge-main, cenu-main → rio-cenu-main. César B absent du registre, signalé sans création de données.

Audit courant : 195 objets (175 axes, 20 surfaces), 176 courseId SVG ; 358 cellules fluviales sans aucun tracé (485 avant import), 516 associations cours/cellule sans tracé du cours (649 auparavant), 162 associations géométriques sans courant attribué au cours. 43 identités registre sans correspondance (56 auparavant), 27 identités SVG absentes registre (26 auparavant). Catégories non additives, aucune correction de grille appliquée. Journal, guide et audit actualisés. Audit texte sans erreur (avertissement préexistant _master_table.txt), git diff --check sans erreur. Pas de commit ni de déploiement.


### 16 décembre 2026 — Orénoque, lot 22 et retouche Europa

29 objets du groupe Orenoque de l’export pavillon-noir-reference-fluviale-corrections.svg intégrés (26 axes, 3 surfaces), 25 courseId. Trois surfaces : lac-de-caslipa-main, varacoyari-river-main--surface, orenoque-main--surface. Les deux portions axiales Varacoyari et Orénoque partagent chacune le courseId du principal ; suffixes techniques Illustrator remplacés par --aval pour les secondes portions, sans lien géométrique inventé par identité. Le lac de Caslipa garde son propre courseId utilisateur. Les autres cours/bras : Spruyt, Amacuro, Amachara, Maritere, Sebarrima, Corobana, Maryowapaneko principal/B, Coyrama principal/B, Orénoque B/C/D, Zuata, Caturi Voari, Capuri, Bariquicometo principal/B/C, Buria o de San Pedro, Pato principal/B.

Europa : géométrie de europa-river-main_1_ reprise, orientation conservée par comparaison avec les extrémités du principal ; métadonnées existantes maintenues, source et date de révision actualisées. Aucun autre objet existant modifié. Source native 8500×5320 sans transformation, points et courbes des 29 nouveaux objets exacts, IDs uniques. Export utilisateur, backup, masque et fond vérifiés inchangés par assertions et SHA-256. Sens des nouveaux axes marqués non revalidés, aucune connexion runtime créée. Priorité au dessin utilisateur sur les cellules héritées.

Outil integrate-orenoque-europa.py ; suivi Audit-OCEAN/import-orenoque-europa-suivi.json. Renderer --lot22 : Controles/controle-lot-22.png, -delta, -ouest et -europa ; images ouvertes et inspectées, étiquettes du delta ajustées. Inventaire/audit/identités/CSV régénérés depuis les JS courants. Bilan : 224 objets (201 axes, 23 surfaces), 201 courseId SVG ; 178 cellules fluviales sans aucun tracé (358 auparavant), 323 associations cours/cellule sans tracé du cours (516 auparavant), 193 associations géométriques sans courant attribué au cours. 21 identités registre sans correspondance (43 auparavant), 30 identités SVG absentes registre (27 auparavant : Zuata, Maryowapaneko B et Coyrama B). Les conflits de masque restent relevés sans déformer le dessin ni corriger la grille. Navigation surfacique toujours à implémenter.

Audit texte sans erreur (avertissement préexistant _master_table.txt) ; git diff --check sans erreur. Pas de modification runtime, de commit ou de déploiement.


### 16 décembre 2026 — six cours et deux lacs, lot 23

Groupe import-nicaragua-2026-12-16 de l’export pavillon-noir-reference-fluviale-corrections.svg : six axes may-r-main (Rivière de May), arba-de-canaveral-main, rio-chiriqui-viejo-main, rio-chiriqui-main, rio-david-main et rio-valladolid-main ; deux polygones lac-maracaibo-main et lac-nicaragua-main. Les lacs portent désormais data-navigation-geometry=surface et leur courseId exact du registre. Ils fournissent explicitement le domaine lacustre évoqué auparavant comme sélection à définir dans le masque ; aucun tracé axial artificiel créé à travers les lacs. Praticabilité par intersection avec le masque existant, obstacles conservés.

Géométries natives exactes, 8500×5320 sans transformations, IDs uniques. Autres objets, métadonnées hors lot, masque/fond et fichiers utilisateur/backup vérifiés intacts (assertions et SHA-256). Les directions des nouveaux axes restent celles du dessin non revalidées, aucune donnée runtime modifiée. Outil integrate-cours-lacs.py, suivi Audit-OCEAN/import-cours-lacs-suivi.json. Renderer --lot23 : montage Controles/controle-lot-23.png et détails -nicaragua, -maracaibo, -floride, -chiriqui et -valladolid. Montage ouvert et inspecté, lacs et six cours visibles.

Contrôle supplémentaire surface–surface Nicaragua / San Juan-Colorado : intersection dans le masque = LineString de 27,294688 px, aire nulle, distance nulle ; frontière commune réellement linéaire, pas simple point. Surface praticable Nicaragua 57577,5 px² et Maracaibo 18653,4 px². Rapport Audit-OCEAN/interface-nicaragua-colorado-suivi.json. Aucun point unique ni médiane imposé. La navigation surfacique reste à implémenter dans l’import et le routage.

Audit OCEAN réexporté/régénéré. Quatre correspondances d’ID d’analyse ajoutées : f-59-55-main → rio-valladolid-main ; f-102-68-a/b/c-main → rio-chiriqui-viejo-main / rio-chiriqui-main / rio-david-main. Bilan : 232 objets (207 axes, 25 surfaces), 209 courseId SVG ; 114 cellules fluviales sans aucun tracé (178 auparavant), 250 associations cours/cellule sans tracé du cours (323 auparavant), 198 associations géométriques sans courant attribué au cours. 13 identités registre sans correspondance (21 auparavant), 30 identités SVG absentes registre (inchangé). Les références SVG sans cible précédentes vers les lacs sont désormais résolues. Conflits de masque/cellules toujours relevés sans déplacement automatique des dessins. Guide, conventions et journal actualisés. Audit texte sans erreur (avertissement préexistant _master_table.txt) ; git diff --check sans erreur. Aucun commit ni déploiement.


### Masque OCEAN actualisé et cours restant sans tracé identifié

Réexport JS et audit recalculés après mise à jour utilisateur de ZONES_OCEAN_BOUNDS. 232 objets et 209 courseId inchangés ; cellules fluviales sans aucun tracé 112 (114 auparavant), aucune surface sans espace praticable : le conflit du lac de Mexico est résolu dans le masque d’analyse. SVG principal inchangé, son masque incorporé non synchronisé automatiquement.

Lecture humaine des 13 entrées registre sans correspondance directe : huit cours sont présents sous d’autres ID (Stono, Ashley, Cooper, San Juan/Colorado, Cihuatlán, Coyuquilla, Ouachita, Zuata). Quatre cours sans objet identifié : North Edisto River f-8-87-d-main ; Rio Chiquito pacific-1 (ne pas confondre Chico sans validation) ; Caño Mánamo f-95-143-a-main (ancienne hypothèse 030/031 invalidée par San Juan de Monagas) ; Waymy r-waymy-main. Cinquième dossier Balsas f-42-14-d-d1 : trois candidats A/B/C existants, aucune assimilation validée au seul candidat B malgré la provenance. Les anciennes entrées peuvent être erronées : absence ne signifie pas obligation de redessin.

Document Audit-OCEAN/COURS-SANS-TRACE.md avec tableau complet et distinctions, lié depuis le bilan. Pas d’ajout automatique des huit rapprochements à la table d’alias ni de migration de cellules ; notamment Charleston exige encore une révision des anciennes affectations. Aucun fichier runtime ou dessin modifié par cette vérification.


### Testa/Chiquito, Waymy et correspondance complète pour l’index — lot 24

Confirmation utilisateur : f-8-87-d-main North Edisto → five-fathom-creek-main ; f-95-143-a-main Caño Mánamo → r-san-juan-monagas-main. Cette confirmation remplace les anciennes réserves sur ces identités, sans valider les anciennes cellules. pacific-1 Rio Chiquito moderne → rio-testa-main, nom Jaillot Rio Testa ; nouvel axe importé avec data-modern-river-name=Rio Chiquito et data-jaillot-river-name=Rio Testa. Nouvel axe R. Waymy importé sous r-waymy-main. Source corrections.svg, coordonnées natives et absence de transformation vérifiées ; exactitude des deux courbes, métadonnées hors lot, masque/fond et fichiers utilisateur/backup contrôlés inchangés. Sens du dessin conservé, non revalidé. Outil integrate-testa-waymy.py et Audit-OCEAN/import-testa-waymy-suivi.json.

Table centrale préparatoire versionnée : tools/fluvial-research/correspondance-courseids-svg-ocean.json. 39 alias d’identité, intégrés dans l’audit ; les huit cours déjà présents sous d’autres ID sont maintenant effectivement rapprochés. Balsas exclu de la migration automatique. L’audit lit cette table plutôt que plusieurs listes codées en dur, et en conserve l’empreinte parmi les sources.

Livrables index générés par build-fluvial-index-correspondence.py dans Audit-OCEAN : CORRESPONDANCE-INDEX.md, correspondance-index.csv, correspondance-index.json, identites-SVG-sans-index.csv. Toutes les 192 entrées du registre sont couvertes : 39 renommages validés, 152 identités conservées, un arbitrage Balsas. 191 destinations distinctes représentées dans le SVG ; 20 identités SVG sans entrée ancienne correspondante (dont trois candidats Balsas), à examiner pour création éventuelle. La table distingue les courseId des IDs d’objets graphiques, les types axe/surface, anciens noms/watercourseId/branche/politique terminale, noms modernes et notes. Aucune mise à jour de l’index ou des cellules appliquée. Éviter les remplacements de chaînes globaux : Charleston, Paria et Zacatula nécessitent une réconciliation géographique séparée.

Audit courant : 234 objets (209 axes, 25 surfaces), 211 courseId SVG ; 109 cellules fluviales sans aucun tracé. 193 associations cours/cellule sans géométrie du cours, 149 associations géométriques sans courant attribué au cours. Un seul courseId du registre sans correspondance active : f-42-14-d-d1, Balsas A/B/C à arbitrer. Les autres anciens cours sont désormais tous représentés par géométrie directe ou renommage validé ; cela ne valide ni cellules, ni vitesses, ni connexions. COURS-SANS-TRACE.md réécrit pour refléter cet état, bilan relié à la table.

Contrôle visuel : Controles/controle-lot-24.png (Testa et Waymy) ouvert/inspecté. Suivis et LIRE-MOI actualisés. Contrôles de cohérence : 192 entrées CSV/JSON exactement égales au registre, 191 destinations uniques, Balsas seul sans destination, CSV parsables et empreintes sources intactes. Audit texte sans erreur (avertissement préexistant _master_table.txt) ; git diff --check sans erreur. Aucune mutation runtime, commit ou déploiement. Navigation surfacique toujours à implémenter.


### 17 décembre 2026 — corrections embouchures et jonctions, lot 25

Export utilisateur du 17 décembre 07:05 : 13 géométries réellement modifiées identifiées par comparaison des formes (écarts > 0,15 px), en ignorant les seules réécritures/arrondis Illustrator du reste. Import de Chama, affluent Nicaragua 1, Santa Maria, Chico, Marateka principal, Corretine B, Poumaron, Spirito Sancto, Barania B/C, Cenu, Waymy et May. Suffixes techniques _1_/_2_ rapprochés des IDs stables. Aucun objet hors périmètre ni métadonnée hors révision modifiés ; masque/fond et fichiers utilisateur/backup préservés (assertions et SHA-256).

Autorisation utilisateur de raccourcir les débordements : Waymy tronqué de 1,133325 px vers 101_156 ; Cenu de 2,055954 px vers 98_94, suivant leur courbe, avec marge intérieure de 0,25 px. Aucun autre cours raccourci ni prolongement inventé. Poumaron : l’embouchure 103_157 se trouve au début du chemin exporté ; inversion amont-aval sans changement de forme pour en faire le terminal. Les autres courbes utilisateur sont conservées exactement, dont la révision Chico. Contrôle indépendant : huit terminaux (Waymy, Cenu, Poumaron, Santa Maria, May, Spirito Sancto, Ovarabiche, Bariquen) contenus dans leurs cellules validées.

Ovarabiche : embouchure exclusivement 96_145 ; bras nord Caño Bariquen : 95_144. Géométries inchangées pour ces deux cours, métadonnées SVG explicites actualisées. Configuration versionnée tools/fluvial-research/corrections-donnees-ocean.json : cibles d’embouchure validées et classifications des écarts Charleston/Marateka côté nomenclature OCEAN. L’audit utilise ces cibles pour les contrôles géométriques et conserve l’ancienne affectation 95_144 à Ovarabiche comme anomalie de données. Le registre et les cellules runtime ne sont pas modifiés, leur réconciliation globale restant le chantier différé.

Audit du 17 décembre : 234 objets, 211 courseId ; 106 cellules fluviales sans aucun tracé. Tous les défauts géométriques visés sont résolus. Sept écarts d’embouchure résiduels et une jonction sans contact sont exclusivement ceux de Charleston/Marateka, annotés correction-donnees-ocean-nomenclature. Une réaffectation d’embouchure Ovarabiche/Bariquen à préparer, deux embouchures Balsas sans correspondance active (dossier candidat inchangé). Les autres proximités faibles restent dans le diagnostic sans création de connexions runtime.

Outil integrate-mouth-junction-corrections.py ; Audit-OCEAN/diagnostic-corrections-25.json et corrections-25-suivi.json. Renderer --lot25 : montage controle-lot-25.png, huit détails sectoriels, points terminaux et cellules cibles affichés. Images ouvertes/inspectées ; étiquettes ajustées. Audit et table index régénérés, colonnes des cibles validées et notes de nomenclature ajoutées. Document CORRECTIONS-OCEAN-A-PREVOIR.md relié au bilan. Sources utilisateur inchangées ; aucune mutation runtime ni commit/déploiement.


### 17 décembre 2026 — validation Balsas/Zacatula et rangement du SVG

Décision utilisateur : r-balsas-a validé, r-balsas-b devient r-balsas-main, r-balsas-c devient zacatula-r-main. IDs SVG et data-course-id simultanément mis à jour ; A = bras a de Rio Balsas, principal = Rio Balsas, Zacatula = cours distinct watercourseId zacatula. Trois objets identifiés en vert, attributs de candidature retirés/remplacés par validation utilisateur. Provenance des anciens exports conservée. Géométries d, points et sens strictement inchangés. Les anciennes cellules OCEAN de Zacatula restent à réconcilier ultérieurement, aucune mutation runtime.

Rangement : choix d’un seul calque réseau, 234 objets directs triés par ID SVG alphabétique, intitulé « 03 Réseau fluvial — axes et surfaces (A–Z) », ID reseau-fluvial. Tous les anciens groupes lot/import/secteurs et groupes vides supprimés, leurs attributs historiques archivés dans le suivi (60 groupes retirés). Les surfaces dont Logwood ne restent plus isolées à la racine. SVG désormais à quatre calques seulement : fond-jaillot, masque-navigable, reseau-fluvial, connexions-a-declarer. Fond, masque et repères de connexion copiés octet pour octet ; verrous et styles hérités conservés. Les groupes retirés ne portaient aucune transformation ni style hérité, vérifié avant aplatissement. Métadonnées de tous les objets hors Balsas/Zacatula identiques ; titres/description et attributs racine conservés. Export utilisateur et backup inchangés (SHA-256). Les anciens scripts par lot sont historiques et ne doivent pas être relancés en supposant les anciens calques.

Outil tidy-fluvial-svg.py avec extraction par positions d’octets UTF-8 (pas de réécriture du fond/masque) ; suivi Audit-OCEAN/rangement-svg-balsas-suivi.json. Renderer --lot26, Controles/controle-lot-26.png et détail -detail.png ; PNG ouvert et inspecté, trois noms lisibles, dessins en vert. Pas de nouveau SVG de version.

Table centrale d’identités : f-42-14-d-d1 → r-balsas-main ajouté ; casNonResolus vide ; validation des trois identités Balsas/Zacatula et deux renommages d’objets enregistrés. Audit et tables CSV/JSON/MD régénérés : 234 objets, 211 courseId, 192 correspondances distinctes pour toutes les entrées OCEAN ; 40 renommages, 152 identités conservées, 0 arbitrage. 19 identités SVG sans entrée ancienne correspondante, dont Balsas A et Zacatula validés. Aucun courseId du registre sans objet correspondant désormais. 106 cellules fluviales sans aucun tracé ; huit écarts d’embouchure hérités (dont Balsas désormais rapproché) restent pour les corrections OCEAN, sans déformation des dessins validés.

Contrôles structurels : exactement quatre groupes non vides, 234 enfants triés dans le réseau, IDs uniques, tous les statuts identifie, géométries inchangées, fragments protégés et exports intactes. Guide et documents de réconciliation actualisés ; aucun commit ni déploiement.


### État de clôture géométrique — vérification avant migration OCEAN

Question utilisateur : peut-on considérer le SVG terminé ? Inventaire graphique terminé au sens du registre : 234 objets, 211 courseId ; toutes les 192 entrées OCEAN ont une géométrie ou une correspondance validée. 19 identités SVG sont à considérer pour ajout au registre. Aucun cours manquant connu ; ne pas déduire de 106 cellules fluviales sans tracé qu’il manque 106 cours, ces cellules héritées restant à réconcilier.

Trois réserves techniques avant une clôture opérationnelle : (1) masque incorporé non synchronisé avec ZONES_OCEAN_BOUNDS actuel : comparaison des contours/points ordonnés après normalisation des fermetures, Atlantique SVG 778 contours / 22771 points contre JS 778 / 22809 ; Pacifique SVG 92 / 3273 contre JS 93 / 3307. L’audit utilise le masque JS actuel, les images de contrôle dessinent les enveloppes sur Jaillot ; ne pas confondre avec le masque incorporé historique conservé sur demande. Une synchronisation ciblée du seul masque est à prévoir, sans déplacer les axes. (2) 25 jonctions proches à environ 0,013–0,448 px ; préciser les connexions déclarées ou une tolérance d’import contrôlée, pas un raccordement aveugle au seul partage de cellule. Aucun gros défaut de jonction nouveau : l’unique relation sans contact restante est Marateka D → principal, classée erreur de nomenclature OCEAN. (3) 88 axes ont un sens marqué non revalidé (59 dessin-utilisateur-sens-non-revalide et 29 dessin-utilisateur-non-revalide), à vérifier notamment pour les bras sortants avant exploitation des courants ; cela ne signifie pas que leurs formes sont fausses.

Les écarts de dessin/cellules Charleston, Marateka et Balsas relèvent des anciennes données à corriger. Les portions axiales hors masque ne sont pas automatiquement des erreurs de tracé : l’intersection obligatoire avec le masque est explicitement définie pour les surfaces, et les axes fluviaux peuvent décrire des passages à l’intérieur des terres. Ne pas couper les axes pour résoudre ce seul indicateur.

Aucun SVG, masque ou fichier runtime modifié durant cette vérification. La navigation surfacique reste à implémenter dans l’import et le routage.


### 17 décembre 2026 — passe technique finale autorisée (lot 27)

Masque incorporé synchronisé exactement avec ZONES_OCEAN_BOUNDS courant : Atlantique 778 contours / 22809 points, Pacifique 93 contours / 3307 points. Comparaison ordonnée de tous les points et anneaux après normalisation de fermeture, îles/trous conservés sans simplification. Fond incorporé, attributs du calque masque et verrous inchangés. Quatre calques et tri alphabétique des 234 objets maintenus. Les données JS OCEAN et tous les exports utilisateur sont restés identiques (SHA-256 avant/après).

88 axes revus individuellement : 82 sens conservés, six inversions sans changement de forme. Inversés : Barania B (lac vers principal), Marateka B (vers principal), Maryowapaneko B (vers principal), N. Segovia principal (vers Yare), puis Marateka D et Costaricha selon arbitrage utilisateur. Les 88 attributs de sens non revalidés sont remplacés par amont-aval avec statut, date et justification de revue. Un ancien attribut de direction résiduel sur la surface lac de Mexico est retiré car inapplicable à une surface.

Trois décisions utilisateur obtenues pendant la passe : Marateka D va de Copanama vers Marateka B ; Costaricha débouche dans San Juan/Colorado (sens inversé) ; Pánuco B va de B1 au sud à B2 au nord (sens actuel conservé). Cibles d’entrée/sortie précises déclarées dans le SVG, sans inférer de continuité du seul partage de courseId entre axe et surfaces.

25 jonctions proches inspectées : points projetés sur les courbes exactes via segment/paramètre ou sur l’intersection surface/masque. Déclarations locales data-start/end-connection-* avec cours et objet cible, coordonnées, écart exact, tolérance 0,5 px, statut/date/méthode. Aucune forme déplacée, aucun axe prolongé, aucune tolérance globale activée. La confirmation Marateka D requiert un raccord local de 0,596871 px vers Marateka B, déclaré avec limite de 1 px ; cinq déclarations complémentaires pour les trois arbitrages. La revue a aussi contrôlé l’arrivée Bariquicometo → Orénoque (0,845174 px), déclaration locale de 1 px après inspection individuelle. Total : 31 déclarations contrôlées, sans effet runtime.

Audit enrichi : vérification des points projetés et paramètres exacts, des écarts et tolérances, et de l’appartenance aux surfaces navigables ; distinction explicite entre contact géométrique et connexion déclarée. Les 25 proximités initiales sont résolues dans l’audit ; 31 déclarations valides, aucune invalide. 28 relations du registre ont désormais une déclaration vérifiée (les 25 initiales et trois relations déjà en contact exact) ; l’ancienne relation Marateka D → principal reste signalée comme anomalie de données OCEAN, le SVG visant désormais Marateka B. Aucune mutation de cellules, courants, index ou registre. Navigation surfacique toujours à implémenter dans l’import/routage.

Outils : finalize-fluvial-technical-pass.py, resolve-fluvial-direction-decisions.py, declare-bariquicometo-outlet.py ; audit-fluvial-ocean.py et renderer actualisés. Rapports : Audit-OCEAN/passe-technique-suivi.json, revue-sens-88.csv, jonctions-declarees-25.csv, connexions-SVG-declarees.csv et PASSE-TECHNIQUE-FINALE.md. Contrôle Controles/controle-lot-27.png, 18 vues sectorielles avec flèches bleues pour sens conservé, rouges pour inversions, masque cyan ; images ouvertes/inspectées et étiquettes ajustées. Table de correspondance index régénérée (40 renommages/152 conservations/0 arbitrage).

Vérifications indépendantes réussies : masque identique JS/SVG ; 88 décisions sans attente ; six inversions sans altération de forme ; les 25 couples de jonction sont présents parmi les déclarations auditables ; 31 déclarations valides ; directions utilisateur et objets B1/B2 corrects ; OCEAN/exports inchangés ; quatre calques et tri de 234 objets préservés. Contrôles node --check carte.js/navigation-jaillot.js/carte-mobile.js réussis ; audit texte sans erreur (seul avertissement antérieur _master_table.txt), git diff --check sans erreur. Pas de commit ni de déploiement.


### 17 décembre 2026 — révision Tabasco/Grijalva, Usumacinta et San Pedro y San Pablo (lot 28)

Sept objets utilisateur intégrés exactement : tabasco-r-main → rio-tabasco-main ; tabasco-r-b → rio-tabasco-b ; ancien F → rio-tabasco-c ; tabasco-r-c → san-pedro-y-san-pablo-river-main ; tabasco-r-d → rio-usumacinta-b ; anciens débouchés tabasco-r-main--embouchure-66-40 et -66-41 → rio-usumacinta-main et rio-usumacinta-c. Suffixe technique _2_ retiré pour C. Noms actifs établis selon les nouveaux ID utilisateur, les labels Illustrator restant anciens. Rio Tabasco conserve le nom Jaillot, Rio Grijalva est son nom moderne ; Usumacinta et San Pedro y San Pablo ont leurs identités propres. L’ancien F n’est plus provisoire.

Six raccords déclarés sur les courbes exactes (écarts ~0,00456 à 0,07997 px, limite locale 0,5 px) : B/C Tabasco vers principal ; San Pedro vers Usumacinta ; Usumacinta B du principal Usumacinta vers principal Tabasco ; C sort du principal Usumacinta. Trois terminaux vérifiés dans 66_39 (Tabasco), 66_40 (Usumacinta principal), 66_41 (Usumacinta C). Aucun déplacement pour forcer un raccord. Anciennes métadonnées de connexions/embouchures remplacées pour les sept objets, provenance conservée, aucun autre objet modifié. Sources/backup, masque synchronisé, fond et données OCEAN inchangés (SHA-256 et attributs).

Répartition d’identité à préparer côté OCEAN : ancien tabasco-r-main regroupait trois débouchés désormais portés par trois courseId. Ajout de repartitionsCourseIds à la table centrale ; pas de remplacement global des cellules/courants. CSV/JSON enrichis avec destinations, règles par objet/embouchure et statut repartition_par_objet_et_cellule. Le JSON expose aussi les règles nativement. Les anciennes connexions OCEAN C → principal et D → C sont classées anomalies de données, les nouveaux raccords étant explicites dans le SVG.

Outil integrate-tabasco-revision.py ; suivi revision-tabasco-usumacinta-suivi.json, rapport REVISION-TABASCO-USUMACINTA.md et contrôle Controles/controle-lot-28.png + détail. Images ouvertes/inspectées ; noms et cellules terminales lisibles après ajustement des étiquettes. Audit et table actualisés : 234 objets, 213 courseId ; 37 déclarations SVG valides. Table ancienne : 192 entrées, 43 renommages simples, 148 identités conservées, une répartition obligatoire, zéro arbitrage ; 21 identités sans entrée actuelle dont deux issues du partage de l’ancien Tabasco. Masque synchronisé et sens de la passe précédente conservés.

Contrôles réussis : géométries utilisateur, trois embouchures dans leurs hexagones, 37 déclarations valides, quatre calques/234 objets triés strictement par ID (tri explicitement sur l’attribut id, pas data-watercourse-id), plus de référence active aux anciens tabasco-r-*, CSV 192 lignes et statut de répartition. Audit texte sans erreur (avertissement antérieur _master_table.txt) ; git diff --check sans erreur ; syntaxe des trois JS cartographiques vérifiée. Aucune mutation runtime, commit ou déploiement. Navigation surfacique toujours à implémenter.


### Laguna Termina et suffixes d’identité

Surface logwood-creek--surface renommée laguna-termina-main, courseId logwood-creek-main → laguna-termina-main ; nom Laguna Termina, type surface et courbe inchangés. Ordre alphabétique du réseau maintenu. Correspondance OCEAN ajoutée et tables/audit actualisés, données runtime et export utilisateur inchangés. Suivi renommage-laguna-termina-suivi.json ; PNG lot 28 régénéré et détail inspecté.

Précision à proposer : -main est facultatif techniquement et peut être maintenu par cohérence sans harmonisation globale immédiate. Les suffixes B/C distinguent des bras avec leurs propres courseId, pas les objets représentant des portions successives. Ces portions partagent un courseId et ont des ID SVG uniques, par exemple --amont, --aval, --surface. L’identité commune seule ne prouve toujours pas une connexion.


### 17 décembre 2026 — harmonisation générale des identifiants SVG (lot 29)

Autorisation utilisateur d’harmoniser avant migration de l’index et de la grille OCEAN, avec rapport détaillé de liaison pour le projet historique Claude. Convention appliquée : courseId toponymique sans -main ni préfixes r-/rio- ou suffixes génériques -r/-river ; bras B/C/etc. distincts préservés. Objets nommés courseId--axe / courseId--surface ; portions multiples avec suffixes amont/aval, Izabal/Golfete, surface-1/2. Les toponymes historiques lisibles ne sont pas modernisés. data-watercourse-id et data-branch=main restent inchangés et distincts de cette convention.

213 identités, dont 203 renommées ; 234 objets réseau (209 axes, 25 surfaces) et quatre repères, dont 237 ID graphiques renommés. Aucun regroupement d’identité, aucune collision, aucune modification de forme, sens, style ou statut. Quatre calques maintenus, réseau trié par nouvel ID. Fond incorporé et masque synchronisé préservés octet pour octet ; données JS OCEAN et sources/backup utilisateur inchangés (empreintes contrôlées). Les anciens ID restent dans les attributs de provenance et les champs historiques du registre. Plusieurs objets conservent le même courseId, sans inférer de nouvelle continuité.

Normalisations particulières : dernier f-66-32-a-main → sarstun ; cheapo → chepo selon nom existant ; marrawani-b → marrawini-b ; St Pedro → san-pedro ; S Maria → santa-maria ; st_marks → st-marks ; coyuquilla-m → coyuquilla. Laguna Termina devient laguna-termina / laguna-termina--surface. Cours homonymes San Juan/Colorado et San Juan Monagas restent séparés : colorado et san-juan-monagas. Dulce conserve trois axes et deux surfaces sous dulce ; ses cinq affluents distincts restent dulce-1 à -5. Objets des lacs nommés par cours/portion, noms Lago de Izabal / El Golfete / Amuitan maintenus comme métadonnées lisibles.

Références actives actualisées de manière typée : courseId, origines, connexions, objets cibles, entrées/sorties de lacs et repères. Dix références secondaires contrôlées, dont l’ancien data-terminal-feature de St Ann déjà obsolète, réparé vers st-anns--surface. Les 37 déclarations locales restent valides, coordonnées/segments/paramètres/tolérances identiques. Les champs data-registry-target-course-id des affluents Nicaragua sont volontairement historiques, de même que data-source-id et data-user-revision-source.

Configuration préparatoire d’alias composée directement jusqu’aux clés canoniques. Toutes les 192 entrées OCEAN couvertes : 181 renommages simples, dix identités inchangées, une répartition Tabasco obligatoire ; aucun arbitrage d’identité. Les 21 identités sans entrée ancienne incluent les deux sorties Usumacinta issues de cette répartition. Tableau des objets séparé du tableau des cours ; les valeurs objetsReattribues de la répartition ciblent les courseId, objetsSVGActuels précisent les objets. Aucune migration runtime de cellules/courants/registre/index.

Outils : harmonize-fluvial-identifiers.py (migration unique, protégée contre rejeu), report-fluvial-harmonisation.py (vérification indépendante et dossier Claude). Audit/générateur de correspondance et renderer adaptés ; le renderer conserve ses placements historiques via traduction en mémoire, sans réécriture du SVG. Les importeurs et suivis antérieurs sont historiques et ne doivent pas être relancés naïvement.

Livrables Audit-OCEAN/Harmonisation : RAPPORT-TRANSMISSION-CLAUDE.md (conventions, historique des décisions, exceptions, contrat géométrique, prochaines étapes, table complète des 213 cours), correspondance-courseids.csv, correspondance-objets-svg.csv (238 lignes), migration-identifiants.json (tous attributs avant/après, changements et empreintes), verification.json. Ancienne correspondance OCEAN 192 entrées et audit régénérés. Contrôle Controles/controle-lot-29.png et quatre détails, ouverts et inspectés ; étiquettes ajustées dans les zones denses. SVG principal inchangé de chemin, export utilisateur non modifié.

Compétence plugin-management consultée ; recherche Claude/Anthropic dans le catalogue sans résultat. Aucun connecteur Claude disponible dans cette session et aucune transmission effectuée. MCP permet des ressources/outils partagés, sans synchroniser automatiquement les conversations/projets ; proposition d’un dossier/dépôt documentaire commun à configurer ultérieurement, pas de service ajouté. Rapport prêt à transmettre à Claude avec instruction de répercuter les références techniques et conserver les noms historiques.

La navigation surfacique reste à implémenter dans l’import et le routage. Prochaine étape : index puis réconciliation ciblée OCEAN, en traitant explicitement Tabasco/Usumacinta, Charleston, Marateka, Ovarabiche/Bariquen et Balsas/Zacatula. Aucun commit ni déploiement.

Contrôles de clôture harmonisation : vérificateur indépendant et audit final sur les SHA-256 courants réussis ; 37 déclarations explicitement valides. Syntaxe des trois JS cartographiques et des cinq scripts Python vérifiée ; audit texte zéro erreur (seul avertissement antérieur _master_table.txt sans newline finale), git diff --check sans erreur. Dernier PNG réouvert et inspecté après déplacement des étiquettes Dulce/Pánuco/Charleston. Archive documentaire transmission-claude-identifiants.zip préparée et testée : rapport, deux tables de migration, manifeste/vérification et table complète des anciennes identités OCEAN ; SVG/PNG restent accessibles séparément. Aucun envoi à Claude.


### 17 décembre 2026 — migration de l’index fluvial et adaptation Zone Editor

Suite au suivi de répercussion Claude et à l’autorisation utilisateur : registre OCEAN migré vers les 213 identités canoniques SVG, avec les noms du dernier dessin. Les 21 identités absentes de l’ancien registre sont créées. Table versionnée tools/fluvial-research/familles-watercourse-id.json : 213 correspondances explicites et 167 familles. Les bras alphabétiques recensés partagent le radical du principal ; Colorado bras 1 et 2 → colorado ; les cinq affluents Dulce et les cinq affluents du lac Nicaragua sont indépendants (chacun son watercourseId). Yayrepo/Boccades/Trigu gardent leurs propres familles. Aucune connexion induite par famille ou identité.

SVG principal : 87 objets complétés/normalisés pour data-watercourse-id, dont 61 auparavant sans cet attribut. Aucun autre attribut, ID, nom, sens, d/points ou style modifié depuis lot 29 ; quatre calques/234 objets triés conservés. Fond et masque identiques octet pour octet ; sources utilisateur et backup inchangés. Le manifeste d’harmonisation du lot 29 reste historique ; complément Migration-index/familles-svg-suivi.json et verification-index.json.

Schéma fluvial OCEAN 3 : suppression des 1594 riverId dupliqués dans les courants ; le nom reste dans fluvialCourses[courseId].riverId. Renommages non ambigus appliqués aux courants, embouchures et connexions par table typée. Toutes les cellules, vecteurs/vitesses/directions, natures/domaines, anciens mouthCellKey et ancrages restent identiques hors renommages d’identité. Aucune réconciliation géographique effectuée. Archive complète du départ Audit-OCEAN/Migration-index/avant-migration-ocean.json.gz ; outil migrate-fluvial-index.js refuse le rejeu/écrasement.

Exception explicite : tabasco-r-main reste uniquement une entrée transitoire marquée identityMigrationPending, avec vingt courants composites à répartir. Les anciennes indications sont incohérentes : douze mouthCellKey=66_40, sept=66_35, un absent ; même 66_39 porte 66_40. Aucun remplacement global vers tabasco. Registre total 214 entrées = 213 canoniques + 1 transitoire. Les trois identités tabasco/usumacinta/usumacinta-c existent avec les règles terminales validées 66_39/66_40/66_41 ; ancrages hérités maintenus jusqu’à réconciliation. La transitoire est exclue des 167 familles et du fichier léger, disparaîtra après répartition validée de ses occurrences et ancrages.

Zone Editor : noms dans libellés, formulaires, état initial et diagnostics résolus dans le registre ; compatibilité de lecture ancienne conservée et garde >=2 pour ne pas reconstruire la version 3. Ajout/modification/réaffectation/renommage technique ne dupliquent plus les noms dans les courants. Modifier le nom d’un cours ne renomme plus silencieusement tous les bras ; les noms distincts validés d’une même famille ne constituent plus une anomalie automatique. Élagueur préserve les identités SVG sans cellule/courant ; les 21 nouvelles entrées sont sélectionnables. Création manuelle avec clé à tirets et collisions contrôlées. Diagnostic signale les vingt courants à répartir. Aucune mise en route de navigation surfacique.

js/fleuves-data.js conservé et régénéré : 167 familles/213 cours, noms SVG, objets et rôles axe/surface, topologie déclarée SVG. Générateur historique remplacé par point d’entrée vers tools/generate-fleuves-current.js ; préparation XML via prepare-fluvial-index.py. Source de juillet fluvial-research-inventory.json et fluvial-database-finale.json désormais historiques, apply-fluvial-canonical-names.js non relancé. Les relations héritées OCEAN ne sont pas certifiées : embouchures exposées ocean-a-reconcilier et politiques oceanTopologyPending. L’origine Green Creek → Stono est conservée comme déclaration d’origine sans interface calculée. Pas de coordonnées pixel ou courants dans le fichier léger, pas de chargement joueur ajouté.

Audit et outils adaptés à la version 3 : noms par registre, groupe transitoire non aliasé vers Tabasco, absence historique d’index distinguée de l’état courant. Table de 192 correspondances conserve l’ancien registre depuis l’archive, marquée migration appliquée ; identites-SVG-ajoutees-index.csv garde les 21 ajouts, identites-SVG-sans-index.csv n’a plus aucune ligne de données. Bilan courant relié au rapport Migration-index/MIGRATION-INDEX.md. Les compteurs par identité varient pour les vingt cellules composites désormais explicitement non attribuées, sans changement géographique.

Tests tools/test-fluvial-index-migration.js : comparaison exhaustive des cellules et ancrages au départ, couverture des 213 identités, 167 familles et familles indépendantes ; exécution du vrai code Zone Editor dans un DOM minimal (lecture du nom, édition sans toucher au vecteur, maintien des identités sans cellule, création, renommage technique, absence de riverId dans les courants). Pas d’essai visuel du navigateur revendiqué. Vérificateur Python indépendant : toutes métadonnées SVG hors watercourseId inchangées, sources/fond/masque préservés, 37 déclarations locales toujours valides. Documents de continuité et suivi Claude complétés sans transmission automatique.

Prochaine étape : réconciliation sectorielle des cellules/embouchures/connexions, notamment Tabasco–Usumacinta, Charleston, Marateka, Ovarabiche/Bariquen et Balsas/Zacatula. La navigation surfacique reste à implémenter dans l’import et le routage. Aucun commit ni déploiement.

Contrôles de clôture migration réussis : test exhaustif JS et vérificateur indépendant Python, 37 déclarations SVG valides, zéro identité SVG absente du registre, noms canoniques alignés sur le SVG. Syntaxe des trois JS cartographiques et des scripts/fichiers migrés vérifiée ; audit texte zéro erreur (seul avertissement antérieur _master_table.txt sans saut final), git diff --check sans erreur. Aucune modification des fichiers de jeu ni activation du fichier léger côté joueur. Les fichiers .pyc produits par la compilation ont été retirés/rétablis à leur état initial afin de ne pas inclure de caches générés dans les modifications.


### 17 décembre 2026 — première réconciliation Tabasco–Usumacinta (lot 30)

Demande utilisateur : commencer les vingt courants transitoires, avec automatisation et PNG plutôt qu’édition manuelle obligatoire dans Zone Editor. Recoupement des hexagones OCEAN réels avec les sept axes du secteur, courbes densifiées à <=0,1 px. Aucun choix selon les anciens mouthCellKey contradictoires, la seule proximité, la longueur dominante ou un courant supposé depuis le SVG.

Treize intersections uniques appliquées, sans conflit de courant déjà présent : neuf → tabasco (66_39, 68_38, 69_37, 71_33, 71_34, 71_35, 72_34, 72_35, 72_36), deux → usumacinta (66_40, 68_40), deux → usumacinta-c (66_41, 67_40). Trois embouchures validées 66_39/66_40/66_41 renommées vers leurs identités canoniques, politiques sea/single correspondantes. Entrée transitoire conservée pour sept courants, politique unresolved avec motif explicite. Aucun courant créé/copié/supprimé, aucune vitesse/direction/composante/position/nature/domaine/autre courant modifié, SVG et données zones inchangés. Connexions héritées et ancrages conservés jusqu’à arbitrage des cellules correspondantes.

Sept arbitrages : 67_38 (Tabasco + Usumacinta B), 67_39 (Usumacinta + C), 68_39 (Usumacinta + B), 69_38 (San Pedro déjà présent ; transitoire probablement redondant, Tabasco passe à 0,23 px hors de l’hexagone), 70_36 (Tabasco + B, B possède déjà un courant), 70_37 (Tabasco + B + C, B possède déjà un courant), 71_36 (Tabasco + C). Propositions non appliquées : suppression du transitoire 69_38 ; attribution à Tabasco des transitoires 70_36/70_37/71_36, avec traitement distinct des éventuels courants manquants de C. Les valeurs d’un courant ancien ne sont pas automatiquement partagées entre plusieurs bras. D’autres courants San Pedro hors du nouveau dessin et les connexions erronées restent à réconcilier ; cette étape ne valide pas tout le secteur.

Livrable principal Controles/controle-lot-30.png et détail -detail.png : Jaillot, hexagones, treize cellules vertes/sept ocres, axes verts identifiés, terminaux, flèches bleues des vecteurs existants conservés, tableau des vingt décisions. Images ouvertes/inspectées ; note de doublon SP précisée. Outils reconcile-tabasco-currents.py (--apply protégé contre rejeu), renderer étendu --lot30 via render_tabasco_reconciliation.py ; aucune géométrie SVG modifiée.

Suivis Audit-OCEAN/Reconciliation-Tabasco : RECONCILIATION-TABASCO.md, repartition-20-courants.json (mesures/avant/après/SHA), repartition-cellules.csv, avant-repartition.json.gz. Vérificateur exhaustif verify-tabasco-reconciliation.py autorise seulement les treize courseId et trois embouchures/politiques ; toutes les autres données comparées à l’archive. Tests de migration et vérificateur de l’index adaptés à la chaîne de cette étape, sans effacer le départ historique. Index léger/audit/table ancienne régénérés ; les sept transitoires ne sont pas aliasés arbitrairement vers Tabasco.

L’utilisateur pourra confirmer les cas restants à partir du PNG et du tableau ; aucune édition manuelle dans Zone Editor n’est indispensable. Les vitesses/directions des éventuels nouveaux courants distincts nécessitent une décision, le SVG n’apportant aucune valeur de courant. Navigation surfacique toujours à implémenter dans l’import/routage. Aucun commit ni déploiement.


### 17 décembre 2026 — revue de l’export utilisateur Tabasco (lot 31, sans intégration)

Export utilisateur ocean-hex-grid→Tabasco.js comparé en lecture seule à la grille après lot 30 et au SVG principal. Douze cellules effectivement modifiées : 67_38, 67_39, 67_41, 68_39, 68_41, 68_42, 69_38, 69_39, 70_36, 70_37, 70_39, 71_36. 67_40 est identique à la grille courante malgré sa mention utilisateur. Nombre de cellules inchangé (14744), aucune modification des propriétés non fluviales des douze cellules. Deux courants ajoutés, total export 1596 ; tous les sept transitoires réattribués et entrée tabasco-r-main retirée. Aucune référence invalide ni doublon courseId dans une cellule.

Six connexions ajoutées vérifiées géométriquement : point du contact réel dans les hexagones source/cible et distance au tracé cible <=0,5 px. Tabasco B → Tabasco en 70_37 ; San Pedro y San Pablo → Usumacinta en 69_39 ; Usumacinta → B en 68_39 ; B → Tabasco en 67_38 ; Usumacinta → C en 67_39 ; Candelaria → Laguna Termina en 67_41. Pour Candelaria, deux cellules correctes 68_42/67_41, terminal réellement dans polygone ∩ masque ; 68_42 n’intersecte pas Laguna, sa réattribution à Candelaria est correcte.

Omission nette : tabasco-c n’a aucun courant déclaré, malgré son passage en 71_36 et 70_37 ; jonction C → Tabasco en 70_37 encore absente, terminalPolicy unresolved. Courants et politique de C restent à compléter avec les valeurs choisies. Couverture des autres axes du secteur complète.

Laguna : polygone effectif ∩ masque couvre aussi 66_41 (641,50 px², 30,2 % d’hexagone), 66_42 (351,86 px², 16,6 %) et 67_42 (24,62 px², 1,2 %), sans courant laguna-termina propre. À décider, pas une obligation de créer un courant pour toute intersection surfacique. Si courant fluvial ajouté en 66_42/67_42, compléter nature côtière + fluviale. Aucune direction unique ne peut être déduite d’un axe pour la surface Laguna.

69_38 : Tabasco conservé, axe à 0,234 px hors hexagone, approximation locale possible à documenter, aucun redessin suggéré. Directions : aucun écart axial moyen >90° ; Usumacinta B en 68_39 garde 277,5° pour un axe moyen ~230,4° (47° d’écart), Tabasco en 72_36 garde 300° contre ~343,1° (43°). Suggestions d’affinement, pas prescriptions de courant déduites du SVG. Les métadonnées fluvialIdentityMigration.pendingCourseIds mentionnent encore l’entrée supprimée ; nettoyage technique à l’intégration, pas erreur de saisie utilisateur.

Outil review-tabasco-export.py, appelé par render-fluvial-review.py --lot31. Contrôle Controles/controle-lot-31.png produit, ouvert et inspecté, avec export utilisateur, axes identifiés verts, surface effective violette, cellules modifiées vertes, points à vérifier ocres et vecteurs hérités. Rapport Audit-OCEAN/Revue-export-Tabasco/REVUE-EXPORT-TABASCO.md ; mesures, différences exactes et six contrôles de contacts dans revue-export.json. Hashes contrôlés avant/après : export utilisateur, grille runtime, zones-data.js, SVG principal et corrections inchangés. Aucun import, aucune correction automatique des données utilisateur. Audit texte sans erreur (avertissement antérieur _master_table.txt) ; git diff --check sans erreur.


### 17 décembre 2026 — intégration finale de l’export Tabasco et corrections locales de masque (lot 32)

Nouvel export utilisateur ocean-hex-grid→Tabasco.js vérifié puis intégré sur autorisation. Tabasco C complété : 0,8 nd, 300° en 71_36 et 275° en 70_37 ; jonction C → Tabasco en 70_37 et politique junction. En 68_39, Usumacinta B = 240°, principal = 290°. Laguna Termina désormais aussi en 66_41 et 66_42 avec nature côtière + fluviale. 14 cellules de l’export diffèrent de la grille après lot 30 ; toutes les valeurs utilisateur intégrées exactement, sans recalcul. 1600 courants, 213 cours canoniques/167 familles, zéro transitoire. Nettoyage pendingCourseIds et mise à jour de l’empreinte SVG uniquement comme différences techniques à l’export.

Correction SVG explicitement demandée en 69_38 : deux contrôles du segment cubique 40 de tabasco--axe déplacés de (+0,6 ; +0,4) px. Déformation maximale de la courbe 0,540833 px ; longueur désormais dans l’hexagone 0,980552 px. Extrémités, autres segments et métadonnées inchangés. Ni prolongement en mer, ni déplacement des embouchures.

Masque : ouverture d’un corridor graphique de 3 px suivant tabasco-c--axe, sans modifier l’axe. 116,967486 px² ajoutés, majoritairement en 71_36 et petit raccord nécessaire dans 70_37 (sinon portion isolée). Un seul sommet de l’extérieur Atlantique remplacé par 45 sommets locaux ; tous les autres points/rives conservés, simplification uniquement du corridor local à 0,1 px. Deux îles devant Laguna Termina ajoutées comme trous en 66_41/66_42 (393 px² retirés), contours d’après Jaillot, passes séparées de largeur positive >2 px. Polygone Laguna lui-même inchangé, obstacles uniquement dans le masque.

ZONES_OCEAN_BOUNDS modifié localement dans zones-data.js ; masque du SVG principal synchronisé exactement. Atlantique 780 contours/22880 points, Pacifique 93/3307 inchangé. Les 777 anciens trous Atlantique sont conservés et deux ajoutés ; extérieur identique hors corridor. L’asset d’aperçu natif tools/assets/oceanbounds-mask.svg reçoit uniquement les mêmes corrections locales (deux exclusions insulaires et corridor ajouté), ses dessins historiques hors secteur/Barania/Pacifique restant préservés. Pas de régénération globale de cet ancien asset. Fond incorporé exact, quatre calques/234 objets triés et métadonnées préservés ; seuls d de Tabasco et du masque Atlantique changent. SVG corrections, autres SVG utilisateur/backup et export utilisateur inchangés (hashes contrôlés).

Outils integrate-tabasco-grid-32.py et verify-integration-tabasco-32.py ; archive complète de départ Audit-OCEAN/Integration-Tabasco-32/avant-integration.json.gz (grille, zones, SVG, aperçu natif, export accepté). Suivi integration-32.json avec SHA avant/après, retouche cubique, modifications de contour, îles et attributs ; vérification indépendante verification-32.json ; rapport INTEGRATION-TABASCO.md. Tests de migration et de l’index adaptés à la chaîne historique, test lot 30 vérifié contre son instantané archivé. L’export accepté reste la référence exacte des valeurs physiques intégrées.

Renderer --lot32 : Controles/controle-lot-32.png et trois détails -detail-69-38, -detail-tabasco-c, -detail-iles ; images ouvertes/inspectées, étiquettes ajustées en deux lignes. Diagnostic, index léger, audit et tables régénérés. Les 37 déclarations de contact restent valides ; plus d’écart d’identité/cellule pour les axes du secteur. Faible recouvrement Laguna en 67_42 sans courant propre conservé comme choix de l’export, conditions côtières inchangées. Les diagnostics d’axes hors masque ailleurs dans le secteur restent historiques, aucune mutation hors demande.

Navigation surfacique toujours à implémenter dans l’import et le routage. Aucun commit, déploiement ou envoi à Claude.

Contrôles de clôture lot 32 réussis : vérificateur indépendant intégration/masque/SVG, vérificateur de l’index, test historique lot 30 et tests réels de formulaire/sauvegarde Zone Editor. Syntaxe des trois JS cartographiques et des données zones/OCEAN/fleuves vérifiée. Audit texte sans erreur (avertissement antérieur _master_table.txt sans saut final), git diff --check sans erreur. Audit courant : 213 cours, 1600 courants sur 1451 cellules fluviales ; 37 déclarations locales valides ; une seule ancienne jonction sans contact restante ailleurs, aucun conflit d’affectation des axes de Tabasco–Usumacinta. Quatre PNG finaux ouverts/inspectés, les quatre diagnostics intermédiaires rangés dans Archives/2026-12-17-lot-32-diagnostics pour limiter le dossier Controles.


### 18 décembre 2026 — clôture Tabasco–Usumacinta, ultimes corrections (lot 33)

Utilisateur : masque ZONES_OCEAN_BOUNDS révisé pour améliorer l’île de Laguna Termina, export révisé pour 66_43/67_40/67_42. Vérification : 66_43 hors surface Laguna de 13,1 px ; question de localisation posée, puis correction explicite utilisateur : côtière calme sans courant fluvial. Intégration de l’export avec restauration de 66_43 aux valeurs côtières calmes et retrait de la déclaration d’embouchure Laguna en 66_43. Le fichier export source reste intact. 67_40 reprend sa nature fluviale et ses courants existants ; 67_42 reprend les deux courants utilisateur, Laguna 0,4 nd à 305° et Candelaria 0,8 nd à 265°, sans ancien courant côtier. Aucun recalcul de valeur physique. Grille courante : 213 cours, 167 familles, 1602 courants et zéro transitoire.

Masque utilisateur conservé exactement dans zones-data.js, non réécrit par l’intégrateur. Les deux nouveaux trous insulaires du lot 32 sont remplacés par un seul contour utilisateur de 22 sommets ; tous les anciens trous/extérieur/Pacifique sont préservés. Masque du SVG principal synchronisé exactement : Atlantique 779 contours/22875 points, Pacifique 93/3307. Le masque insulaire de l’asset d’aperçu natif reprend ce nouveau contour, autres dessins hors secteur inchangés. Aucun axe ni aucune métadonnée de réseau modifiés ; fond incorporé et SVG corrections/backup intacts. Le chenal C et l’ajustement Tabasco 69_38 du lot 32 sont conservés.

Précision de bord : Candelaria déclaré en 67_42 par l’utilisateur ; chenal du masque recoupe l’hexagone, axe central à environ 0,29 px. Écart conservé dans l’audit strict et documenté, sans nouvelle déformation de tracé ni connexion déduite d’une cellule. Secteur clos au niveau de la réconciliation des cellules/identités, avec cette précision de grille explicite ; navigation surfacique toujours à implémenter dans l’import/routage.

Outils close-tabasco-sector-33.py et verify-close-tabasco-33.py ; suivis Audit-OCEAN/Cloture-Tabasco-33/CLOTURE-TABASCO.md, cloture-33.json, verification-33.json et avant-cloture.json.gz (sources exactes avant application). Comparaison exhaustive de la grille à l’export archivé avec les seules exceptions de 66_43 et des métadonnées techniques ; tests migration/Zone Editor et vérificateur d’index adaptés à la chaîne 30 → 32 → 33. Index léger, diagnostic, audit et tables actualisés. 37 déclarations locales toujours valides.

Contrôle Controles/controle-lot-33.png et détail -detail-ile.png ouverts et inspectés : nouveau contour insulaire, valeurs intégrées, cellule 66_43 explicitement côtière calme. Dernier diagnostic avant clôture rangé dans les archives. Suivi Claude complété localement, aucun envoi automatique ; aucun commit ni déploiement.

Contrôles de clôture lot 33 réussis : vérificateur indépendant de l’export/correction 66_43/masque, vérificateur de l’index et tests migration/Zone Editor. Syntaxe JS cartographique et données vérifiée, syntaxe Python compilée sans cache, audit texte sans erreur (avertissement antérieur _master_table.txt) et git diff --check sans erreur. 37 déclarations locales toujours valides. Deux PNG finaux ouverts et inspectés ; diagnostic intermédiaire archivé sous 2026-12-18-lot-33-diagnostics.


### 18 décembre 2026 — revue de la première version Charleston (lot 34, sans intégration)

Export utilisateur ocean-hex-grid→Charleston.js examiné en lecture seule contre la grille courante, le SVG harmonisé et le masque. 14 cellules modifiées : 8_87, 8_88, 9_86, 9_88, 9_89, 10_87, 10_88, 10_89, 10_90, 11_86, 11_87, 11_88, 12_87, 12_88. Aucun changement de propriétés non fluviales de ces cellules, aucune différence de cellule hors secteur. Export total 1608 courants (grille actuelle 1602). Aucun doublon de courseId ni courant absent du registre. Affectations Stono/Cooper corrigées selon le SVG, autres cours/surface renseignés dans les bonnes cellules.

Sept connexions cohérentes : Ashley → baie en 10_88 ; Cooper/Wando → baie en 10_89 ; Stono → Green Creek en 11_86 ; Green Creek → Folly en 11_87 ; baie → Folly et Folly → Rat Island en 11_88. Points source/entrée dans les cellules déclarées. Quatre contacts réels avec surface ; trois contacts axiaux proches : Green Creek origine sur Stono à 0,3902 px, Green Creek arrivée Folly à 0,3698 px, Rat Island origine Folly à 0,4947 px. Consolidation possible par déclarations géométriques locales à l’intégration ; pas de tolérance globale ni de connexion du seul partage de cellule.

Omission principale : Folly couvre bien 11_88/11_87/12_88, mais aucune embouchure folly n’est déclarée en 12_88 et sa terminalPolicy reste unresolved. À compléter : fluvialMouth en 12_88 et sea/single. Aucun courant ni nouveau dessin supplémentaire nécessaire pour cette omission. Green Creek sort du Stono vers Folly, sens conforme à la décision utilisateur antérieure.

Précisions secondaires : Cooper tête en 8_88 à 0,679 px de l’hexagone, série 9_88/10_89 correcte ; baie effective déborde en 11_89 sur 1,234 px² (0,058 % de cellule), sans courant BA propre, pas une obligation d’inventer un courant. Five Fathom terminal atteint réellement 10_90 malgré recouvrement très court. Aucune inversion axiale franche >90° ; écarts d’orientation indicatifs les plus forts Stono 8_87 (120° contre axe moyen ~75° sur 1,2 px) et Cooper 10_89 (75° contre ~40°). Ne pas prescrire de vitesse/direction depuis le dessin ; la baie ne se réduit pas à une médiane.

Outil review-charleston-export.py, appelé par render-fluvial-review.py --lot34. Livrables Controles/controle-lot-34.png et -detail.png, fond Jaillot, axes identifiés verts, surface effective violette, masque/cellules et flèches des courants utilisateur, noms/lettres et points terminaux ; images ouvertes/inspectées et noms Green Creek/Folly repositionnés. Rapport Audit-OCEAN/Revue-export-Charleston/REVUE-CHARLESTON.md ; différences exactes, couvertures, orientations et sept distances de contacts dans revue-export.json. Hashes avant/après de l’export, SVG principal, corrections utilisateur, grille runtime et zones-data.js inchangés. Aucun import, commit, déploiement ou envoi à Claude.

Syntaxe des deux scripts Python vérifiée sans cache ; audit texte zéro erreur (avertissement antérieur _master_table.txt sans saut final), git diff --check sans erreur. Secteur Charleston non clos tant que la terminaison Folly n’est pas complétée ; navigation surfacique toujours à implémenter dans l’import et le routage.


### 18 décembre 2026 — intégration Charleston et rognage local de baie (lot 35)

Nouvel export utilisateur ocean-hex-grid→Charleston.js complété : débouché Folly en 12_88 et politique sea/single, courant Cooper supprimé de 8_88. Export vérifié puis intégré à la grille de référence, 14 cellules modifiées, 1607 courants au total, 213 identités et 167 familles. Valeurs physiques, vecteurs/vitesses/directions, natures de navigation, embouchures et relations de l’export conservés exactement. Autres secteurs dont Tabasco inchangés. Seules différences techniques à l’export : métadonnées dérivées des connexions SVG, statut de réconciliation pour neuf identités du secteur et empreinte SVG.

Surface charleston-harbor--surface localement rognée pour exclure 11_89 : seul le bord linéaire 5 est subdivisé par une encoche suivant le coin de l’hexagone avec marge de 0,02 px. 1,303892821 px² retiré ; aire résiduelle en 11_89 nulle. Autres bords et masque inchangés, quatre contacts réels avec Ashley/Cooper/Wando/Folly préservés dans polygone ∩ masque. Aucun axe déplacé, aucune médiane/point fixe imposé à la surface, aucun changement de courseId ou d’ID.

Sept déclarations de connexion SVG consolidées : fins Ashley/Cooper/Wando → baie, départ Folly dans la baie, départ Green Creek sur Stono, fin Green Creek sur Folly, départ Rat Island sur Folly. Pour les trois contacts axiaux proches : projection sur les segments exacts, paramètre t, point, écart et tolérance locale de 0,5 px ; distances respectives ~0,3902 / 0,3698 / 0,4947 px, sans déplacement des axes ni tolérance globale. Quatre contacts surfaciques réels à écart nul. Total des déclarations locales SVG désormais 44, toutes valides. Attributs préexistants, origine Green Creek, géométries des autres axes et métadonnées conservés ; seuls d de la baie et nouveaux attributs de connexion changent.

Registre et index léger régénérés : les neuf entrées Charleston portent cellReconciliation=valide-utilisateur-2026-12-18 ; svgConnections sont issus du SVG validé. Le générateur du fichier léger reflète ce statut dans oceanTopologyPending et source des embouchures, sans prétendre implémenter la navigation. La cellule 8_88 reste étiquetée fluviale mais sans courant nominatif, conformément à l’export ; ce diagnostic est conservé sans réintroduire Cooper. Aucun nouveau tracé ni courant supplémentaire arbitraire.

Outils integrate-charleston-35.py (garde anti-rejeu) et verify-integration-charleston-35.py. Suivis Audit-OCEAN/Integration-Charleston-35 : integration-35.json (SHA avant/après, retouche de baie et sept déclarations, métadonnées dérivées), avant-integration.json.gz (sources exactes et export accepté), verification-35.json et INTEGRATION-CHARLESTON.md. Vérification exhaustive de la grille contre l’export, comparaison de tous les attributs SVG, fond et masque incorporés octet pour octet, projections/contacts et absence de débordement ; toutes sources SVG utilisateur/corrections et export JS utilisateur inchangés. Masque ZONES_OCEAN_BOUNDS et aperçu natif non modifiés par cette étape.

Renderer --lot35 : Controles/controle-lot-35.png, -detail.png (réseau sud) et -detail-baie.png (rognage fortement agrandi), ouverts/inspectés. Audit, diagnostic courant, tables et journal actualisés. Charleston traité au niveau de la réconciliation des cellules/identités ; navigation surfacique toujours à implémenter dans l’import et le routage. Aucun commit, déploiement ou envoi automatique à Claude.
