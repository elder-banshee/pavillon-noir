# REPRISE_88 — Synthèse générale du réseau fluvial, des géométries axe/surface au masque 61

<!-- SYNTHESE-GENERALE-RESEAU-FLUVIAL -->

**Document général de continuité consolidé en fin de session. État de référence : clôture des affectations au lot 59, puis masque 61.** Il couvre le travail des sessions précédentes et de celle-ci, depuis la création du SVG principal et l’adoption des géométries « axe » / « surface ». La chronologie détaillée36–61 est conservée après la synthèse ; la reprise 87 conserve les étapes antérieures. Les anciennes mentions « en attente », anciens identifiants et compteurs intermédiaires sont historiques lorsque cet état final les remplace.

## 1. Lecture immédiate et point d’arrêt

- **Réconciliation des associations cours/cellule OCEAN terminée : zéro affectation restant à arbitrer.** Aucun conflit d’embouchure ni raccord sans contact ;79 déclarations SVG vérifiées.
- Harmonisation des identifiants et migration du registre/Zone Editor acquises. Ne pas les recommencer ni réouvrir les secteurs clos pour supprimer des diagnostics de bord déjà acceptés.
- **Masque 61 intégré au SVG principal** depuis les dernières coordonnées utilisateur. Hors secteurs non navigables : aucune lacune franche selon le triage,48 candidats à qualification sans retouche et57 cas encore à examiner (15 décalages longitudinaux,42 écarts locaux). Ces propositions ne sont pas toutes appliquées.
- **Exploitation par le pilote à implémenter.** Axes, polygones, contacts et métadonnées ne rendent pas le nouveau réseau opérationnel pour le calculateur. Cadrage arrêté le 19 décembre 2026 (section 8) : axes comme rails invisibles prioritaires sur le masque, surfaces en navigation classique, topologie lue dans OCEAN, dépassements des axes coupés logiquement à l’import et non dans le SVG.
- **Point découvert lors de cette clôture documentaire : `js/fleuves-data.js` conserve des données dérivées anciennes.**25 enregistrements de compteurs `cellCount`,41 indicateurs `oceanTopologyPending` et une liste d’objets (surface terminale Spirito Sancto) sont périmés. Régénération contrôlée à prévoir ; aucune effectuée pendant cette clôture documentaire, voir section 9.
- Aucun commit, déploiement ou envoi à Claude réalisé dans ce travail. Dépôt encore très modifié, avec de nombreux outils et cette reprise non suivis par Git.

**Lecture conseillée :** cette synthèse, le rapport Masque 61 pour le travail restant, puis la clôture59 pour les décisions d’affectation. N’ouvrir les archives historiques que pour la question précise qui l’exige ; ne pas relancer tous les audits/intégrateurs.

[Dernier rapport du masque — état61](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Masque-61/MASQUE-61.md>)

[Clôture des affectations — lot 59](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Cloture-OCEAN-59/CLOTURE-OCEAN.md>)

[Historique antérieur — reprise 87](<REPRISE_87.md>)

## 2. État vérifié des sources autoritaires

| Élément | État après masque 61 |
| --- | ---: |
| Schéma fluvial OCEAN | 3 |
| Cellules OCEAN totales | 14 688 |
| Courants fluviaux nominatifs | 1 573 |
| Cellules avec au moins un courant fluvial | 1 393 |
| Cours/bras `courseId` du registre | 214 |
| Familles explicites `watercourseId` | 168 |
| Objets fluviaux SVG | 243 |
| Axes / surfaces | 210 / 33 |
| Déclarations SVG vérifiées | 79 |
| Affectations restant à arbitrer | 0 |
| Conflits de bouche / raccords sans contact | 0 / 0 |

Une cellule peut porter plusieurs courants/identités. Les243 objets sont les objets fluviaux, pas tous les éléments XML ou repères du SVG.

L’audit courant conserve **241 diagnostics bruts** :108 axes partiellement hors masque,32 cellules fluviales sans aucun tracé,2 sans courant nominatif,26 diagnostics de géométrie hors de toute cellule OCEAN,35 associations avec courant sans géométrie correspondante et38 avec géométrie sans courant du cours. Les73 associations des deux dernières catégories sont toutes qualifiées ; elles n’ont pas été effacées artificiellement. Ne pas sommer ces catégories comme autant d’arbitrages indépendants.

Les73 qualifications sont :34 précisions de bord/historiques,7 terminaux/interfaces,30 recouvrements purement surfaciques sans courant,1 passage axial sans courant confirmé (Vergues94_69),1 traversée Bézier exacte (Coyuq/Coyuquilla61_14). Le décompte courant vient de `summarize-ocean-reconciliation.py`, pas de la seule somme des conflits bruts.

Le registre comporte147 identités avec un statut `cellReconciliation` commençant par `valide-utilisateur-`. **Zéro association en attente ne signifie pas que les214 fiches ont été uniformément réétiquetées « validées »**, ni que la topologie est importée/routable. Les identités sans diagnostic ou exclues n’ont pas toutes reçu une validation sectorielle artificielle.

## 3. Sources et responsabilités

Répertoire documentaire de référence, noté **D** ci-dessous :

`C:/AI/Site Pavillon Noir/Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14`

[SVG principal](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/pavillon-noir-reference-fluviale.svg>)

[Grille et registre OCEAN](<../js/ocean-hex-grid.js>)

[Contours ZONES_OCEAN_BOUNDS](<../js/zones-data.js>)

[Dérivé léger FLEUVES_DATA](<../js/fleuves-data.js>)

- `D/pavillon-noir-reference-fluviale.svg` : unique principal à poursuivre, repère8500×5320, fond Jaillot incorporé et métadonnées conservés.
- `js/ocean-hex-grid.js` : grille native et registre actuels, courants/natures/domaines/cours/bouches/relations. Un export complet d’un secteur n’est jamais autoritaire sur les autres sans comparaison exhaustive.
- `js/zones-data.js` / `ZONES_OCEAN_BOUNDS` : masque de référence pour le calcul ; le masque incorporé au SVG est synchronisé sur ces coordonnées. Les corrections de rives/îles/obstacles portent sur ce masque.
- `D/diagnostic-reseau-courant.json` : instantané exporté des JS courants, destiné aux contrôles. Les autres diagnostics anciens ne sont pas des sources courantes indépendantes.
- `D/Audit-OCEAN/audit-complet.json` : audit courant avec empreintes des sources. `Masque-61/bilan-restant.json` donne les associations restantes ; `Masque-61/triage-propose.json` et CSV donnent le triage du masque.
- `js/fleuves-data.js` : dérivé léger des identités/familles/topologies déclarées, sans autorité sur géométries/courants/décisions natives ; fraîcheur à rétablir, section 9.
- `tools/assets/oceanbounds-mask.svg` : calque visuel historique du Zone Editor, distinct des contours JS et du masque du principal. Ne pas le réimporter sur les JS ni supposer qu’il représente la passe 61.
- Le SVG de corrections, le backup utilisateur et `ocean-hex-grid→corrections.js` actuellement présents sont à préserver. Les anciens exports sectoriels ne sont plus tous à la racine ; les archives gzip conservent les versions exactes intégrées.
- `SUIVI-REPERCUSSION-CLAUDE.md` est un suivi local, pas la preuve d’une transmission à une autre personne/application.

**Les bases `ocean-hex-grid-...base-integree-N.js` des rapports sont historiques.** Même la base de clôture59 précède les mises à jour d’empreinte SVG60/61. Continuer depuis les fichiers natifs actuels, jamais écraser le natif avec une ancienne base complète.

## 4. Modèle géométrique et conventions à conserver

### Identités et objets

- `courseId` : cours ou bras ; `watercourseId` : famille explicite ; `id` SVG : objet graphique précis. Nom lisible dans `fluvialCourses[courseId].riverId` et métadonnées SVG.
- Clés canoniques toponymiques ASCII à tirets, sans préfixes `r-`/`rio-` ni suffixe générique `-main`. Bras B/C distincts, par exemple `balsas-b`, `copanama-b`. `data-branch="main"` reste un rôle valide.
- Objets `<courseId>--axe` / `<courseId>--surface`, suffixes descriptifs pour les portions multiples. Exemple : trois axes/deux surfaces Dulce ; deux surfaces Pánuco B reliées par son axe.
- Même identité, famille, nom ou cellule ne suffit jamais à fusionner des géométries ou établir un passage.
- Familles définies par `tools/fluvial-research/familles-watercourse-id.json`, pas par retrait automatique d’un suffixe. Les affluents numérotés de Dulce et du lac Nicaragua sont indépendants ; les bras Colorado appartiennent à Colorado.
- Anciens IDs conservés dans manifestes/provenances/alias, sans les rétablir comme clés actives. Les suffixes techniques Illustrator `_1_`, `_2_` se rapprochent d’objets stables, sans créer de nouveau cours.

### Axes, surfaces et masque

Sans `data-navigation-geometry`, l’objet est axial par défaut. Avec `data-navigation-geometry="surface"`, son espace praticable est **le polygone intersecté avec le masque courant**, en conservant trous, îles, obstacles et composantes séparées. Ne pas déformer le polygone utilisateur pour suivre toutes les rives du masque.

Une surface peut dépasser le masque brut sans exiger une correction : sa politique d’intersection est déclarée. Les33 surfaces actuelles ont une aire praticable positive dans l’analyse. Pas de courant à inventer pour chaque minuscule recouvrement hexagonal ; conserver les absences approuvées.

Les axes portent un sens amont→aval après revue individuelle. Inverser le sens d’une courbe autorisée ne signifie pas déplacer sa forme. Vitesses, directions et vecteurs proviennent d’OCEAN ; le dessin ne les fabrique pas. Une tangente moyenne est un indicateur de vérification, pas une valeur à imposer.

### Raccords

| Interface | Représentation |
| --- | --- |
| Axe–axe | Intersection réelle ou raccord local explicitement vérifié. |
| Axe–surface | Entrée/sortie réelle dans l’espace praticable, pas le centre d’un hexagone. |
| Surface–surface | Frontière commune de longueur utile ou recouvrement navigable ; franchissement libre sur son étendue, sans centre/médiane/point unique imposé. |

Un contact surfacique limité à un sommet n’ouvre pas un passage de largeur nulle. L’interface doit être praticable des deux côtés et restreinte par le masque. Les déclarations `data-start-connection-*` / `data-end-connection-*` stockent cible, objet, point de contrôle, écart, méthode et tolérance locale ; segment/paramètre peuvent permettre une revalidation exacte sur courbe. Le point de contrôle n’est pas un point de routage surfacique obligatoire.

Tolérances **locales et documentées**, généralement0,5 px, exceptionnellement1 px après revue individuelle historique. Aucune tolérance globale de connexion ou masque activée. Revalider après changement de géométrie/masque cible : exemple récent Orénoque B en 60, écart0,04213 px et même limite0,5 px.

[Convention détaillée et historique axe/surface](<../tools/fluvial-research/convention-geometries-navigation-svg.md>)

## 5. Rétrospective générale et décisions acquises

### Genèse et adoption des surfaces

Le prototype `centerlines` comportait241 chemins anonymes ouverts, regroupés géographiquement, sans identité de cours exploitable. Un SVG autonome de travail a été créé le 14 décembre2026 : fond Jaillot incorporé, masque exporté des JS sans simplification, objets `axe-a-identifier-NNN`, couches et provenance. Des chemins littoraux figuraient dans le prototype ; ils ont été qualifiés au lieu d’être tous assimilés à des fleuves.

Les lots 01–19 ont identifié, retouché ou écarté progressivement les objets avec validation utilisateur : Pánuco/Tamesí, Dulce/Izabal/Golfete, Caraïbes, Panama–Darién, Maracaibo, Guyanes/Paria, golfe nord, Pacifique mexicain et Nicaragua. Côtes/repères n’ont pas été réintroduits comme passages fluviaux.

L’adoption explicite axe/surface commence notamment avec Colorado, puis Guyanes, St Ann, San Pedro, Dulce/Michataya et polygones Nicaragua/Maracaibo. Les objets d’îles redondants ont été retirés lorsque le masque devait porter l’obstacle. Commewijne–Suriname, Pánuco B et Nicaragua–Colorado conservent des interfaces réelles, pas une connexion implicite par identité.

Les compléments20–26 ont ajouté les derniers grands ensembles, vérifié bouches/jonctions, noms et couverture de l’ancien registre. La passe 27 a revu88 sens non revalidés, conservé82 et inversé6 après contrôle. La révision28 a séparé Tabasco, Usumacinta et San Pedro y San Pablo ; Laguna Termina a remplacé l’ancien nom Logwood pour la surface concernée.

### Harmonisation et migration, déjà réalisées

Le lot 29 a harmonisé213 identités (203 renommées) et234 objets fluviaux (209 axes/25 surfaces), sans changer les formes. Noms historiques lisibles conservés, tables et manifestes avant/après disponibles.

La migration a appliqué le schéma fluvial3 : noms centralisés au registre, suppression des1594 champs `riverId` dupliqués dans les courants de l’époque, familles explicites, lecture des anciens exports conservée. L’entrée composite transitoire Tabasco a ensuite été répartie sectoriellement et supprimée ; aucun courant transitoire aujourd’hui.

Zone Editor lit les noms du registre, conserve les identités SVG sans courant et sait éditer/créer/renommer une clé technique sans réécrire les vecteurs ou renommer tous les bras d’une famille. Les tests exécutent le vrai code d’édition dans un DOM minimal ; ce n’est pas une validation visuelle complète du navigateur.

Alias modernes explicitement maintenus : Tabasco→Grijalva, Ovarabiche→Caño Guariquén, Europa River→Caño Manamo. Ne pas moderniser les noms historiques ni déduire d’autres alias par ressemblance.

### Clôtures et étapes sectorielles

Les résultats acquis sont résumés ci-dessous. Les revues intermédiaires non intégrées restent historiques ; les rapports d’intégration sont les références par secteur.

| Étapes | Secteur / phase | Résultat et décisions principales | Référence |
| --- | --- | --- | --- |
| 01–19 | Qualification initiale | Axes anonymes, surfaces et repères progressivement qualifiés ; corrections utilisateur et convention axe/surface adoptée. | [Rapport / historique](<REPRISE_87.md>) |
| 20–26 | Compléments géométriques | Mississippi/Pánuco/Tamesí, Nouvelle-Grenade, Orénoque, six cours/deux lacs, Testa/Waymy, bouches et Balsas/Zacatula. | [Rapport / historique](<REPRISE_87.md>) |
| 27–29 | Conventions, sens, identifiants | 88 sens revus, projections locales contrôlées ; révision Tabasco–Usumacinta et harmonisation des213 identités sans altérer les formes. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Harmonisation/RAPPORT-TRANSMISSION-CLAUDE.md>) |
| Migration | Index et Zone Editor | Schéma3, familles explicites, noms centralisés, sélection/édition/création/renommage adaptés ; composite Tabasco réparti ensuite. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Migration-index/MIGRATION-INDEX.md>) |
| 30–33 | Tabasco–Usumacinta | Composite réparti, bouches/raccords et masque corrigés ;66_43 reste côtière calme, Candelaria67_42 confirmée. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Cloture-Tabasco-33/CLOTURE-TABASCO.md>) |
| 34–35 | Charleston | Folly12_88 déclaré, Cooper retiré de8_88 ; baie rognée en 11_89, sept déclarations ajoutées. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Charleston-35/INTEGRATION-CHARLESTON.md>) |
| 36–38 | Balsas–Atoyac–Zacatula | Baie zacatula-harbor ajoutée, Balsas A→B, Zacatula rejoint Atoyac ;61_9 supprimée, Balsas B57_7 confirmé. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Balsas-38/INTEGRATION-BALSAS.md>) |
| 39–40 | Marateka–Copanama–Saramacca | Marateka tronqué à107_162,106_162 sans courant ; Marateka D→Copanama B, bouches corrigées et Marrawini B placé. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Marateka-40/INTEGRATION-MARATEKA.md>) |
| 41–42 | Ovarabiche–Caño Bariquen | Masque synchronisé et fork Ovarabiche→Caño Bariquen97_142 intégré ; ancrages obsolètes nettoyés. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Ovarabiche-42/INTEGRATION-OVARABICHE.md>) |
| 43–46 | Orénoque élargi | Surfaces de largeur, alias modernes, corrections-01 intégrées, quatre coupes exactes, Uracoa→Europa corrigé,99 ancrages retirés. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Orenoque-46/INTEGRATION-ORENOQUE.md>) |
| 47–48 | Madalena élargie | Nouvelle surface grande-de-la-madalena--surface-2 ; coupes Cesar/Carare/Santa Martha/San Jorge ;102_100 à235°, vides/ancrages nettoyés, calque connexions-a-declarer retiré. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Madalena-48/INTEGRATION-MADALENA.md>) |
| 49–50 | Mississippi principal/B | Surfaces de largeur, trois réattributions et six coupes ;7_23→B, fork8_24, jonction10_22 ; bouches30_25/31_24 conservées. Affluents restés ouverts, clos en 58. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Mississippi-50/INTEGRATION-MISSISSIPPI.md>) |
| 51 | Nicaragua–San Juan/Colorado | Trigu89_68 et Yayrepo89_65 confirmés, fork91_65 retiré, vides et89 ancrages nettoyés ; aucun courant ajouté aux surfaces. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Nicaragua-51/INTEGRATION-NICARAGUA.md>) |
| 52 | Panama–Darién | Axes Negro/Tucuti actualisés ; Coclé103_76, Negro103_91, Tuira108_87/109_86 confirmés ; deux vides et34 ancrages nettoyés. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Panama-52/INTEGRATION-PANAMA.md>) |
| 53 | Nettoyage automatique certain | 448 mouthCellKey obsolètes retirés,305 légitimes conservés ; surfaces Mississippi et traversée Bézier exacte Coyuquilla61_14 qualifiées sans déformer le dessin. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Triage-automatique-53/TRIAGE-AUTOMATIQUE.md>) |
| 54 | Guyanes élargies | Tracés/surface Commewijne actualisés ; Corretine111_161 confirmé ; aucun courant Essequebe105_157 ni Commewijne107_165 ajouté. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Guyanes-54/INTEGRATION-GUYANES.md>) |
| 55 | Pánuco–Tamesí–San Pedro | Raccord San Pedro B, quatre vides, directions Pánuco/Tamesí et compléments Brave North/Rivière aux Vaches ; delta sans courant principal conservé. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Panuco-55/INTEGRATION-PANUCO.md>) |
| 56 | Dulce–Honduras–Nicaragua nord | Axes Xagua/B, Granda/Guaiapo exacts, projection Xagua B actualisée ; cinq vides, directions Pech77_43/Segovia85_64, trois bords confirmés, masque Granda. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Dulce-56/INTEGRATION-DULCE.md>) |
| 57 | Floride élargie | Axes Marpequeue/Spirito, surface terminale Spirito et masque intégrés ; Spirito19_70 couvert, Nieves16_58 à45°, trois vides supprimés. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Floride-57/INTEGRATION-FLORIDE.md>) |
| 58 | Affluents Mississippi | Ochio/B, Sablomuere/B/C, Ouachita : neuf raccords, cinq bords confirmés, Sablomuere25_17 à96°, quatre vides supprimés. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Integration-Affluents-Mississippi-58/INTEGRATION-AFFLUENTS-MISSISSIPPI.md>) |
| 59 | Clôture des associations | Treize derniers cas : trois retraits, sept confirmations de bord, trois absences confirmées ; bilan13→0. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Cloture-OCEAN-59/CLOTURE-OCEAN.md>) |
| 60–61 | Masque et exclusions | Contours utilisateur synchronisés ; Barania/B/C et lac de Mexico non navigables ; projection Orénoque B actualisée en 60 ; après 61 aucune lacune franche selon le triage. | [Rapport / historique](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Masque-61/MASQUE-61.md>) |

Le calque `connexions-a-declarer` et ses quatre cercles visuels Dulce ont été retirés au lot 48 après archivage. Les déclarations effectives sur les axes et interfaces restent présentes. Ne pas recréer ce calque comme condition de validité des raccords.

Les coupes ont été limitées aux cas autorisés : débord au-delà d’un terminal retenu ou entrée d’un affluent dans une nouvelle surface. Elles ont été vérifiées sur les courbes, sans redessiner des secteurs pour obtenir artificiellement une couverture hexagonale.

## 6. Nettoyages et qualifications à ne pas annuler

- Supprimer uniquement les cellules strictement vides, sans nature/domaine utile ni référence de bouche/connexion. Une cellule côtière calme ou volontairement fluviale sans courant n’est pas vide.
- Les `mouthCellKey` incompatibles avec les bouches/politiques du registre ont été nettoyés par lots, dont448 champs au nettoyage53. Ancrages légitimes conservés : pas de suppression aveugle de tous les champs.
- Valeurs physiques de chaque export final accepté conservées exactement, y compris les vecteurs arrondis par l’utilisateur. Les signaux angulaires ont donné lieu à ses corrections/confirmations, pas à une génération arbitraire.
- Coyuquilla61_14 est une traversée Bézier exacte extrêmement courte, démontrée au lot 53 ; ne pas la reclasser comme écart à corriger avec un buffer.
- Les faibles contacts terminaux, absences de courant surfacique et bords confirmés restent documentés. L’audit brut peut les signaler à nouveau : consulter les qualifications avant de demander un nouvel arbitrage.
- Les treize derniers cas de59 sont clos : courants retirés Carrizal67_31, de los Yopes58_17, Pato115_134 et trois vides supprimés ; sept présences confirmées Barania50_9, Brave North32_18, Coyuquilla64_14, Meracaybo101_119, Pato114_132/115_129, Testa92_49 ; absences confirmées lac Maracaibo92_119/92_120 et Vergues94_69. Auzuelos94_69 demeure distinct et présent.

## 7. Masque : état final61 et travail restant

L’analyse initiale après 59 mesurait116 axes signalés. Après60 puis61,108 diagnostics axiaux bruts subsistent ;3 concernent Barania/B/C, explicitement exclus. Le lac de Mexico est aussi exclu mais c’est une surface, pas un quatrième axe à retrancher.

**Barania, Barania B, Barania C et lac de Mexico sont inaccessibles/non navigables selon l’utilisateur.** Décision enregistrée dans `tools/fluvial-research/qualifications-masque-ocean.json`. Cette configuration qualifie le triage/audit ; elle ne supprime pas les courants historiques et n’ajoute pas un filtrage runtime de routage. Le futur import devra respecter ces exclusions et ne pas leur donner accès du seul fait de leur présence dans le registre.

Les105 axes signalés hors exclusions se répartissent ainsi :

| Catégorie | Nombre | Portée |
| --- | ---: | --- |
| Lacune franche dans les cellules attribuées | 0 | Aucune au-delà du niveau de gravité retenu (>5 px). |
| Candidats à qualification sans retouche | 48 | Propositions, pas toutes appliquées ; bords sous-pixel ou parties hors cellules attribuées. |
| Décalages longitudinaux | 15 | Bandes parfois longues à vérifier pour la continuité d’un chenal. |
| Autres écarts locaux | 42 | Contrôle ciblé, sans élargissement automatique. |

Bariquicometo C, Palmas dos Bogas, Candelaria et De Aluerado sont entièrement couverts. Restent Tondelo0,522 px dans 67_34 (6,898 px cumulés), Meracaybo0,659 px dans 102_119/102_120 (7,378 px cumulés, terminal99_121 résolu), San Juan Monagas0,040 px dans 98_143 (2,003 px cumulés).

Prochains écarts les plus marqués, **distances maximales sur les portions recoupant des cellules attribuées** :

| Cours | Cellules | Distance max approximative |
| --- | --- | ---: |
| Grande del Darién | 109_89,109_90,112_91,116_91 | 3,00 px |
| Xagua | 80_57,82_57 | 2,83 px |
| Chequapeque | 67_37,68_37 | 2,66 px |
| Ovarabiche | 98_138 | 2,56 px |
| Nieves | 8_54 | 2,50 px |
| Guazacoalco / Guashigwalp | 66_33,70_32,70_33,71_32 | 2,40 px |
| Tabasco B | 69_35,69_36,70_36,70_37 | 2,32 px |
| Tabasco principal | 70_36,70_37,71_33,71_36,72_36,72_34,72_35 | 2,23 px |
| Del Canaveral | 10_46 | 2,23 px |

Brave North934,84→128,19 px cumulés hors masque (max actuel~1,23 px dans ses cellules) ; Rivière aux Vaches conserve~191,29 px pour~1,14 px latéral. Une grande longueur cumulée peut n’être qu’une mince bande, mais un faible écart latéral ne prouve pas un passage continu. Les15 décalages et42 écarts locaux sont tous listés dans le rapport/CSV61.

Seuils documentaires, pas tolérances runtime. Mesures sur courbes échantillonnées0,2 px et portions échantillonnées0,25 px : sous-estimation sur polyligne au plus0,125 px, hors erreur Bézier. Les cas proches d’un seuil et toute connexion critique demandent inspection locale ; ne pas qualifier uniquement à partir d’un nombre arrondi.

