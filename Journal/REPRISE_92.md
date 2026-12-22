# REPRISE 92 — Calibrage du pilote, accès fluvial, vents et point libre (sessions des 21 et 22/12/2026)

Ce document s'adresse à la prochaine instance de travail. Il fait suite à REPRISE_90 (moteur à maillage, calibrage du vent en cours) et à REPRISE_91 (outil des zones de vent). Il existe aussi dans les documents du projet, sous `claude/REPRISE_92.md`.

Branche `dev`, dernier commit de code : `b0eeaee` (22/12 au soir), suivi des commits de ce document. C'est Ronan qui pousse, avec GitHub Desktop ; au 22/12 au soir, `origin/dev` est à `2ca1d41` et **tous les commits suivants restent à pousser** (de `0c63a10` au dernier commit de ce document).

**Prochaine session : refonte des vitesses du courant des fleuves (§ 9).** Le Pilote est par ailleurs jugé prêt par Ronan, aux broutilles près.

**Ce qui change par rapport à REPRISE_90 :**
- Les **zones de vent régionales sont suspendues**. Le **déventement est abandonné** et supprimé du code (décision de Ronan : inadéquat à cette échelle). Tout le § 3 de REPRISE_90 est donc en attente. Le vent unique ENE 15 nœuds du 21/12 a été remplacé le 22/12 par un **vent par cellule** (grille NCEP, hiver et été, § 7) ; l'ENE reste le vent dominant hors grille.
- Le plancher de 1 nœud, l'option « près = louvoyage inclus » et la vitesse moyenne pour tous sur les fleuves **n'existent plus**.

---

## 1. Décisions de Ronan

| Sujet | Règle retenue |
|---|---|
| Méthode | Caler les durées sur un corpus de trajets historiques, avant toute modélisation plus fine du vent. |
| Encombrement, carénage, toilage | Dans le pilote, 1 nœud de bonus ou malus = 10 % de vitesse. La règle en nœuds reste telle quelle pour le combat tactique. |
| Vitesse de navire erronée | Elle se corrige dans la fiche, jamais dans le pilote. Barque : près 2. Polacre : près 3,5 (voilure carrée). |
| Avirons | Plancher à toutes les allures : 1/3 de la fiche en mer (environ 8 h de nage par jour ; seuls galère, galiote, galéasse et pirogue y gagnent face au vent), 2/3 sur les fleuves. |
| Fleuves : vitesse | Pas de vent. Minimum 0,5 nœud, sauf avirons (2/3 de la fiche) et navires fluviaux (vitesse moyenne). |
| Fleuves : accès | Limite par catégorie de taille, comme les hauts-fonds. Cat 2 par défaut. Un navire fluvial compte une catégorie de moins. |
| Navires fluviaux | Barge/chaland, petit et grand flibot, hourque, poon de Hollande (`perimetreNaturel: 'fluviale'`). |
| Réglage de l'accès | Dans Zone Editor, par cellule, hérité vers l'amont. Un affluent repart à Cat 2. |
| Lacs | Maracaibo et Nicaragua en « Côtière + fluviale ». Aucune exception pour Golfete et Izabal. |
| Niveau 4 | Donne accès à tout ce qu'il faut pour un calcul juste (déjà le cas). La répartition des navires par niveau ne change pas. |
| Niveau 5 | Durée du trajet réduite de 10 %, même route qu'au niveau 4 : le maître pilote corrige les erreurs des cartes, que le moteur ne modélise pas. Mode MJ sans bonus par défaut. |
| Points d'accès des ports | Audit général **plus tard**, une fois le moteur stabilisé. |

## 2. Commits

