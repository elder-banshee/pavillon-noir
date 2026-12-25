# REPRISE 95 — Bancs de la Jamaïque, de Porto Rico, de Saona et du cap Tiburon (24 et 25/12/2026)

Suite de REPRISE_94, § 15 et § 17. Ce document existe aussi dans les documents du projet, sous `claude/REPRISE_95.md`.

## 1. Bancs intégrés

Source : `bathymetrie-09-bancs-simples-jaillot-adaptés.svg` (dossier Bathymétrie, Générés), tracés de Ronan. Même méthode que REPRISE_94, § 14 : découpe au trait de côte (masque + 3 px), géométrie dans `ZONES_DATA`, fiche dans `ZONES_SHOAL`.

| Tracé SVG | Identifiant | Visible | Libre | Avec expérience |
|---|---|---|---|---|
| `jamaique-1` | `banc-de-morant` | Nav 2 | 2,5 m | 3,5 m à Nav 3 |
| `porto-rico-1` et `-2` | `banc-de-porto-rico` (2 contours) | Nav 2 | 3,5 m | 5 m à Nav 4 |
| `Saona` | `banc-de-saona` | Nav 2 | 2,5 m | 3,5 m à Nav 3 |
| `Tiburon-1` et `-2` | `banc-de-tiburon` (2 contours) | Nav 2 | 3,5 m | 5 m à Nav 4 |

- **À relire par Ronan** : limites, niveaux de visibilité et textes des fiches, proposés par Claude d'après les fonds GEBCO de REPRISE_94, § 15.
- L'identifiant `banc-de-porto-rico` est réutilisé, sans rapport avec l'ancien tracé supprimé.
- Aucun port ni aucune rade ne se trouve dans ces bancs ; les passes de Kingston et de San Juan restent sans effet.
- Guide mis à jour dans les deux copies (§ 1.4 et § 2.2).

## 2. Effets et contrôles

- **Trajets les plus touchés** : Santiago de Cuba → Kingston, 142 → 151 milles pour 3,5 m au Nav 2 (+7,5 % de durée), 140 → 151 milles pour 5 m au Nav 5 (+10,7 %). Aucun trajet essayé ne devient impossible.
- **Deux routes témoins changent** : DE-03 (Santo Domingo → San Juan), 251,3 → 252,1 h, à cause de Saona, et FL-12 (Charles Town → Truxillo), 790,0 → 780,3 h, conforme. Elle traverse le banc de Porto Rico, où le courant ne compte pas : le Pilote y gagne un peu de temps. Référence réenregistrée.
- Maillage à jour (masque non modifié), `tester-worker.js` 12 identiques, audit de texte inchangé (3 erreurs antérieures), carte et fiche de Porto Rico affichées dans le navigateur sans erreur.

## 3. Saona (25/12/2026)

- Contour tracé par Ronan, intégré avec la même méthode. Il ferme le détroit entre Saona et Hispaniola aux navires qui calent trop. Avec un tracé presque identique, un navire de 5 m au Nav 5 fait 280 milles au lieu de 267 de Santo Domingo à San Juan, et 489 au lieu de 465 de Cap-Français à Santo Domingo.
- `banc-saona-proposition.svg`, proposition de Claude devenue inutile, supprimé.

## 4. Petits bancs : pertinents à l'échelle du Pilote ? (25/12/2026)

Question de Ronan : quelques km² à risque comptent en combat tactique, pas dans le Pilote. Essai dans le pire cas (banc interdit au navire, Nav 5), 90 trajets entre 10 ports. Sainte-Croix, Nevis et Tiburon : contours approximatifs relevés sur Jaillot par Claude.

| Banc | Trajets modifiés | Effet le plus fort |
|---|---|---|
| Binoras | 0 | aucun |
| Ranas | 0 | aucun |
| Sainte-Croix (est) | 0 | aucun |
| Nevis | 1 | Basseterre → Bridgetown, +2,9 h (+1,5 %) |
| Formiga | 5 | Santiago de Cuba → Santo Domingo, +9,2 h (+2,3 %) |
| Tiburon (ouest) | 10 | Petit-Goâve → Cartagena, +22 milles, +18,3 h (+7,7 %) |

- **Décision de Ronan** : Binoras, Ranas et Formiga retirés (contours, fiches, guide) ; leurs tracés restent dans le SVG (`jamaique-2` à `-4`). Sainte-Croix et Nevis non dessinés. Tiburon ajouté.
- Critère proposé par Claude : un banc entre dans le Pilote s'il borde une côte ou un passage que les routes serrent.

## 5. Cap Tiburon (25/12/2026)