**Topologie historique :** le Pacifique conserve un trou hors de sa coque extérieure, index91, premier point697,2134, emprise694–743 /2129–2192, aire2393,5 px², secteur lac de Mexico. Déjà présent avant 60, non modifié en 61. `make_valid` est limité à l’analyse ; aucune réparation silencieuse des coordonnées utilisateur. Un nettoyage ultérieur peut retirer cet anneau extérieur de la liste des trous tout en gardant le lac non navigable ; ne pas traiter ce point comme une demande de rendre le secteur accessible.

[Rapport exhaustif et cellules — masque 61](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Masque-61/MASQUE-61.md>)

[Inventaire de triage CSV — masque 61](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Masque-61/triage-masque.csv>)

[Planche des quatorze détails du masque](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Masque-61/triage-masque-planche.png>)

[Contrôle fluvial de clôture59](<../../Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Controles/controle-lot-59.png>)

## 8. Exploitation du nouveau réseau : cadrage décidé le 19 décembre 2026

**Ce cadrage remplace le plan en six étapes rédigé à la clôture du masque 61.** Il a été arrêté avec Ronan le 19 décembre 2026, avant toute implémentation. Le chantier n’est pas commencé ; aucune navigation par rails n’est livrée.

### Finalité

Le réseau géométrique répond à deux besoins que la grille OCEAN ne couvre pas seule :

1. lever l’ambiguïté des cellules partagées : deux cours présents dans une même cellule peuvent être parallèles ou communiquer ;
2. fournir des trajectoires valides dans les cours étroits, où le calcul par approches de 12 px / 8 px dans un masque très mince est fragile, coûteux et visuellement heurté.

Il ne s’agit pas d’un second moteur de routage concurrent. En haute mer et sur le littoral, rien ne change.

### Une source de vérité par question

| Question | Source qui fait foi |
| --- | --- |
| Vitesse, direction du courant, conditions | OCEAN uniquement ; le dessin ne fabrique aucune valeur physique. |
| Quels cours se raccordent et dans quelle cellule | OCEAN : relations `fork` / `junction` de la grille. |
| Trajectoire sur une portion axiale | L’axe SVG, utilisé comme **rail de guidage invisible**. |
| Trajectoire en mer et dans les surfaces | Le moteur classique, dans le masque (intersecté avec le polygone pour une surface). |

Le SVG a servi à vérifier et compléter la grille ; **désormais OCEAN fait foi pour la topologie.** Les déclarations `data-*-connection-*` du SVG deviennent un contrôle dérivé, recalculable à chaque mise à jour du SVG. Cycle de mise à jour : retouche du SVG → audit → correction d’OCEAN si nécessaire → nouvel import.

### Règles décidées

- **Le rail prime sur le masque sur les portions axiales.** Le masque n’est pas revérifié le long d’un rail : les débords de bord qualifiés (108 diagnostics axiaux) ne sont pas des obstacles. Le masque s’applique en mer et dans les surfaces.
- **Les surfaces sont des zones de navigation ordinaires dès la première version.** Plusieurs trajectoires y sont possibles ; le moteur classique choisit librement dans polygone ∩ masque. La surface sert à indiquer le cours de la portion (donc le courant OCEAN à lire) et d’interface : la bascule rail ↔ surface se fait là où l’axe entre dans le polygone. Pas de point fixe imposé.
- **Les points de bascule entre rails sont calculés à l’import** : pour chaque relation OCEAN (A, B, cellule X), intersection des deux axes dans X, ou entrée de l’axe dans la surface. Une relation sans contact géométrique dans sa cellule est signalée par l’import, jamais inventée.
- **Les exclusions non navigables** (Barania, Barania B, Barania C, lac de Mexico) sont absentes du graphe.

### Graphe de navigation fluviale

- Arêtes : tronçons d’axes entre deux nœuds ; nœuds : embouchures, points de bascule, entrées de surface, sources amont.
- Coût d’une arête : temps de parcours, avec courant OCEAN échantillonné le long du rail ; remonter coûte plus que descendre.
- Itinéraire type : route maritime jusqu’à l’embouchure, parcours du graphe, éventuel retour en mer. Environ 210 axes : recherche quasi instantanée.

### Dépassements volontaires des axes : conservés dans le SVG

Les axes dessinés au-delà de leurs croisements, ou chevauchant les surfaces mitoyennes, **ne sont pas coupés dans la source.** Le croisement franc rend le raccord robuste ; une coupe au ras ramènerait des contacts à quelques centièmes de pixel, fragiles à chaque retouche. La coupe est **logique, à l’import**, déduite du sens amont→aval et du type de relation OCEAN :

- `junction` A → B : la partie de A au-delà du point de rencontre est ignorée ;
- `fork` A → B : la partie de B en amont du point de départ est ignorée ;
- axe entrant dans une surface : la partie intérieure est ignorée, la surface prend le relais.

Seuls les tronçons utiles entrent dans le graphe ; toute extrémité libre restante est une source amont ou une embouchure, jamais un moignon. Aucune bascule n’existe sans relation OCEAN : deux axes qui se croisent sans relation restent indépendants, le pilote ne peut donc ni s’accrocher à un excédent ni hésiter entre deux rails à un croisement. Aucune « jolie » carte des axes coupés n’est demandée ; un dérivé pourra être généré si un besoin apparaît, sans toucher au principal.

**Point à traiter à l’implémentation :** le rattachement d’un départ ou d’une arrivée situés en pleine rivière, quand plusieurs rails coexistent dans la cellule ; règle entièrement automatique, sans aucune question au joueur ni au MJ : rail du graphe le plus proche du point exact ; à égalité, cours attaché au lieu (port, repère) ; à égalité persistante, rattachement aux deux rails et conservation de l’itinéraire le plus rapide.

Les coupes déjà réalisées aux lots 46, 48 et 49 (débords au-delà d’un terminal validé) restent valables ; elles ne sont pas généralisées aux raccords.

### Ordre de travail retenu

1. Aligner le pilote sur OCEAN comme moteur unique et préparer le retrait de la grille carrée et du comparateur. **Réalisé le 19 décembre 2026** : grille carrée, sélecteur « Grille macro », bouton « Comparer » et API de comparaison retirés de `js/navigation-jaillot.js` et `css/carte.css` ; nouvelles API `NavigationJaillot.mesurerRoute(depart, arrivee, options)` et `mesurerRouteEntrePorts(...)` pour le corpus ; `CONFIG.grillePx` renommé `pasEchantillonnageTempsPx` (pas d’intégration du temps sur un segment). Contrôle navigateur par Ronan : Nassau → Charles Town 733,83 milles, 23 points, 466 itérations, 1,2 s à froid, identique à la mesure OCEAN historique.
   Amélioration retenue pour plus tard, après la mesure de référence du corpus : intégrer le courant en coupant chaque segment aux bords des hexagones OCEAN (courant constant par cellule, pondéré par la longueur réellement parcourue) au lieu du pas fixe de 50 px.
2. Constituer le corpus de routes témoins (maritimes, côtières, fluviales, impossibles) avec mesures de référence. **Réalisé le 19 décembre 2026**, liste à valider par Ronan :
   - `tools/pilote-corpus/harness.js` charge le pilote réel dans Node avec les données du site (`vm.runInThisContext` ; un contexte `vm` séparé ralentissait le calcul d’un facteur 10). Résultats identiques au navigateur (Nassau → Charles Town 733,83 milles, 466 itérations).
   - `tools/pilote-corpus/corpus.json` : 32 routes (7 haute mer, 7 détroits/passages, 5 côtières, 9 fluviales, 4 impossibles), identifiants de `VILLES`, résultat attendu. Deux profils : `complet` (Nav 5 MJ, courants, vent, déventement, navire PJ par défaut) et `geometrie` (Nav 0).
   - `node tools/pilote-corpus/run-corpus.js --label <nom> [--compare tools/pilote-corpus/resultats/<fichier>.json]` : mesure à froid puis à chaud, contrôle de déterminisme, contrôle des segments, comparaison avec une référence.
   - Référence : `tools/pilote-corpus/resultats/2026-12-19-reference-ocean.json`. Profil complet : 24/32 succès ; toutes les routes sont déterministes ; calcul à froid médian 2,1 s, maximum 3,6 s pour une route réussie.
   Constats de la référence :
   - Quatre routes fluviales échouent : FL-01 et FL-02 (Mompox, Madalena), FL-03 (Granada, San Juan et lac Nicaragua), FL-06 (Santo Tomé de Guayana, Orénoque). C’est précisément la cible du graphe à rails. Les quatre routes impossibles échouent bien.
   - **Défaut probable, non corrigé** : dans 8 routes réussies, le premier ou le dernier segment traverse la terre sur 70 à 207 px (départ de Kingston, arrivées Harbour Island, San Juan, Maracaibo, Lac Izabal, Kyk-Over-Al, les deux extrémités sur le Chagres, départ de Pensacola). Piste : `coutTransitionTerminaleHeures` accepte une transition de port jusqu’à 260 px (`rayonApprochePx`) sans contrôle de navigabilité. Deux autres cas (arrivées à Nassau) ne sont que des ports dont le point est hors masque.
   - Coût des échecs : une route impossible ou fluviale non résolue explore toute la grille et met 9 à 14 s à échouer (IM-02, IM-03, FL-03).
   - Le vent modifie fortement les routes : Nassau → Charles Town fait 734 milles et 229 h en Nav 5, contre 451 milles et 127 h en Nav 0. Comportement attendu, non évalué ici.
   Décisions de Ronan sur le corpus : liste des 32 routes acceptée pour l’instant, révisable au besoin. Puebla de los Ángeles est accessible par le Rio de los Yopes (l’ancienne IM-04 devient FL-10, attendue possible ; 3 routes impossibles restent).
   **Données à compléter plus tard** : les destinations sans accès côtier n’ont pas de point de rade ; il faudra probablement définir pour chacune un point navigable à proximité immédiate, comme pour les ports. Le point de rade de La Nouvelle-Orléans (aujourd’hui sur la côte, au delta) sera peut-être révisé maintenant que le Mississippi est disponible.
2 bis. **Correction des raccordements terminaux, réalisée le 19 décembre 2026.**
   - Diagnostic : les 10 segments terminaux qui traversaient la terre venaient tous du même repli. Quand l’approche fine (`routeLocaleFine`) échouait, `candidatsNoeudPassage` et `candidatsNoeudArrivee` reliaient le port à la grille par une ligne droite non vérifiée, coûtée par `coutTransitionTerminaleHeures`.
   - Cause racine n° 1, corrigée : `getTerres()` intégrait les 4 polygones de `ZONES_SHOAL` (bancs des Bahamas, de Cuba, de Jamaïque et de Porto Rico). Ils servaient donc de terre ferme pour la collision, la distance à la côte et le déventement, ce qui rendait inopérante la règle de franchissement par catégorie de navire et niveau Nav (`segmentTraverseHautFond`). Les hauts-fonds sont désormais exclus des terres. Conséquence : routes nettement plus courtes à travers les bancs (Nassau → Carthagène 1 274 → 834 milles ; Cap-Français → Nassau 798 → 422 ; Kingston → Nassau 844 → 575).
   - Cause racine n° 2, corrigée : rades décalées hors du masque après les retouches 60/61. Corrections validées par Ronan, recalculées avec une marge de 2 px dans le masque : Nassau (4534, 1734), Harbour Island (4722, 1605), Santiago de Cuba (4824, 2544), Manzanillo (4539, 2476), Saint-Pierre (7312, 3288), Saint George’s des Bermudes (6560, 424), San Antonio de Gibraltar (6040, 4272), Pensacola (1728, 880).
   - Repli supprimé : un candidat de raccordement n’est retenu que si une approche navigable existe, et `plusProcheNoeudNavigable` ne renvoie plus de nœud non navigable. Une route impossible échoue au lieu de traverser la terre.
   - Outil `tools/pilote-corpus/audit-rades.js [--lieux id,...] [--json fichier]` : contrôle que chaque point de route est dans le masque, hors terre et raccordé à la grille, et propose une position corrigée. `diagnostic-approche.js <id...>` détaille l’échec d’une approche fine. Le harnais accepte `internes: [...]` pour exposer des fonctions privées en diagnostic, sans modifier le fichier source.
   - Nouvelle référence : `tools/pilote-corpus/resultats/2026-12-19-reference-terminaux-corriges.json`. Plus aucun segment ne traverse la terre. Toutes les routes maritimes réussissent ; échecs restants (profil complet) : CO-01 et FL-01, 02, 03, 04, 06, 07, 08, 10, plus les 3 impossibles attendues.
   - Les échecs restants relèvent des rails. Mompox, Porto Morequito et Santo Tomé de Guayana ont leur rade à terre ; lac Izabal, Kyk-Over-Al, Venta de Cruces, Fort San Lorenzo et Puebla n’ont pas de rade. **Décision de Ronan : placer leurs repères au moment de l’implémentation des rails.** Le lac de Maracaibo n’est pas relié au golfe par la grille OCEAN (CO-01 échoue en 12 s) : seule l’ancienne ligne droite franchissait la barre ; le détroit est à traiter avec les rails. La traversée du lac (FL-05) fonctionne.
3. Implémenter l’import des rails et le graphe fluvial selon ce cadrage, puis rejouer le corpus.
   **3a, générateur de rails, réalisé le 19 décembre 2026** (`tools/fluvial-rails/`) :
   - `node tools/fluvial-rails/generer-rails.js [--sans-ecriture]` lit le SVG principal (chemin dans `config.js`, surcharge par `PN_SVG_FLUVIAL`) et la grille OCEAN, puis écrit le dérivé `js/fleuves-rails.js` (`FLEUVES_RAILS` : nœuds, arêtes amont→aval, surfaces ; 489 Ko, pas encore chargé par `carte.html`) et `rapport/rapport-rails.json`. `python tools/fluvial-rails/rendre-apercu.py` produit une vue d’ensemble et un détail par bassin sur le fond Jaillot (PNG ignorés par Git, régénérables).
   - `geometrie.js` : aplatissement des Bézier au pas de 2 px (écart maximal de 0,59 px avec les 79 points de raccord déclarés), intersections, intervalles intérieurs aux surfaces. `test-geometrie.js` le contrôle sur le SVG réel.
   - Résultat : 207 axes et 32 surfaces (hors exclusions) donnent 260 arêtes et 408 nœuds (56 bascules, 76 entrées de surface, 99 embouchures, 177 sources). Les 121 relations non exclues ont toutes un contact : 64 par projection dans la tolérance de 1 px, 39 par une extrémité posée sur le bord de la surface réceptrice (coupes des lots 46, 48, 49), 3 par intersection franche, 4 interfaces surface–surface, 11 contacts axe–surface. Les 102 composantes connexes rejoignent toutes la mer. Seules anomalies : les 3 relations des cours exclus. Les axes Commewijne, Mississippi et Mississippi B sont entièrement couverts par une surface, donc sans arête.
   - Contrôle visuel des bassins Orénoque, Nicaragua, Maracaibo, Panama et Mississippi : raccords conformes à la carte, aucun moignon.
   - **Correction après remarque de Ronan (même jour)** : la première version retirait la partie d’un axe intérieure à la surface de *son propre cours*, ce qui effaçait les rails doublés par une surface de largeur. `inventaire-surfaces.js` montre que cette double représentation est la règle pour les grands fleuves : Mississippi (1 223/1 226 px d’axe dans `mississippi--surface-2`), Orénoque (axe amont 370/370 dans `surface-amont`, aval 570/573 dans `surface-aval`), Madalena (908/1 176 dans `surface-2`), Mississippi B, Commewijne, Bariquicometo. **Règle corrigée** : dans la surface de son propre cours, un axe reste un rail ; ses passages de bord deviennent des nœuds d’interface rail/surface. Seule la surface d’un *autre* cours (celle où se jette un affluent) coupe un axe. Un nœud d’interface peut border plusieurs surfaces contiguës (`surfaceIds`). Les surfaces sans axe propre sont celles que Ronan désigne comme non linéaires : lacs (Maracaibo, Nicaragua, Caslipa, Izabal, Golfete), Colorado/San Juan et Marrawini à îlots, Varacoyari, Laguna de Términos, baies de Charleston et Zacatula.
   - **Portails mer** détectés automatiquement : portions du bord d’une surface donnant sur de l’eau navigable côtière ou hauturière (masque, cellule OCEAN non exclusivement fluviale, hors de toute autre surface), largeur utile ≥ 4 px, un ancrage tous les 60 px au plus (le delta de l’Orénoque a une ouverture de 282 px). 34 ancrages ; aucun sur les surfaces intérieures.
   - État après correction : 295 arêtes, 478 nœuds (67 bascules, 96 interfaces de surface, 104 embouchures, 177 sources, 34 portails mer), 101 composantes connexes, toutes reliées à la mer ; seules anomalies : les 3 relations exclues. Dérivé : 535 Ko.
   - **Navigation dans les surfaces (3b), validée par Ronan** : recherche fine (pas de 4 à 8 px) limitée au polygone intersecté avec le masque, calculée à l’exécution ; franchissement libre et physique OCEAN de la cellule. Elle relie les interfaces (affluents arrivant au bord), les portails mer et le rail du cours quand il existe. Les îlots sont portés par le masque : la recherche dans le polygone intersecté avec le masque les contourne. Aucun complément du SVG n’est nécessaire à ce stade.

Ne pas transformer une qualification de bord de l’audit en tolérance générale du calculateur hors des portions axiales.

## 9. Dérivé léger à rafraîchir : constat nouveau de fin de session

Contrôle en lecture seule du natif et de `FLEUVES_DATA`, effectué pour cette synthèse : familles/cours et noms alignés, mais **25 enregistrements de `cellCount` divergent** (comptes de familles et branches, pas 25 cours distincts), **41 booléens `oceanTopologyPending` divergent** de l’état natif, et **une liste d’objets est périmée** : `del-spirito-sancto` ne contient dans le dérivé que l’axe, alors que le registre possède aussi `del-spirito-sancto--surface`.

Exemples : Carrizal : 3→2 cellules, de los Yopes : 24→23, Dulce 4 : 5→4, Granda : 8→7. Aucun nom erroné trouvé dans cette comparaison. Ce décalage ne rouvre pas les décisions d’affectation et ne justifie aucun écrasement du SVG ou des courants.

Action conseillée : régénérer ce dérivé depuis les sources natives après conservation de leurs empreintes ; contrôler diff, compteurs, objets, statuts et tests existants. L’entrée actuelle est `node tools/generate-fleuves-current.js`, qui appelle `tools/prepare-fluvial-index.py`. Ce préparateur peut réécrire le principal si une famille diffère : vérifier les familles avant/après et exiger que géométries/fond/masque restent inchangés. Ne pas relancer une ancienne harmonisation ou l’inventaire de juillet pour « corriger » le dérivé.

Les contrôles d’identité/Zone Editor avaient réussi ; ils ne couvraient pas la fraîcheur de tous les compteurs/statuts du fichier léger. Cette limite est désormais explicitée. Aucune régénération ni modification fonctionnelle supplémentaire pendant la préparation de cette reprise.

## 10. Procédure sûre de reprise et outils actuels

Commencer par une lecture locale simple, cette reprise (dernier suffixe vérifié numériquement :88), `AGENTS.md` et `git status --short`. Les sources autoritaires ont été revérifiées par empreintes contre l’audit et le manifeste masque 61 lors de cette clôture documentaire.

Avant une reprise importante de la carte, depuis le dépôt :

```powershell
node --check .\js\carte.js
node --check .\js\navigation-jaillot.js
node --check .\js\carte-mobile.js
node .\tools\audit-text-integrity.js
git status --short
```

Outils à employer selon l’action, pas tous systématiquement :

| Outil | Usage et précaution |
| --- | --- |
| `tools/verify-fluvial-index.py` | Entrée de contrôle courante, connaît la chaîne jusqu’au masque 61 et sélectionne le dernier vérificateur indépendant. |
| `tools/test-fluvial-index-migration.js` | Chaîne exhaustive de migration/intégration et tests réels d’édition/création/renommage Zone Editor. |
| `tools/export-fluvial-review-current.js` | Réexport du diagnostic depuis les JS natifs, préalable à un audit pertinent. |
| `tools/audit-fluvial-ocean.py` | Audit courant en lecture des sources ; régénère ses rapports. Après changement pertinent, pas pour relire l’historique. |
| `tools/summarize-ocean-reconciliation.py` | Distingue diagnostics bruts et qualifications utilisateur ; état courant écrit dans Masque-61. |
| `tools/triage-ocean-mask.py --lot61` | Mesures du masque après vérification des empreintes ; analyse61. |
| `tools/render-ocean-mask-triage.py --lot61` | Images de diagnostic du masque, contours et débords ; quatorze détails et planche. |
| `tools/render-fluvial-review.py --lot59` | Exemple récent de contrôle fluvial complet (Jaillot, grille, noms, terminaux, courants), distinct du rendu de masque. |
| `tools/generate-fleuves-current.js` | Régénération du dérivé léger, précautions en section 9. |

Les intégrateurs `integrate-*`, `sync-ocean-mask-*` et certains préparateurs sont ponctuels, avec garde anti-rejeu. **Ne pas les rejouer sur le natif pour restaurer un état ancien.** Les vérificateurs de lots isolés peuvent être attachés à leur instantané et à des exports déplacés/retirés ; utiliser l’entrée courante et les archives nécessaires, sans invalider une modification ultérieure légitime.

Pour tout export complet : archive avant changement, comparaison exhaustive de toutes les cellules/registres, détection des régressions hors périmètre, conservation des valeurs utilisateur, suppression uniquement des vides stricts non référencés, nettoyage des seuls ancrages obsolètes démontrés. Préserver les sources de corrections et ne reporter au principal que les géométries autorisées.

Les PNG doivent être ouverts/inspectés, avec détails lisibles. Les vues de masque ne remplacent pas un contrôle des courants ; les anciennes revues non intégrées restent historiques. Le prochain numéro après 61 est62, à vérifier libre et à prendre en charge explicitement dans le renderer si nécessaire ; aucun lot 62 réservé ou préparé.

## 11. Documents, archives et état Git

- La reprise 87 conserve genèse et lots 01–35 ; celle-ci consolide toute la trajectoire puis conserve ci-dessous le journal détaillé36–61.
- `Prompts/RELAIS-RECONCILIATION-OCEAN-APRES-CHARLESTON.md` décrit historiquement le lot 35 ; un avertissement le renvoie désormais vers cette synthèse. Ne pas prendre1607 courants/44 déclarations de cet ancien relais comme état courant.
- Rapports/archives dans D/Audit-OCEAN, contrôles fluviaux dans D/Controles, vues récentes de masque dans D/Audit-OCEAN/Masque-61. Empreintes et archives `.json.gz` permettent de revoir les preuves sans relancer les anciens scripts.
- `REPRISE_88.md` est le fichier de reprise de cette session et reste non suivi dans l’état Git observé. Le conserver et l’inclure dans un futur versionnement autorisé avec les outils/documents utiles ; ne pas le déplacer hors dépôt comme seule copie.
- Dépôt non propre : modifications historiques conservées, nombreux scripts nouveaux et un cache Python non suivi. Aucun tri, suppression, commit ou déploiement pour clore cette session. Examiner les fichiers à inclure dans un futur commit, notamment les caches, sans détruire le travail utilisateur.
- UTF-8 sans BOM, fins de ligne LF. Derniers contrôles texte sans erreur ; seul avertissement historique `tools/fluvial-research/staging/_master_table.txt` sans saut final. `git diff --check` sans erreur. Vérifications de sources de clôture en lecture seule ; aucun audit historique ou nouveau calcul de routes lancé pour produire cette synthèse.

## 12. Prochaines actions, sans rouvrir les acquis

1. Lire l’état61 et protéger les fichiers non commités ; rafraîchir le dérivé léger de façon contrôlée si cette tâche est reprise.
2. Si poursuite du masque : traiter les prochains secteurs précis du tableau/CSV61, ou obtenir les confirmations de qualification des résidus. Conserver les quatre exclusions, ne pas déplacer les tracés pour faire disparaître les indicateurs.
3. Développement du pilote (choix du 19 décembre 2026) : suivre l’ordre de la section 8 — moteur OCEAN unique, corpus de routes témoins, puis graphe fluvial à rails avec topologie OCEAN et surfaces en navigation classique. Ne pas annoncer ce comportement comme déjà livré.
4. Toute publication/commit relève d’une étape ultérieure autorisée ; cette session s’arrête avec sources, preuves et reprises conservées localement.

<!-- FIN-SYNTHESE-GENERALE-RESEAU-FLUVIAL -->

---

## Journal détaillé de cette session — historique des lots 36 à61

**Les sections ci-dessous sont conservées comme historique chronologique. Les compteurs et attentes intermédiaires y sont liés à leur étape ; la synthèse générale ci-dessus décrit l’état final et prévaut pour la reprise.**


18 décembre 2026. Relais après Charleston et dernières sections de REPRISE_87 lus ; AGENTS.md respecté, git status --short vérifié. Dépôt déjà modifié par les lots précédents, changements préservés.

Secteur proposé, pas encore choisi : Balsas / Balsas A / Zacatula. Audit existant exploité sans relance globale ; ses cinq empreintes sources correspondent exactement aux fichiers courants. État intégré inchangé : 213 cours, 167 familles, 1607 courants, 44 déclarations SVG valides.

