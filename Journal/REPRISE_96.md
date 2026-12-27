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
