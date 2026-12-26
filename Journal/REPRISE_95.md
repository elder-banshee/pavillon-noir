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

## 13. Contre-courants côtiers actifs dans le Pilote (26/12/2026)

- **Constat** : 285 cellules portent un courant côtier (`coastal`), que le moteur ne lisait pas. Le choix du plus favorable était prévu dans REPRISE_67.
- **Correction** (`js/pilote-maillage.js`, `courantsCellule`) : dans chaque cellule traversée, la vitesse est calculée avec chacun des deux courants, dérive comprise, et la meilleure est gardée. Les majorants de la recherche en tiennent compte.
- **Affichage** : Zone Editor, SÉMAPHORE, donne le courant principal et le courant côtier. Guide, § 1.3.
- **Effet** : 12 routes témoins sur 34 changent, toutes conformes et toutes plus rapides ; profil Nav 0 inchangé. Référence réenregistrée, `tester-worker.js` 12 identiques.

| Route | Avant | Après | Écart |
|---|---|---|---|
| CO-01 Willemstad → Maracaibo | 75,0 h | 55,8 h | −25,6 % |
| FL-02 Cartagena → Mompox | 389,1 h | 350,6 h | −9,9 % |
| DE-04 Cap-Français → Nassau | 161,9 h | 152,3 h | −6,0 % (sans lien avec les contre-courants, voir plus bas) |
| CO-02 Campeche → Salamanca de Bacalar | 487,5 h | 478,6 h | −1,8 % |
| FL-12 Charles Town → Truxillo | 795,4 h | 771,4 h | −3,0 % |
| FL-11 (sens inverse) | 597,6 h | 590,0 h | −1,3 % |
| HM-02, HM-03, HM-05, DE-07, FL-03, FL-06 | | | moins de 0,5 % |