Rapport : Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/PROPOSITION-LOT-36.md. Il détaille neuf cellules candidates Balsas → Balsas A, trois Balsas → Zacatula, deux cellules sans tracé (57_7, 61_9), les cellules partagées 61_10/62_11 et les politiques terminales. Terminaux vérifiés par inclusion géométrique : Balsas A 62_10, Balsas et Zacatula 62_11. Aucun courant créé, transféré ou recalculé.

Numéro 36 libre au démarrage : controle-lot-36.png et controle-lot-36-detail.png créés avec le renderer existant via une entrée --lot36 et le module render_balsas_proposal.py. Deux PNG ouverts et inspectés : fond Jaillot, grille, masque, axes verts, légende B/A/Z, terminaux et courants hérités avec valeurs lisibles. Ces images présentent une proposition, pas une réconciliation intégrée.

Aucune modification des sources runtime, SVG principal, métadonnées, fond, masque, exports et corrections utilisateur. Charleston et Tabasco clos, identifiants harmonisés inchangés. Avant toute future intégration d’export complet, comparer toutes les cellules et protéger les valeurs hors secteur. Navigation surfacique toujours à implémenter dans l’import et le routage, chantier distinct. Aucun commit ni déploiement.

## Révision utilisateur intégrée ensuite — lot 36

Instruction utilisateur : nouvelle baie de Zacatula, Balsas A renommé Balsas B, Zacatula rejoint Atoyac ; révisions des axes et du masque à intégrer. SVG corrections du 18 décembre 07:06 lu sans modification. Quatre géométries d reprises exactement (Atoyac, Balsas, Balsas B, Zacatula), nouvelle surface zacatula-harbor--surface exacte. Métadonnées antérieures préservées, label [A] corrigé en [B], nouveau courseId balsas-b/branche b dans la famille balsas. Baie : courseId et famille zacatula-harbor, nom Baie de Zacatula. Alias historique balsas-a → balsas-b, destinations des correspondances actualisées, archives d’harmonisation intactes.

Trois fins d’axe vers baie utilisable (Balsas, Balsas B, Atoyac), fin Zacatula vers Atoyac. Écarts respectifs ~0,010626 / 0,032000 / 0,012181 / 0,098333 px ; quatre déclarations projetées avec tolérance locale 0,5 px, aucune forme déplacée. 48 déclarations SVG valides. Aucune connexion par partage de cellule, aucun point unique de navigation surfacique.

Masque ZONES_OCEAN_BOUNDS utilisateur non réécrit et synchronisé exactement dans le SVG. Surprise documentée : delta utilisateur situé à Charleston (x=4304–4539, y=389–575), pas dans le Pacifique, qui reste inchangé. Les copies d’analyse utilisent make_valid pour la topologie historique ; aucun contour écrit n’est réparé ou simplifié. L’export comporte aussi un dessin Charleston différent du principal (~0,85 px), non importé : rognage lot 35 préservé. Fond et repères inchangés octet pour octet, tous les objets hors secteur préservés.

Registre et index léger : 214 cours, 168 familles, 235 objets dont 26 surfaces ; 1607 courants inchangés, zéro transitoire. Toutes les cellules, natures, vitesses/directions, anciennes embouchures et connexions runtime conservées exactement. La baie utilisable traverse 62_10/62_11/63_10, sans courant propre ; cellules et politiques terminales à réconcilier ensuite. La première proposition de cette reprise est désormais historique et ne doit pas servir à imposer des débouchés directs en mer.

Outils : integrate-zacatula-36.py (garde anti-rejeu), verify-zacatula-36.py, renderer --lot36 actualisé. Preuves/archives : Audit-OCEAN/Revision-Zacatula-36/avant-revision.json.gz, revision-36.json, verification-36.json et REVISION-ZACATULA.md. Deux PNG lot 36 actualisés, ouverts et inspectés après correction des étiquettes. Audit courant et tables régénérés après les modifications pertinentes.

Contrôles réussis : vérification indépendante des géométries utilisateur, masque ordonné exact, métadonnées et objets protégés ; verify-fluvial-index.py adapté à la nouvelle étape sans supprimer la chaîne historique ; tests réels Zone Editor (balsas-b/baie sélectionnables, conservés après sauvegarde, balsas-a absent des choix). Syntaxe des trois JS cartographiques et des données vérifiée. Audit texte sans erreur (avertissement antérieur _master_table.txt), git diff --check sans erreur. Suivi Claude mis à jour localement ; aucun envoi, commit ni déploiement. Navigation surfacique toujours à implémenter dans l’import/routage, distincte de cette révision.

## Revue de l’export Balsas — lot 37, sans intégration

Export utilisateur ocean-hex-grid→Balsas.js du 18 décembre 07:48 comparé intégralement à l’état après lot 36. 31 cellules modifiées, 14744 cellules conservées, 214 cours/168 familles, 1612 courants proposés contre 1607 intégrés. Aucune différence de cellule ou registre hors secteur, aucune référence inconnue ni doublon courseId. Pas d’import, aucune modification de l’export ou des sources runtime/SVG/masque.

Deux corrections certaines : Balsas B n’a pas sa junction vers zacatula-harbor en 62_10 et garde terminalPolicy unresolved ; ajouter la relation dans 62_10 et politique junction. En 53_10, natureNav=fluviale a disparu sans remplacement par naturesNav : malgré domain=fluvial et le courant Balsas conservé, la navigation considère cette cellule hauturière par défaut. Restaurer sa nature fluviale.

Deux écarts de bord hérités : Balsas B attribué en 57_7 (axe à 0,374 px) et 61_9 (1,670 px), sans intersection stricte ; à confirmer comme approximations ou retirer, pas de déformation de l’axe ni de suppression automatique. Quinze courants Balsas/Atoyac conservent mouthCellKey=62_10 devenu obsolète avec leurs politiques junction ; nettoyage technique à prévoir, sans valeurs physiques recalculées.

Couverture complète des quatre axes et de la baie sur 62_10/62_11/63_10 ; trois connexions utilisateur ajoutées conformes (Zacatula → Atoyac, Atoyac → baie, Balsas → baie en 62_11). Débouché baie en 63_10 et sea/single cohérents. Aucun écart axial moyen >90°. Atoyac en 62_11 à 165° correspond à la tangente finale ~164,74°, malgré moyenne locale ~107° : aucune correction de direction préconisée. Passage 62_10/62_11 à fluviale seule documenté, pas classé erreur certaine.

Outil review-balsas-export.py via render-fluvial-review.py --lot37, module Balsas réutilisé avec export en mémoire. Rapports Audit-OCEAN/Revue-export-Balsas/REVUE-BALSAS.md et revue-export.json ; controle-lot-37.png et détail créés, ouverts/inspectés, PNG lot 36 préservés. Empreintes avant/après des cinq sources identiques, syntaxe export valide. Pas de relance d’audit historique. Même reprise 88 mise à jour ; aucune nouvelle reprise, aucun commit ou déploiement. Navigation surfacique distincte.

## Intégration finale et clôture Balsas — lot 38

Utilisateur : omissions corrigées dans ocean-hex-grid→Balsas.js, courant Balsas B 57_7 confirmé, tout courant 61_9 retiré et suppression de la cellule autorisée, nettoyage des mouthCellKey=62_10 résiduels confié à Codex. Nouvel export vérifié exhaustivement : 31 cellules différant de la grille après lot 36, aucun écart hors secteur. Nature fluviale 53_10 rétablie, Balsas B politique junction et relation vers zacatula-harbor en 62_10 présentes.

Le nouvel export contient aussi quatre directions affinées sur trois cellules : Balsas B 60_10 à 60° (ancien 90°), Balsas 60_11 à 110° (ancien 120°), Balsas 61_10 à 79,9° (ancien 90°), Balsas B 61_10 à 90° (ancien 45°). Valeurs/composantes utilisateur intégrées exactement, vitesses inchangées. Toutes les valeurs physiques, natures et domaines de l’export sont conservés sans recalcul.

Exceptions autorisées à l’export : 61_9, laissée vide par l’éditeur, supprimée complètement de la grille native ; quatorze ancrages mouthCellKey=62_10 Balsas/Atoyac encore présents retirés (le quinzième de la revue avait déjà disparu dans l’édition utilisateur de 60_11) ; statut cellReconciliation=valide-utilisateur-2026-12-18 ajouté aux cinq identités sectorielles. Aucune autre différence technique. 57_7 conservé exactement et accepté malgré l’écart strict de 0,374 px, diagnostic non masqué et sans redessin.

État final : 14743 cellules, 214 cours, 168 familles, 235 objets (209 axes/26 surfaces), 1611 courants, zéro transitoire, 48 déclarations SVG valides. Quatre junctions utilisateur intégrées ; seul débouché mer du secteur = baie en 63_10, sea/single. Couvertures des quatre axes et de la baie complètes ; seul écart d’affectation du secteur = précision 57_7 confirmée. Secteur clos au niveau de la réconciliation des cellules. Aucun SVG, fond, masque ou source utilisateur modifié à cette étape ; autres secteurs intégralement préservés.

Outils integrate-balsas-38.py (anti-rejeu), verify-integration-balsas-38.py ; preuves Audit-OCEAN/Integration-Balsas-38/avant-integration.json.gz, integration-38.json, verification-38.json et INTEGRATION-BALSAS.md. Comparaison exhaustive indépendante à l’export archivé avec les seules exceptions autorisées, vérifications 61_9 sans référence et 57_7 exact. Chaîne de l’index/tests adaptée au lot 38 ; vérification historique lot 36 effectuée contre son instantané avant lot 38, assertions conservées.

Index léger, diagnostic, audit courant et tables régénérés après changements. Renderer --lot38 : controle-lot-38.png et détail ouverts/inspectés, 57_7 entourée en vert, 61_9 absente, courants et nouvelles directions lisibles. PNG des lots 36/37 inchangés. Vérificateurs indépendants, index et vrais tests formulaire/sauvegarde Zone Editor réussis ; syntaxe des trois JS cartographiques et des données contrôlée. Audit texte sans erreur (avertissement antérieur _master_table.txt), git diff --check sans erreur. Suivi Claude local actualisé ; aucun envoi, commit ni déploiement. Navigation surfacique reste à implémenter dans l’import/routage, chantier distinct.

## Proposition du prochain secteur, après lot 38

Demande utilisateur : consulter l’audit courant et proposer un secteur cohérent avec conflits précis, sans secteur préalablement imposé. Audit existant exploité, cinq empreintes sources conformes, aucun audit global/historique relancé. État Git vérifié, changements antérieurs préservés.

Secteur proposé : Marateka / Copanama / Saramacca, avec Marateka B et D (cinq axes, cinq identités, trois familles). Document détaillé Audit-OCEAN/PROPOSITION-SECTEUR-MARATEKA.md : cellules précises, terminaux et connexions à traiter. Marateka : sept affectations sans son tracé, courant manquant en 106_162 ; Copanama : cinq affectations sans son tracé, courants manquants en 107_163/109_163/110_164 ; Saramacca : sept cellules traversées sans courant propre. B et D n’ont pas d’écart de couverture ; leurs relations héritées nécessitent une correction.

Terminaux vérifiés localement : Marateka 106_162, Copanama 106_164, Saramacca 106_165. Marateka a deux embouchures héritées à corriger (106_164 et 107_162) ; Saramacca reste unresolved sans embouchure. Chaîne SVG validée à répercuter : Copanama → D (fork en 110_164) → B (junction en 110_163) → Marateka (108_162). Retirer la fausse junction D → principal en 110_164 ; remplacer l’ancien fork B → D en 110_163. C’est la dernière connexion sans contact du bilan global. Ne pas rouvrir les arbitrages de sens ni redessiner les raccords locaux déjà validés.

Suriname partage 108_165/110_165 : ses courants doivent être préservés. Aucun transfert de vitesse/direction ni correction de cellule effectué. Proposition seulement, pas de nouveau numéro de lot réservé et pas de PNG de secteur généré avant choix. Les grands ensembles Orénoque/Mississippi restent pour des étapes ultérieures. État intégré inchangé au lot 38 ; navigation surfacique distincte.

## Lot 39 — Marateka 107_162, Copanama B et première revue d’export

Utilisateur valide le secteur, demande Marateka main terminé dans 107_162 (106_162 sans courant), coupe du débordement et renommage Marateka D en Copanama B ; première version ocean-hex-grid→Marateka.js inclut Marrawini B. Géométrie et identité appliquées ; export physique revu sans intégration.

Marateka : 2,445402260 px retirés exclusivement sur son dernier segment cubique (19), en suivant la courbe exacte, marge longitudinale intérieure 0,25 px. Dix-neuf segments précédents inchangés, raccord B préservé. Terminal strictement en 107_162, zéro longueur en 106_162, cellule sans courant fluvial conservée. Cible d’embouchure du plan d’audit actualisée à 107_162. Pas de prolongement ni déformation.

Renommage marateka-d--axe/courseId marateka-d → copanama-b--axe/copanama-b, famille copanama, branche b, nom Copanama. Géométrie et connexions locales exactes. Registre, deux courants hérités et relations renommés uniquement sur l’identité, tables de familles/correspondances actualisées, alias de compatibilité, index léger généré. Les relations runtime héritées restent à réconcilier avec l’export définitif. 214 cours, 168 familles, 235 objets, 1611 courants natifs, 48 déclarations SVG valides. Fond, masque et autres objets préservés.

Export première version : 17 cellules modifiées, aucune ajoutée/supprimée, 1614 courants proposés. Ancien marateka-d normalisé en mémoire vers copanama-b pour analyse ; source utilisateur intacte. Couvertures des six axes complètes (après coupe de Marateka), trois raccords du réseau principal corrects. À corriger : Saramacca sans embouchure et unresolved (terminal 106_165, sea/single attendu) ; deux bouches Copanama identiques en 106_164 et sea/multiple (une bouche, sea/single attendu). À confirmer comme bords ou retirer : Saramacca 106_164 (0,584028 px), Copanama 111_164 (0,794793 px). Dix anciens mouthCellKey à nettoyer à l’intégration. Aucune inversion ou divergence axiale moyenne >45° détectée.

Marrawini B : quatre cellules bien couvertes. Junction en 110_167 correcte avec la surface navigable du principal (polygone ∩ masque, distance zéro). Une première mesure à la seule frontière donnait ~2,65 px ; erreur de méthode corrigée et expliquée à l’utilisateur, aucune déformation proposée. Courant principal remplacé par B en 111_167 : corrige l’affectation sans géométrie du principal. Suriname et les autres courants Marrawini préservés. Routage surfacique toujours distinct.

Outils revise-marateka-39.py (anti-rejeu), verify-marateka-39.py, review-marateka-export.py et render_marateka_review.py via renderer --lot39. Preuves/archives dans Audit-OCEAN/Revision-Marateka-39 et Revue-export-Marateka. Quatre PNG lot 39 créés, ouverts/inspectés, détails jonctions/embouchure/surface Marrawini ; anciens PNG conservés. Audit et tables actualisés après modification des sources. Vérifications indépendantes, index et vrais tests Zone Editor réussis ; anciens lots vérifiés contre leurs archives lorsqu’une source utilisateur a été déplacée/actualisée par l’utilisateur. Le backup SVG présent au démarrage39 est conservé exactement (diffère de celui des anciens lots, mise à jour utilisateur).

Journal88 continué, pas de nouvelle reprise. Aucun export physique intégré, aucune valeur de vitesse/direction inventée, aucun commit, déploiement ni envoi automatique. Navigation surfacique toujours à implémenter dans l’import/routage.

## Lot 40 — intégration Marateka/Copanama/Saramacca et Marrawini B

Utilisateur : embouchures corrigées dans l’export, Saramacca déplacé en 107_164 ; Copanama confirmé en 106_164, bouche unique, origine 111_164 et sens sud → nord. Intégration et nettoyage des ancrages obsolètes autorisés, coupe des tracés excédentaires demandée. Explication fournie : « bord » signifie distance axe/hexagone ~0,795 px à la tête Copanama, pas doute sur le sens. Origine 111_164 conservée exactement comme précision utilisateur validée, aucun prolongement du dessin.

Source corrigée présente = ocean-hex-grid→Saramacca.js (ancien fichier Marateka déplacé/renommé par utilisateur). L’export comporte encore Saramacca sea/multiple avec bouches 106_164/106_165 : consigne textuelle 107_164 appliquée en priorité et explicitement signalée. Une seule bouche Saramacca 107_164, sea/single. Copanama bouche unique 106_164/sea/single, Marateka 107_162/sea/single. Ancien marateka-d normalisé copanama-b sans modifier le fichier utilisateur.

Saramacca : 14,448614437 px retirés en suivant la courbe exacte, coupe du segment15 avec marge longitudinale intérieure0,25 px, segment16 excédentaire retiré ; quinze segments précédents inchangés. Nouveau terminal strictement107_164, aucune longueur en106_164/106_165. Deux courants Saramacca hors nouveau terminal retirés ; Copanama106_164 et valeurs côtières/principales préservés ; 106_165 côtière seule. Aucune cellule supprimée. Dix anciens mouthCellKey du secteur nettoyés, aucun recalcul de vitesse/direction.

17 cellules de l’export diffèrent avant application ; 25 cellules natives modifiées au résultat en comptant les nettoyages d’ancrages amont. Comparaison exhaustive hors secteur sans régression ; correction Marrawini principal → B en111_167 conforme au SVG et à l’export. Suriname et autres voisins préservés. Quatre raccords corrects appliqués : Copanama → Copanama B → Marateka B → Marateka ; Marrawini B → principal en110_167. Contact surfacique Marrawini B consolidé dans le SVG : point réel à l’intérieur du polygone ∩ masque, distance0 ; aucune géométrie déplacée, pas de point fixe de routage imposé.

Seules mutations SVG : d et métadonnées terminales Saramacca, nouvelle déclaration Marrawini B. Marateka demeure coupé107_162, 106_162 sans courant fluvial. Autres objets et métadonnées exacts ; fond, masque et repères identiques octet pour octet ; backup, corrections et export utilisateur inchangés. Six cours au statut de réconciliation validée ; famille Copanama B correcte.

État final : 14743 cellules, 214 cours, 168 familles, 235 objets (209 axes/26 surfaces), 1612 courants, zéro transitoire, 49 déclarations SVG valides. Toutes couvertures des six axes renseignées ; seul écart strict sectoriel = Copanama111_164 confirmé. Trois bouches contrôlées dans leurs cellules, quatre contacts cohérents, aucune inversion. Bilan global n’a plus de connexion_sans_contact. Secteur clos au niveau cellules, navigation surfacique toujours à implémenter séparément.

Outils integrate-marateka-40.py (anti-rejeu), verify-integration-marateka-40.py, renderer--lot40. Preuves Audit-OCEAN/Integration-Marateka-40 : avant-integration.json.gz (sources et export accepté exacts), integration-40.json, verification-40.json, revue-export.json et INTEGRATION-MARATEKA.md. Vérification indépendante compare toute la grille à l’export archivé avec les seules exceptions d’identité/décisions textuelles/ancrages/métadonnées dérivées ; coupe exactes et protections vérifiées. Chaîne d’index et tests Zone Editor adaptés au lot40, étapes historiques conservées contre leurs archives. Index léger, diagnostic, audit et tables régénérés une fois après changement.

Cinq PNG lot40 produits, ouverts/inspectés : principal, détail jonctions, Marateka, surface Marrawini, Saramacca. Tests indépendants/index/formulaire-sauvegarde Zone Editor et syntaxe JS réussis. Audit texte sans erreur (avertissement historique _master_table.txt), git diff--check sans erreur. Journal88 et suivi Claude locaux actualisés ; aucune nouvelle reprise, aucun envoi, commit ni déploiement.

## Proposition après lot 40 — Ovarabiche / Caño Bariquen

Demande utilisateur : consulter l’audit courant et proposer le prochain secteur, avec conflits précis. Audit existant exploité et cinq empreintes sources conformes, état Git vérifié, aucun audit global/historique relancé. Proposition : Ovarabiche et Caño Bariquen, deux axes/identités/familles déjà enregistrés, secteur compact. Rapport Audit-OCEAN/PROPOSITION-SECTEUR-OVARABICHE.md ; aucun numéro de lot réservé, aucune correction ni PNG nouveau avant choix du secteur.

Ovarabiche : 14 cellules attribuées pour10 traversées, quatre sans son axe ; Caño : zéro courant pour cinq cellules traversées. Trois candidates à réattribuer Ovarabiche → Caño : 95_143,95_144,96_143. Deux cellules partagées par les axes, actuellement Ovarabiche seul :96_144,97_142 ; courants Caño distincts à examiner, pas de duplication automatique. 96_142 sans aucun axe : distances Ovarabiche7,41 px/Caño2,06 px, retrait ou justification à examiner sans redessin.

Bouches déjà validées et vérifiées localement : Ovarabiche96_145 exclusivement, Caño95_144 exclusivement. Ancienne bouche Ovarabiche95_144 à réaffecter au Caño, sea/multiple Ovarabiche à revoir et unresolved Caño à compléter en sea/single. C’est la dernière embouchure_registre_a_reaffecter du bilan. Départ Caño dans97_142 sur Ovarabiche, contact local échantillonné ; formalisation du fork Ovarabiche → Caño à contrôler sur courbe exacte. Pas de connexion du seul partage96_144. Treize anciens mouthCellKey95_144 à nettoyer selon les réattributions retenues.

Diagnostic Ovarabiche hors masque111,496 px conservé comme indice, sans coupe ni déplacement proposé. Aucun transfert de vitesse/direction ni modification d’identité. État intégré reste lot40 :1612 courants,214 cours,168 familles,49 déclarations SVG valides. Documents seulement actualisés ; navigation surfacique distincte.

## Lot 41 — première revue Ovarabiche/Caño Bariquen et masque utilisateur

Utilisateur valide le secteur, fournit ocean-hex-grid→Ovarabiche.js première version et indique une retouche ZONES_OCEAN_BOUNDS à synchroniser. Export revu sans intégration physique ; masque intégré au SVG principal. État Git vérifié, modifications antérieures préservées.

Six cellules modifiées : 95_143,95_144,96_142,96_143,96_144,97_142 ; aucune ajoutée/supprimée, pas de régression de cellule ou registre hors secteur, pas de référence inconnue/doublon. 1613 courants proposés contre1612 natifs. Affectations exactes : Ovarabiche10 cellules traversées/attribuées, Caño5. Bouches uniques Ovarabiche96_145 et Caño95_144, sea/single, terminaux vérifiés dans leurs hexagones. 96_142 ancien courant retiré correctement, cellule reste fluviale sans courant nominatif ; recouvrement masque ~0,9343 px², aucune suppression imposée.

Seule omission de connexion : fork Ovarabiche → cano-bariquen en97_142 (deux ancrages dans97_142). Contact exact au départ Caño (7067,2 ;4183,7), segment24/t0 d’Ovarabiche, écart0. Aucune connexion OCEAN ou déclaration SVG ajoutée à cette revue. Ne pas déduire un second raccord du partage96_144. Neuf anciens mouthCellKey95_144 encore sur Ovarabiche à nettoyer à l’intégration ; pas de valeur physique inventée. Aucune divergence axiale moyenne >45°.

Masque utilisateur inchangé dans zones-data.js, synchronisé point par point au SVG : seul contour Atlantique révisé, delta local x7070–7201/y4098–4198, aire de différence symétrique322,428571429 px². Pacifique conservé exactement ; aucune simplification ni réparation à l’écriture (make_valid limité aux copies d’analyse). Fond, réseau entier avec métadonnées et repères identiques octet pour octet, autres attributs SVG conservés. Sources corrections, backup et export utilisateur intactes. Pas de régénération globale de l’ancien asset natif. Grille native : seule fluvialIdentityMigration.svgSha256 actualisée, toutes les données physiques et identités/bouches/relations inchangées.

Outils sync-ovarabiche-mask-41.py (anti-rejeu), verify-ovarabiche-mask-41.py, review-ovarabiche-export.py et render_ovarabiche_review.py via renderer--lot41. Preuves Audit-OCEAN/Revue-export-Ovarabiche-41 : avant-synchronisation.json.gz (sources exactes et export), masque-41.json, verification-41.json, revue-export.json et REVUE-OVARABICHE.md. Trois PNG lot41 créés, ouverts/inspectés : principal, raccord, embouchures ; étiquette raccord déplacée pour préserver la lisibilité des courants. Anciens PNG préservés.

Index léger/identités et diagnostic/audit/tables régénérés après synchronisation. Chaîne d’index conservée, vérificateurs historiques adaptés aux archives pour le changement légitime de masque ; vérification indépendante41 et vrais tests Zone Editor réussis, syntaxe JS données/export vérifiée. Audit texte sans erreur (avertissement historique _master_table.txt), git diff--check sans erreur. État physique natif1612 courants/214 cours/168 familles/49 déclarations SVG valides. Export courant non intégré en attente du fork. Journal88 et suivi Claude locaux actualisés, aucune nouvelle reprise, aucun envoi/commit/déploiement. Navigation surfacique reste distincte et à implémenter.

## Lot 42 — clôture Ovarabiche/Caño et décompte des conflits restants

Utilisateur ajoute le fork97_142 et autorise intégration/cleaningmouthCellKey, demande combien de conflits restent. Export vérifié : aucune différence de cellule depuis revue41, seule connexion attendue ajoutée, aucune régression hors secteur. Intégration exacte des valeurs physiques ; neuf anciens mouthCellKey95_144 retirés d’Ovarabiche, métadonnées SVG/statut validé dérivés pour les deux cours et empreinte SVG actualisée. Aucun autre écart à l’export accepté.