| Commit | Contenu |
|---|---|
| `1b0f999` | Modificateurs à 10 % par nœud. Bug corrigé : le worker ne recevait pas l'état réglé dans la fiche navire. |
| `387fc3c` | Fiches barque et polacre. |
| `debae5c` | Vitesses de voyage calées sur l'histoire, vent ENE, avirons en plancher, louvoyage exact dans le courant. |
| `30356f8` | Trajets lac-mer-fleuve possibles dans les deux sens. |
| `fbb4fe6` | Vitesses sur les fleuves. |
| `1cd15dc` | Accès aux cours d'eau par catégorie (table provisoire, remplacée ensuite). |
| `9995080` | Accès réglé dans Zone Editor, hérité de l'aval. |
| `d2c2849` | Couleurs de l'affichage d'accès, lac Nicaragua en côtière + fluviale. |
| `6083045` | Durée réduite de 10 % au niveau 5, déventement supprimé, encadré Test MJ calé sur le niveau et la catégorie réels (il affichait 0 et 1 au chargement). |
| `0745843` | Recherche accélérée, routes identiques. |
| `3646e62` | Passes pilotées vers Kingston, San Juan et Charlotte Amalie (22/12). |
| `6d9e59c` à `0c63a10` | 22/12 : passes tirées du SVG, mode Anémologie, directions au compas, vent par cellule, petit largue, grilles de vents (repères puis NCEP), saisons et sélecteur, guide (détail au § 7). |
| `6589f33`, `be413cf` | Point libre choisi sur la carte, et guide (§ 7). |
| `cead3b2` | Grille : 255 cellules passées en côtière + hauturière (§ 7, Harbour Island). |
| `a2ad749` | Moteur : liens d'approche des ports à tous les niveaux ; référence des routes réenregistrée. |
| `b0eeaee` | Point libre nommé par ses coordonnées. |

## 3. Fonctionnement actuel

### Vitesses en mer (`js/navigation-jaillot.js`, constantes `pilote*` de `CONFIG`)

- Près = 0,20 × moyenne + 0,25 × près de la fiche, plafonné au largue.
- Largue = 0,60 × moyenne. Grand largue et vent arrière = 0,90 × moyenne.
- Avirons = 1/3 de la fiche, en plancher, même bout au vent.
- Progression minimale en mer : 0,5 nœud (`PLANCHER_NOEUDS`).
- Vent actif à partir de Nav 2, courants à partir de Nav 1.
- **Bonus de niveau 5** (`reductionMaitrePilote`, `bonusMaitreActif`) : appliqué dans `dureeRouteHeures`, donc à l'affichage. Le moteur et le worker rendent la durée sans bonus (`dureeHeuresMoteur`). En mode MJ, case « Maître pilote » de l'encadré Test MJ, disponible au niveau 5.

Les vitesses par allure des fiches sont des vitesses tactiques : tenues sur plusieurs jours, elles donnaient des traversées deux à trois fois trop rapides. Les durées obtenues et leur comparaison aux sources sont dans `claude/CORPUS-ROUTES-HISTORIQUES.md` (documents du projet), § 6 ter.

### Moteur (`js/pilote-maillage.js`)

- **Louvoyage** : la vitesse sur le fond vient de l'enveloppe convexe de la polaire (`enveloppePolaire`, `vitesseFond`). `tireBord` a disparu. Une remontée au vent s'affiche donc en ligne droite.
- **Recherche exacte** : `POIDS_HEURISTIQUE = 1`. `dureeMinimale` minore la durée entre deux points, direction par direction (`majorantsVitesse`) : elle guide la recherche sans exclure l'optimum.
- **Enchaînement des eaux** (`politique`) : le navire passe librement de lac en mer et en fleuve, mais ne revient jamais dans une mer ou un lac déjà quitté.
- **Fleuves** (`tempsCourantFluvial`) : vitesse propre `physique.fluviale` ± courant, avec 0,5 nœud au minimum. En dessous de Nav 2, vitesse moyenne. Les lacs de type `lac` sont navigués comme la mer, vent compris.
- **Accès** : `accesCours` répond `ouvert`, `ferme` ou `mixte`. En `mixte`, chaque segment est vérifié cellule par cellule. `accesPossible` écarte d'emblée les ports inaccessibles, sans explorer toute la mer. Statut `acces_interdit`, message « Navire trop grand pour les cours d'eau à emprunter ».