- Tracés de Ronan. Chez Jaillot, « C. and Bay Tabran » : le cap et la baie de Tiburon (lecture de Ronan).
- **Effet**, navire de 5 m au Nav 3 ou de plus de 5 m dès que le banc est visible (Nav 2) : Petit-Goâve → Cartagena, 489 → 511 milles (+18 h) ; → Santo Domingo, 351 → 379 (+18 h) ; → Willemstad, 614 → 645 (+16 h). Rien de notable jusqu'à 3,5 m, ni pour 5 m à partir du Nav 4.
- Deux routes témoins changent, HM-03 (466,3 → 465,3 h) et FL-11 (606,3 → 607,6 h), conformes ; référence réenregistrée. Mêmes contrôles qu'au § 2, carte et fiche vérifiées dans le navigateur.

## 6. SVG de travail unique (25/12/2026)

Demande de Ronan : un seul SVG, un calque par sujet, avec trois fichiers (référence, copie de secours, version éditée).

- **Emplacement** : `Accessoires site pavillon noir\Sources SVG\Carte-de-travail\`. `pavillon-noir-carte.svg` (référence, lue par les outils), `pavillon-noir-carte - backup.svg`, `pavillon-noir-carte-corrections.svg` (le seul que Ronan ouvre dans Illustrator). Mode d'emploi dans `Sources SVG\README.txt`.
- **Calques dont le SVG est la source** : `reseau-fluvial`, `passes-pilotees`, `hauts-fonds-ecartes` (Binoras, Ranas, Formiga).
- **Calques dont le site est la source** : `masque-navigable`, `hauts-fonds`, `territoires`, `lieux` (188 positions, 80 rades), `domaines-ocean`. Recopiés par `tools/svg-reference/actualiser.js` ; `--verifier` dit s'ils sont périmés. Raison : dans l'ancien SVG fluvial, le masque avait 7 contours en retard, les hauts-fonds étaient les quatre bancs supprimés et les domaines dataient d'une ancienne grille.
- **Fichier de corrections** : l'outil le remet à neuf seulement s'il est identique à la référence. Après intégration d'un chantier, le supprimer puis relancer l'outil.
- **Fond de carte lié** (`jaillot-1708.jpg`) et non plus incorporé : 0,9 Mo au lieu de 10,5.
- **Illustrator supprime les attributs `data-*`** des fleuves : toujours reporter les tracés dans la référence, ne jamais la remplacer par le fichier de corrections.
- `CFG.SVG_PRINCIPAL` pointe vers la nouvelle référence. Contrôles : 245 objets fluviaux et 4 passes strictement identiques, `generer-rails.js --sans-ecriture` et index des fleuves sans différence ; seul l'en-tête de `passes-data.js` change. Rails et maillage non régénérés, inutile.
- **Archivés** dans `Archives\dossier-parent-2026-12-25\` : `Reference-fluviale-2026-12-14\`, `Vents\` et `bathymetrie-09-bancs-simples\`.
- **Non repris** : les 26 zones de vent dessinées le 22/12, obsolètes (remarque de Ronan) : la grille OCEAN porte depuis un vent par cellule, tiré des moyennes NCEP/NCAR. Dessin conservé dans l'archive ; `courants-marionnette.svg` et `courants-copernicus-quiver.svg` (données d'entrée de la bathymétrie, pas des dessins à éditer) ; `jaillot_1708-contour_global.svg` (chargé par le site).
- **Outil « Zones de vent » supprimé** (décision de Ronan : approche abandonnée pour de bon, remplace la consigne de REPRISE_94, § 2) : `tools/zones-vent.html`, `.css`, `.js`, `tools/zones-vent-data.js` et sa carte dans l'Atelier. Le vent par cellule se consulte dans Zone Editor.
- **Essai dans Illustrator réussi** (Ronan) : échelle, neuf calques et noms conservés, aucun objet perdu. Un objet modifié peut recevoir un suffixe (`passe-campeche_1_`), à ignorer au report.

## 7. Premier chantier sur le SVG unique (25/12/2026, après-midi)

- **Passe de Campêche** redessinée par Ronan : l'ancienne traversait une île (30 points à terre sur 76), la nouvelle reste en mer et finit à 8 px du bord du banc. `passes-data.js` régénéré.
- **Cellule `50_69`** corrigée par Ronan dans la grille : `gulf_mexico` au lieu d'`atlantic`, courant 0,18 nœud vers 145° au lieu de 0,51 vers 0°, comme ses voisines.
- **Tracés parasites des domaines** : défaut de `tools/svg-reference/actualiser.js`, corrigé. Les sommets d'hexagones étaient appariés par coordonnées arrondies ; deux cellules voisines pouvaient différer d'un pixel, d'où des lignes le long de certaines rangées. Ils le sont maintenant par leur rang dans le réseau.
- **Contrôles** : 0 route témoin différente, `tester-worker.js` 12 identiques, maillage à jour. Référence, copie de secours et fichier de corrections remis au même état.
- **Cellule `48_78`** (3889 ; 2088), au nord-ouest de Cuba, rattachée à `florida` au lieu de `bahamas` (accord de Ronan), comme ses voisines. Plus aucune cellule isolée de son domaine, hors fluvial.

## 8. Ajustements d'affichage (25/12/2026)

- **Masque navigable** : `oceanbounds-mask.svg` était une copie figée, donc en retard. Zone Editor (OCÉANOGRAPHIE, ANÉMOLOGIE, SÉMAPHORE) et la carte le dessinent maintenant depuis les contours en mémoire, avec `js/masque-navigable.js`. Dans Zone Editor, c'est la copie de travail : une retouche de l'onglet Ocean Bounds se voit aussitôt.
- **Aspect** (demande de Ronan) : `styleMasqueNavigable`, dans ce même fichier, donne le même bleu et le même contour partout. Opacité 0,16 sur la carte et la carte de travail ; 0,45 dans Zone Editor (`OCEAN_MASK_OPACITY`). L'image de l'Atelier reste opaque.
- Le fichier `tools/assets/oceanbounds-mask.svg` ne sert plus qu'à l'image de l'Atelier. Régénéré par `tools/svg-reference/actualiser.js`, et contrôlé par `--verifier`. L'ancien contenait aussi le Bariana et une retouche du Tabasco, absents du masque.
- **Overlay Hauts-fonds** : eaux navigables en bleu sous les bancs, bancs en rouge (`#d1495b`, contour `#8f1d2c`) au lieu de l'ocre ; pastilles de la légende et du panneau assorties. Toujours réservé au mode MJ.
- **ANÉMOLOGIE** : libellé du menu lisible (couleur du bouton de mode) ; plus de bordures de nature de navigation sur les cellules, ni de couleur selon la force du vent (uniforme, 15 nœuds, sans usage) ; seules les cellules sans vent restent grisées. OCÉANOGRAPHIE inchangée.
- **Contrôles** : carte, Zone Editor et Atelier vérifiés dans le navigateur sans erreur ; 0 route témoin différente.