Fork Ovarabiche → Caño en97_142 intégré. Déclaration locale de départ Caño ajoutée au SVG : point (7067,2 ;4183,7), segment24/t0 d’Ovarabiche, écart0. Aucune géométrie, fond ou masque modifié ; sources corrections/backup/export intactes. Bouches uniques96_145/95_144 et sea/single exactes. Couverture complète10+5 cellules, aucun écart d’affectation pour ces cours. 96_142 conservée fluviale sans courant nominatif selon export ; pas de suppression imposée.

État final :14743 cellules,214 cours,168 familles,235 objets,1613 courants, zéro transitoire,50 déclarations SVG valides. Secteur clos. 13 cellules natives modifiées en comptant nettoyages amont (six cellules de l’export et neuf champs résiduels dont deux recouvrent ces cellules). Vérification exhaustive indépendante à l’export archivé, protections et contact exact contrôlés. Chaîne d’index/migration conservée et adaptée au lot42, tests réels Zone Editor réussis. Index léger, diagnostic, audit et tables actualisés après modification.

Audit actualisé455 entrées brutes :136 affectations sans géométrie,78 couvertures sans courant,105 cellules fluviales sans trace,2 sans courant nominatif,112 axes hors masque,22 géométries hors toute cellule. Aucune embouchure en conflit/connexion sans contact signalée. Pour les affectations à examiner :214 associations brutes moins trois précisions acceptées (Balsas B57_7, Candelaria67_42, Copanama111_164) = **211 écarts non encore validés**, dont133 affectations sans géométrie et78 couvertures sans courant. Ces écarts portent sur90 cours/bras et196 cellules distinctes. Les105 cellules sans trace se recouvrent avec102 cellules de ces écarts plus trois cas déjà connus (57_7 et cellules sans courant8_88/96_142). Ne pas sommer les catégories en arbitrages indépendants ; les diagnostics géométriques hors masque/grille ne commandent pas automatiquement des corrections.

Outils integrate-ovarabiche-42.py (anti-rejeu), verify-integration-ovarabiche-42.py, renderer--lot42 et summarize-ocean-reconciliation.py (décompte depuis audit existant avec empreintes, sans relance). Preuves Audit-OCEAN/Integration-Ovarabiche-42 :avant-integration.json.gz, integration-42.json, verification-42.json, revue-export.json, bilan-restant.json et INTEGRATION-OVARABICHE.md. Trois PNG lot42 ouverts/inspectés, historiques préservés. Syntaxe JS cartographique/données valide, audit texte sans erreur (avertissement antérieur _master_table.txt), git diff--check sans erreur. Journal88 et suivi Claude locaux continués, aucune nouvelle reprise. Aucun envoi, commit ni déploiement ; navigation surfacique toujours distincte et à implémenter.

## Proposition après lot 42 — secteur Orénoque élargi

Utilisateur demande le prochain secteur et souhaite traiter davantage de cours à la fois. Audit courant exploité et cinq empreintes sources conformes, état Git vérifié ; aucun audit global/historique relancé. Proposition : Orénoque principal/B/C/D et delta/affluents directs, Bariquicometo/B/C–Capuri, Caslipa, Varacoyari, Caturi Voari, Zuata, Coyrama/B, Maritere, Amachara, Corobana, Sebarrima, Maryowapaneko/B, Europa, Uracoa, San Juan (Monagas), Amacuro. Total24 identités/17 familles/28 objets (25 axes,3 surfaces) ;59 écarts d’affectation sur54 cellules, dont27 sans géométrie et32 couvertures sans courant, soit~28 % des211 restants. Vingt identités ont des écarts, quatre autres sont incluses pour contrôle d’interface sans conflit de couverture.

Rapport Audit-OCEAN/PROPOSITION-SECTEUR-ORENOQUE-ELARGI.md et preuve proposition-orenoque-elargi.json : liste complète des59 écarts, périmètre et frontières, ancrages à vérifier. Principaux blocs : Orénoque21 écarts (principal19+B1+C1), Europa/Uracoa13, Maryowapaneko/B5, Bariquicometo/B/C7 et Capuri2, autres affluents/lac11. Ne pas imposer des courants pour tous les petits recouvrements surfaciques ni déplacer les axes pour résoudre la grille.

Terminaux vérifiés localement : Orénoque B102_147 (ancrage actuel102_146), Corobana102_152 (actuel101_151), Varacoyari aval103_144 (actuel104_145), Bariquicometo113_143 (deux ancrages hérités114_143/113_142 même événement), Maryowapaneko101_150 (source actuelle102_150, deux cibles d’un même événement101_149/101_150). Contrôler chaque interface avant recalage, ne pas qualifier aveuglément les événements multi-ancrages de doublons. Conserver les déclarations locales et sens déjà validés (notamment Bariquicometo → Orénoque gap0,845 px/limite1 px).

Uracoa sans courant couvre sept cellules dont cinq anciennes affectations Europa erronées ; terminal101_144 à qualifier, pas de cible de connexion inventée. Maryowapaneko B et Coyrama B également sans courant et unresolved. Plusieurs têtes sont hors cellules natives : à qualifier sans création automatique ni coupe. Surfaces Orénoque/Caslipa/Varacoyari à traiter selon polygones ∩ masque et interfaces navigables, routage surfacique toujours distinct. Pato/Buria se raccordent à Bariquicometo : contrôle des contacts frontières, pas de réconciliation de leurs cours amont à ce lot.

Proposition seulement, aucun numéro réservé et aucun PNG généré avant choix. Prévoir ensuite un contrôle principal avec détails sectoriels pour cette échelle, un seul export complet comparé exhaustivement avant intégration. État intégré reste lot42 :1613 courants,214 cours,168 familles,50 déclarations SVG valides. Aucune valeur physique, géométrie ou métadonnée modifiée ; journal88 continué et bilan relié à la proposition.

## Lot 43 — surfaces de largeur Orénoque et alias modernes

Ajout ciblé au SVG principal de trois surfaces utilisateur : orenoque--surface-amont, orenoque--surface-aval et bariquicometo--surface. Les axes et la surface de delta existante sont conservés. Les surfaces partagent le courseId du cours ; leur couverture utile est le polygone intersecté avec le masque navigable. Le masque seul ne suffit pas à attribuer un cours. La polyline amont est fermée comme polygone entre ses extrémités distantes de 0,7 px, sans déplacer ses 86 points ; les points des trois objets sont repris exactement.

Les six cellules 100_149, 103_146, 104_145, 108_144, 111_142 et 114_143 ont désormais une couverture Orénoque justifiée. Aires utiles respectives : 51,139 ; 55,969 ; 128,093 ; 37,004 ; 71,937 ; 212,723 px². Bariquicometo couvre également 113_142 (43,366 px²). Deux petits recouvrements supplémentaires Orénoque apparaissent en 101_146 et 102_150 (~5,8 px² chacun) : indices à examiner, aucun courant créé automatiquement. Les 0,743 px² de surface aval hors cellules natives sont conservés.

Alias modernes ajoutés dans le SVG, le registre et les données dérivées : Ovarabiche → Caño Guariquén ; Europa River → Caño Manamo. Noms historiques et identités conservés. Aucun export complet ni changement de valeur physique intégré : 1613 courants, 214 cours, 168 familles et 50 déclarations SVG valides. Réseau : 238 objets, dont 209 axes et 29 surfaces. Fond incorporé, masque, repères, anciens objets et sources utilisateur protégés ; vérification indépendante des points et comparaison exhaustive de la grille.

Audit courant : 448 entrées brutes ; 129 affectations sans géométrie, 80 couvertures sans courant, 102 cellules sans trace, 2 sans courant nominatif, 112 axes partiellement hors masque et 23 géométries hors cellules. Les écarts d’affectation non validés passent de 211 à 206 après retrait des trois précisions historiques acceptées. Ce chiffre est un diagnostic courant, pas la clôture du secteur Orénoque ; la proposition des 59 écarts reste une photographie avant surfaces.

Preuves : avant-revision.json.gz, revision-43.json et verification-43.json dans Audit-OCEAN/Revision-Orenoque-43. Outils integrate-orenoque-surfaces-43.py, verify-orenoque-surfaces-43.py et render-orenoque-surfaces-43.py via render-fluvial-review.py --lot43. Contrôle principal controle-lot-43.png et trois détails amont/aval/Bariquicometo générés, ouverts et inspectés. Les suivis historiques utilisent leurs archives ; les protections utilisateur prennent en compte la nouvelle révision légitime du SVG corrections.

Vérifications indépendantes, index, migration et sauvegarde Zone Editor réussies ; syntaxe JS cartographique et données valide. Audit texte sans erreur (avertissement antérieur _master_table.txt) et git diff --check sans erreur. Aucune nouvelle reprise, aucun envoi, commit ni déploiement. Navigation surfacique dans l’import et le routage toujours à implémenter séparément.

## Lot 44 — revue export Orénoque élargi, sans intégration

Export réel ocean-hex-grid→Orenoque.js.js vérifié sur24 cellules/1613 courants, aucun courant ni registre hors secteur modifié. Attention au changement de repère du SVG corrections (8192 contre8500, fond redimensionné et centré) : revue normalisée ; retouches locales certaines Bariquicometo C et San Juan, autres petits écarts dans la quantification de réexport. Source utilisateur, SVG principal, masque et données natives inchangés.

Cinq coupes exactes préparées dans la revue : Bariquicometo, Bariquicometo C, Orénoque B, Varacoyari aval, Maryowapaneko. Limites terminales très courtes conservées avant surfaces :102_147/Orénoque B0,166 px et101_149/Maryowapaneko0,681 px. Exceptions textuelles utilisateur respectées (Bari110_132/113_142,Capuri110_141/111_140,Coyrama102_149,Mary104_150).

À préciser : Uracoa102_142 sans axe (~0,98 px), raccord Uracoa→Europa export101_143 contre terminal101_144 sans courant Uracoa ; direction Bari112_134 (0° contre~70,3° axial/35,24 px), signal secondaire108_133 (120° contre~59,6°/2,34 px). Sept bouches cohérentes y compris quatre Orénoque par surface. Interfaces Bari/Orénoque et Caslipa contrôlées ;109 anciens mouthCellKey dont101 inappropriés à nettoyer à l’intégration. Aucun courant inventé, export non intégré.

Rapport Audit-OCEAN/Revue-export-Orenoque-44/REVUE-ORENOQUE.md, preuves JSON et archive exacte sources-revue.json.gz. Contrôle44 et six détails générés et inspectés ; principal agrandi ensuite. Outils review-orenoque-44.py et renderer --lot44. État intégré demeure43 ; pas d’audit historique relancé, aucune nouvelle reprise, aucun envoi/commit/déploiement. Navigation surfacique distincte.

## Lot 45 — export Orénoque corrigé et SVG corrections-01 vérifiés

Revue sans intégration, principal/natif et sources utilisateur inchangés. Export actuel comparé exhaustivement à l’archive44 : seules trois cellules changent (Uracoa102_142 retiré ; Bari108_133 →90°,112_134 →55°, vitesses conservées et composantes conformes) et raccord Uracoa101_143 →Europa101_144 corrigé. Interface cohérente : terminal0,375 px dans cellule réceptrice, gap axial~0,082 px ; aucune addition de courant imposée. Aucun écart axial moyen>60° restant, aucun courant/registre hors secteur modifié. Export1612 courants ; état intégré demeure43/1613 courants.

Corrections-01 au repère natif8500×5320 sans transform. Cinq formes différentes de la source43 : Bariquicometo, Coyrama, Orénoque amont/aval, San Juan ; aval déjà identique au principal, donc quatre changements effectifs nouveaux. Bari ne déborde plus113_143, Coyrama traverse réellement102_149. San Juan conserve bouche98_145. Source San Juan renommée --axe_1_ à rapprocher du même objet/courseId, sans nouvelle identité. Aucun nouveau changement géométrique hors secteur, surfaces et contours masque identiques à la source43. Ne pas importer le SVG complet : préserver les coupes, métadonnées et fond du principal.

Sept bouches et raccords sectoriels contrôlés ; exceptions textuelles antérieures respectées. Quatre coupes restent préparées/non appliquées : Bari C, Orénoque B, Varacoyari aval, Maryowapaneko. Très courts terminaux de bord102_147/101_149 conservés dans la proposition.99 mouthCellKey inappropriés restent à nettoyer à l’intégration (107 champs présents,8 propres valides). Navigation surfacique distincte.

Rapport Audit-OCEAN/Revue-export-Orenoque-45/REVUE-ORENOQUE.md ; revue-export.json, verification-45.json, geometries-revue.json et archive exacte sources-revue.json.gz. Outils reviewer --lot45, verify-orenoque-review-45.py et renderer --lot45. Contrôle45 et six détails produits et inspectés, dont une planche de vérification. Vérification indépendante et syntaxe JS réussies ; audit texte sans erreur hors avertissement historique, git diff--check sans erreur. Journal88 continué, aucune nouvelle reprise, aucun envoi/commit/déploiement.

## Lot 46 — Orénoque élargi intégré,152 écarts restant à arbitrer

Utilisateur autorise intégration export/corrections-01, quatre coupes et nettoyage ancrages. Application ciblée au même SVG principal harmonisé : formes exactes Bariquicometo, Coyrama, Orénoque amont, San Juan (identifiant canonique conservé), quatre coupes Bézier exactes Bari C/Orénoque B/Varacoyari aval/Maryowapaneko. Orénoque aval déjà identique. Fond incorporé, masque, repères, autres objets et sources utilisateur préservés exactement ; aucune régression physique/registre hors secteur à l’export complet.

99 mouthCellKey obsolètes retirés,8 propres valides conservés. Valeurs physiques de l’export exactes, dont directions Bari et retrait Uracoa102_142 ; cellule reste calme. Raccord Uracoa101_143→Europa101_144 intégré. Seize déclarations SVG locales ajoutées et deux actualisées vers les surfaces ;66 déclarations valides. Les événements multi-ancrages restent conformes à l’export, pas de point fixe de routage surfacique ajouté. Statut validé pour24 cours/bras sectoriels.

État final :14743 cellules,214 cours,168 familles,238 objets (209 axes/29 surfaces),1612 courants,66 déclarations SVG valides. Audit courant407 entrées brutes :176 diagnostics d’affectation (113 sans géométrie/63 sans courant) moins24 cas qualifiés = **152 écarts à arbitrer :106 affectations sans géométrie et46 couvertures sans courant**, sur70 cours/bras et142 cellules distinctes. Moins59 depuis211 après Ovarabiche, moins54 depuis206 après surfaces43. Zéro embouchure en conflit, zéro connexion sans contact/déclaration invalide.

Les24 exclusions sont documentées sans effacer l’audit :7 confirmations de bord (3 historiques +Bari110_132/Capuri110_141/111_140/Mary104_150),3 très courts terminaux de connexion (Orénoque B102_1470,166 px/Mary101_1490,681 px/Uracoa101_1440,375 px),14 recouvrements purement surfaciques de largeur/delta Orénoque dont l’absence de courant reste celle de l’export approuvé. Pas de courant inventé ni de géométrie déformée. Secteur clos au niveau affectations fournies, routage surfacique distinct.

Preuves Audit-OCEAN/Integration-Orenoque-46 :avant-integration.json.gz, integration-46.json, verification-46.json, bilan-restant.json et INTEGRATION-ORENOQUE.md. Outils integrate-orenoque-46.py/verify-integration-orenoque-46.py, décompte --lot46, renderer --lot46. Contrôle46 et six détails ouverts/inspectés (planche complémentaire), historiques conservés. Index/données légères, diagnostic, audit et tables actualisés une fois ; chaîne d’index et tests réels Zone Editor réussis. Syntaxe JS et audit texte valides, avertissement historique seulement, git diff--check sans erreur. Journal88 et suivis locaux actualisés, aucune nouvelle reprise, aucun envoi/commit/déploiement.

## Proposition après lot46 — bassin Madalena élargi

Demande utilisateur de passer au secteur suivant, en maintenant la préférence pour des lots plus larges. Audit existant et bilan152 exploités, cinq empreintes sources + empreinte du bilan conformes ; état Git vérifié et dernier journal88 déterminé numériquement. Aucun audit global/historique relancé, aucune mutation du réseau.

Proposition : Madalena principal/B/C/D/E, Cesar Pompatao principal/B, Santa Martha principal/B, Carare principal/B, San Jorge et Auyamas.13 identités,6 familles,14 objets (13 axes/1 surface),35 écarts d’affectation sur30 cellules (24 sans géométrie/11 sans courant),~23 % des152 restants. Quatre bras sans écart inclus pour contrôle d’interface : Madalena D/E, Santa Martha B, Carare B. Rio Negro exclu car embouchure autonome ; pas de regroupement géographique artificiel.

Priorités : quatre affectations Cesar principal96_109/96_110/96_111/97_109 candidates vers B ; B sans aucun courant sur ses cinq cellules, avec97_108 partagée à examiner distinctement. Contact B→principal terminal97_108 gap~0,04145 px, relation absente et terminalPolicy unresolved ; origine B96_111 hors principal, pas de fork inventé. Auyamas105_109 candidate vers Cesar (Auyamas ne la traverse pas, Cesar sans courant). Ancrage Cesar→Madalena106_102 à rapprocher du terminal réel105_101 ; San Jorge97_98 à rapprocher de97_99. Départ Madalena B95_99 près du principal (~0,331 px), fork à formaliser si validé. Deux bouches cohérentes principal92_100/B91_103 ; delta91_99/91_100 couvert par surface sans courant, pas de flux/bouches automatiques.

Petits écarts de bord à isoler : Madalena93_1000,118 px/B93_1010,162 px/C113_1030,045 px ; Carare116_1110,319 px ; Cesar100_1090,887 px/103_1080,528 px. Cesar95_110 isolée à~119 px ; quatre mauvais principaux sur B à34–122 px.132 mouthCellKey hérités, dont102 ne correspondent pas à une bouche propre du cours ; nettoyage différé après export validé. Valeurs et sens à fournir par utilisateur, géométrie prioritaire.

Rapport Audit-OCEAN/PROPOSITION-SECTEUR-MADALENA-ELARGIE.md et preuve proposition-madalena-elargie.json : liste exhaustive35 écarts, distances locales, terminaux, contacts, bouches, relations et ancrages. Proposition seulement ; pas de numéro réservé ni nouveau PNG avant choix/données. État intégré demeure46 (1612 courants/214 cours/168 familles/66 déclarations SVG valides), navigation surfacique distincte. Journal88 continué, aucune nouvelle reprise, aucun envoi/commit/déploiement.

## Lot47 — première passe Madalena revue, masque synchronisé et cellules natives vides supprimées

Utilisateur fournit ocean-hex-grid→Magdalena.js, signale retouche ZONES_OCEAN_BOUNDS et demande suppression des cellules vides. Masque Atlantique du SVG principal synchronisé exactement avec contours utilisateur (delta x4740–5560/y4572–5030,1637,192429087 px²), Pacifique/réseau/fond/repères et sources utilisateur préservés. Sept cellules natives réellement vides supprimées (103_125,105_128,105_142,109_149,102_142,105_125,101_154), sans nature/courant/référence ; autres cellules calmes/fluviales renseignées préservées. Natif14736 cellules/1612 courants inchangés,214 cours/168 familles/238 objets/66 déclarations valides.

Première passe des valeurs physiques non intégrée :21 cellules utilisateur modifiées,1600 courants proposés, Cesar B correct sur5 cellules avec jonction97_108 ajoutée ; aucun courant/registre hors secteur modifié. Copie préparée Audit-OCEAN/Revue-export-Madalena-47/ocean-hex-grid-Magdalena-nettoye-lot-47.js :20 cellules vides retirées (7 déjà nettoyées natif +13 de la première passe),14723 cellules/1600 courants, autre contenu exact de l’export sauf empreinte SVG dérivée. Fichier utilisateur inchangé.103_108 reste fluviale sans courant/géométrie, à qualifier ; pas une cellule réellement vide selon son contenu.

Onze écarts bruts dans la première passe contre35 à la proposition (6 sans géométrie/5 sans courant, dont2 recouvrements surfaciques delta sans courant imposé). À traiter : Auyamas105_109 candidate vers Cesar ; Cesar105_101 et ancrage hérité106_102 ; San Jorge97_99 et ancrage97_98 ; fork Madalena→B95_99 absent ; petits écarts Madalena93_100/96_100/97_98,B93_101,C113_103. Direction Madalena102_100 export300° contre~235° axial sur36 px à vérifier. Deux embouchures92_100/91_103 cohérentes.

Nouveau masque : cinq axes partiellement hors contour (Carare24,77 px de longueur/Madalena15,85/C19,08/D5,34/Santa Martha B18,63), écarts latéraux maximaux~0,45–1,53 px ; mesures et cellules dans le rapport. Contour utilisateur respecté, pas de déformation des axes ni d’élargissement automatique. Bilan natif reste152 affectations à arbitrer puisque première passe non intégrée ; audit courant régénéré une fois,411 diagnostics bruts dont117 axes hors masque,66 contacts valides.

Preuves Revue-export-Madalena-47 :avant-synchronisation.json.gz, masque-nettoyage-47.json, revue-export.json, verification-47.json, bilan-restant.json, REVUE-MADALENA.md et copie nettoyée. Outils review-madalena-47.py/verify-madalena-mask-47.py et renderer --lot47. Contrôle47 et quatre détails ouverts/inspectés, historiques préservés. Vérification indépendante masque/nettoyage/source réussie, chaîne d’index par archives et vrais tests Zone Editor réussis. Syntaxe JS valide, audit texte sans erreur hors avertissement historique, git diff--check sans erreur. Journal88 continué, aucune nouvelle reprise, aucun envoi/commit/déploiement. Navigation surfacique distincte.

## Lot48 préparé — seconde passe Madalena, intégration en attente du choix de direction102_100

Utilisateur autorise intégration conditionnelle si cohérence, géométries corrections, nouvelle surface grande-de-la-madalena--surface-2, coupes et vides ; suggère retrait calque connexions-a-declarer. Préparation complète et vérification indépendante réalisées, **aucune mutation native appliquée** : direction102_100 demeure300° alors que nouvel axe~234,977° sur35,907 px, signal47 non corrigé. Question asynchrone envoyée pour confirmer300° ou correction de l’export ; réponse requise avant --apply, ne pas inventer direction.

Préparation : trois formes utilisateur (Cesar/Madalena/San Jorge), nouvelle surface valide8851,5 px² entièrement dans masque, points exacts de polyline convertie en polygon (fermeture4,472 px). Quatre coupes exactes sans perte de cellule avec courant : Cesar3,028 px, Carare6,444 px, Santa Martha6,303 px, San Jorge8,987 px. Nouveaux ancrages SVG cohérents avec entrées de surface. Auyamas105_109→Cesar corrigé et103_108 vide dans l’export, fork Madalena→B95_99 ajouté.

21 cellules vides retirées de l’export préparé (7 déjà supprimées du natif47 +14 nouvelles),85 mouthCellKey inappropriés nettoyés. Candidat14722 cellules/1600 courants/214 cours/168 familles/239 objets (209 axes/30 surfaces),71 contacts SVG valides. Petit bord B93_1010,162 px/C113_1030,045 px conservé sans redessin ; aucun courant inventé sur recouvrements de surface. Fond/masque/autres secteurs/sources protégés.

Calque connexions-a-declarer : uniquement quatre repères visuels Dulce sans usage runtime (références historiques seulement), aucune déclaration effective. Suppression préparée avec archive ; métadonnées/axes Dulce et déclarations réelles sur axes préservés. Navigation surfacique toujours distincte.

Preuves Integration-Madalena-48 :svg-prepare.svg, export-prepare.js, preparation-48.json, verification-preparation-48.json, avant-preparation.json.gz et PREPARATION-MADALENA.md. Scripts integrate-madalena-48.py (prépare par défaut ; --apply pour appliquer ; --accept-300 seulement après confirmation explicite) et verify-integration-madalena-48.py. Contrôle48 et quatre détails générés/inspectés, titre PRÉPARATION NON INTÉGRÉE. Réseau courant reste47/1612 courants/14736 cellules/152 écarts globaux. Aucun nouvel audit lancé ni index courant régénéré. Journal88 continué ; vérifications syntaxe/intégrité réussies, avertissement texte historique seulement, aucun envoi/commit/déploiement.

## Lot48 intégré — Madalena clos,117 écarts restant à arbitrer

Utilisateur corrige102_100 à235° dans l’export puis autorise explicitement intégration, coupes, vides et retrait du calque. Seule102_100 diffère de la préparation précédente, signal angulaire levé ; intégration appliquée sans --accept-300. Export utilisateur exact pour valeurs physiques, natures, bouches et connexions, seuls nettoyages et métadonnées dérivées ajoutés. Pas de régression hors secteur.

Trois formes utilisateur Cesar/Madalena/San Jorge intégrées, nouvelle surface grande-de-la-madalena--surface-2 (points exacts, polygon valide8851,5 px² dans masque, fermeture4,472 px). Quatre coupes Bézier exactes aux entrées : Cesar3,028 px, Carare6,444 px, Santa Martha6,303 px, San Jorge8,987 px ; aucune cellule renseignée perdue.21 vides supprimés de l’export dont7 déjà absents du natif47 =14 suppressions natives supplémentaires.85 anciens mouthCellKey inappropriés nettoyés. Fond incorporé, masque, autres objets/métadonnées et sources utilisateur conservés.

