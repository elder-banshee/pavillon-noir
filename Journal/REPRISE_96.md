# REPRISE 96 — Courants Copernicus, route par les côtes, avirons (27/12/2026)

Suite de REPRISE_95. Ce document existe aussi dans les documents du projet, sous `claude/REPRISE_96.md`. Travail sur `dev`, **non commité** à la fin de la session.

## 1. Point de départ

- **Question de Ronan** : Nassau → Puerto España, 2 152 milles pour le Cúchulainn contre 1 382 pour la pirogue, à durée presque égale.
- **Constat** : le détour est un vrai optimum (courant de Floride, vents d'ouest, puis alizé par le travers) ; la route directe prenait 10 jours de plus. L'anomalie était la pirogue, que le vent ne freinait jamais.

## 2. Avirons freinés par le vent

- `CONFIG.piloteAvironsVent` (`navigation-jaillot.js`) : part du tiers de la vitesse à l'aviron, selon l'allure. Calme 100 %, face au vent 70, près 75, petit largue 85, largue 90, portant 100. Estimation de Claude, acceptée par Ronan ; aucune source chiffrée trouvée sur le vent de face.
- Une source sur la vitesse : pirogue reconstituée, 3 à 3,2 nœuds avec 28 personnes (core.ac.uk/download/15514401.pdf), contre 5 sur la fiche. Non appliqué.
- Les fleuves ne changent pas. Nouvelle allure « calme » dans le moteur.

## 3. Réglage « Route : la plus rapide / par les côtes »

- Dans la fenêtre du Pilote, ordinateur et mobile (`#nav-modale-route`). Variable globale `routeCotiere`, transmise au worker, « rapide » par défaut.
- `CONFIG.piloteMalusHauteMer = 1.5` : dans le choix de la route, le temps passé en haute mer (`natureNav`) compte 1,5 fois. `surcoutHeures` est ôté de la durée affichée. À 1,25, le Cúchulainn gardait le détour ; à 2, la route est presque la même qu'à 1,5 (essais sur l'ancienne grille).
- `tester-worker.js` : deux cas de plus, 14 en tout.

## 4. Contre-courant du Vieux Canal

- La bande à 0,05 nœud passait sur le banc des Bahamas. Elle suit maintenant l'« Old Canal de Bahama », de la pointe Hicacos au cap Maisi : 30 cellules retirées, 22 ajoutées, 5 inchangées.

## 5. Courants marins tirés de Copernicus