- **Îles dans les bancs** : `ilesDansContour` (`js/carte.js`) découpe à l'affichage les îles du masque entièrement comprises dans un haut-fond (241, dont Andros). Ne pas ajouter de `holes` dans `ZONES_DATA` : un haut-fond y reste une simple liste de contours. Le Pilote n'en a pas besoin, ces îles étant déjà hors du masque.

## 9. Points ouverts

1. Relecture des fiches (§ 1).
2. Points non traités du § 11 (`107_82`, effet de seuil des courants).

## 10. Retouches de tracés et régénération (25/12/2026 au soir)

- **Tracés de Ronan** : banc des Bahamas, banc de Coro (maintenant en deux contours), Cuba et Venezuela ; dans le masque, côte de Cuba et quatre îlots.
- **Régénérés** : rails, maillage, carte de travail et image de l'Atelier. Index des fleuves inchangé.
- **Maracaibo** : deux portails mer de 4 px deviennent un seul de 14 px, les îlots de l'entrée ayant été déplacés.
- **Routes témoins** : 12 changent, toutes conformes. La plus nette, Nassau → Harbour Island, 71,8 → 77,0 h à distance égale, vient du nouveau contour du banc des Bahamas (le courant ne compte pas sur un banc). Willemstad → Maracaibo : 72,0 → 76,0 h, à cause du masque. Référence réenregistrée, `tester-worker.js` 12 identiques.
- **Rades** : les 80 contrôlées, aucune n'a changé de situation (en mer ou à terre, dans un banc ou non). Harbour Island reste à 8 px hors du banc.

## 11. Courants sur les bancs : règle supprimée (25/12/2026 au soir)