Calque connexions-a-declarer et ses quatre cercles visuels Dulce retirés, contenu archivé ; géométries/métadonnées Dulce et déclarations effectives sur les axes préservées. Trois calques restent, réseau trié. Cinq déclarations ajoutées et deux actualisées,71 valides ; aucune connexion inférée du seul partage de cellule, aucun point fixe de routage surfacique introduit.

État final :14722 cellules,1600 courants,214 cours/168 familles,239 objets (209 axes/30 surfaces),71 déclarations SVG valides. Statut de cellules validées pour13 cours/bras Madalena. Bilan courant117 écarts à arbitrer (82 sans géométrie/35 sans courant) sur61 cours/bras et112 cellules, soit35 de moins que152.146 diagnostics bruts d’affectation moins29 qualifications explicites :9 précisions de bord/historiques,3 terminaux,17 recouvrements surfaciques. Cinq nouvelles qualifications Madalena : B93_1010,162 px/C113_1030,045 px et surfaces91_99/91_100/99_98 sans courant de l’export approuvé. Aucun courant inventé. Audit366 entrées brutes, zéro conflit d’embouchure/connexion sans contact/déclaration invalide.

Preuves Integration-Madalena-48 :avant-integration.json.gz, integration-48.json, verification-48.json, bilan-restant.json, INTEGRATION-MADALENA.md. Sources utilisateur protégées, vérification indépendante des valeurs/coupes/attributs/contacts réussie, index/provenance et tests réels Zone Editor réussis. Audit actualisé une fois après changement, pas d’audits historiques relancés. Contrôle48 et quatre détails régénérés en INTÉGRÉ et ouverts/inspectés (planche complémentaire). Syntaxe JS/intégrité texte/diff valides, avertissement texte historique seulement. Journal88 et suivis actualisés, aucune nouvelle reprise, aucun envoi/commit/déploiement. Navigation surfacique toujours distincte et à implémenter.

## Proposition après lot48 — Mississippi élargi

Demande utilisateur : nouveau lot large/cohérent avec conflits précis. Audit existant et bilan117 exploités ; cinq empreintes sources et empreinte du bilan vérifiées, état Git lu, dernier journal88 déterminé numériquement. Aucun audit global/historique relancé, aucune mutation du réseau.

Proposition : Mississippi principal/B, Ochio principal/B, Sablomuere principal/B/C et Ouachita.8 identités,4 familles,9 objets (8 axes/1 surface),34 écarts sur31 cellules (24 sans géométrie/10 sans courant),~29 % du reste. Sablomuere B/Ouachita sans écart inclus pour contrôle des interfaces27_20 ; Brave North exclu car maritime autonome.

Priorités : trois Mississippi principaux8_23/9_21/9_22 candidats vers B ; B sans aucun courant sur5 cellules8_23/8_24/9_21/9_22/10_22, cellules8_24/10_22 partagées. B quitte/rejoint le principal en8_24/10_22, gaps~0,05957/~0,12507 px, deux relations absentes et terminalPolicy B unresolved à qualifier junction. Ochio7 affectations à examiner, dont9_36/9_39 très petits écarts0,064/0,173 px ; ses confluences/fork8_25/10_23/11_30 sont géométriquement cohérents.

Sablomuere principal : ancrage26_20, terminal réel26_21 (3,162 px dans cette cellule sans courant, contact~0,11039 px). C : ancrage26_20, terminal et intersection réelle avec Mississippi27_20 (9,119 px de C sans courant, gap terminal~0,26592 px, petit excédent à examiner). Axe Mississippi absent de26_20. Forks26_19 et27_19 déjà déclarés à conserver/compléter, B et Ouachita rejoignent27_20. Main Mississippi11 autres affectations après3 transferts candidats vers B ; delta30_26/31_25/32_24 sans courant sur surface, pas de flux imposé. Bouches actuelles31_24/30_25 cohérentes, axe finit28_24 dans surface.

Rapport Audit-OCEAN/PROPOSITION-SECTEUR-MISSISSIPPI-ELARGI.md et preuve proposition-mississippi-elargi.json :34 écarts exhaustifs, distances de bord, terminaux, contacts, politiques, bouches et113 anciens mouthCellKey inappropriés. Proposition seulement, pas de numéro réservé ni nouveau PNG. État intégré reste48/1600 courants/14722 cellules/71 déclarations valides et3 calques ; ne pas réintroduire le calque visuel retiré. Navigation surfacique distincte. Journal88 et suivis locaux continués, aucune nouvelle reprise, aucun envoi/commit/déploiement.

## Lot49 préparé — surfaces Mississippi et préaffectations automatiques, natif inchangé

Utilisateur accepte Mississippi élargi, crée mississippi--surface-2 et mississippi-b--surface puis demande si attributions/ID peuvent être automatisés. Deux polygones valides19128/2748 px² entièrement dans masque, points exacts, repère8500×5320 sans transform. Préparation sur copies uniquement, aucune mutation principale/natif ; ne pas réimporter les anciennes coupes Madalena encore présentes dans le SVG utilisateur. Natif reste48/14722 cellules/1600 courants/239 objets/71 déclarations et117 écarts globaux.

Copie ocean-hex-grid-Mississippi-preaffectations-49.js : quatre courseId Mississippi→B proposés en7_23/8_23/9_21/9_22, vecteurs/vitesses/directions inchangés. Trois cas nets avec axe+surface (8_23/9_21/9_22),7_23 surface seule15,932 px² à inspecter particulièrement.113 mouthCellKey obsolètes nettoyés séparément. Aucun courant/cellule créé/supprimé, bouches et relations OCEAN conservées ; références SVG dérivées cohérentes avec copie. Dix anciennes affectations sans axe du principal sont couvertes par nouvelle surface, dont très petits recouvrements7_24/9_24/14_22 à qualifier comme bords, sans changement d’ID imposé.

Six coupes exactes préparées vers la surface principale sans perte d’une cellule renseignée : Ochio4,776 px/Ochio B11,137/Sablomuere9,272/B14,965/C10,400/Ouachita10,331. Sablomuere principal et C finissent alors26_20 : les ancrages actuels26_20 sont cohérents avec surface, déplacer vers26_21/27_20 n’est plus nécessaire contrairement au diagnostic précédent fondé sur axes seuls. Métadonnées de fin révisées dans copie, pas de déformation des tracés.

Surfaces MS/MS-B : frontière commune46,772 px en7_24/8_24/10_22, deux interfaces à formaliser d’après axe B (départ8_24/retour10_22), pas de troisième lien du seul partage7_24. La copie ne crée pas de courant B dans les cellules partagées et ne modifie pas la terminalPolicy unresolved. Après préparation16 diagnostics locaux :10 affectations sans géométrie sur Ochio/Ochio B/Sablomuere et6 absences de courant sur delta/interfaces. Pas de valeur physique inventée ni de routage surfacique implémenté.

Preuves Revue-surfaces-Mississippi-49 :avant-revue.json.gz, revue-49.json, verification-49.json, svg-prepare.svg, copie JS et REVUE-MISSISSIPPI.md. Scripts review-mississippi-surfaces-49.py/verify-mississippi-surfaces-49.py, renderer --lot49. Contrôle49 et quatre détails ouverts/inspectés (planche complémentaire), titre PRÉPARATION NON APPLIQUÉE. Vérification indépendante des valeurs/ID/coupes/surfaces/calques/protections réussie ; aucune source modifiée et aucun audit historique/global relancé. Journal88 et suivis locaux continués, syntaxe/intégrité/diff valides, avertissement texte historique seulement, aucun envoi/commit/déploiement.

## Lot 49 intégré partiellement — Mississippi

Intégration autorisée : deux surfaces utilisateur `mississippi--surface-2` et `mississippi-b--surface`, trois réattributions `8_23`, `9_21`, `9_22` de Mississippi vers Mississippi B, six coupes exactes et nettoyage de 113 `mouthCellKey` obsolètes. Les valeurs physiques des 1600 courants, les cellules, les bouches et les relations OCEAN sont conservées. Aucun courant inventé.

Les axes Ochio, Ochio B, Sablomuere principal/B/C et Ouachita sont tronqués exactement à leur entrée dans la surface principale, sans perte de cellule renseignée. Les ancrages Sablomuere principal et C en `26_20` deviennent cohérents avec la nouvelle surface. Deux anciennes déclarations actualisées et quatre ajoutées : 75 déclarations SVG valides.

`7_23` conserve Mississippi ; les courants de `7_24`, `8_24`, `10_22` restent inchangés pour le prochain export utilisateur. Les relations OCEAN départ B en `8_24` et retour en `10_22`, ainsi que sa politique terminale, restent à traiter. Les autres écarts Ochio/Sablomuere et les diagnostics surfaciques du delta restent ouverts. Le secteur n’est pas clos. La navigation surfacique reste un chantier distinct.

État : 14722 cellules, 1600 courants, 214 cours, 168 familles, 241 objets SVG (209 axes et 32 surfaces). Audit courant : 101 écarts d’affectation à examiner (69 sans géométrie, 32 sans courant), contre 117 avant intégration ; zéro conflit d’embouchure et zéro connexion sans contact. Aucun nouvel écart qualifié artificiellement pour clore le secteur.

Fond incorporé, masque, autres secteurs, métadonnées et sources utilisateur protégés ; seules les géométries autorisées sont intégrées, sans reprise complète du SVG utilisateur contenant d’anciennes données hors secteur. Vérificateur indépendant, index/provenance et tests réels Zone Editor réussis. Contrôle49 et quatre détails régénérés depuis le natif, ouverts et inspectés via planche. Pas d’audits historiques relancés.

Preuves : `avant-integration.json.gz`, `integration-49.json`, `verification-49.json`, `bilan-restant.json`. Base pour poursuivre : `ocean-hex-grid-Mississippi-base-integree-49.js` dans Integration-Mississippi-49. L’ancienne copie de préaffectation proposait aussi `7_23` vers B : elle est historique et ne représente pas l’état approuvé.

## Lot 50 — revue de l’export Mississippi, non intégré

Comparaison exhaustive au natif49 : huit cellules modifiées seulement, aucune différence de métadonnées, bouches, relations, géométries ou autres secteurs. Natif et SVG principal inchangés. Copie nettoyée `Audit-OCEAN/Revue-export-Mississippi-50/export-nettoye.js` : six cellules vides non référencées supprimées, 14716 cellules et 1596 courants ; valeurs de l’export exactement préservées. Source utilisateur intacte. Aucune intégration native à ce stade.

### Vérifications principales

- **7_23 demeure Mississippi principal**, même courant 0,713 nd /120° que dans le natif49. Aucun objet du principal ne la recoupe ; surface B seulement, 15,932 px². L’export ne contient donc pas le traitement annoncé : réattribuer à B si le courant est conservé, ou supprimer ce courant si l’intention est de laisser ce recouvrement sans courant. Aucun choix imposé automatiquement.
- **8_24** : principal conservé 0,713 nd /120°, B ajouté 0,71 nd /179,9° ; les deux identités ont axe et surface dans la cellule. Origine de B dans la surface principale, distance nulle. Courants cohérents avec les branches.
- **10_22** : principal corrigé 0,735 nd /155°, B ajouté 0,73 nd /75° ; les deux identités ont une géométrie. Fin de B dans la surface principale, distance nulle. Retour cohérent.
- Deux **relations OCEAN toujours absentes** : `fork` Mississippi → Mississippi B en8_24 ; `junction` Mississippi B → Mississippi en10_22. Un courant ajouté ne déclare pas une connexion. Aucune nouvelle relation à créer en7_24, supprimée conformément à l’export. `terminalPolicy` de B demeure `unresolved` et doit refléter cette jonction vers le principal ; B n’a pas d’embouchure maritime propre.
- **Embouchures Mississippi 30_25 et31_24** : inchangées, dans la surface delta, avec courant du principal. Politique mer/multiple cohérente. Aucun ancrage obsolète réintroduit par cette passe.

### Suppressions et diagnostics résiduels

Six cellules devenues strictement vides et sans référence de bouche/connexion : **7_24,9_24,12_31,14_22,28_22,28_25**. Supprimées dans la copie préparée uniquement, pas dans le fichier utilisateur ni le natif.12_31 n’a aucune géométrie ; les cinq autres recoupent des surfaces, ce qui n’oblige pas à leur inventer un courant. Ces suppressions sont traitées comme choix utilisateur, sans étendre les polygones ni tronquer les surfaces pour les masquer.

Autres affectations sans géométrie, déjà présentes : Ochio10_33/9_36/9_39 ; Ochio B11_25/12_28/12_29 ; Sablomuere20_16/21_17/23_16. Les cas de bord ne deviennent pas des suppressions automatiques. Sablomuere25_17 conserve30° alors que la tangente axiale moyenne vaut~96,7° (écart~66,7° sur29,3 px) : signal de contrôle, pas preuve d’une direction à recalculer ; inchangé dans cette passe. Delta30_26/31_25/32_24 toujours sans courant sur surface : pas de flux inventé.

Contrôle50 et quatre détails produits via `render-fluvial-review.py --lot50`, ouverts et inspectés (détail Mississippi B et planche complète). Revue ciblée fondée sur géométries du lot49 dont empreinte SVG inchangée, pas de relance des audits globaux/historiques. Preuves `avant-revue.json.gz` et `revue-export.json`, égalité exhaustive de la copie à l’export moins les six cellules vides. Bilan natif inchangé :101 écarts globaux,75 déclarations SVG valides. Navigation surfacique toujours distincte et à implémenter.

## Lot 50 intégré — passe Mississippi et raccords de B

L’utilisateur valide les remarques de la revue50 et demande de les appliquer sans nouvel export. Export existant intégré avec les seules corrections validées : `7_23` réattribuée de Mississippi principal à Mississippi B (valeurs physiques inchangées), fork principal→B en `8_24`, jonction B→principal en `10_22`, `terminalPolicy` de B remplacée par junction. Les deux courants B de l’export en8_24/10_22 et la direction principale155° en10_22 sont intégrés exactement.

Six cellules strictement vides, sans référence de bouche ou connexion, supprimées du natif : `7_24`, `9_24`, `12_31`, `14_22`, `28_22`, `28_25`. État final : **14716 cellules,1596 courants,214 cours/168 familles,241 objets SVG (209 axes/32 surfaces),77 déclarations SVG valides**. Les deux embouchures du principal30_25/31_24 sont conservées et vérifiées. Aucun ancien mouthCellKey réintroduit. Export utilisateur, SVG de corrections et sauvegardes préservés.

Deux déclarations SVG ajoutées aux extrémités de l’axe Mississippi B vers mississippi--surface-2 : origine1236,3/365,7 en8_24 et fin1131,6/474,6 en10_22, toutes deux dans la surface, distance nulle. Il s’agit du contrôle de ces extrémités axiales existantes ; l’interface surfacique étendue reste conservée, aucun point fixe de routage surfacique n’est introduit. Aucune géométrie modifiée, aucune nouvelle coupe, aucun changement de fond/masque ou d’autre secteur. Navigation surfacique toujours distincte et à implémenter.

Vérification indépendante : grille entièrement égale à l’export sauf six suppressions, un ID, deux relations, une politique terminale et métadonnées dérivées ; vitesses/directions/vecteurs exactement préservés. SVG octet pour octet identique à l’état49 après retrait des seuls nouveaux attributs de déclaration sur Mississippi B. Sources protégées par empreintes. Vérifications index/provenance et tests réels de lecture/édition/création/renommage Zone Editor réussis.

Audit courant régénéré une fois après intégration :335 diagnostics bruts,124 écarts d’affectation bruts,29 qualifications historiques conservées, **95 écarts d’affectation restant à examiner** (67 sans géométrie,28 sans courant),59 cours/bras et93 cellules concernés ; zéro conflit d’embouchure, zéro connexion sans contact,77 déclarations vérifiées. Aucun audit historique relancé.

Le secteur élargi reste ouvert : neuf affectations sans géométrie sur Ochio10_33/9_36/9_39, Ochio B11_25/12_28/12_29, Sablomuere20_16/21_17/23_16 ; surfaces du delta30_26/31_25/32_24 sans courant, sans flux inventé. Signal angulaire historique Sablomuere25_17 inchangé (pas d’instruction permettant d’inventer une direction). Les suppressions de cellules de bord ne justifient pas de déformer les surfaces.

Preuves Integration-Mississippi-50 : `avant-integration.json.gz`, `integration-50.json`, `verification-50.json`, `bilan-restant.json`, `ocean-hex-grid-Mississippi-base-integree-50.js`. Les copies de revue restent historiques et ne doivent pas être réimportées intégralement. Contrôle50 et quatre détails régénérés depuis le natif intégré, ouverts et inspectés via planche. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement.

## Proposition après lot50 — Lac Nicaragua–San Juan/Colorado élargi

Bilan courant95 exploité, cinq empreintes sources et empreinte audit vérifiées ; aucun audit global/historique relancé, aucune mutation native. Lot proposé16 identités/12 familles/16 objets (14 axes,2 surfaces),118 courants existants,17 écarts (8 sans géométrie,9 sans courant) sur15 cellules,~18 % du reste. Périmètre relié lac et5 affluents, Colorado et2 bras, Yayrepo/B, Boccades/B, Trigu, Serapique, Costaricha.

Priorités : relation lac→Colorado en93_62 hors frontière commune réelle27,295 px en92_62/93_61 ; courant lac93_62 sans surface (2,099 px), courant Colorado déjà présent (pas de réattribution avec doublon). Forks Yayrepo91_65/91_66 et Trigu91_67/90_67 à dédupliquer selon origines réelles91_66/90_67. Boccades fork91_66 versus départ réel90_66. Deux bras Colorado sans courant ni relations, unresolved, départs91_67/91_68, fins91_68 hors surface principale à qualifier. Autres écarts de bord0,205–1,461 px et recouvrements purement surfaciques à arbitrer sans flux inventé. Quatre bouches existantes à préserver,94 anciens mouthCellKey inappropriés listés pour nettoyage ultérieur.

Rapport PROPOSITION-SECTEUR-NICARAGUA-SAN-JUAN.md et preuve proposition-nicaragua-san-juan-elargi.json. Contrôle51 disponible, prévu après choix du secteur ; pas de PNG ni de numéro réservé à ce stade. Journal88 et suivis continués ; état intégré50 inchangé14716 cellules/1596 courants/77 déclarations. Navigation surfacique distincte et non implémentée. Aucun envoi, commit ni déploiement.

## Lot51 préparé — revue Nicaragua, natif inchangé

Export utilisateur comparé exhaustivement au lot50, aucune différence hors secteur ; dix cellules modifiées, deux bouches/politiques bras Colorado ajoutées, relations révisées. Six bouches cohérentes : Colorado92_69, bras1/2 chacun91_68, Yayrepo87_68, Boccades89_68, Trigu90_69. Aucun signal angulaire axial >60°.

Interface lac→Colorado correctement représentée par deux références93_61/92_62→93_62 partageant eventId connection-event-4. Boccades91_66→90_66, brasColorado1 91_67→91_68 et affluentlac4 89_57→90_58 sont des liaisons intercellulaires valides, ne pas exiger systématiquement une cellule unique. Deux courts segments sans courant propres~3,869 px (bras1 en91_67) et~3,654 px (aff4 en90_58) explicables par ces raccords. Cinq recouvrements surfaciques sans courant à qualifier, aucune vitesse imposée.

Double fork Colorado→Yayrepo91_65/91_66 encore présent : correction directe proposée, garder91_66, retirer relation91_65 sans retirer son courant. Deux affectations de bord restent à confirmer : Trigu89_68 (~0,881 px), Yayrepo89_65 (~0,680 px) ; cellules recoupées par masque, pas de suppression imposée. Neuf diagnostics de couverture bruts sur l’export, pas neuf erreurs certaines. Natif et bilan95 restent inchangés jusqu’à intégration.

Copie nettoyée export-nettoye.js :14713 cellules/1592 courants, trois vides94_55/94_60/95_64 supprimés et89 anciens mouthCellKey nettoyés ; valeurs de l’export exactement préservées, source intacte. Aucune intégration ni coupe native. Six petits suffixes internes aux surfaces mesurés (affluents2/3/4/5, Serapique, Costaricha), aucune cellule renseignée perdue si coupe ultérieure ; aff1 coupe nulle. Ne pas tronquer pour effacer artificiellement un diagnostic.

Revue-export-Nicaragua-51 : archive avant-revue.json.gz, revue-export.json, geometries-revue.json, export-nettoye.js, REVUE-NICARAGUA.md. Contrôle51 et quatre détails générés via renderer commun, ouverts/inspectés (delta et planche). Aucun audit global/historique relancé. Journal88 et suivis continués ; aucun envoi, commit ni déploiement. Navigation surfacique toujours distincte et à implémenter.

## Lot51 intégré — Nicaragua–San Juan/Colorado, réconciliation des cellules validée

Utilisateur confirme Trigu89_68 et Yayrepo89_65, autorise intégration de l’export, retrait du fork91_65, suppression des vides et nettoyage des ancrages, sans nouveau courant aux surfaces. Export Nicaragua intégré exactement pour valeurs physiques, natures, bouches et relations, avec seuls nettoyages et statuts de validation. Les16 cours/bras du secteur sont marqués valide-utilisateur-2026-12-18.

Trois cellules strictement vides et sans référence de bouche/connexion supprimées :94_55,94_60,95_64.89 anciens mouthCellKey inappropriés nettoyés. Seule relation retirée de l’export : fork Colorado→Yayrepo91_65 ; fork91_66 conservé, courant Yayrepo91_65 inchangé. Trigu89_68 et Yayrepo89_65 conservent leurs valeurs exactes (hors ancien ancrage obsolète). Aucun ajout de courant par l’intégrateur, aucune coupe ni modification de géométrie.

État final : **14713 cellules,1592 courants,214 cours/168 familles,241 objets SVG (209 axes/32 surfaces),77 déclarations SVG valides**. Les six bouches du secteur sont conservées et vérifiées : Colorado92_69, brasColorado1/2 chacun91_68, Yayrepo87_68, Boccades89_68, Trigu90_69. Politiques mer/single des bras intégrées. Aucun conflit d’embouchure ni connexion sans contact.

Interface lac→Colorado préservée comme un événement connection-event-4 avec deux références93_61/92_62→93_62, sans création d’un point fixe de routage. Raccords intercellulaires Boccades91_66→90_66, brasColorado1 91_67→91_68 et affluentlac4 89_57→90_58 conservés. Courants de l’export respectés, pas de courant inventé sur leurs courtes amorces/terminaux. Navigation surfacique reste distincte et à implémenter.

Bilan courant :324 diagnostics bruts,116 écarts d’affectation bruts,38 qualifications explicites conservées, **78 écarts d’affectation restant à examiner** (59 sans géométrie,19 sans courant),49 cours/bras et78 cellules concernés, contre95 avant intégration. Les neuf diagnostics résiduels du secteur sont qualifiés : deux bords confirmés explicitement, deux courts segments de raccord intercellulaire approuvés et cinq recouvrements purement surfaciques sans courant (Colorado90_66/92_62/93_61, lac89_57/93_57). Aucun des16 cours/bras du secteur ne reste dans les écarts à arbitrer. Classification globale :11 précisions de bord/historiques,5 terminaux/interfaces,22 recouvrements surfaciques. Les diagnostics de géométrie/masque restent distincts et ne sont pas effacés en redessinant les objets.

Vérifications indépendantes réussies : égalité exhaustive du natif avec l’export moins trois vides,89 ancrages et un fork, plus les statuts de validation ; aucune réintroduction de données hors secteur. Valeurs physiques/natures/courants côtiers et autres secteurs préservés. SVG principal inchangé octet pour octet, donc fond incorporé, masque, géométries, métadonnées et déclarations existantes conservés. Sources utilisateur/export/SVG de corrections protégés par empreintes. Vérifications index/provenance et tests réels de lecture/édition/création/renommage Zone Editor réussis. Audit courant régénéré une seule fois après intégration, pas d’audits historiques relancés.

Preuves Integration-Nicaragua-51 :avant-integration.json.gz, integration-51.json, verification-51.json, bilan-restant.json, ocean-hex-grid-Nicaragua-base-integree-51.js. Cette dernière copie est la base intégrée pour poursuivre ; les copies de revue restent historiques et leur ancien fork91_65 ne doit pas être réimporté. Contrôle51 et quatre détails régénérés depuis le natif intégré, ouverts et inspectés via planche. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement.

## Proposition après lot51 — Panama–Darién élargi

Bilan courant78 exploité, cinq empreintes sources et empreinte de l’audit vérifiées, aucune relance d’audit global/historique ni modification native. Proposition15 cours/bras,11 familles,15 axes,75 courants existants ;14 écarts (10 sans géométrie,4 sans courant) sur14 cellules,~18 % du reste. Périmètre : Chagre/B/C et Indio, Coqueto/B, Chepo/B, Grande de Coclé, Santa Maria/Chico/Tuquesa, Negro, Tuira, Tucuti. Lot régional de réseaux autonomes voisins, aucun lien inféré du seul voisinage.