### Accès fluvial (`js/fleuves-acces.js`, nouveau)

- Partagé par la page, le worker, les outils Node et Zone Editor.
- **Source unique** : le champ `catMax` d'un courant fluvial dans `js/ocean-hex-grid.js`. Il n'est posé que là où la limite change : 1 à 4, ou 5 pour « Libre ».
- Un réglage vaut pour la cellule et l'amont du même cours, jusqu'au réglage suivant. Là où le fleuve fait deux cellules de large, la limite la plus basse l'emporte ; entre plusieurs embouchures, la plus large.
- **Zone Editor**, Océanographie : menu « Accès, cette cellule et l'amont » dans les Options avancées d'un courant fluvial, et case « Accès fluvial (Cat max) » pour colorer les cours d'eau.

Réglages en place, posés aux embouchures et aux jonctions :

| Accès | Cours d'eau |
|---|---|
| Libre | rade de Charles Town, lacs Maracaibo et Nicaragua, Laguna de Términos, port de Zacatula, Veracruz, Panuco jusqu'à Tampico |
| Cat 4 | Mississippi (deux cours) |
| Cat 3 | Orénoque (et `lac-de-caslipa`, sur son cours), Madalena, Essequibo, Suriname, Corretine, Marrawini, Commewijne, Dulce |
| Cat 2 | tous les autres, dont le San Juan (`colorado`) ; Panuco à partir de `45_22` |
| Cat 1 | Stono, Green Creek, Folly, Wando, Five Fathom Creek, Rat Island Creek |

Ces catégories sont des choix de jeu proposés par Claude, sans vérification historique cours par cours, sauf pour les deux fleuves du § 5.

## 4. Repères de durée (Cúchulainn, Nav 5)

| Trajet | Durée |
|---|---|
| Nassau → Charles Town | 7,0 j |
| Charles Town → San Antonio de Gibraltar | 36,6 j (1 558 milles) |
| San Antonio de Gibraltar → Charles Town | 25,7 j (1 472 milles) |
| Baranca de Malambo → Mopox, et retour | 10,8 j, 4,1 j |
| Portobelo → Granada | 14,1 j |
| Puerto España → Santo Tomé | 25,0 j |

L'aller Charles Town → San Antonio paraît long, mais il est cohérent : le navire gagne vers l'est contre l'ENE, puis descend à l'est d'Hispaniola. Avant la session, le retour échouait (« Aucune route praticable »), même sans vent.

## 5. Recherches historiques

**San Juan (Desaguadero), laissé en Cat 2.** Les *fragatas* du commerce de Granada demandaient quatre ou cinq *palmos* d'eau, soit environ 1 m : rien à voir avec une frégate de Cat 4. Un auteur parle de bateaux d'environ 120 tonneaux au plus, avant les séismes du milieu du XVIIe siècle. Ensuite, le trafic passe à des bateaux plats, les *chatas*. Cat 3 resterait défendable pour un San Juan plus généreux.
- eduardoperezvalle.blogspot.com, « ¿Fue navegable el río San Juan durante la Colonia? » (2014)
- sajurin.enriquebolanos.org/docs/199.pdf
- Bolaños Geyer, *Campana rota…* (Scribd 45908347), pour la citation des *palmos*

**Santo Tomé de Guayana, accessible en Cat 3.** Deux navires anglais et plusieurs plus petits mouillent devant la ville en 1618 ; Gumilla parle de neuf ou dix *fragatas* chargées certaines années, bien avant 1700 ; une goélette armée y est basée en 1760. Vers 1700-1734, les documents d'Essequibo ne montrent guère que de petits bateaux. Aucun tirant d'eau ni tonnage trouvé, et rien au-delà, vers Morequito. Pour restreindre l'amont : `orenoque` sur Cat 2 en `111_143`.
- eada.lib.umd.edu, Audiencia de Santa Fe sur la prise de Santo Tomé (1618)
- Gumilla, *El Orinoco ilustrado* (1741)
- guyananews.org/Western, volumes 1689-1714, 1715-1737 et 1759-1761