- **Avant** : le Pilote comptait un courant nul sur tout haut-fond visible. Règle héritée de REPRISE_43, quand les courants étaient de grands tracés. Elle faisait des bancs des abris contre le courant contraire, et le courant dépendait du niveau Nav auquel le banc devenait visible.
- **Maintenant** (accord de Ronan) : le courant est celui de la cellule OCEAN, sur un banc comme ailleurs. Règle retirée de `courantEnPoint` (`navigation-jaillot.js`) et de `cout` (`pilote-maillage.js`) ; `pointDansHautFond`, devenue inutile, supprimée. Les mentions « le courant ne compte pas sur un banc » plus haut et dans REPRISE_94 ne valent plus.
- **Grille** : courant affaibli vers l'ouest sur les vasières de Paria : `98_148` 1,66 → 1,2 ; `98_147` 1,41 → 0,8 ; `98_146` 0,72 → 0,5 nœud, sens conservé. Le reste du golfe est inchangé : il dessine une circulation continue, de l'entrée sud-est vers la sortie nord.
- **Effet** : 16 routes témoins changent, toutes conformes. Nassau → Harbour Island 77,0 → 94,6 h ; Puerto España → Santo Tomé 548,7 → 598,2 h ; Nassau → Cartagena +3,5 % ; Nassau → Tampico +2,5 % ; les autres à moins de 2 %. Hors corpus : Kingston → Manzanillo, environ 174 → 198 h. Référence réenregistrée, `tester-worker.js` 12 identiques.
- **Cellules revues et gardées** : `28_84` (2,83, bord ouest du banc des Bahamas) et les Martyrs sont dans le courant de Floride ; `64_56` (Catumal, 1,15) prolonge ses voisines du large `64_57` et `65_56`, les autres étant à 0 derrière le récif.
- **Non traitées** : `107_82` (4111 ; 4619, îles des Perles), 1,44 nœud sans relevé, voisines de sens variés ; `36_94`, `37_94` et `38_96`, au nord-est de Nassau, 0,5 à 0,65 nœud sans relevé, cohérentes entre elles.
- **Effet de seuil sur toute la grille** : 340 cellules marines, presque toutes entre 0,5 et 0,7 nœud, valent au moins le double de la médiane de leurs voisines. Presque aucune cellule n'est entre 0,30 et 0,40. Origine probable : l'ancienne accentuation du contraste (`speedCorrection`). À traiter globalement, pas à la main.

## 12. Grille OCEAN accordée au masque (25/12/2026 au soir)

- **L'ancien outil se trompait** : `sync-ocean-hex-grid-ocean-bounds.js` proposait 51 retraits et 71 ajouts. Parmi les retraits, 39 cellules portaient des fleuves, dont le carrefour `90_67` du Río Nicaragua. La plupart des ajouts ne contenaient pas d'eau, et l'eau située entre des îles lui échappait.
- **Outil réécrit** : critère unique, la part d'eau du masque dans l'hexagone, mesurée pixel par pixel. Les cellules des fleuves ne sont jamais touchées. Une cellule créée reçoit de ses voisines marines directes le courant (moyenne des vecteurs), les trois vents et le domaine majoritaire (`source: 'voisines'`, nature côtière). Simulation par défaut, `--write` pour écrire. À relancer après toute retouche du masque.
- **Retirées (23)**, sans eau : `14_84`, `15_40`, `48_78`, `50_83`, `53_89`, `65_91`, `73_27`, `80_69`, `82_38`, `94_144`, `95_128`, `97_62`, `109_2`, `111_2`, `117_56` à `117_64`.
- **Créées (17, dont 13 marines)** : `51_74`, `52_86`, `55_87`, `56_97`, `58_97`, `58_99`, `58_100`, `63_123`, `63_131`, `64_115`, `89_119`, `93_149`, `101_70`. Quatre sont fluviales, les trois premières corrigées par Ronan : `94_99` (Magdalena, bras principal, calquée sur `94_100`), `27_78` (Arba de Canaveral, calquée sur `28_79`), `101_67` (Chiriquí d'après `101_68`, et Chiriquí Viejo d'après `102_68`), `101_71` (Río David, 1,25 nœud vers 135°). `101_70`, mer et fleuve, porte aussi le courant du Río David. L'outil les avait toutes créées côtières ; il signale maintenant, sans les créer, les cellules dont la moitié au moins des voisines sont fluviales.
- **Contrôles** : 14 689 → 14 683 cellules, aucune autre modifiée, les 1 232 cellules de fleuve existantes inchangées ; 0 route témoin différente ; rails sans différence ; `tester-worker.js` 12 identiques. Un second passage ne propose plus rien.
- **Zone Editor** : ces cellules portent l'étiquette « voisines » au lieu de « Copernicus » (`tools/zone-editor-ocean.js`).
- **Têtes de cours ajoutées (6)**, accord de Ronan, fluviales, calquées sur la cellule d'aval du même cours : May `20_80` et `20_79` (0 nœud), bras B du Pato `115_124`, bras B du Bariquicometo `106_124`, Maryowapaneko `105_150` (bras principal seul), bras D de l'Orénoque `106_145`. Total : 14 689 cellules. Six autres cellules absentes sont traversées sur moins de 8 px, laissées telles quelles.
- **May et Arba de Canaveral à 0 nœud** : voulu, classées « estuaire » dans `tools/fleuves/types-cours.json`.