Priorités : Negro104_94 à24,812 px au-delà de l’origine104_93, Tucuti111_87 à21,530 px (origine111_86) ; Tuira108_87/109_86 et Tucuti110_87 à examiner. Axes sans courant Chagre99_77 (11,342 px), Coqueto100_76 (6,871 px), Chepo100_84 (15,085 px), avec d’autres cours présents : pas de transfert aveugle ou vitesse inventée. Tuquesa terminal réel106_87, relation/métadonnée105_87 ; liaison intercellulaire105_87→106_87 candidate plutôt qu’ajout d’un courant sur les3,536 px terminaux. BordsChepo101_85/Coclé104_77/SantaMaria104_88 à0,315–0,387 px, autres à1,200–2,278 px à qualifier selon masque.

Sept relations et huit bouches existantes à préserver, contacts cohérents hors ancrage Tuquesa ; déclaration Chico→SantaMaria déjà vérifiée. Bouches partagées98_78 (Chagre/Coqueto) et108_85 (Tuira/Tucuti) ne créent pas de connexion.37 anciens mouthCellKey inappropriés listés. Rapport PROPOSITION-SECTEUR-PANAMA-DARIEN.md et preuve proposition-panama-darien-elargi.json. Contrôle52 disponible, prévu après choix du secteur ; pas de PNG ni de numéro réservé à ce stade. Journal88 et suivis continués ; état intégré51 inchangé14713 cellules/1592 courants/77 déclarations. Navigation surfacique distincte. Aucun envoi, commit ni déploiement.

## Lot52 — SVG Panama actualisé, export non intégré

Utilisateur fournit première passe sous le nom réel ocean-hex-Panama.js et modifie SVG de corrections. Deux axes réellement prolongés intégrés exactement : negro--axe_2_→negro--axe (+29,057 px), tucuti--axe_2_→tucuti--axe (+24,151 px), fins aval conservées. Aucun nouvel objet/ID. Autres écarts géométriques de sérialisation <0,05 px ou nuls non réimportés ; conserver points de raccord et labels/métadonnées natives. Aucun ancien changement hors secteur, fond incorporé, masque, autres balises et sources utilisateur protégés.

Grille native inchangée sauf SHA SVG, reste14713 cellules/1592 courants/214 cours/168 familles/241 objets/77 déclarations. Audit courant régénéré une fois après changement géométrique, aucun historique relancé :75 écarts globaux (56 sans géométrie,19 sans courant),38 qualifications conservées, zéro conflit de bouche ou connexion sans contact. Index/provenance et tests réels Zone Editor réussis.

Export : six cellules modifiées, aucun courant hors secteur. Ajouts principaux Chagre99_77, Coqueto100_76, Chepo100_84 cohérents ; retraits Chepo101_85/Coclé104_77/SantaMaria104_88 respectés.104_77 reste côtière. Copie nettoyée14711 cellules/1592 courants, deux vides101_85/104_88 retirés et34 anciens mouthCellKey nettoyés ; valeurs export exactes, export source intact. Aucune intégration OCEAN à ce stade.

Restent quatre affectations sans axe à confirmer, toutes recoupées par masque : Coclé103_76 (2,278 px), Negro103_91 (0,730 px), Tuira108_87 (6,062 px) et109_86 (4,728 px). Tuira n’a pas changé géométriquement dans le SVG utilisateur. Huit bouches cohérentes ; sept raccords valides. Nouvelle relation Tuquesa105_87→SantaMaria106_87 correcte ; terminal3,536 px sans courant propre dans la cellule réceptrice explicable, aucun courant inventé. Pas de coupe ni surface ajoutée. Aucune anomalie angulaire >60°.

Revue-export-Panama-52 : avant-revision.json.gz/revision-52.json/verification-52.json pour la mutation SVG et SHA seule, avant-revue.json.gz/revue-export.json/geometries-revue.json/export-nettoye.js pour la revue, REVUE-PANAMA.md et bilan-restant.json. Contrôle52 et détails isthme/Coclé/Darién/Negro générés, ouverts/inspectés via planche. Journal88 et suivis continués ; aucun envoi, commit ni déploiement. Navigation surfacique distincte.

## Lot52 intégré — Panama–Darién, réconciliation des cellules validée

Utilisateur confirme Grande de Coclé103_76, Negro103_91, Tuira108_87 et109_86, puis autorise intégration de l’export, suppression des vides et nettoyage des ancrages. Source réelle ocean-hex-Panama.js intégrée ; valeurs physiques, natures, bouches et relations utilisateur exactement conservées. Les15 cours/bras du secteur sont marqués valide-utilisateur-2026-12-18.

Deux cellules strictement vides et non référencées supprimées :101_85 et104_88.34 anciens mouthCellKey inappropriés nettoyés.104_77 conserve sa nature côtière après retrait du courant Coclé : cette cellule n’est pas vide et reste dans la grille. Les quatre courants explicitement confirmés sont conservés sans changement de vitesse/direction/vecteur. Aucun autre courant ajouté ou recalculé par l’intégrateur.

État final : **14711 cellules,1592 courants,214 cours/168 familles,241 objets SVG (209 axes/32 surfaces),77 déclarations SVG valides**. Ajouts principaux de l’export Chagre99_77, Coqueto100_76, Chepo100_84 et courants des bras correspondants préservés exactement. Huit embouchures inchangées/cohérentes, sept raccords sectoriels vérifiés, notamment Tuquesa105_87→Santa Maria106_87. Terminal Tuquesa3,536 px dans la cellule réceptrice accepté comme raccord intercellulaire sans courant propre ajouté.

SVG principal conservé exactement dans son état révisé52 : nouveaux axes utilisateur Negro/Tucuti déjà intégrés sous ID harmonisés, aucune nouvelle coupe ou autre modification géométrique pendant cette intégration. Fond incorporé, masque, autres secteurs et métadonnées SVG préservés. Seule métadonnée SHA du SVG synchronisée dans l’export accepté. Sources utilisateur/export/SVG de corrections protégés par empreintes. Navigation surfacique reste distincte et à implémenter.

Audit courant régénéré une seule fois après intégration, sans relance des audits historiques :308 diagnostics bruts,107 écarts d’affectation bruts,43 qualifications explicites conservées, **64 écarts d’affectation restant à examiner** (49 sans géométrie,15 sans courant),40 cours/bras et64 cellules concernés. Aucun conflit d’embouchure ni connexion sans contact ;77 déclarations SVG vérifiées. Plus d’écart à arbitrer dans les15 cours/bras de Panama–Darién. Classification globale des qualifications :15 précisions de bord/historiques,6 terminaux/interfaces,22 recouvrements surfaciques. Le bilan passe de75 après la révision SVG à64, ou de78 avant l’ensemble du lot52 à64.

Vérifications indépendantes réussies : natif entier égal à l’export sauf deux vides,34 ancrages obsolètes, statuts de validation et SHA SVG dérivé ; aucun changement hors secteur, valeurs physiques/natures/courants côtiers et sources utilisateur préservés. Index/provenance et tests réels de lecture/édition/création/renommage Zone Editor réussis. Syntaxe JS et intégrité texte vérifiées ; seul avertissement historique du fichier _master_table.txt sans saut final, aucune erreur d’encodage.

Preuves Integration-Panama-52 :avant-integration.json.gz, integration-52.json, verification-52.json, bilan-restant.json, ocean-hex-grid-Panama-base-integree-52.js. Cette base intégrée52 est à utiliser pour poursuivre. La révision géométrique préalable reste documentée dans Revue-export-Panama-52/revision-52.json et son archive. Contrôle52 et quatre détails isthme/Coclé/Darién/Negro régénérés depuis le natif, ouverts et inspectés via planche. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement.

## Triage automatique53 — quatre diagnostics levés,448 anciens ancrages nettoyés

Demande utilisateur : examiner l’audit courant et automatiser sans ambiguïté. Bilan64 et empreintes des cinq sources/audit vérifiés, mesures ciblées des64 associations. Trois diagnostics Mississippi30_26/31_25/32_24 qualifiés comme surfaces sans courant déjà présentes dans l’export50 approuvé. Coyuquilla61_14 qualifié comme faux positif d’échantillonnage : traversée Bézier exacte0,002240557 px, segment5 entre t0,798486484 et0,798607743, témoin strictement intérieur, aucun buffer ni mouvement de tracé. Preuve analytique et vérification indépendante des points/bords.

448 anciens mouthCellKey hors registre supprimés sur77 cours/bras,305 champs légitimes conservés. Grille exhaustive identique au lot52 sauf ces448 champs ;14711 cellules/1592 courants, bouches/connexions/identités/valeurs physiques/natures/courants côtiers inchangés. Tous SVG et exports utilisateur protégés, fond/masque/géométries inchangés. Aucun nouveau courant, aucune coupe, aucun remplacement de courseId : seul candidat N.SegoviaB86_62 aurait doublonné le principal déjà présent (valeurs et sens différents).

Audit courant régénéré une fois après changement de métadonnées, pas d’audits historiques relancés.308 diagnostics bruts/107 écarts bruts inchangés ;47 qualifications (15 bords,6 terminaux,25 surfaces,1 traversée exacte), **60 écarts restant à arbitrer** (48 sans géométrie,12 sans courant),39 cours/bras et60 cellules. Zéro conflit de bouche/connexion sans contact,77 déclarations SVG valides. Neuf autres recouvrements surfaciques non encore approuvés et trois petits axes sans courant restent ouverts ; neuf écarts de bord positifs <0,5 px ne sont pas assimilés à des intersections exactes. Pas de tolérance globale inventée.

Triage-automatique-53 :analyse-64.json, analyse-60-restants.json avec raisons de non-automatisation, preuve-coyuquilla.json, avant-nettoyage.json.gz, integration-53.json, verification-53.json, bilan-restant.json, TRIAGE-AUTOMATIQUE.md. Vérifications indépendantes, index/provenance et tests réels Zone Editor réussis. Aucun changement visuel, contrôle52 toujours applicable ; pas de PNG53 sans changement de carte. Journal88 et suivis continués ; aucun envoi, commit ni déploiement. Navigation surfacique distincte.

## Proposition après triage53 — Guyanes élargies

Bilan60 exploité, cinq empreintes sources et empreinte de l’audit vérifiées ; aucun audit global/historique relancé, aucune modification native. Proposition9 cours/bras,7 familles,12 objets (8 axes/4 surfaces),67 courants existants : Spruyt, Poumaron, Essequebe, Berbice, Corretine/B/C, Suriname, Commewijne.11 écarts sur11 cellules (~18 % du reste), six sans géométrie et cinq sans courant. Lot régional, réseaux autonomes non reliés artificiellement. Marateka–Copanama–Saramacca hors périmètre ; Marrawini/B contrôlés en bord sans reprendre les corrections validées.

Affectations : Spruyt103_155 (3,420 px), Poumaron106_157 (1,433), Essequebe111_155 (2,071), Corretine111_161 (0,678), CorretineB113_159/113_160 (1,054/1,078). Sans courant : Berbice112_160 (0,811 px d’axe, Corretine B déjà présent) ; surfaces Essequebe105_157, Corretine107_160, Suriname106_165, Commewijne107_165. Pas de vitesse/direction ni transfert d’identité imposé.

Interface Suriname–Commewijne24,395 px sur106_166/107_165, jonction existante106_166 cohérente. Interface Commewijne–Marrawini82,245 px² sur107_168/108_168 ; deux références eventId connection-event-1 à préserver comme événement unique, pas de déduplication aveugle. Confluences Corretine B/C111_160/112_161 cohérentes (gaps terminaux~0,016/~0,105 px), six bouches à conserver. Contrôle54 disponible après choix du secteur, aucun PNG/numéro réservé maintenant. Rapport PROPOSITION-SECTEUR-GUYANES-ELARGIES.md et preuve proposition-guyanes-elargies.json. Journal88 et suivis continués ; état intégré53 inchangé, aucun envoi/commit/déploiement. Navigation surfacique distincte.

## Lot54 — géométries Guyanes actualisées, export en revue non intégré

Utilisateur fournit première version ocean-hex-grid→Guyanes.js et SVG de corrections. Trois remplacements exacts sous ID natifs : Corretine B (prolongement amont26,046 px), axe Suriname (aval23,357 px), surface Suriname fermée valide346,25 px². Nouvel axe Commewijne exact ajouté (origine108_168 dans surface Marrawini, fin107_165 dans surface Suriname), deux déclarations axiales vérifiées,79 au total. Registre SVG dérivé Commewijne et SHA synchronisés, aucune valeur/cellule native changée. Autres objets, fond, masque, labels/métadonnées et sources utilisateur préservés.

Natif :14711 cellules/1592 courants/214 cours/168 familles/242 objets (210 axes,32 surfaces)/79 déclarations. Audit courant régénéré une fois après changement géométrique, pas d’audits historiques relancés :58 écarts globaux (47 sans géométrie,11 sans courant),47 qualifications conservées, zéro conflit de bouche ou connexion sans contact. Vérification indépendante, index/provenance et tests réels Zone Editor réussis.

Export : six cellules modifiées, aucun courant hors secteur. Retraits Spruyt103_155/Poumaron106_157/Essequebe111_155/CorretineB113_160 respectés ; Berbice ajouté112_160 et Corretine107_160. Copie nettoyée14707 cellules/1590 courants, quatre vides correspondants retirés ; zéro ancrage obsolète réintroduit. Source intacte et export non intégré. Aucun signal angulaire >60°.

Reste Corretine111_161 à confirmer (0,679 px, masque recoupant cellule). Deux autres diagnostics : Essequebe105_157 surface seule0,438 px² ; Commewijne107_165 surface et court terminal axial1,358 px entièrement dans Suriname, pas de courant à inventer. Sept bouches cohérentes : nouvelle107_160 Corretine, politique mer/multiple ; autres bouches conservées. Raccords B/C Corretine et Commewijne–Suriname cohérents ; interface avec Marrawini conserve ses deux références d’un même eventId connection-event-1. Marateka/Copanama/Saramacca et Marrawini B validé inchangés. Aucune coupe appliquée.

Revue-export-Guyanes-54 : archives avant-revision/avant-revue, revision-54.json/verification-54.json, revue-export.json/geometries-revue.json/export-nettoye.js, REVUE-GUYANES.md et bilan-restant.json. Contrôle54 et quatre détails générés, ouverts/inspectés via planche. Journal88 et suivis continués, aucun envoi/commit/déploiement. Navigation surfacique distincte.

## Lot54 intégré — Guyanes élargies, réconciliation des cellules validée

Utilisateur confirme Corretine111_161, autorise intégration de l’export et suppression des vides, sans ajouter de courant Essequebe105_157 ni Commewijne107_165. Export ocean-hex-grid→Guyanes.js intégré exactement pour valeurs physiques, natures, bouches et relations. Les neuf cours/bras du secteur sont marqués valide-utilisateur-2026-12-18 ; aucun autre secteur ne change de statut.

Quatre cellules strictement vides et non référencées supprimées :103_155,106_157,111_155,113_160. Aucun ancrage obsolète réintroduit, aucun nettoyage supplémentaire nécessaire après53. Corretine111_161 conserve son courant exact et son ancrage légitime ; Essequebe105_157 et Commewijne107_165 restent sans courant du cours indiqué, leurs autres courants éventuels sont conservés.

État final : **14707 cellules,1590 courants,214 cours/168 familles,242 objets SVG (210 axes/32 surfaces),79 déclarations SVG valides**. Ajouts utilisateur Berbice112_160 et Corretine107_160 préservés, aucune vitesse/direction/vecteur recalculé. Sept bouches cohérentes : Spruyt101_156, Poumaron103_157, Essequebe105_158, Berbice107_160, Corretine107_160 et107_161, Suriname106_166. Politique Corretine mer/multiple correctement intégrée ; partager107_160 avec Berbice ne crée pas une connexion supplémentaire.

SVG principal conservé exactement dans l’état révisé54 : axes Corretine B et Suriname et surface Suriname actualisés, nouvel axe Commewijne et ses deux déclarations axiales vérifiées ; aucun changement géométrique ou coupe pendant l’intégration. Registre SVG dérivé Commewijne et SHA du SVG reportés dans l’export accepté pour préserver l’ajout d’axe et les connexions vérifiées. Fond incorporé, masque, autres secteurs et métadonnées SVG préservés ; sources utilisateur/export/corrections protégés par empreintes. Marateka–Copanama–Saramacca et Marrawini B validé inchangés.

Interface Suriname–Commewijne et jonction106_166 conservées ; court terminal Commewijne1,358 px en107_165 entièrement dans la surface réceptrice Suriname accepté sans courant propre ajouté. Interface avec Marrawini conserve ses deux références107_168/108_168 de même eventId connection-event-1 ; pas de déduplication d’un événement étendu. Ces métadonnées axiales ne créent pas un point fixe de routage surfacique. Navigation surfacique distincte et à implémenter.

Audit courant régénéré une seule fois après intégration, pas d’audits historiques relancés :296 diagnostics bruts,99 écarts d’affectation bruts,50 qualifications explicites, **49 écarts d’affectation restant à examiner** (42 sans géométrie,7 sans courant),31 cours/bras et49 cellules concernés. Aucun écart à arbitrer dans les neuf cours/bras du lot ; zéro conflit d’embouchure ou connexion sans contact,79 déclarations SVG valides. Classification :16 précisions de bord/historiques,7 terminaux/interfaces,26 recouvrements surfaciques,1 traversée géométrique exacte. Bilan de58 après révision SVG à49, ou de60 avant l’ensemble du lot54 à49.

Vérification indépendante exhaustive réussie : natif entier égal à l’export sauf quatre vides, statuts de validation, registre SVG dérivé Commewijne et SHA ; aucune modification physique hors secteur. Absences de courant explicitement revérifiées dans les deux cellules demandées ; toutes les bouches/connexions de l’export préservées, nouvelle politique multiple contrôlée. Index/provenance et tests réels de lecture/édition/création/renommage Zone Editor réussis. Syntaxe JS, intégrité texte et diff vérifiés ; seul avertissement historique _master_table.txt sans saut final, aucune erreur d’encodage.

Preuves Integration-Guyanes-54 :avant-integration.json.gz, integration-54.json, verification-54.json, bilan-restant.json, ocean-hex-grid-Guyanes-base-integree-54.js. Cette base intégrée54 est à utiliser pour poursuivre. La révision géométrique préalable reste documentée dans Revue-export-Guyanes-54/revision-54.json et son archive. Contrôle54 et quatre détails Essequebe/Corretine/Suriname/Marrawini régénérés depuis le natif, ouverts et inspectés via planche. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement.

## Proposition après lot54 — Pánuco–Tamesí–San Pedro élargi

Bilan49 et cinq empreintes sources/audit vérifiés, rapports existants exploités ; mesures locales des interfaces et terminaux. Aucun audit global/historique relancé ni changement natif. Lot proposé7 cours/bras (Pánuco/B/C, Tamesí, San Pedro/B, Sampoval),4 familles,12 objets (7 axes,5 surfaces),79 courants ;10 écarts sur10 cellules (~20 % du reste), sept sans géométrie et trois sans courant. Réseaux côtiers voisins, pas de connexion inventée entre les bassins autonomes.

Affectations : Pánuco33_14/36_15/39_15/46_22 (0,188/0,765/0,898/1,477 px), Tamesí38_20 (2,326 px), SanPedro53_16 (0,192 px), Sampoval56_22 (3,552 px). Absences : surfaces principales Pánuco45_23/47_23 (7,824/59,629 px²) ; SanPedroB53_22,8,218 px d’axe dont5,353 hors surface du principal. Terminal réel B53_22 versus relation53_21→53_21 : coupe/confluence ou raccord intercellulaire à qualifier sans courant inventé.

Pánuco B : deux surfaces séparées30,794 px, correctement reliées par l’axe48_23 (origine dans1, fin dans2). Interface B2/principal en47_23 aire0,406997 px², relation B47_23→principal46_24 cohérente ; pas de faux conflit fondé sur la distance de la seule fin axiale. C relie le principal45_21 à Tamesí44_23. Quatre bouches cohérentes46_24/44_24/53_23/56_23 à préserver ; Tispe/Almaria en référence seulement, Brave North/Barania/lac Mexico hors périmètre. Rapport PROPOSITION-SECTEUR-PANUCO-TAMESI-SAN-PEDRO.md et preuve proposition-panuco-tamesi-san-pedro.json. Contrôle55 disponible après choix, pas de PNG/numéro réservé maintenant. Journal88 et suivis continués, état intégré54 inchangé, aucun envoi/commit/déploiement. Navigation surfacique distincte.

## Lot55 — revue Pánuco et clarification des surfaces, natif inchangé

Première passe ocean-hex-grid→Panuco.js, six cellules modifiées et jonction San Pedro B révisée, aucune différence hors secteur ; cours/bouches et autres métadonnées identiques. Ajout B53_22 à0,86 nd/330°, relation B53_22→principal53_22 correcte, quatre bouches cohérentes. Direction Pánuco39_15 corrigée55° préservée. Retraits33_14/38_20/46_22/56_22 respectés ; copie nettoyée14703 cellules/1587 courants avec ces quatre vides retirés, zéro ancrage obsolète, source intacte. Aucune intégration native, aucun SVG ni masque changé, audit global/historique non relancé.

Clarification demandée : delta Pánuco45_23/47_23 = choix explicite de conserver l’absence de courant du principal (cohérent pour surfaces seules,7,824/59,629 px²), pas une obligation de saisir un flux. Conserver le courant B47_23 et la relation B47_23→principal46_24. Pánuco B ne demande aucune modification : deux surfaces reliées par axe48_23 et interface réelle avec le principal47_23 ; préserver ces objets/ID/raccords, pas de nouvelle bouche ou fusion. La distance de la seule fin axiale au principal n’est pas une rupture du cours composé.

Restent Pánuco36_15 (0,765 px) et39_15 (0,898), SanPedro53_16 (0,192) à confirmer ; changement de direction39_15 ne supprime pas le cas de bord. Signaux angulaires anciens inchangés : Pánuco42_18 à0° vs tangente~80,1° sur13,746 px ; Tamesí42_22 à120° vs~48,6° mais seulement1,588 px de bord, peu concluant. Aucun recalcul imposé. Natif et bilan49 inchangés jusqu’à intégration.

Revue-export-Panuco-55 :avant-revue.json.gz, revue-export.json, geometries-revue.json, export-nettoye.js et REVUE-PANUCO.md. Contrôle55 et détails amont/delta/SanPedro/Sampoval générés, ouverts/inspectés via planche. Journal88 et suivis continués, aucun envoi/commit/déploiement. Navigation surfacique distincte.

## Lot55 intégré — Pánuco et directions complémentaires

Utilisateur révise les directions indiquées et certaines de Brave River puis autorise le nouvel export. Export final ocean-hex-grid→Panuco.js intégré avec les nettoyages préparés. Depuis la première passe revue, cinq modifications supplémentaires, sans changement de vitesse : Rivière aux Vaches31_18 60°→20° ; Brave North33_17 0°→40° et37_20 0°→39,5° ; Pánuco42_18 0°→80° ; Tamesí42_22 120°→60°. Les directions/vecteurs exacts de l’export sont conservés, ainsi que l’absence des deux champs mouthCellKey que l’utilisateur a retirés sur Brave. Pánuco39_15 à55°, déjà corrigé dans la première passe, reste conservé.

Comparaison exhaustive de l’export final avec l’archive de revue : seules ces cinq cellules changent, et seulement direction/vecteurs avec retrait de deux champs de métadonnée Brave. Aucun changement de vitesse, de cours ou de nature hors ces modifications explicites. Rivière aux Vaches et Brave sont une extension ciblée de directions autorisée par le nouvel export ; leurs statuts de réconciliation globale ne sont pas validés artificiellement. Brave32_18 reste un écart distinct à arbitrer.

Quatre vides stricts sans référence supprimés :33_14,38_20,46_22,56_22. Aucun ancrage obsolète à nettoyer. Sept identités du secteur Pánuco/Tamesí/San Pedro/Sampoval marquées validées à la date d’intégration. Les trois affectations de bord Pánuco36_15/39_15 et SanPedro53_16, conservées dans l’export final dont l’intégration est autorisée, restent sans déplacement de tracé. Les surfaces Pánuco45_23/47_23 restent sans courant principal, conformément à cet export ; courant B47_23 et relation47_23→46_24 préservés.

San Pedro B : courant53_22 à0,86 nd/330° et jonction B53_22→principal53_22 intégrés ; quatre bouches Pánuco46_24, Tamesí44_24, SanPedro53_23, Sampoval56_23 cohérentes et inchangées. Pánuco C conserve son fork45_21 et sa jonction vers Tamesí44_23. Chaînage des deux surfaces Pánuco B par son axe48_23 et interface avec le principal préservés. Aucun courant de surface inventé, aucune nouvelle bouche ni connexion inférée.

État final : **14703 cellules,1587 courants,214 cours/168 familles,242 objets SVG (210 axes/32 surfaces),79 déclarations SVG valides**. SVG principal inchangé octet pour octet, donc géométries, métadonnées, fond incorporé, masque et autres secteurs préservés ; aucune coupe. Pas de métadonnée de cellule ancienne à remplacer sur l’axe San Pedro B dans le SVG principal, la relation OCEAN suffit ici. Sources utilisateur/export/SVG de corrections protégés. Navigation surfacique reste distincte et à implémenter.

