# REPRISE 94 — Nettoyage du dépôt et du dossier parent (session du 22/12/2026 au soir)

Session hors série de rangement. Seul changement visible : rails et maillage régénérés le 23/12 (§ 7). L'état fonctionnel reste celui de REPRISE_93 et REPRISE_92. Ce document existe aussi dans les documents du projet, sous `claude/REPRISE_94.md`.

## 1. Où sont les archives

`C:\AI\Site Pavillon Noir\Accessoires site pavillon noir\Archives\`, hors dépôt :

- `depot-2026-12-22\` : 268 fichiers retirés du dépôt (80,9 Mo), arborescence d'origine conservée, `inventaire.json` (SHA-256, commit source). Ils restent aussi dans l'historique Git.
- `dossier-parent-2026-12-22\` : 177 éléments déplacés (369,5 Mo), plus `Audit-OCEAN.zip` et `Controles.zip`, `inventaire.json`.

Les journaux et reprises antérieurs citent des chemins d'avant ce rangement : chercher le fichier au même chemin relatif dans ces deux dossiers.

## 2. Dépôt

**Archivé** : `Archives/` en entier (l'ancien pilote le 23/12, § 7) ; 175 fichiers à la racine de `tools/` (surtout des scripts fluviaux ponctuels) ; `tools/fluvial-research/` sauf deux fichiers ; `tools/fluvial-currents/` ; `tools/coastal-navigation/` ; `tools/bathymetrie/output/` sauf `global/` ; résultats suivis de `tools/pilote-corpus/resultats/`. Caches Python supprimés et ignorés.

**Gardé, parce qu'encore utilisé :**

| Fichier | Raison |
|---|---|
| `tools/sync-ocean-hex-grid-ocean-bounds.js` | Synchronisation de la grille avec `oceanBounds`. |
| `tools/bathymetrie/` et `output/global/` | Chantier non terminé ; `prioritize_gebco_global.py` lit `output/global/`. |
| `tools/zones-vent*` | À laisser tel quel (décision de Ronan). |
| `Journal/` en entier | Décision de Ronan. |

## 3. Dossier parent

- `Prompts\` ne contient plus que les feuilles de route bathymétrie et océanographie.
- `Reference-fluviale-2026-12-14\Audit-OCEAN\` n'existe plus : son dernier dossier, `Migration-index\`, a été archivé le 24/12 avec `fleuves-data.js` (§ 16).
- `Outils generation\` : les scripts et essais de courants de juin-juillet sont archivés. Reste `svg_to_zones.py`, la bathymétrie et, dans `Sources\`, le fichier Copernicus `.nc`, les vents NCEP, `courants-copernicus-quiver.svg` et `courants-marionnette.svg` (lus par la bathymétrie).

## 4. Contrôles

Identiques avant et après : `verifier-routes.js` (0 route différente), `tester-worker.js` (12 identiques, 0 écart). Harnais de l'ancien pilote chargé, syntaxe des fichiers JS et liens locaux des pages vérifiés. `audit-text-integrity.js --strict-eol` : 3 erreurs antérieures (`vents-ncep*.json`), contre 4 auparavant.

Non exécuté, car il réécrit des données : `generer-rails.js`. Ses fichiers d'entrée ont été vérifiés présents.

## 5. Points ouverts

- Points ouverts de REPRISE_93, § 7, inchangés.

## 6. Complément (accord de Ronan)

- Archivés aux mêmes chemins relatifs, hors inventaires : `tools/pilote-maillage/assembler-module.js` et, depuis `Reference-fluviale-2026-12-14\`, quatre JPEG non liées, `apercu-reference-fluviale.jpg`, la copie `- backup.svg`, les `diagnostic-*.json` et `Diagnostic-Panuco\`.
- `Reference-fluviale-2026-12-14\` ne garde que le SVG principal, le SVG de corrections de Ronan, `381AA961.jpeg` et, dans `Audit-OCEAN\Migration-index\`, `identites-svg.json` et `familles-svg-suivi.json`. Tous ses documents de session et son sous-dossier `Archives\` sont archivés. Ronan y travaille régulièrement : ne plus y laisser de document de session.
- `pavillon-noir-reference-fluviale-corrections-passes.svg` archivé : ses passes sont dans le SVG principal.
- `Sources SVG\` : `oceanBounds.svg` (19/07) est la dernière de sa série mais **n'est plus à jour** : la référence du masque est `ZONES_OCEAN_BOUNDS` (`js/zones-data.js`), retouchée jusqu'en décembre. Ne pas régénérer `zones-data.js` depuis ce SVG avec `gen_sea_data.py`. `README.txt` réécrit : il indique le fichier de référence. Les quatre anciennes versions, `overlay-maritime-rognage.svg` et le sous-dossier `Archives\` sont archivés.
- Archivés ensuite de `Sources SVG\` : `oceanBounds.svg`, `earthBounds-01.svg`, `jaillot-1708 - ContourGlobal+fleuves.svg` et `jaillot-1708 - Fleuves-centerlines.svg`.
- `gen_sea_data.py` archivé (ses sources le sont, et `sea-data.js` n'existe plus) ; `Outils generation\README.txt` réécrit.
- `gen_zones_data.py` archivé : lancé sur `js/zones-data.js`, il n'aurait gardé que `ZONES_DATA`. 36 scripts archivés capables d'écrire dans le projet sont neutralisés en `.old` (liste dans `Archives\LISEZMOI.txt`).
- En-tête de `js/zones-data.js` corrigé (`Édité dans Zone Editor ; ne pas régénérer`). L'empreinte du fichier étant contrôlée, le maillage a été régénéré par `generer-tout.js` : géométrie strictement identique, seul le manifeste change.
- Branches locales supprimées : `backup/dev-before-repair-20260719` (`cfb8265`), `claude/zone-editor-nav-limits-01bhr7` (`8aecd84`), `claude/code-natural-language-question-fbc42d` (`71dd6da`, dont la REPRISE_71 est identique à celle du Journal).

## 7. `generer-rails.js` indépendant de l'ancien pilote (23/12/2026)

Demande de Ronan : ne plus dépendre de fichiers obsolètes. Le dossier `Archives/` n'existe plus dans le dépôt ; l'ancien pilote est dans `Archives\depot-2026-12-22\Archives\`, hors dépôt.

- **Avant** : les raccords mer étaient des routes d'approche complètes, calculées par l'ancien pilote vers les nœuds de sa grille. `reseau.py` n'en lit que les 96 premiers pixels.
- **Maintenant** : `tools/fluvial-rails/raccords-mer.js` trace localement jusqu'à 8 amorces par ouverture vers l'eau libre (et dans le lac, pour Maracaibo et Nicaragua), à partir du masque et des surfaces seulement. Le champ `cellule` des raccords a disparu ; rien ne le lisait.
- **`reseau.py`** : une embouchure dessinée dans une surface de son propre cours (Madalena, Panuco, St Anns) y est rattachée directement. Auparavant, ce cas ne marchait que si un raccord inutilisable était fourni.
- **`--sans-ecriture`** n'écrit plus le rapport non plus.

**Comparaison ancien / nouveau générateur**, sur le même SVG et dans une copie du dépôt : mêmes nœuds, arêtes et surfaces ; mêmes ouvertures reliées ; 0 ouverture sans raccord (5 avant). Kingston ↔ 78 ports, 4 profils, 624 trajets : mêmes réussites et mêmes échecs, écart de durée médian nul, extrêmes −3,2 % et +2,0 %. Temps de calcul moyen 704 → 732 ms. Routes témoins toutes conformes, écarts de −4,3 % à +1,3 %.

**Données régénérées et validées par Ronan dans le navigateur (23/12)** : `js/fleuves-rails.js`, `js/pilote-maillage-data.js`, et référence des routes réenregistrée.

- Axes et surfaces identiques à ceux du 19/12 : le SVG principal n'avait changé que par les passes, déjà lues par `generer-passes.js`. Les écarts de durée viennent du nouveau tracé des amorces.
- Un portail de plus au bord du lac Nicaragua (2975,8 ; 4020), dû au classement « côtière + fluviale » : il donne sur une poche d'eau fermée, sans effet. Frégate, galion et flûte restent interdits vers Granada.
- **Point clos** : les raccords mer manquants de REPRISE_90 et 92 (Meracaybo, Charleston, St Anns). Plus aucun raccord manquant ; St Anns passe par sa surface fluviale.

## 8. Le maillage ne dépend plus que du masque (23/12/2026)

**Décision de Ronan** : le maillage dépend du masque `ZONES_OCEAN_BOUNDS` et des rails, pas des territoires de `ZONES_DATA`. Les îlots sont dans le masque, mieux définis.

- `domaines.py` ne retranche plus les îlots de `ZONES_DATA` aux surfaces fluviales ; `exporter-sources.js` ne les exporte plus.
- `tools/pilote-maillage/empreintes.js` : empreinte du contenu du masque, et non du fichier `zones-data.js` entier. Une retouche de frontière, de haut-fond ou de commentaire ne déclare plus le maillage périmé. Contrôle : `exporter-donnees.js --verifier`.
- Si le masque change : `generer-rails.js`, puis `generer-tout.js`.
- Effet : les 27 îlots concernés (Mississippi, Orénoque, San Juan, rade de Charles Town) sont tous présents dans le masque. Les chenaux y sont un peu plus larges (+1 % à +15 % de surface d'eau selon le cours). Deux trajets témoins changent, de moins de 0,3 % : Portobelo → Granada et FL-06. Référence des routes réenregistrée.

## 9. Faux accès à la mer dans les bras de fleuve (23/12/2026)

**Constat de Ronan** : Portobelo → Granada fait un large détour par le nord, puis entre dans le San Juan par le plus petit bras du delta.

- **Le détour est normal.** La grille de courants porte vers l'est le long de Veragua (environ 1 nœud), vers l'ouest plus au nord. De Portobelo à l'embouchure, hiver, Nav 5 : 98 h par le nord, 149 h par la côte. Aucune pénalité de manœuvre n'a été ajoutée.
- **L'entrée par le petit bras était un défaut.** `generer-rails.js` créait un portail mer là où un axe quitte une surface fluviale : le navire remontait le bras « par la mer », plus vite que par le rail. Règle appliquée : le rail prime sur le masque, donc pas de portail à la sortie d'un rail (`DEMI_BRAS_PX`). Six portails retirés : Charles Town (2), Colorado, lac Nicaragua, Orénoque (Amachara), Panuco. Le SVG et le masque sont inchangés.
- **Effet** : un seul trajet témoin change, Portobelo → Granada, 345,2 → 356,8 h. Référence réenregistrée.
- Le Cúchulainn entre maintenant par le rail `colorado-bras-1` (356,6 h), devant `colorado-bras-2` (360,9 h) et l'embouchure principale (366,8 h) : tous à 0,5 nœud, le bras 1 est plus court de 5 milles. D'où la décision suivante.
- **Décision de Ronan** : `colorado-bras-1` et `colorado-bras-2` limités à la **Cat 1** (`catMax` en `91_68`). Trop modestes pour porter un nom sur la carte, ils restent un raccourci pour les pirogues, fermé aux navires proprement dits. Le Cúchulainn (Cat 2) entre par l'embouchure principale.
- `constructifs.json` ne cite plus d'identifiants de nœuds, qui changent à chaque génération ; `approches.py` retrouve le portail par sa position.

## 10. Niveaux de Navigation et encombrement (23/12/2026)

- **Décision de Ronan** : les courants comptent à partir du **Nav 2**, avec le vent (auparavant Nav 1). En Nav 1, le calcul se fait à l'estime : l'aller et le retour se valent. Guide mis à jour, dans les deux copies.
- **Bug corrigé** : l'encombrement (72 % pour le Cúchulainn) était converti en tonneaux d'après le tonnage total sous Nav 2, puis comparé au tonnage utile au-dessus. Un premier calcul à bas niveau laissait donc un malus de surcharge (Portobelo → Granada, Nav 5 : 383 h au lieu de 368 h). L'encombrement se rapporte maintenant toujours au tonnage utile (`capaciteUtileNavire`) ; le niveau ne règle que l'affichage de la fiche.
- **Décision de Ronan** : le Pilote Automatique est **ouvert à tous dès le Nav 0**. Le verrou réservé au mode MJ (`accesPiloteAutomatique`) est supprimé. Guide mis à jour, dans les deux copies.

## 11. Bahamas et Caicos (23/12/2026)

- **Prochain navire des PJ** : goélette à huniers (Cat 3, 3,5 m), au prochain scénario. Modifier la fiche `navire-pj` plutôt que pointer vers celle du catalogue.
- **Banc des Bahamas redessiné par Ronan** d'après la carte Jaillot : cinq contours séparés, chenal Nord-Est de la Providence ouvert entre Abaco et Eleuthera. **Banc de Caicos ajouté** (visible au Nav 1 ; Cat 1-2 libres, Cat 3 à partir du Nav 4), fiche remplie.
- **Bug corrigé** : `getIndexHautsFonds` fondait les contours d'un haut-fond en une seule liste et prenait les suivants pour des trous. Seul le premier contour (Petit Banc) comptait pour savoir si un point est sur le banc. Une entrée par polygone maintenant ; `normaliserZoneSea` supprimé.
- **Effet** : goélette Nassau → Kingston au Nav 1, 714 → 577 milles (483 au Nav 0) ; Nassau → Charles Town, 460 → 392 milles. Cinq trajets témoins changent (−3,4 % à +0,7 %), tous conformes. Référence réenregistrée.
- **Harbour Island** : sa rade est maintenant juste hors du banc (8 px), donc ouverte à toutes les catégories, sans passe. Sources : mouillage de 18-19 pieds à marée basse, navires de 200 tonneaux au plus (Chadwell 1707) ; deux navires de 90 tonneaux de Boston vus sur place en 1717 (Musson). **Décision de Ronan** : port laissé ouvert à tous.

## 12. Accès par tirant d'eau (23/12/2026)

**Décision de Ronan** : les hauts-fonds et les cours d'eau se règlent en mètres de tirant d'eau, plus en catégorie de taille.

- **Champs** : `tirantMax`, `tirantMaxNav` (avec `passageNav`) dans `ZONES_SHOAL` ; `tirantMax` sur les courants fluviaux d'`OCEAN_HEX_GRID` (hérité vers l'amont, 2,5 m par défaut, 99 = libre). `catMax` et `catMaxNav` n'existent plus.
- **Conversion** : Cat 1 → 1,5 m ; Cat 2 → 2,5 ; Cat 3 → 3,5 ; Cat 4 → 5 ; Cat 5 → libre. Les mentions de catégorie plus haut dans ce document se lisent avec cette table.
- **Navire** : `tirantEauPassage` prend le tirant dérives relevées quand il existe. L'exception « une catégorie de moins » des navires fluviaux est supprimée. `categorieTaille` ne sert plus qu'au carénage et au classement ; `restrictionNav` est inchangé.
- **Test MJ** : simule un tirant d'eau (`tirantEauTest`, pas de 0,5 m, saisie libre au dixième).
- **Nav 0** (décision de Ronan) : cours d'eau ouverts à tous les navires, y compris ceux dont `restrictionNav.fluviale` vaut `interdit`. Les limites et l'affichage du tirant d'eau sur la fiche commencent au **Nav 1**.
- **Contrôles** : 10 293 accès comparés avant et après ; seuls changent felouque, prao caraïbe, barge, grand flibot et goélette balaou (gagnent), hourque (petits bras), bisquine, brick et trois-mâts goélette (perdent). Aucun changement pour le Cúchulainn et la goélette à huniers. 0 route témoin différente. Carte et Zone Editor vérifiés dans le navigateur.
- **Brick** (décision de Ronan) : 3,5 m jusqu'à 299 tonneaux, puis 0,5 m de plus par tranche de 100. La fiche du site (200 tonneaux) passe à 3,5 m et retrouve ses accès. Le trois-mâts goélette garde ses 5 m (pêche hauturière). Source des règles : `Catalogue navires.pdf` de Ronan.
- **Catalogue comparé au PDF des règles**, corrections validées par Ronan : marchand et négrier 3,5 m (200 tx) ; grand flibot 3 m ; lougre interdit en rivière ; sloop malus de −1 en haute mer ; vitesses moyennes de la flûte, des flibots, du prao caraïbe (3,33 nd) et du trois-ponts (2,92 nd) ; cotre 85/65 tx (milieu de 70-100) ; deux-ponts trois-mâts barque 755 tx ; gabare +1. **Écarts volontaires, à garder** : barque à 2 nd au près (voilure carrée, avantage aux gréements auriques), marchand des Indes à −2, tirants corrigés du galion, de la flûte, de la galéasse et de la barge, petit prao ralenti.
- **Cotre à tape-cul** : 72/60 tx (fourchette 55-90 / 45-75, décision de Ronan). `Carac_Navires_corrigées.tsv` (documents du projet) aligné sur les corrections du catalogue.

## 13. Profondeurs réelles des bancs de Pickerling et de Porto Rico (23/12/2026)

Mesures GEBCO 2026 (mailles d'environ 450 m, donc petits écueils invisibles), Coast Pilot 5 de la NOAA, carte Jaillot.

- **Pickerling / Cayman Ridge** : le tracé, entre les Caïmans et la Jamaïque, tombe sur la fosse des Caïmans : 401 m au moins, 4 400 m de médiane. Le vrai Pickle Bank est au nord des Caïmans (20,417° N, 80,417° O), 5 km², 14 m au moins. Jaillot n'y dessine rien. Aucun navire n'y est gêné.
- **Porto Rico** : le tracé couvre toute la côte nord et ferme le passage de la Mona et les îles Vierges. En réalité : plus de 480 m sur les trois quarts de la bande côtière nord, 384 m de seuil dans la Mona, 32 m dans le Virgin Passage. Les vrais dangers sont à l'ouest et au sud de l'île (Jaillot les borde de pointillés), au sud-est d'Hispaniola autour de Saona, et entre Porto Rico, Culebra et Vieques (écueils de 1,5 à 9 m).
- **Effet en jeu**, frégate (5 m), Nav 5, sans les deux bancs : Willemstad → Cap-Français 1106 → 608 milles ; San Juan → Cartagena 932 → 738 ; Charlotte Amalie → San Juan 171 → 65.
- **Origine des tracés** : Pickerling, Pedro et Porto Rico viennent d'une illustration de l'Encyclopædia Universalis (« Mer des Caraïbes et golfe du Mexique »), pas de Jaillot, auquel Ronan ne se fie pas. Sa légende dit « reliefs sous-marins entravant la circulation des eaux » : des dorsales profondes, pas des hauts-fonds.
- **Illustration calée sur GEBCO** (recouvrement des côtes : 90 %). Part de ses reliefs à 10 m ou moins : Bahamas 43 %, Jamaïque 2 %, Porto Rico 2 %, dorsale des Caïmans 0,3 % (médianes 169, 1 382, 1 433 et 2 726 m). Elle ignore Caicos, le golfe de Batabano, les Jardines de la Reina, le banc de Campêche, le Belize et le banc des Mosquitos, et manque le vrai Banc de Pedro (couvert à 2 %), au sud du relief dessiné autour de la Jamaïque. Le vrai Pedro n'a qu'une dizaine de km² à 5 m ou moins.
- **Pickerling conservé pour l'instant** (décision de Ronan). Cotre à tape-cul ramené à +1 en Manœuvrabilité.
- **Chantier Bathymétrie rouvert** (demande de Ronan : couches simples, lisibles, faciles à dessiner). `tools/bathymetrie/simplifier_bancs.py` : une seule couche (fonds de 6 m ou moins), tirée directement des cellules GEBCO. Sortie : `bathymetrie-09-bancs-simples-jaillot.svg` (dossier Bathymétrie, Générés). Bahamas et Caicos, dessinés par Ronan, sont conservés tels quels.
- **À trancher par Ronan** : bancs à garder dans cette liste, puis tracé final dans Zone Editor. Les formes du golfe du Mexique (Louisiane, nord de la Floride) flottent au large : la côte de Jaillot y est trop au nord pour le calage. À placer à la main ou à écarter.
- **Position réelle des formes numérotées** (remontée aux cellules GEBCO) : 7 archipel de Sabana et 18 archipel de Camagüey (côte nord de Cuba, distincts de Cay Sal = Cajadzal-Auguilla et de Ragged I.) ; 21 marais de Bulls Bay au cap Romain, au nord-est de Charles Town, déjà traités par les petits cours d'eau ; 14 baies de l'Ascension et du Saint-Esprit, sur le continent, et non Cozumel ; 17 nord de Cozumel ; 4 lagon du Belize, de Chetumal au golfe du Honduras (banc de l'I. de Catumal chez Jaillot) ; 13 golfe de Coro, et non l'entrée de Maracaibo ; 19 lagune de Términos elle-même.
- **Yucatan** : l'ouest est réellement moins profond que le nord (6 m à 7 milles de la côte contre 3 ; 10 m à 14 milles contre 7), à l'inverse de Jaillot.
- **Honduras / côte des Mosquitos** : l'avancée de Jaillot a un équivalent réel, un plateau de 40 000 km² à 50 m ou moins, mais 5 % seulement à 6 m ou moins, surtout aux Cayos Miskitos (forme 12).
- **Ronan reprend les tracés de Jaillot** pour 1, 2, 16, 10, 11 et 13. 19 écarté.

## 14. Nouveaux bancs dessinés par Ronan (23/12/2026)

Source : `bathymetrie-09-bancs-simples-jaillot-adaptés.svg` (dossier Bathymétrie, Générés), mêmes numéros que `bathymetrie-09`. Contours découpés au trait de côte (masque + 3 px) puis écrits dans `ZONES_DATA` ; fiches dans `ZONES_SHOAL`.

| N° | Identifiant | Visible | Libre | Avec expérience |
|---|---|---|---|---|
| 01 | `banc-de-batabano` | Nav 2 | 1,5 m | 2,5 m à Nav 3 |
| 02 | `banc-des-jardines` | Nav 2 | 3,5 m | 5 m à Nav 4 |
| 03 | `banc-des-martyrs` | Nav 1 | 2,5 m | 3,5 m à Nav 4 |
| 04 | `banc-de-catumal` | Nav 3 | 1,5 m | 2,5 m à Nav 3 |
| 7 et 18 | `banc-des-cavezas` | Nav 2 | 1,5 m | 2,5 m à Nav 3 |
| 8 | `banc-de-panama` | Nav 3 | 3,5 m | 5 m à Nav 4 |
| 09 | `banc-de-campeche` | Nav 2 | 3,5 m | 5 m à Nav 4 |
| 10 | `banc-de-margarita` | Nav 3 | 3,5 m | 5 m à Nav 4 |
| 11 | `banc-de-paria` | Nav 3 | 2,5 m | 3,5 m à Nav 3 |
| 12 | `banc-de-gracias-a-dios` | Nav 3 | 2,5 m | 3,5 m à Nav 3 |
| 13 | `banc-de-coro` | Nav 3 | 3,5 m | 5 m à Nav 4 |
| 16 | `banc-des-colorados` | Nav 2 | 3,5 m | 5 m à Nav 4 |
| 17 | `banc-de-cozumel` | Nav 3 | 3,5 m | 5 m à Nav 4 |
| 20 | `banc-de-manglares` | Nav 3 | 2,5 m | 3,5 m à Nav 3 |

- **`banc-de-cajadzal`** (Cay Sal) : quatrième contour des Bahamas, détaché avec sa propre fiche (accord de Ronan). Visible au Nav 1, libre jusqu'à 5 m, interdit au-delà. Chez Jaillot, « Cajadzal » est l'îlot de l'ouest, « Auguilla » celui de l'est.
- Limites et niveaux de visibilité proposés par Claude d'après les profondeurs GEBCO : à relire par Ronan.
- **Effet**, 84 trajets depuis Kingston (navire des PJ, goélette à huniers, frégate, galion) : 11 changent. La durée vers Manzanillo baisse de 4 à 10 % (le courant ne compte pas sur un banc). Le galion (plus de 5 m) n'entre plus à **Campêche** ni à **Manzanillo**, situés dans un banc sans passe pilotée. À tout niveau inférieur au Nav 4, la limite y est de 3,5 m dès que le banc est visible.
- Neuf routes témoins changent, toutes conformes ; référence réenregistrée. Maillage inchangé, `tester-worker.js` 12 identiques, carte vérifiée dans le navigateur.
- **À trancher par Ronan** : passes pilotées pour Campêche et Manzanillo ; suppression de Pickerling ; nouveau tracé pour Porto Rico et Pedro.

## 15. Anciens bancs supprimés, accès à Campêche et Manzanillo (23/12/2026 au soir)

- **Décision de Ronan** : Pickerling (`banc-de-cuba`), Pedro (`banc-de-jamaique`) et Porto Rico (`banc-de-porto-rico`) supprimés, géométries et fiches. Les passes de Kingston, San Juan et Charlotte Amalie restent dans `passes-data.js`, sans effet tant que ces ports ne sont pas dans un banc.
- **Effet**, navire calant 5 m, Nav 5 : Nassau → Kingston 1037 → 586 milles ; Kingston → Cap-Français 703 → 291 ; Willemstad → Cap-Français 1105 → 655 ; San Juan → Cartagena 932 → 738. Navire calant 3,5 m : presque rien au Nav 5, même gain que ci-dessus au Nav 2 pour les trajets de Kingston. Référence des routes réenregistrée sur la version validée dans Git.
- **Ce que Jaillot dessine en pointillés** dans ces parages : Binoras et Ranas au sud de la Jamaïque ; Formiga au nord-est ; le pourtour de la pointe Morant ; l'ouest et le sud de Porto Rico, d'un seul tenant, plus une petite tache à l'ouest (P. Guani) ; Saona ; l'est de Sainte-Croix ; Nevis ; l'ouest du cap Tiburon.
- **Identification** : Binoras est très probablement le banc de Pedro, que les Espagnols appelaient Placer de la Víbora. Ranas correspondrait aux Morant Cays, d'après la position seulement (non confirmé par une source).
- **Fonds réels (GEBCO 2026)**, surface à 6 m ou moins / à 20 m ou moins, en km² : Pedro 12 / 2 103 ; Morant Cays 8 / 58 ; Formigas 3 / 93 ; est de la Jamaïque 70 / 157 ; Porto Rico ouest 79 / 543, sud 161 / 628, est 130 / 744 ; Saona et Catalina 174 / 339 ; est de Sainte-Croix 7 / 48 ; cap Tiburon 31 / 248.
- **Campêche** : grands navires chargés à 6 ou 7 lieues (18 à 21 milles), déchargés à une lieue ou trois quarts ; deux chenaux avec pilote (González, 1766, https://www.ub.edu/geocrit/b3w-475.htm). Déchargement par 2,5 à 4 brasses, soit 4 à 7 m (derrotero de Valderrama, dans Trejo Rivera, UNAM 2021). Navire de 1 270 tonneaux en 1755 (Signos Históricos 43, 2020). La limite de 5 m au Nav 4 est cohérente ; une passe vers le mouillage du large rendrait le port accessible aux gros navires.
- **Manzanillo** : mouillage à portée de fusil, fond de sable, navires de dix canons au plus (Vivero, vers 1767, https://enciclopedia-manzanillo.alarife.org/medias/1759.pdf). Pas de passe à prévoir. La ville n'existe pas en 1712 : la population de la fiche (1 500 habitants) est douteuse.
- **Masque en cours de retouche par Ronan** (nord d'Hispaniola, Belize) dans `js/zones-data.js`, non validé dans Git : quand il a fini, lancer `generer-rails.js`, puis `generer-tout.js`, puis réenregistrer la référence des routes.
- **Passe de Campêche** (accord de Ronan) : `passe-campeche` ajoutée au calque 06 du SVG de référence fluviale, de la rade au bord ouest du banc ; `passes-data.js` régénéré. Le port est ouvert à tous les tirants d'eau. Justification dans `note_mj`.
- **Manzanillo** (accord de Ronan) : fiche réécrite en embarcadère de contrebande de Bayamo, quelques dizaines d'habitants. Justification dans `note_mj`.
- **Retouche du masque : que régénérer ?** Le maillage, toujours (`generer-tout.js`, environ 1 minute). Les rails, seulement si la retouche est à moins de 125 px (environ 40 milles) d'une embouchure, d'une surface fluviale ou d'un lac (`generer-rails.js`, moins d'une minute, à lancer avant). Dans le doute, lancer les deux. Essai sur les retouches en cours (nord d'Hispaniola, Belize) : rails identiques, à la date près.
- **À trancher par Ronan** : bancs à dessiner parmi ceux de Jaillot.

## 16. Ménage dans le code (23/12/2026 au soir)

Relecture des fichiers de `js/`, hors données. Environ 750 lignes nettes retirées, sans changement de comportement voulu, sauf les deux corrections ci-dessous.

**Supprimé**

- **Vent unique ENE** : `CARTE_VENT_DOMINANT`, `ventDominant()` et la polaire par défaut du moteur. Jamais lu sur 79 routes et 56 567 milles : seules 1 190 cellules purement fluviales n'ont pas de vent. Si une route en mer en touchait une, elle y compterait un calme. Outils adaptés : `run-corpus.js`, `analyser-route.js` (allures sous le vent de chaque cellule), `calibrer-polaire.js`.
- **`carte.js`** : ancienne couche « courants » (sa source renvoyait toujours une liste vide), onglet « Vents dominants » (texte provisoire), anciens formats de polygones. Styles CSS correspondants.
- **`navigation-jaillot.js`** : anciennes zones maritimes explicites, ancienne physique vent et courant (remplacée par le moteur à maillage), alias `speedKnots`, API publique réduite de 32 à 14 entrées, écouteurs en double de la fiche navire.
- **`carte-mobile.js`** : boutons et libellés absents de la page. **`ships-data.js`** : clés de visibilité sans usage. Quelques fonctions orphelines dans `tools/`.

**Corrigé au passage** : les cases de carénage de la fiche navire levaient une erreur JavaScript à chaque clic (masquée par un second écouteur) ; sur mobile, le panneau d'un territoire affichait l'identifiant de la puissance (« britannique ») au lieu de son nom.

**Contrôles** : 0 route témoin différente, `tester-worker.js` 12 identiques, carte (ordinateur et mobile), fiche navire et Zone Editor vérifiés dans le navigateur sans erreur.

**Points relevés et décisions de Ronan (24/12/2026)**

1. **Hauts-fonds sur la carte** et **bouton « Tracer route »** d'une ville : restent réservés au mode MJ jusqu'à relecture et validation par Ronan, qui prévoit une refonte de l'interface et des icônes (notamment celles du calculateur). À ouvrir avant publication.
2. **Légende de densité** : corrigée. `ZONES_DEMO.superficie` est en px², les seuils en habitants par px² ; × 3,03 donne des hab/km² (REPRISE_18). Les libellés de l'ordinateur étaient justes, ceux du mobile donnaient les seuils bruts.
3. **Barre sous la carte** : l'intitulé « Esclavage & Encomienda » était coupé depuis l'ajout du bouton des hauts-fonds. Intitulé à largeur fixe (22,5 rem), date placée à sa suite, soit 43 px plus à droite. Vérifié à 1440, 1024 et 800 px.
4. **`js/fleuves-data.js`** : retiré avec ses générateurs (`Archives\depot-2026-12-24\` et `dossier-parent-2026-12-24\`). Comparé champ par champ à la grille OCEAN : aucune information exclusive. **Il n'y a donc plus rien à régénérer avant publication** de ce côté. Remplacé par `Journal/Index_Fleuves.md`, annexe du guide : 170 fleuves, 216 cours, 245 objets, avec identifiant, nom courant, étiquette de Jaillot, nom moderne, coordonnées d'origine et de fin, destination.
   - Généré par `node tools/fleuves/generer-index.js`, à relancer après toute retouche du SVG fluvial ou du registre des cours. Il refuse d'écrire si un cours manque dans l'une des sources.
   - Les noms modernes sont dans `tools/fleuves/noms-modernes.json`, avec leur degré de confiance. Repris des recherches de juillet (`Archives\depot-2026-12-22\tools\fluvial-research\fluvial-identification-complete.md` et `-synthese.md`) et des décisions de décembre (REPRISE_87 et 88, attributs du SVG), qui priment et sont marquées ✓ (`confiance: valide`) : 18 fleuves, dont Ovarabiche → Caño Guariquén, Caño Bariquen (cours séparé), Europa → Caño Manamo, Tabasco → Grijalva, Testa → Chiquito.
   - Plus aucun cours sans recherche. **Affluents du lac de Nicaragua** (décision de Ronan, 24/12), anciens `lac-nicaragua-bras-1` à `-5` : `sapoa` (?), `las-lajas` (??), `ochomogo` (?), `mayales` (?), `oyate` (?), placés selon leur position sur l'axe Granada – San Juan. Le lac de Jaillot réunit Cocibolca et Xolotlán. **Affluents du Dulce** (décision de Ronan, 24/12), anciens `dulce-1` à `dulce-5` : `sauce` (?), `cahabon` ✓, `boca-nueva` (??), `tinajas` (?), `san-juan-vicente` ✓. `dulce` garde son identifiant d'un bout à l'autre ; en amont du lac d'Izabal, c'est aujourd'hui le Polochic. **Région de Zacatula** (décision de Ronan, 24/12, remplace « aucune correspondance ») : `atoyac` = bas Balsas ✓, `cupatitzio` (?) et `tepalcatepec` (?), anciens `balsas` et `balsas-b`, noms techniques temporaires disparus, `zacatula` = Arroyo Zorcua (??), `coyuquilla` inchangé (?). Écartés : Tacámbaro (trop à l'est), Las Juntas et Paso Ancho (trop petits). Deux fleuves distincts, et non plus un cours et son bras. `zacatula-harbor` est une surface technique, sans nom à rechercher : elle relie les cours à la mer et justifie ses cellules côtières + fluviales. **Golfe de San Miguel** : voir § 18.
   - **Renommages** (décision de Ronan, 24/12) : `colorado` → `nicaragua` (« Río Nicaragua », Río San Juan aujourd'hui), `colorado-bras-1` et `-2` → `nicaragua-bras-1` et `-2`, `san-juan-monagas` → `san-juan`, `balsas-darien` → `balsas`, `ochio` et `ochio-b` → `belle-riviere` et `belle-riviere-b`, `brave-north` → `brave-river`. **Attention** : dans les journaux antérieurs, `balsas` désigne le Cupatitzio et « San Juan » le fleuve du Nicaragua.
   - **Noms courants** : « Río » avec accent pour tous les cours espagnols ; langue de la juridiction, sauf graphie explicite de Jaillot (« Brave River »). « R. [nom] » se lit Río ; « [nom] R. », River, sauf exception (Río Meracaybo).
   - **Coco** (décision de Ronan, 24/12) : `n-segovia` → `segovia` (haut Coco ✓) et `n-segovia-b` → `bocay` (?), fleuve distinct. `yare` inchangé : bas Coco, et sans doute Guayape en amont de la jonction ; axe non découpé, comme pour le Dulce et le Polochic.
   - **Lac de Maracaibo** (décision de Ronan, 24/12) : `meracaybo` = Río Chama (?), et l'ancien `chama` devient `catatumbo` (?, ou Escalante). Clé de lecture trouvée par Ronan : Jaillot a fait pivoter la région, de Mérida à Barquisimeto, d'environ 48° dans le sens horaire, mais pas le lac. À garder en tête pour les autres cours de cette zone.
5. **`regionRestriction`** : retiré des 47 navires. La ligne « Restrictions » de la fiche lit `restrictionNav` : interdictions dès Nav 0, malus à partir de Nav 3. À revoir par Ronan : la pastille « Navigation illimitée » s'affiche par défaut sur les navires sans `perimetreNaturel`, y compris certains qui ont une interdiction (`chaloupe`, `petit_prao`, `pirogue`, `felouque`, `prao_caraibe`, `lougre`, `flute`, `deux_ponts_trois_mats_carre`, `galion`, `marchand_compagnie_indes`, `trois_ponts` ; 40 navires sur 47 sans ce champ).
6. **`audio.js`** : projet conservé, en attente.
7. **`chroniques.js`** : Ronan vérifiera le fonctionnement des chapitres après le Pilote. Ancien format `chapitres` vide dans les données.
8. **Mobile**, en pause le temps du moteur, à reprendre bientôt : volet « Filtres » sans bouton d'ouverture ; chroniques et personnages d'une ville jamais affichés (variable `PNJ` inexistante, champ `lieux` absent des données) ; bouton « Itinéraire » désactivé alors qu'environ 10 Mo de données du Pilote sont chargés.

Non relus : `css/` (hors styles ci-dessus) et le détail des outils de `tools/`.

## 17. Prochaine séance (programme de Ronan)

1. Dessiner les derniers bancs (§ 15) et clore le chantier Bathymétrie. Penser à régénérer rails et maillage si le masque a été retouché.
2. Créer un **SVG de référence unique**, un calque par sujet (hauts-fonds, réseau fluvial, passes, etc.), pour remplacer les versions éparpillées. À adapter : `CFG.SVG_PRINCIPAL` (`tools/fluvial-rails/config.js`) et les scripts de `tools/bathymetrie/`.

## 18. Darién : golfe de San Miguel et El Real (24/12/2026)

- **Source de Jaillot** : Wafer (*A New Voyage*, 1699). Du sud au nord : Gold River, Santa Maria (ville sur la rive sud), bourg de Scuchadero, Congo. La S. Maria River est donc le Tuira. Lecture validée par Ronan.
- **Cours renommés ou recomposés**, d'après `pavillon-noir-reference-fluviale-corrections.svg` :

| Avant | Maintenant |
|---|---|
| `santa-maria` (aval) + `chico` | `tuira` |
| `santa-maria` (branche nord) | `chucunaque` |
| `tuira` (« Gold Riv. ») | `balsas-darien`, puis `balsas` (§ 16) |
| `tucuti` | `sambu` (incertain ; autre lecture : Tucutí = Balsas et `balsas-darien` = Pihuila) |
| `tuquesa` | `tuquesa`, prolongé, affluent de `chucunaque` |

- Intégré au SVG principal (copie d'avant : `Archives\dossier-parent-2026-12-24\`), à la grille (directions des courants conservées, vitesses recalculées), à `types-cours.json` et à `noms-modernes.json`. Embouchure de `grande-del-darien` prolongée de 6 px.
- **Golfes de San Miguel et d'Urabá** : surfaces `baie-de-san-miguel--surface` et `golfe-uraba--surface`, **pour l'index seulement** (`GOLFES_MARITIMES`, `tools/fluvial-rails/config.js`). Ils se naviguent en mer, vent compris ; en surface fluviale, tout navire y serait réduit à 0,5 nœud. Cellules `103_89`, `105_89` et `107_89` passées en côtière + fluviale (idée de Ronan) : aucun effet sur les routes.
- **Rails et maillage régénérés**, avec le masque retouché par Ronan le 24/12. 8 routes témoins changent de moins de 0,4 %, toutes conformes ; référence réenregistrée ; `tester-worker.js` 12 identiques.
- **Fiches** : `el-real-santa-maria` créée (port, rang 2) à la place du symbole « Sta Maria ». `santa-maria-darien` (La Antigua, 1510) gardée **sans coordonnées**, donc absente de la carte et de la recherche ; à replacer sur la rive ouest du golfe d'Urabá.
- Cúchulainn, Nav 5 : Panama → El Real 2,9 j, retour 3,6 j. La frégate est refusée (2,5 m au maximum).
- **À compléter** : mois et auteurs de l'attaque de Cana en 1712.