Ces éléments viennent d'extraits et de résumés en ligne, pas des documents d'archives.

## 6. Contrôles

- `node tools/pilote-maillage/verifier-routes.js` : 34 routes témoins (FL-11 et FL-12 ajoutées : San Antonio ↔ Charles Town). Conformes à la référence, réenregistrée pendant la session.
- `node tools/pilote-maillage/tester-worker.js` : 12 identiques, 0 écart (bonus de niveau 5 compris).
- 2 490 trajets essayés en Nav 0 au départ ou à l'arrivée des ports de rivière et de lac, après `30356f8` et avant les limites d'accès : aucun échec.
- Zone Editor testé dans un navigateur, sur une copie : réglage, retour à « Hérité », Annuler, couleurs.
- Carte du site testée par Ronan dans le navigateur après les commits sur les fleuves : concluant (21/12 au soir).
- `audit-text-integrity.js --strict-eol` signale une erreur hors de cette session : saut de ligne final manquant dans `tools/fluvial-research/staging/_master_table.txt`.
- Lenteur traitée : galion Carthagène → Charles Town 13,7 s → 2,6 s ; Cúchulainn Kingston → Veracruz 3,3 s → 2,0 s. 150 trajets tirés au hasard (6 navires, Nav 0 à 5) comparés à la version précédente : aucun écart. Ne pas interrompre une approche sur sa durée avant lissage : le lissage peut gagner 8 %.

**Scripts Node** : après un changement de navire ou de niveau, appeler `definirConditions()`. Changer de navire : `CARTE_NAVIRE.navireId`.

## 7. Points ouverts

**À décider ou à confirmer par Ronan**
- Les catégories du tableau du § 3.