Audit courant actualisé après intégration, aucun audit historique relancé :287 diagnostics bruts,94 écarts d’affectation bruts,55 qualifications conservées, **39 écarts d’affectation restant à examiner** (35 sans géométrie,4 sans courant),26 cours/bras et39 cellules concernés. Plus d’écart à arbitrer dans les sept identités du secteur Pánuco ; la correction de directions Brave ne ferme pas ses autres diagnostics. Classification :19 précisions de bord/historiques,7 terminaux/interfaces,28 recouvrements surfaciques,1 traversée géométrique exacte. Zéro conflit de bouche ni connexion sans contact.

Vérification indépendante exhaustive réussie : natif entier égal à l’export final moins quatre vides, plus statuts de validation et SHA SVG dérivé ; vitesses, vecteurs, directions, natures, bouches et relations de l’export préservés exactement. Modifications hors secteur limitées aux trois cellules de directions autorisées, avec contrôle du contenu des autres champs. Index/provenance et tests réels de lecture/édition/création/renommage Zone Editor réussis. Contrôle géométrique supplémentaire des cinq directions finales : écarts aux tangentes moyennes tous inférieurs20°, sans recalcul physique ; détails dans controle-directions-finales.json. Syntaxe JS, intégrité texte et diff vérifiés ; seul avertissement historique _master_table.txt sans saut final, aucune erreur d’encodage.

Preuves Integration-Panuco-55 :avant-integration.json.gz (export final et ancienne passe de revue), integration-55.json, verification-55.json, controle-directions-finales.json, bilan-restant.json, ocean-hex-grid-Panuco-base-integree-55.js. Utiliser cette base intégrée pour poursuivre. Contrôle55, quatre détails initiaux et nouveau détail Brave/Rivière aux Vaches régénérés depuis le natif, ouverts et inspectés via planche. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement.

## Proposition après lot55 — Dulce–côte du Honduras–Nicaragua nord

Audit/bilan39 et cinq empreintes sources vérifiés, rapports existants exploités, mesures locales des interfaces et terminaux. Aucun audit global/historique relancé ni modification native. Proposition15 cours/bras (Dulce et1–5, Pech/B, Xagua/B, Granda/Guaiapo, Yare, N.Segovia/B),12 familles,19 objets (17 axes/2 surfaces),120 courants existants ;12 écarts sur12 cellules (~31 % du reste), onze sans géométrie et une surface sans courant. Réseaux voisins distincts, Nicaragua–Colorado et autres secteurs clos hors périmètre.

Priorités Xagua81_57/82_57 à10,612/20,400 px au-delà de l’origine81_56, avec courants Yare déjà présents ; Granda79_61 à7,112 px (origine78_62), Guaiapo déjà présent ; SegoviaB86_62 à0,812 px, principal déjà présent0,792 nd/0° contre B0,8 nd/330°. Aucun transfert aveugle entre ces identités, qui créerait des doublons. Autres bords Dulce74_35,2 74_38,4 76_36,5 75_41, Pech78_42, Xagua80_56, Granda77_62 à qualifier. Dulce75_40 : surface Izabal52,084 px² sans courant principal, affluent5 déjà présent, absence à qualifier sans vitesse inventée.

Chaîne Dulce trois axes/deux surfaces à préserver, contacts à0–0,021 px à vérifier localement ; cinq confluences Dulce et cinq autres relations cohérentes, déclarations vérifiées Dulce5/XaguaB/Segovia à préserver. Cinq bouches74_45/75_45/76_56/74_62/85_69. Ne pas réintroduire le calque connexions-a-declarer ni reprendre l’harmonisation des IDs. Rapport PROPOSITION-SECTEUR-DULCE-HONDURAS-NICARAGUA-NORD.md et preuve proposition-dulce-honduras-nicaragua-nord.json. Contrôle56 disponible après choix, pas de PNG ni numéro réservé maintenant. Journal88 et suivis continués ; état intégré55 inchangé, aucun envoi/commit/déploiement. Navigation surfacique distincte.

## Lot56 — revue Dulce–Honduras–Nicaragua nord, SVG actualisé

Quatre géométries utilisateur intégrées exactement au SVG principal : Xagua, Xagua B, Granda et Guaiapo. Identifiants natifs, métadonnées, fond incorporé, masque et autres secteurs préservés ; aucune coupe. Projection locale vérifiée de Xagua B actualisée sur son parent (écart 0,122 px, tolérance existante 0,5 px inchangée). Sources utilisateur protégées. Export OCEAN non intégré ; seule son empreinte SVG dérivée est synchronisée dans le natif, sans changement de cellule ni de courant.

Comparaison exhaustive export/natif : sept cellules changées, aucune donnée hors secteur ni métadonnée de registre ancienne réintroduite. Suppressions de courant respectées en 74_35, 76_36, 77_62, 78_42 et 80_56 ; ces cinq vides sont retirés de la copie export-nettoye.js seulement. Ajout du courant principal Dulce en 75_40 à 0,81 nd/0°, et directions Granda 255° / Guaiapo 285° en 79_61 préservés. Copie : 14698 cellules, 1583 courants ; natif : 14703 cellules, 1587 courants. Aucun ancrage obsolète à nettoyer.

Trois affectations sans intersection positive restent à confirmer : Dulce-2 74_38 (0,805 px), Dulce-5 75_41 (0,045 px), N. Segovia B 86_62 (0,812 px). Dans cette dernière cellule, principal et B sont distincts : aucun transfert automatique. Deux signaux de direction antérieurs, inchangés dans l’export : N. Segovia 85_64 à 300° contre tangente moyenne ~10,7° sur 22,81 px ; Pech 77_43 à 0° contre ~280,0° sur seulement 4,89 px de bord, donc contrôle moins décisif. Ces tangentes sont des indicateurs de vérification, pas des directions à imposer.

Cinq embouchures cohérentes et inchangées : Dulce 74_45, Pech 75_45, Xagua 76_56, Granda 74_62, Yare 85_69. Dix relations avec courants source/cible et contact géométrique ou projection locale vérifiée : cinq bras Dulce, Pech B, Xagua B, Guaiapo, Segovia vers Yare et Segovia B. Aucun nouveau fork inféré : nouvelle origine Xagua distante de Yare de 11,88 px ; nouvelle origine Granda distante de Guaiapo de 45,45 px, leur confluence existante restant plus bas. Chaîne Dulce trois axes/deux surfaces conservée, contacts historiques très proches (0–0,021 px), sans courant inventé ni navigation surfacique implémentée.

Masque : Granda introduit ~4,92 px de tracé hors masque en 77_61 et 79_61, distance maximale approximative 3,88 px. À corriger dans ZONES_OCEAN_BOUNDS si le tracé fourni est confirmé, sans déformer l’axe. Les débords Xagua (~5,66 px, 80_57/82_57) et Xagua B (~6,10 px, 80_55/81_54) sont fortement réduits mais subsistent ; distance maximale ~2,83 / 1,62 px. Guaiapo entièrement dans le masque. Mesures locales dans controle-masque-traces.json ; petites différences de longueur avec l’audit liées au pas d’échantillonnage.

Audit courant actualisé une fois après révision SVG : 285 diagnostics bruts, 91 écarts d’affectation bruts, 55 qualifications conservées ; 36 écarts restant à examiner (32 sans géométrie, 4 sans courant). Ce bilan concerne le natif, pas l’export en revue. Aucun conflit d’embouchure ni de connexion, 79 déclarations SVG valides. Vérification indépendante du contenu protégé, index/provenance et tests de migration Zone Editor réussis.

Contrôle principal controle-lot-56.png et cinq détails Dulce/Pech/Xagua–Yare/Segovia/Granda–Guaiapo générés avec render-fluvial-review.py --lot56, ouverts et inspectés via planche ; détail Granda–Guaiapo également inspecté en pleine résolution. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement. Navigation surfacique toujours distincte et à implémenter.

## Lot56 intégré — Dulce–Honduras–Nicaragua nord

Nouvelle passe ocean-hex-grid→Dulce.js vérifiée exhaustivement avant intégration : seules deux cellules changent depuis la revue, sans modification de vitesse ni réintroduction hors secteur. Pech 77_43 passe de 0° à 300° (vecteur utilisateur 0,428 / −0,740, vitesse 0,855 nd) ; N. Segovia 85_64 de 300° à 0° (0,828 / 0, vitesse 0,828 nd). Retrait utilisateur de mouthCellKey sur Pech respecté. Contrôle géométrique final : écarts aux tangentes moyennes ~19,57° et ~10,66°, sans direction ni vecteur recalculé dans les données. Preuve controle-directions-finales.json.

Trois affectations de bord explicitement confirmées et conservées : Dulce-2 74_38, Dulce-5 75_41, N. Segovia B 86_62. Les quinze cours/bras du lot portent le statut de réconciliation validée utilisateur. Courant principal Dulce 75_40 à 0,81 nd/0° et directions Granda/Guaiapo 79_61 à 255°/285° intégrés tels que fournis. Aucun transfert entre les deux Segovia de 86_62.

Cinq cellules strictement vides, sans référence de bouche ni de relation, supprimées : 74_35, 76_36, 77_62, 78_42, 80_56. Aucun ancrage obsolète supplémentaire. Cinq bouches et dix raccords du secteur cohérents et préservés ; aucune nouvelle connexion ni courant inventé. Chaîne Dulce à trois axes/deux surfaces inchangée.

Masque Atlantique du SVG principal synchronisé sur ZONES_OCEAN_BOUNDS utilisateur, seul attribut d du chemin concerné changé. Delta local (3001,3183)–(3107,3461), aire symétrique 844,375 px². Granda et Guaiapo entièrement dans le masque après correction. Petits débords connus Xagua/B inchangés (~5,66 / 6,10 px de longueur cumulée), distincts des affectations acceptées. Aucun axe coupé ni déformé. Fond incorporé, métadonnées et tous les autres objets XML conservés exactement ; SVG de corrections et export utilisateur protégés. Empreinte SVG dérivée et provenance des identités actualisées, sans harmonisation d’identifiants.

État final : **14698 cellules, 1583 courants, 214 cours/168 familles, 242 objets SVG (210 axes/32 surfaces), 79 déclarations SVG valides**. Audit courant actualisé une fois après intégration, sans relancer les audits historiques : 273 diagnostics bruts, 85 écarts d’affectation bruts, 58 qualifications conservées ; **27 écarts d’affectation restant à examiner** (24 sans géométrie, 3 sans courant), 18 cours/bras et 27 cellules concernés. Aucun écart d’affectation restant à arbitrer dans les quinze identités du lot, aucun conflit de bouche ni connexion sans contact. Bilan de 36 avant intégration à 27, ou 39 avant la révision géométrique initiale à 27.

Vérification indépendante exhaustive réussie : natif entier égal à l’export final moins cinq vides, plus statuts validés et empreinte SVG dérivée. Valeurs physiques, bouches et relations de l’export préservées ; aucun courant hors secteur modifié. Index/provenance et tests réels de lecture, édition, création et renommage Zone Editor réussis. Syntaxe JS, intégrité texte et diff vérifiés ; seul avertissement historique _master_table.txt sans saut final.

Preuves Integration-Dulce-56 : avant-integration.json.gz (export final, ancienne passe, SVG et bounds avant/après), integration-56.json, verification-56.json, controle-directions-finales.json, bilan-restant.json et ocean-hex-grid-Dulce-base-integree-56.js. Utiliser cette base intégrée pour poursuivre. Contrôle56 et cinq détails régénérés depuis le natif, ouverts et inspectés via planche, Granda–Guaiapo également en pleine résolution. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement. Navigation surfacique reste distincte et à implémenter dans l’import et le routage.

## Proposition après lot56 — Floride élargie, lot57 envisagé

Audit courant et bilan27 exploités, empreintes des sources vérifiées ; aucun audit global/historique relancé. Mesures locales du SVG principal et des hexagones uniquement, aucune cellule, géométrie ni donnée physique modifiée. Périmètre proposé : Marpequeue, Yellow, Rio del Canaveral, Flores, Nieves, Ochlockonee, St Marks, Rio del Spirito Sancto, Rivière de May, Arba de Canaveral. Dix cours/familles, dix axes, 89 courants existants ; ensemble côtier de la Floride élargie, bassins indépendants du golfe et de la façade atlantique. Mississippi et secteurs clos hors périmètre. Rio del Canaveral et Arba de Canaveral restent deux identités distinctes.

Cinq associations sans géométrie, soit ~19 % des27 écarts restants :

| Cours | Cellule | Distance à l’axe | Action à arbitrer |
| --- | --- | ---: | --- |
| Marpequeue | 13_44 | 4,422 px | Courant avant l’origine axiale ; supprimer s’il est excédentaire, ou confirmer la légitimité de la cellule sur le dessin/masque. |
| Yellow | 12_46 | 0,671 px | Affectation juste avant l’origine ; confirmation de bord ou suppression, sans prolongement artificiel. |
| Nieves | 11_54 | 1,858 px | Courant latéral hors axe ; vérifier le masque puis confirmer ou supprimer. |
| Ochlockonee | 11_60 | 1,664 px | Courant latéral près de l’amont ; confirmer ou supprimer après contrôle visuel. |
| Spirito Sancto | 19_70 | 2,973 px | Courant au-delà du terminal et de l’embouchure18_70 ; déterminer s’il est excédentaire. Ne pas déplacer la bouche automatiquement. |

Une direction supplémentaire à contrôler : Nieves16_58 à120° contre tangente axiale moyenne ~45,1°, écart~74,9° sur20,38 px. Indicateur géométrique, pas une direction de remplacement à imposer ; utilisateur arbitre la valeur. Les autres cours ajoutés au périmètre ne portent pas d’écart d’affectation non qualifié dans l’audit courant et servent à vérifier le secteur entier en une passe.

Dix bouches présentes et géométriquement cohérentes, à préserver : Marpequeue14_43, Yellow15_43, delCanaveral17_50, Flores17_52, Nieves18_58, Ochlockonee18_64, StMarks17_66, SpiritoSancto18_70, May20_82, Arba28_80. Tous les terminaux sont dans leur cellule déclarée. Aucune relation OCEAN entre ces dix cours et aucune rencontre axiale à moins1 px ; pas de confluence/fork à inventer entre bassins voisins. Les diagnostics de masque, notamment Nieves/Spirito, seront revus si l’utilisateur ajuste les tracés ou ZONES_OCEAN_BOUNDS.

Preuve locale : proposition-floride-elargie.json ; détail des écarts, valeurs actuelles, bouches et contrôle de direction. Contrôle57 libre au moment de la proposition, à produire après choix avec render-fluvial-review.py et détails lisibles ; aucune image ni numéro réservé à ce stade. Le bilan reste27, le natif reste celui du lot56 intégré. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement. Navigation surfacique reste distincte.

## Lot57 — première revue Floride élargie, SVG actualisé

Source utilisateur précisée : ocean-hex-grid→Florida.js (et non Floride.js). Comparaison exhaustive avec le natif intégré56 : seules quatre cellules changent, aucune donnée hors secteur ni ancien registre réintroduit. Retrait des courants Nieves11_54, Ochlockonee11_60, Yellow12_46 ; correction Nieves16_58 de120° à45°, vitesse0,84 nd inchangée, vecteur exact0,594/0,594 préservé. Aucun ancrage obsolète supplémentaire ; retrait de mouthCellKey sur ce courant Nieves respecté. Copie export-nettoye.js retire les trois cellules strictement vides, sans référence :14695 cellules/1580 courants. Export non intégré au natif, qui garde14698 cellules/1583 courants ; seul SHA SVG dérivé synchronisé.

SVG utilisateur comparé par géométrie, pas par sérialisation des décimales : deux axes réellement modifiés et reportés exactement, Marpequeue (ID utilisateur marpequeue--axe_2_) et Spirito Sancto (del-spirito-sancto--axe_1_). Marpequeue prolonge son amont de~17,25 px, origine déplacée17,40 px, fin ajustée0,14 px ; Spirito ajoute~16,43 px vers l’aval, terminal déplacé15,28 px. Les autres axes du secteur sont géométriquement équivalents, laissés intacts. Fond incorporé, masque, autres secteurs, identifiants natifs et métadonnées préservés ; aucune coupe ni harmonisation. SVG de corrections et export utilisateur protégés.

Affectations : Marpequeue13_44 désormais couvert par le nouveau tracé ; les trois retraits utilisateur éliminent les écarts Nieves/Ochlockonee/Yellow. Une seule association sans géométrie reste dans l’export revu : Spirito Sancto19_70, distance axiale1,932 px. Le nouveau terminal reste en18_70 et la bouche18_70 est cohérente. Cellule19_70 comporte toutefois~59,82 px² de masque navigable : confirmer son courant de bord ou le supprimer, sans déplacer automatiquement la bouche ni prolonger artificiellement le tracé.

Directions : aucun écart supérieur60° aux tangentes moyennes dans les dix cours de la copie export. Nieves16_58 corrigé45° est cohérent avec~45,1° axial ; aucune vitesse/direction calculée à sa place. Dix bouches avec courant et terminal présents dans la cellule déclarée : May20_82, Arba28_80, Yellow15_43, Flores17_52, Nieves18_58, Spirito18_70, Marpequeue14_43, delCanaveral17_50, StMarks17_66, Ochlockonee18_64. Aucune relation OCEAN à ajouter entre ces bassins indépendants.

Contrôle du masque, distinct des affectations : anciens écarts importants May entièrement hors masque (~140,63 px), Arba de Canaveral entièrement hors masque (~98,05 px), StMarks partiellement hors masque (~33,25 px) ; à compléter dans ZONES_OCEAN_BOUNDS si ces axes doivent être couverts par la navigation. Petits débords delCanaveral3,84 px, Flores1,94 px, Nieves4,17 px, Spirito4,59 px inchangés ; nouveau débord Marpequeue~0,71 px, Yellow/Ochlockonee0. Aucun masque élargi automatiquement. Détail controle-masque.json.

Audit courant actualisé une fois après révision SVG, aucun audit historique relancé :272 diagnostics bruts,84 associations brutes,58 qualifications conservées ;26 écarts restant à examiner dans le natif (23 sans géométrie,3 sans courant). Ce bilan ne représente pas encore l’export revu. Zéro conflit de bouche ni connexion sans contact ;79 déclarations SVG valides,242 objets/214 cours/168 familles inchangés.

Preuves Revue-export-Floride-57 : avant-revision.json.gz, revision-57.json, avant-revue.json.gz, revue-export.json, geometries-revue.json, export-nettoye.js, verification-57.json, controle-masque.json, bilan-restant.json. Vérification indépendante du contenu protégé, index/provenance et tests réels de migration/édition Zone Editor réussis. Contrôle57 et cinq détails générés avec render-fluvial-review.py --lot57, ouverts et inspectés via planche ; Spirito également en pleine résolution. Syntaxe JS, intégrité texte et diff vérifiés, seul avertissement historique _master_table.txt sans saut final. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement. Navigation surfacique reste distincte et à implémenter.

## Lot57 intégré — Floride élargie, surface terminale Spirito Sancto

Utilisateur confirme Spirito Sancto19_70 et signale la surface terminale déjà présente dans le SVG de corrections, omise dans la première reprise. Cette omission est corrigée : del-spirito-sancto--surface est reportée exactement depuis le polygone utilisateur, avec métadonnées natives de surface fluviale et association au cours existant. Aucun nouvel identifiant de cours/famille. Index svgObjects et provenance dérivée synchronisés. Aucun axe coupé ni déplacé ; les deux axes de la révision57 précédente restent exactement préservés.

Surface brute valide513,885 px² ; partie navigable après intersection avec masque501,857 px². Elle couvre18_70 (219,438 px²),18_71 (223,209) et19_70 (59,104), toutes déjà munies du courant Spirito. Contact axe/surface sur53,484 px ; aucun point de routage fixe ni courant surfacique inventé. Courant19_70 à0,9 nd/155° conservé exactement, bouche18_70 inchangée et cohérente. L’écart d’affectation19_70 est résolu par la véritable surface, sans exception artificielle.

Export ocean-hex-grid→Florida.js identique à la passe revue, intégralement vérifié avant intégration : aucun retour de données anciennes hors secteur. Nieves16_58 à45°, vitesse0,84 nd et vecteur0,594/0,594 préservés. Trois cellules strictement vides, sans référence de relation ni bouche, supprimées :11_54,11_60,12_46. Aucun ancrage obsolète supplémentaire. Dix identités du lot marquées validées utilisateur. Dix bouches cohérentes, aucune connexion à inventer entre bassins.

Masque Atlantique du SVG principal synchronisé sur ZONES_OCEAN_BOUNDS utilisateur. Delta local d’emprise(3104,380)–(4071,1698), aire symétrique4115,869 px². Débords axiaux réduits May140,626→4,314 px, Arba98,053→3,198 px, StMarks33,249→9,409 px ; résidus conservés sans élargissement automatique. Nouvelle surface brute comporte12,028 px² hors masque, exclus de sa géométrie navigable par la politique d’intersection, sans modifier le polygone source. Tous les autres objets XML, fond incorporé et métadonnées préservés exactement ; SVG de corrections et export utilisateur protégés.

État final : **14695 cellules,1580 courants,214 cours/168 familles,243 objets SVG (210 axes/33 surfaces),79 déclarations SVG valides**. Audit courant actualisé une fois après intégration, aucun audit historique relancé :263 diagnostics bruts,80 écarts d’affectation bruts,58 qualifications conservées ; **22 écarts d’affectation restant à examiner** (19 sans géométrie,3 sans courant),13 cours/bras et22 cellules concernés. Aucun écart d’affectation dans les dix identités Floride, aucun conflit de bouche ni connexion sans contact. Bilan26 avant intégration à22, ou27 avant la première révision géométrique du lot à22. Les débords de masque restent des diagnostics distincts des associations cours/cellule.

Vérification indépendante exhaustive réussie : natif entier égal à l’export moins trois vides, plus statuts validés, svgObjects dérivé et empreinte SVG. Géométries existantes et XML hors masque/nouveau polygone préservés ; ajout exact de la surface utilisateur. Index/provenance et tests réels de lecture, édition, création et renommage Zone Editor réussis. Syntaxe JS, intégrité texte et diff vérifiés, seul avertissement historique _master_table.txt sans saut final.

Preuves Integration-Floride-57 : avant-integration.json.gz (export, SVG, corrections et bounds avant/après), integration-57.json, verification-57.json, controle-surface-terminale.json, geometries-controle.json, bilan-restant.json et ocean-hex-grid-Florida-base-integree-57.js. Utiliser cette base intégrée pour poursuivre. Contrôle57 et cinq détails régénérés depuis le natif, ouverts et inspectés via planche, Spirito également en pleine résolution. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement. Navigation surfacique reste distincte et à implémenter dans l’import et le routage.

## Proposition après lot57 — affluents du Mississippi, lot58 envisagé

Audit courant/bilan22 et empreintes des sources vérifiés, rapports existants exploités ; aucune relance d’audit global/historique. Le rapport d’intégration50 indique explicitement que les neuf affectations des affluents restent ouvertes. Proposition ciblée sur Ochio/B, Sablomuere/B/C et Ouachita : six cours/bras, trois familles, six axes,71 courants. Neuf associations à arbitrer, soit~41 % des22 écarts d’affectation restants ; ensemble cohérent de tributaires du Mississippi. Les surfaces, bras B, bouches et corrections déjà intégrés du principal restent hors périmètre de modification ; ils servent de référence pour les interfaces.

| Cours | Cellule | Distance à l’axe | Action à arbitrer |
| --- | --- | ---: | --- |
| Ochio | 10_33 | 4,256 px | Affectation hors tracé : vérifier le dessin/masque puis confirmer ou supprimer. |
| Ochio | 9_36 | 0,064 px | Très faible écart de bord : confirmer ou retirer, sans déplacer l’axe pour le diagnostic. |
| Ochio | 9_39 | 0,173 px | Faible écart de bord : même arbitrage. |
| Ochio B | 11_25 | 7,381 px | Écart le plus important du lot : vérifier l’itinéraire du bras et la légitimité du courant. |
| Ochio B | 12_28 | 2,109 px | Affectation latérale sans axe : confirmer ou retirer après contrôle du masque. |
| Ochio B | 12_29 | 2,754 px | Même contrôle, ne pas réattribuer au principal sans preuve. |
| Sablomuere | 20_16 | 0,727 px | Affectation de bord à confirmer ou retirer. |
| Sablomuere | 21_17 | 1,090 px | Affectation de bord à confirmer ou retirer. |
| Sablomuere | 23_16 | 1,079 px | Affectation de bord à confirmer ou retirer. |

Direction à contrôler : Sablomuere25_17 à30° contre tangente moyenne~96,46°, écart~66,46° sur29,34 px. Signal historique laissé ouvert au lot50, pas une instruction d’inventer une direction. Valeur à arbitrer par utilisateur.

