# REPRISE 92 — Calibrage du pilote et accès fluvial (session du 21/12/2026)

Ce document s'adresse à la prochaine instance de travail. Il fait suite à REPRISE_90 (moteur à maillage, calibrage du vent en cours) et à REPRISE_91 (outil des zones de vent). Il existe aussi dans les documents du projet, sous `claude/REPRISE_92.md`.

Branche `dev`, dernier commit de code : `d2c2849`. Les 8 commits de code de la session ne sont pas encore poussés : c'est Ronan qui pousse, avec GitHub Desktop.

**Ce qui change par rapport à REPRISE_90 :**
- Les **zones de vent régionales sont suspendues**, ainsi que le déventement et les ombres portées. Le vent est unique : ENE, 15 nœuds. Tout le § 3 de REPRISE_90 est donc en attente.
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

## 3. Fonctionnement actuel

### Vitesses en mer (`js/navigation-jaillot.js`, constantes `pilote*` de `CONFIG`)

- Près = 0,20 × moyenne + 0,25 × près de la fiche, plafonné au largue.
- Largue = 0,60 × moyenne. Grand largue et vent arrière = 0,90 × moyenne.
- Avirons = 1/3 de la fiche, en plancher, même bout au vent.
- Progression minimale en mer : 0,5 nœud (`PLANCHER_NOEUDS`).
- Vent actif à partir de Nav 2, courants à partir de Nav 1.

Les vitesses par allure des fiches sont des vitesses tactiques : tenues sur plusieurs jours, elles donnaient des traversées deux à trois fois trop rapides. Les durées obtenues et leur comparaison aux sources sont dans `claude/CORPUS-ROUTES-HISTORIQUES.md` (documents du projet), § 6 ter.

### Moteur (`js/pilote-maillage.js`)

- **Louvoyage** : la vitesse sur le fond vient de l'enveloppe convexe de la polaire (`enveloppePolaire`, `vitesseFond`). `tireBord` a disparu. Une remontée au vent s'affiche donc en ligne droite.
- **Recherche exacte** : `POIDS_HEURISTIQUE = 1`.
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
- `node tools/pilote-maillage/tester-worker.js` : 9 identiques, 0 écart.
- 2 490 trajets essayés en Nav 0 au départ ou à l'arrivée des ports de rivière et de lac, après `30356f8` et avant les limites d'accès : aucun échec.
- Zone Editor testé dans un navigateur, sur une copie : réglage, retour à « Hérité », Annuler, couleurs.
- Carte du site testée par Ronan dans le navigateur après les commits sur les fleuves : concluant (21/12 au soir).
- `audit-text-integrity.js --strict-eol` signale une erreur hors de cette session : saut de ligne final manquant dans `tools/fluvial-research/staging/_master_table.txt`.

**Piège des scripts Node** : `ventEnPoint` garde le vent en mémoire. Après tout changement de vent ou de navire, appeler `definirConditions()`. Changer de navire : `CARTE_NAVIRE.navireId`.

## 7. Points ouverts

**À décider ou à confirmer par Ronan**
- Les catégories du tableau du § 3.

**À faire**
- Pousser `dev` (Ronan).
- **Audit des points d'accès des ports**, une fois le moteur stabilisé. En attendant, Santa Marta, Riohacha, Nieuw Middelburg, Villahermosa, Porta de Sal et Fort San Lorenzo sont fermés aux Cat 3 et plus, sauf barge et grand flibot.
- Guide utilisateur (`Journal/Guide_Utilisateur_Navigation.md`) : mis à jour le 21/12 (vitesses de voyage, fleuves, voilure, restrictions). À tenir à jour avec le moteur.
- Lenteurs : flûte Jamaïque → Veracruz environ 26 s, galion depuis Carthagène 6 à 7 s. Ce sont les navires interdits de zone ou de hauts-fonds.
- Calme plat non modélisé.

**Repris de REPRISE_90, toujours ouverts**
- Raccords mer manquants : `n316` (Meracaybo), `n464` et `n465` (Charleston), `n492` (St Anns). Ronan s'en occupe.
- Courant provisoire de la cellule `101_68` (Chiriqui amont).
- Filtrer les destinations du calculateur par bassin.
- Étiquette `domain` des cellules OCEAN, obsolète (sujet reporté).
- Avant publication : `FORCER_MODE_MJ = false` dans `carte.js` et régénération de `fleuves-data.js`.

## 8. Fichiers non commités, laissés tels quels

`Journal/REPRISE_91.md`, `tools/zones-vent.html`, `.css`, `.js`, `tools/zones-vent-data.js` et la carte ajoutée dans `tools/tools-index.html`. Ils appartiennent au chantier des zones de vent, suspendu mais pas abandonné : **Ronan demande de les laisser tels quels**. Il n'exclut pas de définir plus tard des zones grossières pour faire varier la direction du vent.