**À faire**
- **Audit des points d'accès des ports**, une fois le moteur stabilisé. En attendant, Santa Marta, Riohacha, Nieuw Middelburg, Villahermosa, Porta de Sal et Fort San Lorenzo sont fermés aux Cat 3 et plus, sauf barge et grand flibot.
- Guide utilisateur (`Journal/Guide_Utilisateur_Navigation.md`, copie dans les documents du projet) : à jour au 22/12 au soir (vitesses de voyage, fleuves, voilure, restrictions, passes, vents saisonniers, petit largue, point libre). À tenir à jour avec le moteur, dans les deux copies.
- **Passes pilotées** (`3646e62`, décision de Ronan du 22/12) : Kingston, San Juan et Charlotte Amalie sont dans un haut-fond interdit aux Cat 4-5 (et aux Cat 3 sous le niveau requis). Un navire interdit sur ce haut-fond en sort et y entre par une passe : port → passe → large, à la vitesse de la mer, vent compris (`routeAvecPasses`, `Physique.enHautFondInterdit`, `cout(…, passe = true)`). Les autres navires gardent leurs routes. La passe ne sert jamais de raccourci : elle ne dessert que son port. Tracés de Ronan (`6d9e59c`) : chemins `passe-<port>` du calque « 06 — Passes pilotées » du SVG de référence fluviale (repris de son export `…-corrections-passes.svg` ; copie d'avant dans `Archives/…-avant-passes-2026-12-22.svg`). `node tools/fluvial-rails/generer-passes.js` écrit `js/passes-data.js` (`PASSES_PILOTE`, `{ id, port, points }`, du port exclu vers le large), chargé par la carte, Zone Editor, le worker et le harnais. Indépendant de `fleuves-rails.js`, non régénéré (le SVG principal a changé depuis sa dernière génération). **Charlotte Amalie** : le trait commence à 19 px de la rade (6753, 2725) et le raccord rade → début du trait passe par la terre ; à corriger par Ronan (déplacer le début du trait ou la rade). Contours des hauts-fonds non définitifs (chantier Bathymétrie inachevé) : n'ajuster que l'extrémité au large. Harbour Island reste fermé aux Cat 4 et 5. Repères : frégate Kingston → Portobelo 6,0 j ; galion San Juan → La Havane 18,7 j. Routes témoins et worker inchangés.
- **Anémologie** (`1cf915e`, Zone Editor) : nouveau mode, même grille et mêmes outils que l'Océanographie (sélection, lasso, lots, Édition courante, filtres Domaine et Nature, filtre Vent renseigné / non renseigné, Annuler, export `ocean-hex-grid.js`), sans les réglages des courants ni copier-coller-supprimer. Donnée : `cell.vent = { dirFromDeg, speedKnot, xKnot, yKnot }` ; `dirFromDeg` = provenance au compas (0 = N, 90 = E) ; `xKnot`/`yKnot` = vecteur vers où il souffle (x Est, y Sud) ; vitesse 0 = calme renseigné ; sans champ = non renseigné. Code : `tools/zone-editor-vent.js`, `ctx.isVent` (avec `ctx.isOcean` vrai). **Branché au moteur le 22/12** : `Physique.polaireCellule` donne la polaire du vent de chaque cellule (une polaire par provenance, en cache ; force 0 = calme : avirons seuls, sinon progression minimale) ; vent dominant (`ventEnPoint(null)`, ENE 15 nd) hors grille et dans les cellules sans vent ; `majorantsVitesse` prend le maximum sur toutes les polaires (heuristique toujours exacte) ; `intervalles` découpe aussi par cellule pour le vent. **Seule la direction compte** : la force ne change pas la vitesse (toutes les cellules à 15 nd au 22/12) ; loi de force à décider par Ronan. `ventEnPoint(point)` lit aussi la grille (inspecteur, allures). Grille de Ronan : 13 456 cellules renseignées, les 1 233 autres presque toutes fluviales. Contrôles : `verifier-routes.js` : 28 routes « complet » changent (attendu), toutes les routes « geometrie » (Nav 0) identiques, référence réenregistrée depuis (voir plus bas) ; `tester-worker.js` : 12 identiques, 0 écart. Écart le plus fort : HM-06, 512 → 670 h (568 → 841 milles).
- **Directions au compas partout dans Zone Editor** (`63cf528`, décision de Ronan) : les courants (principal, côtier, fluvial, invite d'Accentuer) se saisissent et s'affichent en degrés compas, 0 = Nord, vers où porte le courant (`capDepuisDirToDeg`, `dirToDegDepuisCap`). Le stockage `dirToDeg` (0 = Est, 90 = Sud, axes de la carte) et le moteur sont inchangés. L'ancien « 0 = Est » venait de l'`atan2` des scripts Copernicus, pas d'un choix. `tools/test-fluvial-index-migration.js` échoue déjà avant ce changement (cellules intégrées ≠ export validé).
- **Petit largue** (`f7dbe54`, essai demandé par Ronan) : près 45-67°, petit largue 67-90° à mi-chemin entre près et largue (`CONFIG.piloteAnglePetitLargue`, `pilotePetitLargue`) ; polaire échantillonnée au degré. **Calibrage** (`node tools/pilote-corpus/calibrer-polaire.js`, 14 trajets du § 6 ter du corpus, Nav 4, carénage normal, encombrement 50 %, Cap Mongon remplacé par Santo Domingo) : brigantin, facteur moyen calibrage / vérification = vent unique 1,14 / 1,26 ; grille 1,21 / 1,39 ; vent unique + petit largue 1,17 / 1,26 ; grille + petit largue 1,22 / 1,40 (Cúchulainn : même tendance). Le petit largue change chaque durée de moins de 0,6 j : l'enveloppe convexe de la polaire lissait déjà le palier près/largue. La grille de vents dégrade l'accord, surtout Charleston → Nassau (4,5 j pour 10), Grenade → Martinique (2,5 j pour 4,5), Veracruz → La Havane (15,5 j pour 19), Nassau → La Havane, Jamaïque → La Havane ; elle améliore Nassau → Charleston et Martinique → Barbade. Zones à revoir par Ronan : vents de NO au large des Carolines et des Bahamas, ESE dans les Petites Antilles, golfe du Mexique. Coefficients non retouchés. **Cause** : la grille de Ronan venait d'un instantané d'earth.nullschool.net du 21/12 (solstice d'hiver), sauvegardé dans `Accessoires site pavillon noir/Archives-grille-ocean/ocean-hex-grid-vents-nullschool-2026-12-21.js`. **Remplacée** par `node tools/vents/generer-vents.js --ecrire` (`e190fc3`) : 41 repères de vents dominants annuels (alizé ENE/E, ESE de Floride et des Bahamas, SE du nord du golfe, NE du sud-ouest caraïbe, N du golfe de Panama, NO du Pacifique mexicain, SE en direction moyenne au large de Charles Town), interpolés sur 13 499 cellules (les 1 190 seulement fluviales restent sans vent). Brigantin, grille + petit largue : 1,15 / 1,23 (vent unique 1,14 / 1,26) ; Cúchulainn 1,10 / 1,29 (1,10 / 1,27). Restent mal rendus : Jamaïque → La Havane (9,2 j pour 7), Nassau → Charleston (4,7 j pour 7). Grille à repères validée par Ronan ; référence des routes réenregistrée avec elle (`2e5741e`). **Grille NCEP** (`8adc4d7`) : ECMWF a refusé l'inscription de Ronan ; moyennes mensuelles 1991-2020 du vent à 10 m de la réanalyse NCEP/NCAR (NOAA PSL, `uwnd/vwnd.10m.mon.ltm.1991-2020.nc`, copiés dans `Accessoires…/Outils generation/Sources/Vents-NCEP` et `G:\Documents\JdR\Pavillon Noir\AdJ\Database Anémométrie`, avec les Pilot Charts et CLIWOC de Ronan). `python tools/vents/vents-ncep.py` : projection par spline de plaque mince sur 46 ports géolocalisés (écart moyen 12 px), rotation du vent selon l'orientation locale de la carte, moyenne gaussienne (180 px) ; écrit `tools/vents/vents-ncep.json`, appliqué par `generer-vents.js --depuis … --ecrire`. Écart avec la grille à repères : médiane 4° Caraïbes, 5° Bahamas, 9° Atlantique, 17° golfe, 29° Floride, 77° Pacifique. Calibrage brigantin 1,17 / 1,23 (pire 1,36), Cúchulainn 1,12 / 1,26. **Retenue par Ronan** (grille dans `js/ocean-hex-grid.js`, commitée par lui avec ses corrections de cellules orphelines, `2ca1d41`) ; grille à repères sauvegardée dans `Archives-grille-ocean/ocean-hex-grid-vents-reperes-2026-12-22.js` ; référence des routes réenregistrée avec la moyenne annuelle (`5c38561`). **Saisons** (`ad64883`, demande de Ronan) : `vents-ncep.py` écrit aussi `vents-ncep-hiver.json` (novembre-avril) et `vents-ncep-ete.json` (mai-octobre), appliqués par `generer-vents.js --champ ventHiver|ventEte` ; champs `cell.ventHiver`, `cell.ventEte` (même forme que `cell.vent`) ; les cellules seulement fluviales n'ont aucun champ vent. Moteur : `CARTE_SAISON` (`js/carte-data.js`, `'hiver'`, `'ete'` ou `null` = année), surchargeable par la variable globale `saisonVents` (transmise au worker dans `conditionsCalcul`, et par `definirConditions({ saison })` du harnais) ; `ventCelluleSaison` (champ de la saison, sinon `vent`). Zone Editor, Anémologie : menu « Saison » (champ affiché et édité). Écart hiver / été : médiane 14-18° Caraïbes, Atlantique, golfe ; 105° Floride ; 109° Pacifique. Calibrage brigantin, grille + petit largue : hiver 1,17 / 1,29, été 1,18 / 1,25 ; contraste surtout Charleston ↔ Nassau (hiver 4,7 j vers le sud et 5,9 j vers le nord ; été 11,8 j et 4,1 j). **Sélecteur « Saison »** (Hiver / Été) dans la modale « Planifier un itinéraire » (`#nav-modale-saison`, `initModale` : règle `window.saisonVents`) ; `CARTE_SAISON = 'hiver'` par défaut (décision de Ronan) ; référence des routes réenregistrée en hiver. La moyenne annuelle reste dans `cell.vent` (repli et harnais avec `saison: null` → `CARTE_SAISON`).
- **Harbour Island → Nassau, corrigé** (22/12). Deux causes :
  1. *Données* : la nature de navigation du Banc des Bahamas et des ports de Nassau, Harbour Island et Saint-Georges (Bermudes) était « hauturière » seule, interdite aux navires `restrictionNav: { hauturiere: 'interdit' }` (chaloupe, pirogue, barge). Avec l'accord de Ronan (`cead3b2`), 255 cellules sont passées en `naturesNav: ['cotiere', 'hauturiere']` : Banc des Bahamas 225 (Harbour Island compris), Pickerling / Cayman Ridge 20, Pedro 8, cellules des ports `40_91` (Nassau) et `9_131` (Bermudes). Le Banc de Porto Rico n'en avait aucune en hauturière seule.
  2. *Moteur* (`a2ad749`) : les liens d'approche du départ et de l'arrivée (`reseau.approches`, dans `route` et `routeAvecPasses` de `js/pilote-maillage.js`) n'étaient créés que si le vent comptait (`physique.amont`, Nav ≥ 2). Sous Nav 2, un port dont la vue directe vers le maillage traverse une cellule interdite au navire restait inaccessible (le sud et l'ouest de Nassau sont en hauturière seule). Ils sont désormais créés à tous les niveaux ; l'**assistance** (`aide`, segment à vitesse moyenne quand le vent bloque) reste réservée au cas où le vent compte.
  Résultat : chaloupe Harbour Island ↔ Nassau 1,3 j / 1,2 j en Nav 0-1, 1,4 j / 4,0 j en Nav 5 ; pirogue 0,7 j en Nav 0, 2,0 j en Nav 2. Les Bermudes restent inaccessibles en chaloupe (haute mer), comme voulu. `verifier-routes.js` : 20 routes « geometrie » (sous Nav 2) bougent de −5 % (DE-05, FL-02) à +2,5 % (FL-09), en général moins de 2 % ; toutes conformes ; référence réenregistrée. `tester-worker.js` : 12 identiques, 0 écart.
- **Point libre** (`6589f33`, `b0eeaee`, demande de Ronan : ouvert à tous, sans condition de niveau Nav). Bouton à mire (icône SVG `ICONE_CHOIX_CARTE` ; le glyphe ⌖ s'affichait mal avec la police) à droite de chaque champ du panneau et de chaque étape de la modale. `choisirPointSurCarte(input)` : masque la modale (`.nav-modale-overlay--choix`), curseur en croix, bandeau d'aide, prochain clic de la carte, Échap pour annuler. `ancrerPointLibre` garde le point s'il s'ancre au réseau (`bassinsDuPoint` non vide), sinon cherche l'eau navigable la plus proche par cercles de 3 px jusqu'à 240 px (environ 75 milles). Entrée synthétique `_point:x,y` lue par `trouverPort` (`entreePointLibre`), sur le modèle d'`entreeNavirePJ`, nommée **« Point x, y »** en pixels de la carte : le nom d'après le port le plus proche (« Point à 22 milles au sud-est de… ») ne tenait pas dans le champ, Ronan a préféré les coordonnées. Testé dans le navigateur (panneau, modale, vrai clic, Échap). Guide § 1.1 mis à jour.
- Calme plat : possible par cellule (vent de force 0), aucune cellule en calme au 22/12.
- Broutilles signalées par Ronan, sans liste précise : à recueillir auprès de lui.

**Repris de REPRISE_90, toujours ouverts**
- Raccords mer manquants : `n316` (Meracaybo), `n464` et `n465` (Charleston), `n492` (St Anns). Ronan s'en occupe.
- Courant provisoire de la cellule `101_68` (Chiriqui amont).
- Filtrer les destinations du calculateur par bassin.
- Étiquette `domain` des cellules OCEAN, obsolète (sujet reporté).
- Avant publication : `FORCER_MODE_MJ = false` dans `carte.js` et régénération de `fleuves-data.js`.

## 8. Outil des zones de vent

`Journal/REPRISE_91.md`, `tools/zones-vent.html`, `.css`, `.js`, `tools/zones-vent-data.js` et la carte ajoutée dans `tools/tools-index.html`. Commités par Ronan (`e38549b`). Ils appartiennent au chantier des zones de vent, suspendu mais pas abandonné : **Ronan demande de les laisser tels quels**. Il n'exclut pas de définir plus tard des zones grossières pour faire varier la direction du vent.

## 9. Prochaine session : vitesses du courant des fleuves

**Demande de Ronan** (22/12) : les vitesses du courant des fleuves sont « complètement arbitraires pour l'instant ». C'est le chantier de la prochaine session. Rien n'est encore décidé : proposer, puis faire valider.

**État des données** (`js/ocean-hex-grid.js`, 22/12) :
- 1 574 courants fluviaux (`cell.fluvialCurrents[]` : `{ xKnot, yKnot, speedKnot, dirToDeg, source, courseId, catMax?, mouthCellKey? }`), sur 214 cours (`fluvialCourses`).
- Vitesses presque uniformes : médiane 0,80 nd, 10 % sous 0,62 nd, 90 % sous 0,88 nd, maximum 0,90 nd. Aucun écart entre un grand fleuve et une crique.
- `dirToDeg` est stocké avec 0 = Est et 90 = Sud ; Zone Editor l'affiche au compas (§ 7).

**Comment le moteur s'en sert** (§ 3) : `tempsCourantFluvial` (`js/pilote-maillage.js`) prend la vitesse propre `physique.fluviale` et y ajoute la composante du courant dans l'axe du segment (`cellule.fluvialCurrents` du cours, sinon le courant de la cellule), avec 0,5 nd au minimum. Le courant ne compte qu'à partir de Nav 1. Repère actuel, Madalena entre Baranca de Malambo et Mopox : Cúchulainn 10,8 j à la montée, 4,1 j à la descente.

**Plan proposé à Ronan** (accepté dans son principe, détails à valider) :
1. **Types de cours d'eau** : grand fleuve (Mississippi, Orénoque, Madalena…), fleuve moyen, rivière côtière, crique ou bras de marée, lac. Une vitesse de référence par type, tirée de l'hydrologie (vitesse de surface moyenne en chenal).
2. **Variation le long du cours** : plus rapide dans le cours supérieur ou les rapides, plus lent dans le delta ; les bras de marée sans courant net.
3. **Saisons** : basses eaux et crues, à relier au sélecteur hiver / été existant (`saisonVentsActive`). Pour les fleuves tropicaux de l'hémisphère nord, l'été (mai-octobre) correspond surtout aux hautes eaux.
4. **Calage historique** : confronter les durées obtenues à des remontées et descentes d'époque, par exemple la Madalena en *champán* (Barranca → Honda), l'Orénoque jusqu'à Santo Tomé, le Mississippi (premiers convois français).
5. **Outil** : appliquer les vitesses par script (comme `tools/vents/generer-vents.js`), sans toucher aux directions, avec une option d'écriture et un résumé par cours. Ensuite `verifier-routes.js` (routes FL-*), `tester-worker.js`, et mise à jour du guide (§ 1.5).

Garder les principes du projet : corriger à la source, pas de patch ; la vitesse d'un navire se corrige dans sa fiche, jamais dans le pilote.