Neuf relations OCEAN à préserver/vérifier lors de toute retouche : Ochio→Mississippi8_25 ; Ochio B→Mississippi10_23 ; fork Ochio→B11_30 ; fork Sablomuere→B26_19 ; Sablomuere→Mississippi26_20 ; B→Mississippi27_20 ; Ouachita→Mississippi27_20 ; C→Mississippi26_20 ; fork B→C27_19. Courants source/cible tous présents, aucun conflit de connexion dans l’audit courant. Six terminaux d’affluents sont des jonctions, sans bouche maritime propre : ne pas leur en ajouter. Les six déclarations de contact avec mississippi--surface-2 issues des coupes précédentes sont vérifiées dans l’audit courant et à préserver ; aucun nouveau point de routage surfacique fixe. La cellule27_20 partagée entre Mississippi, Sablomuere B et Ouachita ne justifie aucune fusion d’identités.

Sablomuere B/C et Ouachita n’ont pas d’écart d’affectation ouvert dans le bilan courant : ils complètent la vérification des raccords du lot. Aucun transfert, courant, vitesse, direction ni prolongement de tracé automatique. Après traitement complet des neuf écarts, le reste pourrait passer22→13, à confirmer après export et audit effectifs.

Rapport PROPOSITION-SECTEUR-AFFLUENTS-MISSISSIPPI.md et preuve locale proposition-affluents-mississippi.json. Contrôle58 libre au moment de la proposition, à produire après choix, sans réservation ni PNG à ce stade. Natif et état intégré57 inchangés ; journal88 et suivis continués, aucun nouveau journal, commit, envoi ni déploiement. Navigation surfacique reste distincte et à implémenter.

## Lot58 — première revue des affluents Mississippi, natif inchangé

Première passe ocean-hex-grid→Mississippi.js vérifiée exhaustivement avec le natif intégré57. Registres, bouches, relations et métadonnées identiques ; seules cinq cellules changent, aucune réintroduction hors secteur. Courants retirés en10_33 (Ochio),11_25 (Ochio B),21_17 et23_16 (Sablomuere). Direction Sablomuere25_17 corrigée30°→96°, vitesse0,825 nd inchangée et vecteur exact−0,086/0,820 préservé. Aucun signal angulaire supérieur60° ne subsiste dans les six cours/bras de la copie export.

Quatre cellules devenues strictement vides, sans référence de bouche ni relation, retirées de la copie export-nettoye.js seulement :10_33,11_25,21_17,23_16. Aucun ancrage obsolète supplémentaire. Copie14691 cellules/1576 courants (67 courants sectoriels) ; natif inchangé14695 cellules/1580 courants, SVG et masque inchangés. Export utilisateur protégé par empreinte. Aucun audit global ni historique relancé ; bilan natif reste22 écarts d’affectation.

Cinq affectations sans intersection axiale restent à confirmer : Ochio9_36 à0,064 px et9_39 à0,173 px ; Ochio B12_28 à2,109 px et12_29 à2,754 px ; Sablomuere20_16 à0,727 px. Toutes comportent une portion de masque navigable, respectivement26,663 /7,609 /92,389 /52,471 /9,119 px². Le masque présent appuie la vérification visuelle sans constituer à lui seul une attribution au cours : confirmer les courants de bord ou retirer ceux jugés excédentaires, sans déformer les axes ni transférer les identités automatiquement. Aucun autre écart d’affectation sur le secteur dans la copie revue.

Neuf raccords de l’export préservés avec courants source/cible : Ochio→Mississippi8_25, B→Mississippi10_23, fork Ochio→B11_30 ; fork Sablomuere→B26_19, principal→Mississippi26_20, B→Mississippi27_20, Ouachita→Mississippi27_20, C→Mississippi26_20 et fork B→C27_19. Six terminaux d’affluents sont exactement aux interfaces de mississippi--surface-2, déclarations existantes inchangées. Forks Ochio/B et Sablomuere/B se rencontrent ; B/C reste à~0,013 px, contact historique local déjà admis par l’audit courant, aucune nouvelle tolérance ou déclaration ajoutée. Pas de bouche maritime propre aux affluents, aucune à créer. Courants distincts de Mississippi, Sablomuere B et Ouachita en27_20 préservés, aucune fusion.

Preuves Revue-export-Affluents-Mississippi-58 : avant-revue.json.gz, revue-export.json, geometries-revue.json (Mississippi en référence), export-nettoye.js, verification-revue-58.json. Vérification indépendante : export entier comparé, copie exacte moins quatre vides, sources natives et utilisateur intactes, aucun courant hors secteur modifié. Contrôle58 et quatre détails Ochio/OchioB/Sablomuere/confluences produits avec render-fluvial-review.py --lot58, ouverts et inspectés via planche, OchioB également en pleine résolution. Syntaxe JS, intégrité texte et diff vérifiés, seul avertissement historique _master_table.txt sans saut final. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement. Navigation surfacique reste distincte et à implémenter.

## Lot58 intégré — affluents Mississippi

Export ocean-hex-grid→Mississippi.js identique à la passe revue, intégralement comparé avant intégration ; aucune donnée ancienne réintroduite hors secteur. Cinq affectations de bord explicitement confirmées conservées : Ochio9_36/9_39, OchioB12_28/12_29, Sablomuere20_16. Six identités du lot (Ochio/B, Sablomuere/B/C, Ouachita) marquées validées utilisateur. Direction Sablomuere25_17 à96°, vitesse0,825 nd et vecteur exact−0,086/0,820 intégrés sans recalcul.

Quatre cellules strictement vides, sans référence de bouche ni relation, supprimées :10_33,11_25,21_17,23_16. Nettoyage des mouthCellKey obsolètes contrôlé sur les six identités : aucun ancrage obsolète supplémentaire, aucun champ à retirer. Neuf raccords préservés avec courants source/cible et interfaces géométriques existantes ; aucune bouche maritime propre aux affluents. Aucune fusion des courants partagés en27_20, aucune nouvelle déclaration ni tolérance SVG, aucune coupe.

État final : **14691 cellules,1576 courants,214 cours/168 familles,243 objets SVG (210 axes/33 surfaces),79 déclarations SVG valides**. SVG principal inchangé octet pour octet ; géométries, métadonnées, fond incorporé et masque conservés. Sources utilisateur/export protégés ; données physiques hors secteur inchangées. Navigation surfacique reste distincte et à implémenter dans l’import et le routage.

Audit courant actualisé une fois après intégration, sans relancer les audits historiques :255 diagnostics bruts,76 associations cours/cellule brutes,63 qualifications conservées ; **13 écarts d’affectation restant à arbitrer** (10 sans géométrie,3 sans courant),10 cours/bras et13 cellules concernés. Aucun écart restant dans les six identités du lot ; zéro conflit de bouche ni connexion sans contact. Bilan22→13, soit neuf associations traitées par quatre retraits et cinq confirmations de bord. Les diagnostics de masque et de couverture globaux ne sont pas ajoutés à ce décompte d’arbitrages.

Vérification indépendante exhaustive réussie : natif entier égal à l’export moins quatre vides, plus statuts de validation et SHA SVG dérivé inchangé. Cinq affectations confirmées et valeurs physiques exactes préservées, sources/SVG/masque inchangés. Index/provenance et tests réels de lecture, édition, création et renommage Zone Editor réussis. Syntaxe JS, intégrité texte et diff vérifiés ; seul avertissement historique _master_table.txt sans saut final.

Preuves Integration-Affluents-Mississippi-58 : avant-integration.json.gz, integration-58.json, verification-58.json, bilan-restant.json et ocean-hex-grid-Mississippi-base-integree-58.js. Utiliser cette base intégrée pour poursuivre. Contrôle58 et quatre détails régénérés depuis le natif, ouverts et inspectés via planche. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement.

## Dernière passe envisagée — les13 écarts après lot58

Audit courant et bilan13 vérifiés par empreintes, mesures locales du SVG principal et des hexagones, aucun audit global/historique relancé. Dix associations avec courant sans axe : Barania50_9 à0,794 px (aucun masque), BraveNorth32_18 à2,188 px, Carrizal67_31 à0,314 px près de l’origine, Coyuquilla64_14 à0,036 px, deLosYopes58_17 à1,606 px, Meracaybo101_119 à1,081 px, Pato114_132 à0,173 px,115_129 à2,018 px,115_134 à2,274 px (aucun masque), Testa92_49 à0,295 px. Confirmer les affectations de bord ou supprimer les courants excédentaires ; pour Barania/Pato sans masque, vérifier aussi ZONES_OCEAN_BOUNDS si maintien, sans déplacer artificiellement les axes.

Trois associations géométriques sans courant : lacMaracaibo92_119 (211,110 px²) et92_120 (8,436 px²), surfaces seules dont l’absence de courant peut être explicitement conservée ; Vergues94_69, passage axial1,458 px et courant Auzuelos présent. Confirmer l’absence de courant Vergues sur ce faible passage, ou revoir son attribution sans remplacer aveuglément Auzuelos. La bouche Vergues93_69 est distincte d’Auzuelos94_70 ; aucun raccord entre eux à inventer. Les raccords Chama98_120 et Meracaybo99_121 avec le lac restent cohérents. Aucune vitesse/direction proposée automatiquement.

Preuve locale derniere-passe-13-ecarts.json. Natif, SVG, masque et export utilisateur inchangés ; aucune décision encore appliquée pour ces13 cas. Le décompte13 porte sur les associations cours/cellule restant à arbitrer, pas sur tous les diagnostics bruts de masque/couverture. Journal88 et suivis continués, aucun nouveau journal/commit/envoi/déploiement.

## Clôture lot59 — dernière passe des13 associations OCEAN

Utilisateur confirme les trois absences de courant (lac Maracaibo92_119/92_120, Vergues94_69), sept affectations (Barania50_9, Brave North32_18, Coyuquilla64_14, Meracaybo101_119, Pato114_132/115_129, Testa92_49) et indique avoir retiré les courants inappropriés. Nouvel export ocean-hex-grid→corrections.js trouvé dans le dossier courant, comparé exhaustivement avant intégration : exactement trois cellules changées, aucune donnée ancienne réintroduite hors de ces retraits. Carrizal67_31, de los Yopes58_17 et Pato115_134 deviennent strictement vides ; elles sont supprimées après vérification de l’absence de référence de bouche ou connexion.

Sept affectations et trois absences de courant conservées exactement ; courant Auzuelos94_69 préservé, aucune attribution Vergues inventée. Dix identités concernées marquées validées utilisateur. Aucune modification de vitesse, direction, vecteur, bouche, raccord ou géométrie ; aucun courant ajouté aux surfaces. Vérification des ancrages obsolètes : aucun champ supplémentaire à retirer, mouthCellKey Brave38_23 encore valide et conservé. Export utilisateur, SVG de corrections et sauvegarde protégés. L’ancien export Mississippi a été retiré du dossier par l’utilisateur entre les passes ; son contenu exact reste dans les archives historiques58, aucune restauration ni réimportation effectuée.

État final : **14688 cellules,1573 courants,214 cours/168 familles,243 objets SVG (210 axes/33 surfaces),79 déclarations SVG valides**. SVG principal inchangé octet pour octet ; fond incorporé, métadonnées, masque et autres secteurs préservés. Empreinte SVG inchangée. Barania50_9, confirmé sans masque recoupant la cellule, est une décision d’affectation ; aucune déformation de l’axe ni modification silencieuse du masque pour masquer ce diagnostic.

Audit courant actualisé une fois, aucun audit historique relancé :249 diagnostics bruts,73 associations brutes désormais toutes qualifiées ; **zéro écart d’affectation restant à arbitrer**, zéro conflit d’embouchure et zéro connexion sans contact. Bilan13→0 par trois retraits, sept confirmations de bord et trois absences de courant confirmées. Classification des73 diagnostics d’association conservés :34 précisions de bord/historiques,7 terminaux/interfaces,30 recouvrements purement surfaciques,1 passage axial sans courant confirmé (Vergues),1 traversée géométrique exacte (Coyuq historique). Aucun diagnostic brut supprimé artificiellement de l’audit. Les diagnostics de géométrie/masque restent consultables et distincts de cette clôture des associations cours/cellule ; la navigation surfacique dans l’import et le routage reste à implémenter comme chantier séparé.

Vérification indépendante exhaustive réussie : natif entier égal au nouvel export moins trois vides, plus statuts de validation et SHA SVG dérivé inchangé ; valeurs physiques et contenus hors secteur identiques. Sept présences et trois absences de courant revérifiées, aucune fusion avec Auzuelos. Index/provenance et tests réels de lecture, édition, création et renommage Zone Editor réussis. Syntaxe JS, intégrité texte et diff vérifiés ; seul avertissement historique _master_table.txt sans saut final.

Preuves Cloture-OCEAN-59 : avant-integration.json.gz, integration-59.json, verification-59.json, geometries-controle.json, bilan-restant.json et ocean-hex-grid-base-cloture-59.js. Utiliser cette base intégrée pour poursuivre. Contrôle59 sous forme de planche finale de huit régions et huit détails générés avec render-fluvial-review.py --lot59, ouverts et inspectés. Journal88 et suivis continués ; aucun nouveau journal, commit, envoi ni déploiement.

## Triage du masque après clôture59 — analyse sans correction native

Audit courant vérifié,116 diagnostics axiaux étudiés par mesures locales, pas de relance historique. Distinguer longueur cumulée hors masque et éloignement latéral, puis croisement avec les cellules attribuées au même cours. Proposition documentaire :17 lacunes franches (Barania/B/C, Chiriquí/Viejo/David, Pato/B, Bariquicometo/B/C, Orénoque C/D, Zuata, CaturiVoari, Marateka, CorretineB) ;38 candidats à qualification de bord/amorce sans retouche ;17 longs décalages minces à contrôler (notamment Brave North, Rivière aux Vaches, Dulce) ;44 autres écarts locaux à contrôler. Les seuils de triage ne sont pas des tolérances runtime et aucune qualification n’est appliquée automatiquement. Les limites amont non navigables doivent être explicites : ne pas couvrir toutes les queues graphiques par principe.

33 surfaces ont une aire praticable positive,21 présentent une partie brute exclue par la politique d’intersection avec le masque ; aucun élargissement automatique ni courant inventé. Triage-masque/TRIAGE-MASQUE.md, mesures-masque.json, geometries-triage.json, triage-propose.json et CSV détaillent les116 axes. Dix détails et planche de masque générés, ouverts et inspectés. Sources natives/audit/fond/masque/courants inchangés, bilan d’affectations0 conservé. Journal88 et suivis continués ; aucun nouveau journal/commit/envoi/déploiement. Navigation surfacique reste distincte.

## Masque60 — contours actualisés, quatre exclusions non navigables

ZONES_OCEAN_BOUNDS utilisateur synchronisé exactement dans les chemins Atlantique et Pacifique du SVG principal. Courants, cellules, registres, géométries, fond incorporé et autres métadonnées conservés ; seules coordonnées de contrôle du raccord OrénoqueB vers surface aval actualisées pour tenir compte du masque : écart0,04213 px, tolérance locale0,5 px inchangée,79 déclarations vérifiées. Exclusions utilisateur documentées : Barania/B/C et lac de Mexico inaccessibles et non navigables, à ignorer dans le triage de correction ; aucun courant supprimé ni fonctionnalité de routage ajoutée.

Audit courant actualisé, aucun audit historique relancé.112 diagnostics axiaux bruts,3 axes Barania exclus,109 à suivre :1 lacune franche BariquicometoC115_140/116_138 (19,83 px cumulés,9,19 px maximal brut/6,67 px dans cellules attribuées),48 candidats à qualification sans retouche,16 décalages longitudinaux,44 autres écarts locaux. Treize des quatorze anciennes lacunes franches navigables réduites ou disparues selon le triage. Brave North934,84→128,19 px hors masque. Bilan d’affectations reste0, bouche/raccord sans conflit. Les48 qualifications restent proposées, pas automatiquement appliquées.

Topologie Pacifique : trou91 hors coque en697,2134, secteur du lac de Mexico, déjà présent avant cette passe. Conserve les coordonnées utilisateur et documente l’anomalie structurelle ; aucun élargissement du lac non navigable. Rapport Masque-60/MASQUE-60.md, preuves avant/après, tableau exhaustif, quatorze vues et planche. Vérification indépendante, index/provenance et tests de migration/édition réussis ; syntaxe/intégrité/diff vérifiés. Journal88 et suivis continués ; aucun nouveau journal/commit/envoi/déploiement. Navigation surfacique distincte.

## Masque61 — Bariquicometo C et six autres secteurs repris

Seul contour Atlantique de ZONES_OCEAN_BOUNDS modifié et synchronisé exactement dans le SVG principal, delta symétrique1888,972 px². Pacifique, fond incorporé, tracés, surfaces brutes, cellules/courants/registre et déclarations préservés ; seul SHA SVG dérivé actualisé. Exclusions Barania/B/C/lac de Mexico maintenues, aucune qualification nouvelle appliquée automatiquement.

Bariquicometo C, Palmas dos Bogas, Candelaria et De Aluerado entièrement couverts. Restes Tondelo6,898 px cumulés/0,522 px latéral en67_34 ; Meracaybo7,378 px/0,659 px en102_119/102_120, terminal99_121 résolu ; SanJuanMonagas2,003 px/0,040 px en98_143. Aucun cas au-delà5 px dans cellules attribuées hors secteurs exclus : plus de lacune franche selon le triage.108 diagnostics axiaux bruts dont3 Barania exclus,105 à suivre :48 candidats à qualification,15 décalages longitudinaux,42 écarts locaux. Priorités suivantes GrandeDelDarien~3,00 px, Xagua2,83, Chequapeque2,66, Ovarabiche2,56, Nieves2,50, Guazacoalco2,40, Tabasco B2,32, puis Tabasco/delCanaveral~2,23 ; cellules détaillées dans Masque-61/MASQUE-61.md et CSV.

Audit courant actualisé une fois, aucun audit historique relancé :241 diagnostics bruts,73 associations qualifiées, zéro affectation à arbitrer, bouche/raccord sans conflit,79 déclarations SVG valides.14688 cellules/1573 courants inchangés. Vérification indépendante, index/provenance, tests de migration/édition, syntaxe/intégrité/diff réussis. Quatorze vues et planche générées, détails Bariquicometo C/Tondelo inspectés. Journal88 et suivis continués ; aucun nouveau journal/commit/envoi/déploiement. Navigation surfacique toujours distincte.


## Étape 3b — réseau fluvial intégré au pilote (19/12, commit a2a61df)

- `navigation-jaillot.js` : section « Réseau fluvial ». Les rails sont parcourus sans contrôle de masque, au courant de leur cours. Les surfaces passent par une grille fine de 4 px (polygone ∩ masque), puis un Dijkstra géométrique et un lissage. Les départs et arrivées en rivière sont rattachés au rail le plus proche (12 px au plus) ou à la surface qui les contient.
- Raccords mer ↔ réseau **précalculés par le générateur** (`raccordsMer`). Le runtime ne calcule que leur physique, ce qui fait passer une route impossible de 33 s à environ 16 s. Le court prolongement entre une embouchure dessinée à terre et l'eau porte le cours du fleuve : plus aucun segment refusé dans le corpus.
- Une embouchure atteinte depuis la mer ne peut pas relancer vers un autre nœud maritime : le réseau fluvial n'est pas un raccourci entre deux mers.
- Corpus `rails-v4` (profil complet) :
  - Toutes les routes maritimes et côtières réussissent, y compris CO-01, qui réussit désormais.
  - Routes fluviales : FL-01 129 nm, FL-02 268,6 nm, FL-03 (Granada) 390,7 nm, FL-05 86 nm et FL-09 211,4 nm réussissent.
  - FL-04, 06, 07, 08 et 10 échouent encore. Il leur manque un repère ou une rade (étape 3d).
- Ouvertures sans raccord mer (5) :
  - embouchures Ovarabiche (n343) et suere-ou-blewfield (n408) ;
  - deux petits portails à Charleston ;
  - un portail à St Anns.
- Reste à faire :
  - contrôle visuel avec `rendre-routes.py` ;
  - coût des échecs exhaustifs, environ 16 s, dont environ 9 s dans `segmentRaccourciUtilisable`, une partie préexistante ;
  - étape 3d : repères et rades fluviales avec Ronan.


## Étape 3b bis / 3d — physique fluviale, surfaces, lacs maritimes, repères (20/12)

- **Courant sur les rails** : il est lu dans les cellules OCEAN (`fluvialCurrents`). Le rail ne porte que l'identifiant du cours, qui sert à choisir la bonne entrée de la cellule. Audit `audit-courants-rails.js` : 99,9 % de la longueur des rails est couverte. Seule exception, Chiriqui, couvert à 56 % : il faut compléter OCEAN ou recadrer le rail.
- **Physique fluviale (décision de Ronan)** : sur les rails et dans les surfaces, le vent est ignoré. Vitesse = vitesse moyenne du navire + composante du courant le long du segment, avec un plancher de 1 nœud (touage, halage). Code : `vitesseFluvialeSegmentNoeuds`.
  - Cause : avant, 258 arêtes sur 295 n'étaient franchissables que dans un sens, faute de pouvoir louvoyer sur un tracé imposé.
  - Le coefficient fluvial par navire est retenu comme idée, mais pas implémenté.
- **Grille des surfaces** : le polygone de la surface fait foi pour l'eau. On ignore les terres de ZONES_DATA qui débordent la surface (le continent, qui ignore les fleuves) ; seules les îles qu'elle contient entièrement restent des obstacles. Avant ce changement, Caslipa, l'Orénoque amont, Dulce, etc. avaient une grille vide. Audit : `audit-surfaces.js`.
- **Lacs maritimes** (`LACS_MARITIMES` : lac-nicaragua, lac-maracaibo, décision de Ronan) :
  - Leurs surfaces sont marquées `maritime`. Le runtime ne les traite pas comme des surfaces : on y navigue par la grille OCEAN, avec le vent.
  - Chaque nœud de leur bord reçoit des raccords vers les nœuds macro du lac. Quand l'approche maritime échoue (goulet de Maracaibo), le raccord est tracé dans le polygone du lac.
  - La règle « pas de rebond mer → ouverture → mer » ne s'applique pas à ces nœuds.
- **Générateur** : repli `routeFineRegionale` pour les raccords mer. Il ne reste que 3 ouvertures sans raccord : meracaybo n316, deux petits portails à Charleston, et St Anns.
- **Repères validés et posés** (`rade`) :
  - lac Izabal [2028, 3209] ;
  - Santo Tomé de Guayana [7123, 4729] ;
  - Fort Kyk-Over-Al [7827, 4626] ;
  - Fort San Lorenzo [3889, 4266] ;
  - Venta de Cruces [4014, 4321] ;
  - Puebla [793, 2358].
- **Corpus** : FL-10 part désormais d'Acapulco. Le Rio de los Yopes se jette dans le Pacifique, donc Veracruz → Puebla est impossible.
- **Résultats `rails-v7`** (profil complet, plus FL-10) : **toutes les routes possibles réussissent** (28 sur 28 avec FL-10) et les 3 impossibles échouent bien.
  - Les temps fluviaux augmentent nettement en remontée : FL-01 passe de 24 à 72 h, ce qui est plus réaliste sans vent portant.
  - Contrôle visuel fait : FL-01 à 07, FL-10, CO-01.
- **Points à surveiller** :
  - Dans le lac Nicaragua, la route (par la grille OCEAN, peu dense) fait un détour par la rive sud.
  - Dans le delta de l'Orénoque, le tracé coupe peut-être des îles qui ne sont ni dans le masque ni des îlots isolés de ZONES_DATA.
  - Une route impossible met encore environ 15 s à échouer.


## Garde-fou des bassins (20/12, idée de Ronan généralisée)

- **Bassins** : ce sont les composantes connexes du graphe complet, grille OCEAN plus réseau fluvial (rails, surfaces, raccords mer). On les calcule sur la seule géométrie : `segmentNavigable` avec une marge de 0, sans vent. Fonctions : `getBassins()` et `bassinDuNoeud()`. Le cache est invalidé quand la grille change (navire, niveau Nav, hauts-fonds).
  - Construction : environ 0,4 s, une fois par grille.
  - Résultat : 17 bassins. Atlantique et Caraïbes : 9 835 nœuds macro. Pacifique : 2 452. Le reste est fait de petits bassins isolés de 1 à 4 nœuds.
- **`calculerRoute`** : si aucun point d'accroche du départ ne partage un bassin avec un point d'accroche de l'arrivée, la fonction échoue tout de suite. Message : « Aucune route possible : … bassins sans communication. »
  - IM-02 (Nassau → Acapulco) : 171 ms à chaud, contre environ 15 s avant.
  - IM-03 (Cartagena → Panama) : 72 ms, contre environ 15 s.
  - Toutes les autres routes du corpus sont identiques à `rails-v7`.
- **`premierPointHorsBassin(points)`** : tous les points de l'itinéraire (départ, étapes, arrivée) doivent partager un bassin commun. La fonction renvoie l'indice du premier point incompatible, ou -1 si tout va bien. `tracerMultiEtapes` l'appelle avant tout calcul de segment, avec un message qui nomme le point en cause.
- **API** : `NavigationJaillot.bassinsDuPoint(point)` et `premierPointHorsBassin(points)` sont exposées.
- **Chantier futur (Ronan)** : dans le calculateur, dès qu'un point est choisi, ne proposer pour les autres points que des destinations du même bassin. On pourra s'appuyer sur `bassinsDuPoint`.
- **Rappel** : `dev` n'est pas prêt pour `main`. Il reste à régler les paramètres et leurs poids respectifs (vent, courant, etc.), et à terminer certaines fonctions.