- **Calage** : `tools/calage/calage_jaillot.py`, 199 repères (46 ports, 153 caps, îles et embouchures relevés sur Jaillot), spline de plaque mince. Le trait de côte réel suit celui de Jaillot presque partout, sans repli. Un repère retiré est retrouvé à 55 px près en médiane, soit une cellule. Moins sûr : nord du golfe du Mexique, Bermudes, Pacifique mexicain.
- **Calcul** : `tools/courants/courants-copernicus.py`, puis `node tools/courants/appliquer-courants.js --ecrire`. Moyenne des 12 mois, sans retouche de vitesse. 12 708 cellules remplacées, `source: 'copernicus'`. `speedCorrection` (Contraste) supprimé de l'en-tête de la grille.
- **Inchangés** : fleuves, lacs, embouchures calmes, contre-courants côtiers, marées, golfe du Venezuela (REPRISE_95, § 14), 620 cellules hors couverture (surtout à l'ouest du 100e méridien) et 10 sans mer proche.
- **Ancienne grille** : bonnes directions (écart médian 10°), vitesses presque doublées.

| Domaine | Avant, moyenne / max | Après, moyenne / max |
|---|---|---|
| Atlantique | 0,29 / 2,12 | 0,13 / 1,50 |
| Bahamas | 0,42 / 1,08 | 0,20 / 1,83 |
| Caraïbes | 0,64 / 3,12 | 0,40 / 2,17 |
| Floride | 1,17 / 4,26 | 0,63 / 2,64 |
| Golfe du Mexique | 0,40 / 2,88 | 0,19 / 1,74 |
| Pacifique | 0,45 / 1,80 | 0,28 / 1,21 |

- Clôt l'effet de seuil et les cellules suspectes de REPRISE_95, § 11.

## 6. Effets

- **Corpus historique** (`calibrer-polaire.js`) : écart moyen 1,126 → 1,156, biais −3,7 % → −1,4 %. Coefficients inchangés. Principal recul : Veracruz → La Havane, 21 → 26 j pour 19. Mieux : Nassau → Charles Town l'hiver, 6,0 → 7,1 j pour 7.
- **Nassau → Puerto España**, hiver : Cúchulainn 2 180 milles et 40,3 j, ou 1 404 milles et 49,6 j par les côtes ; pirogue 1 385 milles et 47,1 j.
- 27 routes témoins changent, toutes conformes ; profil Nav 0 inchangé. Référence réenregistrée. `tester-worker.js` 14 identiques.
- Fenêtre du Pilote essayée sur ordinateur (deux routes tracées) et en taille mobile (affichage) ; Zone Editor, OCÉANOGRAPHIE, sans erreur.
- Guide mis à jour dans les deux copies (avant-propos, § 1.1, 1.3, 3.2).
- `vents-ncep.py` lit maintenant ses ports dans `calage_jaillot.py`. Relancé, il ne redonne pas exactement les fichiers du 22/12, des lieux et des cellules ayant changé depuis : fichiers d'origine gardés, vents de la grille intacts.

## 7. Points ouverts

1. Veracruz → La Havane, trop lent.
2. Courants par saison : possibles, Copernicus donnant les 12 mois.
3. Points non traités de REPRISE_95, § 9 (relecture des fiches).

## 8. Contre-courants côtiers forts revus (27/12/2026)

- **34 cellules** saisies à la main, de 0,6 à 1,5 nœud, comparées aux 12 mois de Copernicus et à « Countercurrents, South Caribbean » (*USNI Proceedings*, février 1943). Valeurs intermédiaires là où les deux se contredisent : choix de Claude, acceptés par Ronan, pas des mesures. Sens conservés.

| Secteur | Cellules | Avant | Maintenant |
|---|---|---|---|
| Île de la Tortue | `59_104` à `59_107`, `59_109` | 0,7 à 1 | 0,2 |
| Passage du Vent | `60_105` ; `61_104` | 1,2 | 0,6 ; 0,45 |
| Cayes des Perles | `84_70`, `85_70` | 0,6 | 0,2 |
| Nicaragua, plus au sud | `86_69`, `86_70`, `87_68`, `87_69`, `88_69` | 1 | 0,5 |
| Approche du San Juan | `89_68`, `89_69`, `90_69`, `91_69` | 1,2 | 0,8 |
| Chagres | `98_75` à `98_78` | 1,5 | 1 |
| Portobelo ; à l'est | `97_82` ; `97_83` | 1,5 ; 0,6 | 0,8 ; 0,5 |
| San Blas | `98_83`, `98_84`, `99_84`, `99_85`, `100_86`, `100_87`, `101_87` | 0,6 | 0,3 |
| Retirés | `59_108`, `83_70`, `102_88` | 0,6 à 1 | — |

- **Moins sûrs** : Nicaragua et San Blas, où Copernicus ne montre presque aucun contre-courant.
- **Effet** : 0 route témoin différente, référence inchangée. Hors corpus, Cúchulainn, hiver : Port-de-Paix → Santiago de Cuba 70 → 77 h ; Léogane → Cap-Français 101 → 103 h ; Portobelo → Cartagena 198 → 201 h.
- 274 contre-courants restent, 1 nœud au plus. Ceux de moins de 0,6 nœud n'ont pas été revus.

## 9. Recalage des vitesses de voyage : essayé, non retenu par Claude (27/12/2026)

- **48 réglages** essayés sur les 13 traversées du corpus, avec les nouveaux courants. Site (0,85 / 0,60 / 0,15 / 0,19) : écart moyen 15,8 %, biais −1,4 %. Meilleur (0,90 / 0,55 / 0,12 / 0,15) : 14,1 %, mais biais +7 % et Veracruz → La Havane à 30 j.
- **Validation croisée** (réglage choisi sans le trajet jugé) : 20,8 % d'erreur avec recalage, 15,8 % avec le réglage du site. Recaler reviendrait à suivre le hasard de 13 trajets.
- **Veracruz → La Havane** (26 j, référence 19) : route plausible, au nord puis à l'est par le courant du golfe. Sans courant, 32 j ; courants × 1,5, 23,5 j. Aucun coefficient ne corrige ce trajet sans dégrader les autres. La référence est elle-même estimée (15 j nets au XIXe siècle, corrigés à 19) et les convois espagnols mettaient 14 à 38 j.

## 10. Interface du Pilote sur ordinateur (27/12/2026)

- **Fusion** : « Pilote automatique » et « Calculateur d'itinéraire » ne font plus qu'un bloc dans le volet (`#nav-jaillot`, créé par `initUI`). Boutons compas et navire, `#nav-outils-pilote` et le second affichage du résultat supprimés.
- **Un seul itinéraire** (`itineraire`, `navigation-jaillot.js`), commun au volet et à la fenêtre : `lirePanneau`, `ecrirePanneau`, `definirItineraire`, `tracerItineraire`. Remplace `cacheEtapes`, `etapesTracees` et `snapshotPanneau`, qui réconciliaient deux copies. « Tracer » dans le volet tient maintenant compte des étapes intermédiaires, qu'il ignorait.
- **Comportements changés** : départ par défaut sur le navire des PJ (c'était Nassau dans le volet) ; un lieu inconnu est signalé au lieu d'être sauté ; les étapes vides sont retirées à la fermeture ; la croix efface la route et les étapes, comme sur mobile ; « Annuler » rend l'itinéraire d'avant l'ouverture.
- **Saison et route** : présentes dans le volet et la fenêtre, accordées par `lierReglage` (`data-saison-vents`, `data-route-type`).
- **Styles** : lignes, icônes et couleurs des champs passées de `carte-mobile.css` à `carte.css` ; le mobile ne garde que ses tailles et sa police. L'ordinateur garde Cinzel et Crimson Text.
- **Contrôles** : tracés à 2 et 3 étapes, inverser, annuler, effacer, mire, glisser-déposer, isolation d'une ville, fenêtre en mode MJ ; mobile comparé avant et après (styles calculés et capture), tracé compris. `tester-worker.js` 14 identiques.
- **Accès à la fenêtre** : « Étape » dans le volet, ou « Tracer route » dans la fiche d'un port (choix de Ronan).
- **Encadré Test MJ** : dans la fenêtre seulement. Celui du volet, qui n'apparaissait qu'avec `FORCER_MODE_MJ`, est supprimé.
- **Tirant d'eau en mode MJ, corrigé** : l'activation imposait au navire choisi les 2,5 m du Cúchulainn (« Pirogue* », routes fausses). Elle n'impose plus rien : `tirantEauTest` reste à 0 tant que le MJ ne règle pas un autre tirant, et y revient quand on change de navire. `tirantEauNavirePJDefaut` supprimé.

## 11. Réglage « Route » et navires côtiers (27/12/2026)

- **Constat de Ronan** : pirogue, Nassau → Puerto España, hiver, 47 j 3 h « au plus court » contre 47 j 0 h « par les côtes ».
- **Cause** : la route trouvée sur le maillage est affinée localement ; deux recherches différentes peuvent finir sur des tracés voisins, à quelques heures près. Le malus de haute mer agissait sur la pirogue parce que l'interdiction se contrôle tous les 16 px : elle peut couper le coin d'une case de haute mer.
- **Correction** : `navireCotier()` (`navigation-jaillot.js`). Pour un navire interdit de haute mer (chaloupe, petit prao, pirogue, félouque, prao caraïbe, barge), `routeCotiereActive()` est toujours faux et le réglage « Route » disparaît du volet et de la fenêtre. Le choix du joueur revient avec un autre navire.
- **Reste, non corrigé** : pour les autres navires, sur 40 trajets tirés au hasard, 6 ont une route « par les côtes » plus courte que la « rapide », de 0,04 à 0,6 %. Le garantir demanderait de calculer les deux routes à chaque fois, soit environ deux fois plus long.
- 0 route témoin différente. `tester-worker.js` : un cas de plus, 15 en tout.

## 12. Route par les côtes imposée sous le niveau 4 (27/12/2026)

- **Décision de Ronan** : sous Nav 4, route par les côtes imposée ; le choix s'ouvre à Nav 4. La haute mer est réservée aux pilotes chevronnés.
- `CONFIG.niveauChoixRoute = 4` ; `choixRouteOuvert()` et `routeCotiereActive()` (`navigation-jaillot.js`). La ligne « Route » est masquée sous Nav 4. Le mode MJ garde le choix, sauf niveau inférieur simulé par Test MJ. Rien n'est interdit : sans côte à suivre (Kingston → Cartagena), la route traverse.
- **Effet**, Cúchulainn, Nassau → Puerto España, hiver : Nav 0, 13,6 → 15,3 j ; Nav 2, 36,3 → 44,3 j ; Nav 3, 40,3 → 49,6 j. **Prévenir les joueurs** sous Nav 4.
- 18 routes témoins changées, toutes au profil Nav 0, toutes conformes ; référence réenregistrée. `tester-worker.js` : deux cas de plus, 17 en tout.

## 13. Dessin de l'itinéraire (27/12/2026)

- **Repères des points libres** (`majReperes`, `svgRepere`, `navigation-jaillot.js`) : croix à l'arrivée, rond au départ et aux étapes, posés dès le choix sur la carte. Ils suivent l'itinéraire en cours de saisie (fenêtre ouverte, sinon volet). Pas de repère pour un port, qui a son icône.
- **Tracé** (`tracer`, `majDessinRoute`, `DESSIN_ROUTE`) : la route se comporte comme les polygones (choix de Ronan). Le pointillé est fixé à la carte et grandit avec elle ; l'épaisseur et les repères suivent `weightPourZoom` (× 1,5 par niveau). Dimensions en pixels au zoom minimal. `noClip` et `pathLength` ancrent le pointillé, que Leaflet décalait à chaque glissement en recoupant le trait aux bords de l'écran.
- Le tracé passe exactement par les étapes : l'arrondi des virages les évitait.

## 14. Icônes du navire et de « Tracer route » (27/12/2026)

- **Navire des PJ** (`navireSVG`, `carte-core.js`) : pavillon noir à tête de mort, un seul dessin à toutes les tailles (36, 46 et 60 px). Le pied de la hampe marque la position (`ancrageNavire`). La variante selon le zoom est supprimée (demande de Ronan).
- **« Tracer route »** (`SVG_COMPAS_POINTES`, ex `SVG_BARRE_ROUES`) : compas à pointes sèches, sur ordinateur comme sur mobile (où c'était un fanion). Sur ordinateur, bouton sans cadre et doré, comme ceux du Pilote, icône de 26 px au lieu de 16.
- **Choix de Ronan** parmi six esquisses. Écartés : crâne sur disque et sextant (essayés), pavillon nu, cotre, route et croix, rose des vents.

## 15. Couleur des hauts-fonds (27/12/2026)

- **Ultramarin** au lieu du rouge framboise (choix de Ronan) : contour `#1f1a6b`, remplissage `#3f37c9`. Réglage dans `styleMaritime` (`carte-core.js`) ; rappels dans `carte.css` (pastilles de la légende et de la fiche), `carte-mobile.js` (légende).
- Bouton mobile du calque : turquoise `#26b8b6` et icône noire, comme sur ordinateur (choix de Ronan).

## 16. Navire toujours affiché, fiche des hauts-fonds (27/12/2026)

- **Pavillon du navire** (`pinsAffiches`, `carte-core.js`) : affiché même quand les scénarios sont masqués, sur ordinateur et mobile. Seule la carte originale le masque. Pas de catégorie propre tant qu'il est seul ; à revoir si d'autres navires apparaissent sur la carte.
- **Fiche d'un haut-fond** (`donneesHautFond`) : un seul champ, « Passage libre », avec la limite de tirant d'eau au niveau de Navigation actif. Remplace « Passage libre », « Passage Nav » et « Toujours interdit » (demande de Ronan). Une fiche ouverte se met à jour quand le niveau change.

## 17. Réglage de la saison (27/12/2026)

- **Sous Nav 4**, le réglage est masqué et le calcul prend la saison de la campagne, `CARTE_SAISON` (`js/carte-data.js`, « hiver » actuellement). **À changer quand la campagne passe en été** : tous les joueurs suivent. `CONFIG.niveauChoixSaison = 4`, `saisonVentsActive()`.
- **Menu** : nom seul une fois fermé, mois dans la liste, « Hiver (de novembre à avril) » et « Été (de mai à octobre) ». Ronan envisageait décembre-mai et juin-novembre ; dates des données gardées, les vents étant calculés sur elles.
- `tester-worker.js` : deux cas de plus, 19 en tout.