- **Ce qui compte** : moins la force du contre-courant que l'abri qu'il donne. En `92_119`, le courant principal (1,37 nœud vers l'ouest-sud-ouest) clouait le navire à 0,5 nœud ; avec un contre-courant de 0,15 nœud, il en fait 1,7. Cette seule cellule explique presque tout l'écart de CO-01 et de FL-12.
- **Belize et Yucatan** : les 14 contre-courants de `55_57` à `65_52` (1,2 à 2,7 nœuds) divisés par 10 (accord de Ronan), soit 0,12 à 0,27 nœud. Sans cela, CO-02 tombait à 461,6 h.
- **`92_119`** : ce courant principal était faux (voir § 14). Sans contre-courant, le navire n'y tenait pas sa route (vitesse réelle nulle, progression minimale de 0,5 nœud) : 27,9 h pour 18 milles. L'écart de CO-01 dans le tableau vient surtout de là, pas des contre-courants.
- **Défaut de recherche mis au jour, corrigé au § 15** : la nouvelle route de DE-04 ne profite d'aucun contre-courant et était déjà possible avant, en 152,3 h. La recherche est exacte sur le maillage, donc en zigzag, et la route n'est redressée qu'ensuite. Deux zigzags à égalité (178,4 et 178,0 h) donnent 161,9 et 152,3 h une fois redressés.
- **Ensuite** : effet de marée dans les estuaires et bras de marée.

## 14. Golfe du Venezuela recalé sur Copernicus (26/12/2026)

- **Constat de Ronan** : zone incohérente. Paragoana doit abriter le golfe du fort courant d'est ; `92_120` à `92_122` coulaient vers l'est, là où Copernicus donne l'ouest.
- **Source** : `cmems_mod_glo_phy_my_0.083deg-climatology_P1M-m_….nc` (Accessoires, `Outils generation\Sources`), moyenne des 12 mois, en nœuds, sans accentuation du contraste.
- **Méthode** : 18 repères reliant Jaillot aux vraies coordonnées (cap San Roman, pointes Macolla, Cardón, Gallinas et Espada, Castilletes, Adícora, La Vela, fond du golfe de Coro, barre de Maracaibo, Curaçao, Aruba, Monjes, La Guaira…), interpolation en plaque mince, puis moyenne des relevés proches sur la seule partie en eau de chaque cellule. `90_119` et `91_119` : relevés de la rive ouest de Paragoana seulement.
- **21 cellules corrigées** : `88_116` à `88_118`, `89_115` à `89_118`, `90_116` à `90_119`, `91_116` à `91_119`, `92_117` à `92_122`. Dans le golfe, 0,05 à 0,45 nœud ; `92_119` passe de 1,37 à 0,20 nœud vers l'ouest. Contre-courants côtiers inchangés.
- **`92_121`**, à cheval sur la presqu'île : valeur de la côte est (0,48 nœud vers l'ouest-nord-ouest). Le côté ouest, fond du golfe de Coro, est un cul-de-sac sans port.
- **Effet** : CO-01 55,8 → 55,5 h, FL-11 590,0 → 590,6 h, FL-12 771,4 → 770,7 h. Référence réenregistrée, `tester-worker.js` 12 identiques.
- **Ensuite corrigées** : `90_121` et `91_120`, à l'est de Paragoana (0,69 nœud vers l'ouest-nord-ouest), `93_119` et `93_120`, au goulet de Maracaibo (0,12 nœud vers l'ouest, relevés les plus proches).

## 15. Affinage des routes (26/12/2026)

- **Défaut** (§ 13) : la meilleure route du maillage, en zigzag, n'était pas toujours la meilleure une fois redressée.
- **Redresser pendant toute la recherche** : efficace, mais 2 à 4 fois plus lent (12 s pour Nassau → Tampico). Abandonné.
- **Retenu** (`js/pilote-maillage.js`), après la recherche rapide habituelle :
  1. `affiner` : nouvelle recherche dans un couloir de 100 px autour de la route, où chaque point peut être atteint tout droit depuis le précédent ;
  2. `assouplir` : les points de passage sont déplacés, ajoutés ou retirés tant que la durée baisse ;
  3. `meilleureRoute` (idée de Ronan) : une seconde route, écartée de la première, est affinée aussi, et la plus rapide est gardée. Seulement si la première recherche a visité moins de 30 000 points. Une troisième n'apportait presque rien.
- **Résultat** à coefficients égaux, sur 19 routes maritimes : 2,5 % plus rapide en moyenne que la recherche complète ; DE-01 119,8 → 97,2 h. Calcul : 1 à 4,5 s par route sous Node.
- `vitesseFond` parcourt un tableau plat : même résultat, environ un quart de temps en moins.

## 16. Vitesses de voyage recalées (26/12/2026)

- **Mesure** : 13 traversées historiques du corpus, brigantin, Nav 4, moyenne des vents d'hiver et d'été. Le nouveau moteur ne raccourcit ces trajets que de 3 à 6 %. Le réglage précédent allait déjà trop vite : biais de −14 % avec le nouveau moteur.
- **41 réglages essayés**. Retenu : grand largue et vent arrière 0,90 → **0,85** ; largue 0,60 inchangé ; près 0,20 → **0,15** de la moyenne et 0,25 → **0,19** du près de la fiche. Écart moyen 1,23 → 1,14, biais −3 %. Plusieurs réglages voisins se valent.
- **Mal rendus** : Charles Town → Nassau, 5 j l'hiver et 13 à 14 l'été pour 10 ; Jamaïque → La Havane, environ 10 j pour 7.
- **Remontée** Kingston → Bridgetown, vents d'hiver : brigantin 32,9 j, Cúchulainn 37,7 j, flûte 47,6 j (histoire : 30 à 60 j).
- Guide, § 3.2, mis à jour dans les deux copies. Référence réenregistrée, `tester-worker.js` 12 identiques.

## 17. Références du calage revues (26/12/2026)

- **Jamaïque → La Havane, 7 j** : un seul passage de paquebot, parti le 4 juillet 1762, pendant le siège de La Havane ; port de départ non précisé. Calcul : 9,0 à 9,4 j depuis Kingston, 7,4 à 8,0 j depuis la pointe ouest. Poids ramené à un quart (demande de Ronan).
- **Nassau ↔ Charles Town** : la carte fait 390 milles pour 476 réels (−18 %), et la source, généraliste, ne donne pas la saison. Durées corrigées de cet écart : 6,1 j pour 7 à l'aller, 10,7 j pour 10 au retour. Le Pilote n'est pas en cause.
- **Distances** : Jaillot est juste vers le golfe du Mexique et trop court de 15 à 24 % dans l'est et le sud des Caraïbes. Tableau en annexe du guide. Le calage porte sur les durées, pas sur les vitesses : choix conservé.
- **`tools/pilote-corpus/calibrer-polaire.js`** réécrit : poids par trajet, moyenne hiver/été, réglages à comparer avec `--essai`. Réglage du site : écart moyen 13 %, biais −5 % ; coefficients inchangés.

## 18. Marées dans les estuaires (26/12/2026)

- **Règle** (idée de Ronan) : le navire avance sans s'occuper de la marée, ou n'avance que lorsqu'elle le porte et mouille le reste du temps. Vitesse retenue : la plus grande de `s` et `(s + v) / 2`, avec `s` la vitesse sur le fleuve et `v` la force moyenne de la marée. Actif à partir du Nav 2.
- **Où régler** : `tools/fleuves/types-cours.json`, champ `maree` (tout le cours) ou `mareeEmbouchure` (seulement ses cellules d'embouchure), puis `node tools/fleuves/generer-courants.js --ecrire`. La grille porte `maree` sur le courant fluvial de chaque cellule (33 cellules).
- **Valeurs**, en nœuds : Baie de Charleston, May, Ovarabiche et Caño Bariquen 1,3 ; Stono 1,2 ; entrées de la Laguna de Términos 1,1 ; Folly 1,0 ; Ashley 0,9 ; Cooper, Wando, Green Creek, Rat Island Creek et Five Fathom Creek 0,8. Sources et solidité : `claude/MAREES-ESTUAIRES.md`.
- **Golfes et lagunes vérifiés** : Términos a de forts courants dans ses entrées, presque rien à l'intérieur. Urabá, Zacatula et Cuyutlán restent à 0, le lac de Maracaibo aussi. Golfe de San Miguel : voir plus bas.
- **Effet** : trois routes témoins changent, à distance égale : HM-01 Nassau → Charles Town 177,2 → 175,8 h, FL-11 589,6 → 586,9 h, FL-12 767,0 → 765,8 h. Hors corpus, un sloop : rivière de May 88,7 → 49,3 h, Ovarabiche 241,8 → 134,4 h, sortie de Términos 37,5 → 29,5 h. Barge et pirogue, plus rapides que la marée : aucun changement.
- **Golfe de San Miguel** (demande de Ronan) : 2,2 nœuds, d'après des maximums de 3 à 4 nœuds. Il se navigue comme la mer : une cellule marine peut donc porter une marée (`cellulesMer` dans `types-cours.json`), avec la même règle (`avecMaree`, `pilote-maillage.js`). Cellules `107_84` et `108_85`, l'entonnoir de Jaillot ; même valeur aux embouchures du Congo, du Tuira, du Balsas et du Sambú. Plus haut sur les rivières, rien n'est compté, faute de relevé. Sloop, du fond du golfe vers le large : 24,2 → 19,0 h l'été, 15,6 → 13,4 h l'hiver ; Panama ↔ El Real : 1 à 3 h de moins. Aucune route témoin ne change.
- **Zone Editor** : double flèche sur les cellules à marée, et ligne « Marée » dans le panneau ; en mer, la ligne « Marée en mer » seulement.
- **Contrôles** : référence réenregistrée, routes conformes, `tester-worker.js` 12 identiques, maillage, rails, carte de travail et synchronisation de la grille sans différence.

## 19. Villes accessibles par l'eau (26/12/2026)

- **Règle de Ronan** : une ville avec une rade est un `port`. L'icône dit ainsi sans ambiguïté ce qu'un navire peut atteindre. Forts et sites avec une rade gardent leur type et leur icône.
- **Critère** : une source ou notre fiche, pas la proximité de l'eau. Sur la Jaillot, 57 villes sur 76 étaient à moins de 40 px d'une eau navigable, dont Barquisimeto.
- **17 villes deviennent des ports**. Attestés : La Possession, Lavelia, Chiriquí, Nicoya, Tenerife, Tamalameque, Mariquita (par Honda), Sinú, Coro (par La Vela), Araya. D'après la fiche ou la carte seulement : relais du Magdalena, Natá, La Ramada, Santa Cruz del Norte, Saint-George's, Cavaillon. Venta de Cruces avait déjà sa rade.
- **Rang 3 → 2**, donc visibles des joueurs dans le Pilote : La Possession, Lavelia, Tamalameque.
- **Fiches réécrites** : La Possession est El Realejo, l'ancien Puerto de la Posesión, et non Chinandega ; Lavelia est La Villa de Los Santos.
- **Puebla** redevient une ville sans rade. Elle en avait une depuis le 20/12, par le Río de los Yopes, décision de Ronan du 19/12 que Claude n'avait pas rappelée en proposant ce retrait. Pour la rétablir : `type: 'port'` et `rade: [793, 2358]`. La route témoin FL-10 vise maintenant ce point directement ; le corpus accepte un point `[x, y]` à la place d'un lieu.
- **Mérida** (Yucatán) reçoit le type `ville`, qui manquait.
- **Restent des villes** (décision de Ronan) : San Miguel, dont le port est Amapala ; Alanje, peut-être la même ville que Chiriquí ; Conil ; San Salvador, León, Tehuantepec, Nueva Segovia et les autres.
- **Contrôles** : 88 ports, tous avec une rade ; aucune ville avec une rade ; les 17 atteints dans les deux sens par un sloop ; 0 route témoin différente ; `tester-worker.js` 12 identiques ; carte de travail SVG mise à jour ; fiche et icône de La Possession vérifiées dans le navigateur.

## 20. Fiches des villes vérifiées par juridiction (26/12/2026)

- **Puebla, avis de Claude** : non accessible en bateau. L'Atoyac y fait tourner des moulins, et le Balsas qu'il devient est coupé de rapides ; seule une navigation indigène locale y est attestée. Elle reste une ville, sans rade.
- **Portée** : toutes les fiches relues, 113 corrigées sur 190. Les notes MJ citent la source ; « ⚠️ (à sourcer) » marque ce que Claude tient de ses connaissances générales, sans l'avoir vérifié.
- **Identités et types changés**, à valider par Ronan (remplace le § 19 sur ces points) :

| Lieu | Avant | Maintenant |
|---|---|---|
| Villahermosa | sur « Spirito Santo » | déplacée à « Villa de Mose », [1856, 3001], sur le Tabasco ; n'est plus capitale |
| Espíritu Santo (Coatzacoalcos) | n'existait pas | nouveau port, rang 3 |
| Tacotalpa | bourg du Guatemala | capitale du Tabasco (1677-1795), Nouvelle-Espagne, rang 2 |
| La Trinidad (Guatemala) | fort inconnu | Sonsonate, port par Acajutla, rang 2 |
| Saint-George's (Honduras) | port anglais | Olanchito, ville de l'intérieur, sans rade |
| Puebla (Costa Rica) | Alanje, ville | Pueblo Nuevo de los Remedios, port |
| Chiriquí | Chiriquí | Alanje |
| Otchierado | Ocumare de la Costa | Higuerote |
| Bacalar, Castillo de Austria, San Sebastián, Monte Cristi, Maguana, Nieuw Middelburg | villes, ports ou forts actifs | sites historiques : ruinés ou vidés en 1712 ; les rades existantes sont gardées |
| Trujillo (Honduras) | seul port espagnol, 1 000 habitants | port presque désert, abandonné depuis 1643 |

- **Route témoin FL-09** : vise maintenant le point `[1678, 2846]`, ancienne rade de Villahermosa. Campêche → Villahermosa prend 158 h, dont environ 115 pour remonter le Tabasco.
- **`carte-data.js`** : Bacalar en ruine (fiches Yucatán et cayes du Belize) ; Laguna de Términos, expédition armée à Veracruz et contre-attaque anglaise du 16 juillet 1717 ; ouragan de la Jamaïque du 28 août 1712, affiché en 1712 et 1713, ici et dans la fiche Kingston (source : lettre du gouverneur Hamilton, <em>Calendar of State Papers</em>, vol. 27). Les « 400 morts » sont ceux de l'ouragan de 1722.
- **Contrôles** : 97 lieux à rade, 0 hors réseau ; les trois nouvelles rades et Villahermosa atteintes dans les deux sens par un sloop ; 0 route témoin différente ; `tester-worker.js` 12 identiques ; carte de travail SVG à jour ; les 190 fiches s'ouvrent sans erreur dans le navigateur.

## 21. Accès des grands navires et liste des destinations (26/12/2026)

- **Programme retenu par Ronan** : 1. accès des ports ; 2. finitions sur ordinateur ; 3. publication sur `main` ; 4. mobile. Sa liste de broutilles est vide, tout a été traité au fil de l'eau.
- **Accès des ports** (clôt l'audit demandé dans REPRISE_92, § 7) : quatre rades de mer étaient dans l'embouchure d'une petite rivière, limitée à 2,5 m de tirant d'eau, donc fermées aux grands navires. Déplacées de 3 à 9 px vers le large : Santa Marta `[5145, 3939]`, Riohacha `[5483, 3893]`, La Ceiba `[2484, 3270]`, Manzanillo du Mexique `[248, 2549]`. De la pirogue au trois-ponts, tous y entrent et en sortent.
- **Restent fermés aux grands navires, normalement** : les ports de fleuve et de rivière ; San Lorenzo, dont la rade est dans le Chagres ; Nieuw Middelburg, sur le Pomeroon ; Coro et Manzanillo de Cuba, derrière un haut-fond.
- **Destinations filtrées** (`lieuRelie`, `resultatsPorts`, `initChampPort`) : chaque champ ne propose que les lieux reliés par l'eau aux champs qui le précèdent. Le départ reste libre. Sans résultat, la liste dit « Aucune route par l'eau depuis… ». Vaut pour le panneau et la fenêtre à étapes.
- **Champ retapé** : un nom saisi par-dessus un port gardait l'ancien port en mémoire tant qu'aucune suggestion n'était choisie. Corrigé.
- **Messages d'erreur du Pilote** : accents et apostrophes rétablis ; « bassins sans communication » devient « aucune voie d'eau ne relie… ».
- **Avant la publication** : `FORCER_MODE_MJ = false` dans `js/carte.js` (fait, § 22). `main` date du 19/07/2026.
- **Contrôles** : 0 route témoin différente, `tester-worker.js` 12 identiques, 97 lieux sans anomalie, carte de travail SVG à jour, panneau et fenêtre essayés dans le navigateur. Guide, § 1.1, mis à jour.

## 22. Revue de la carte en mode joueur (26/12/2026)

- **Mode MJ forcé désactivé** (demande de Ronan) : `FORCER_MODE_MJ = false`. Pour des essais, la séquence secrète suffit.
- **Révélations retirées** : une vingtaine de textes visibles en 1716 citaient des événements de 1717 à 1723 (Gaoulé, éruption de Saint-Vincent, vice-royauté de Nouvelle-Grenade, chute de Lowther, Términos…). Ils sont maintenant dans des blocs datés, qui apparaîtront l'année venue. Années 1712 à 1716 contrôlées. **À refaire en avançant `CARTE_ANNEE_REFERENCE`** : des blocs qui commencent en 1717 ou 1718 citent des années suivantes. Les faits lointains (1739, 1828, 1902…) sont laissés.
- **Lieux masqués** : taper le nom exact d'un lieu masqué puis Entrée ouvrait sa fiche. La recherche applique maintenant une seule règle de visibilité, celle des suggestions.
- **« Tracer route »** dans la fiche d'un port : réservé au MJ depuis l'époque où le Pilote l'était aussi ; ouvert à tous.
- **Vérifié** : aucune note MJ dans les fiches des joueurs, encadré Test MJ absent, Pilote et fiche navire corrects aux niveaux 0 à 5, séquence secrète et mode MJ intacts.
- **Hauts-fonds ouverts aux joueurs** (accord de Ronan) dès le Nav 1 : chacun voit les bancs de son niveau, les eaux navigables et les limites de tirant d'eau. Risque et notes restent au MJ. Sur mobile aussi depuis le § 23. Guide, § 1.4.
- **Registre des PNJ** : rien à changer. Les fiches à venir ont `visible: false` et ne sont publiées qu'après la séance (Ronan).

## 23. Pilote sur mobile et nouvelle charte de la carte mobile (26/12/2026)

- **Mesure** (`tools/mesure-pilote.html`) : téléphone de Ronan 15 à 30 % plus lent que son PC, 1,5 à 3,2 s par route. Moteur complet gardé tel quel.
- **Un seul code** : la fenêtre du Pilote et la fiche navire de l'ordinateur servent aussi au mobile ; `carte-mobile.css` en fait un volet et une page plein écran. Niveau de Navigation, mots de passe, calque des hauts-fonds et position des marqueurs déplacés de `carte.js` vers `carte-core.js`.
- **Fonctions** : bouton « Itinéraire », icône à droite du nom des lieux accessibles, bandeau durée et distance (événement `pilote-itineraire`), cadrage de la route, mots de passe dans la recherche, « Hauts-fonds » dans Calques dès le Nav 1.
- **Niveau de Navigation mémorisé** sur l'appareil (`pn-niveau-navigation`), ordinateur compris. `nav0`, ajouté par Claude, l'efface. Le mode MJ ne touche pas au niveau mémorisé.
- **Itinéraire** : « Annuler » revient au dernier itinéraire tracé ; un calcul en échec efface l'ancienne route ; pendant le choix d'un point, territoires et icônes laissent passer le clic.
- **Charte de la carte mobile** (choix de Ronan, d'après la maquette de Claude) : une police sans empattement (Hanken Grotesk), en minuscules ; un cadre seulement autour de ce qui se remplit ou se choisit ; l'or pour les titres et l'action. Couleurs et icônes (Tabler, licence MIT) en tête de `carte-mobile.css`. L'année garde Cinzel. Icônes de la barre basse conservées. Hiver : soleil ; été : vent.
- **Portée** : la page Carte sur mobile seulement. Les autres pages ne sont pas concernées. La charte de l'ordinateur sera traitée dans une autre session. Ronan : on gagne en lisibilité, on perd en ambiance.
- **Surlignage de la recherche** (`recherche-commune.js`) : décalé dès qu'un nom contenait une espace ou un tiret. Corrigé, sur ordinateur aussi.
- **Contrôles** : 0 route témoin différente, `tester-worker.js` 12 identiques, pages ordinateur et mobile (360 × 780) sans erreur dans le navigateur. Clavier et gestes confirmés par Ronan sur son téléphone.

## 24. Retours de Ronan sur le mobile (26/12/2026)

- **Volet des fiches** : un geste vif s'arrête au premier palier rencontré, un geste lent au plus proche. Un tap sur la poignée passe de replié à intermédiaire, et replie le volet s'il est intermédiaire ou plein. Un tap sur la poignée des autres volets les ferme.
- **Mention « expérience −10 % »** retirée du résultat, partout. La réduction du niveau 5 reste appliquée.
- **Bouton navire** : « Le Cúchulainn » quand il est choisi, le modèle pour les autres. Changer de navire ne renomme plus le point de départ : c’est toujours la position du Cúchulainn.
- **Régimes de navigation** : trois colonnes (fleuves, côtes, haute mer) remplacent la ligne « Restrictions » et le menu « Conditions affichées ». Interdictions visibles dès le Nav 0, malus à partir du Nav 3. La Manœuvrabilité affichée ne compte donc plus le malus de zone. Fiche commune : vaut aussi sur ordinateur.
- **Gréement** : les codes de `ships-data.js` sont traduits à l'affichage (« Voiles au tiers », « Voiles auriques »…), `LABELS_GREEMENT`.
- **« Tracer route » sur mobile** : fanion triangulaire. Damier écarté par Ronan : peu lisible, et il évoque l'arrivée seulement.
- **À venir** : icônes des boutons Scénarios, Villes, Secondaires et Sites à revoir, sans drapeau.
- **Badge « Navigation illimitée » supprimé** (accord de Ronan) : 36 navires sur 47, sans `perimetreNaturel`, le portaient par défaut, même la chaloupe, interdite de haute mer. Restent « Fleuve » et « Exotique ».
- **Dérive relevée** (poon de Hollande, petit flibot) : le −1 se lit dans les trois colonnes, ajouté au malus de zone, et n'entre plus dans la Manœuvrabilité affichée. La case ne sert qu'à la fiche : le Pilote compte toujours le tirant d'eau dérives relevées (`tirantEauPassage`), sans malus.
- **Contrôles** : 0 route témoin différente, `tester-worker.js` 12 identiques, fiche des 47 navires ouverte sans erreur.
