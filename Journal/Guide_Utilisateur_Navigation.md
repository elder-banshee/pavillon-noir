# Guide du Pilote Automatique — Comprendre la navigation

*Pavillon Noir — document de référence, à corriger et compléter au fil de l'eau.*

---

## Avant-propos

Ce guide explique le fonctionnement du **Pilote Automatique**, l'outil de calcul d'itinéraire
intégré à la carte du site. Il ne remplace pas le livre de règles — il explique comment l'outil
*traduit* les règles de navigation en calcul, et où les deux se rejoignent ou s'écartent encore.

Le **Pilote Automatique** ne calcule qu'une *projection* de route. La route réellement suivie en
jeu n'est jamais garantie identique : elle reste soumise aux aléas météorologiques, aux
rencontres, aux événements survenant à bord, etc. Le Pilote donne une estimation, pas une
prophétie.

Le moteur est en cours de développement : certains comportements décrits ici peuvent encore changer d'une session de travail à l'autre. Si
quelque chose ici ne correspond plus à ce que tu observes sur le site, dis-le-moi et je mets le
guide à jour.

Certaines règles ci-dessous sont **prévues mais pas encore actives** dans l'outil — chacune est
signalée par 🛠️. Elles sont documentées ici parce que tu en auras besoin à table dès maintenant,
même si le Pilote Automatique ne les applique pas encore de lui-même.

Les termes en **gras** sont définis dans le **Lexique** en fin de document.

---

## 1. La Navigation — comment le Pilote Automatique calcule une route

### 1.1 Vue d'ensemble

Pour calculer un itinéraire, le Pilote Automatique prend en compte, quand ils sont actifs :

- le **vent** et l'**allure** du navire par rapport à lui (§1.2) ;
- les **courants** marins (§1.3) ;
- les **hauts-fonds** et les terres à éviter (§1.4) ;
- les **fleuves** et les lacs, avec leurs propres règles (§1.5) ;
- les caractéristiques du navire utilisé : sa vitesse, son **encombrement**, son **carénage**, sa
  **voilure** (détaillées en §3).

Tous ces paramètres ne sont pas actifs en permanence : leur prise en compte dépend du
**niveau de Navigation** du pilote qui effectue le calcul (§2). Un pilote peu expérimenté ne voit
tout simplement pas certains de ces paramètres, et son calcul s'en trouve à la fois plus simple et
moins fiable.

**Le Pilote Automatique ne mérite vraiment son nom qu'à partir du niveau de Navigation 4**, où toutes
les données sont prises en compte. En dessous, c'est davantage un **simulateur de projection de route** selon la compétence du
pilote — il donne une estimation de bonne foi, mais qui ignore délibérément le vent, les
courants, ou le relief côtier selon ce que le pilote est censé savoir. C'est précisément ce qui
permet à plusieurs joueurs de comparer leurs résultats sur un même trajet : celui dont le calcul
est le plus complet (et donc le plus lent à obtenir, le plus prudent) met en valeur sa compétence
face à un pilote qui annonce un trajet "trop simple pour être vrai". Au niveau 5, l'expérience du
pilote va plus loin encore : elle raccourcit réellement la traversée (§2.2).

**Ports et villes.** Sur la carte, une ancre signale un port : un navire peut l'atteindre, par la mer ou par
un fleuve. Une ville sans ancre n'a pas d'accès par l'eau et ne figure pas dans la liste du Pilote. Quelques
forts et sites naturels sont eux aussi accessibles, bien qu'ils gardent leur propre icône.

Une fois le départ choisi, la liste des étapes suivantes ne montre que les lieux que l'eau relie à lui :
depuis Nassau, les ports du Pacifique n'y sont pas. Le départ, lui, reste toujours libre.

**Point libre.** Départ, arrivée et étapes ne sont pas limités aux ports connus : le bouton à
mire, à droite de chaque champ, permet de cliquer directement sur la carte (Échap pour annuler).
Un clic sur la terre est ramené à l'eau navigable la plus proche (mer, lac ou fleuve). Le point
est désigné par ses coordonnées sur la carte, par exemple « Point 4859, 2951 », et marqué d'une croix
pour l'arrivée, d'un rond pour le départ et les étapes. Cette possibilité
est ouverte à tous, quel que soit le niveau de Navigation.

**Sur ordinateur.** Le bloc « Pilote automatique », dans le volet de gauche, suffit pour aller d'un point à un
autre : départ, arrivée, navire, puis saison et route à partir du niveau de Navigation 4. « Étape » ouvre la fenêtre « Itinéraire », où l'on ajoute,
déplace ou retire des étapes. La durée et la distance s'affichent sous « Tracer » ; la croix efface la route.

**Sur téléphone.** Le bouton « Itinéraire », en bas de l'écran, ouvre le Pilote ; il fait les mêmes calculs que sur
ordinateur. Dans la fiche d'un port, le compas, à droite du nom, prépare une route vers lui. Une fois la route
tracée, un bandeau donne la durée et la distance : on le touche pour modifier l'itinéraire, la croix
efface la route. Le mot de passe de ton niveau (§2.3) se tape dans la recherche.

**Route rapide ou par les côtes.** En dessous du **niveau de Navigation 4**, le Pilote longe toujours les
côtes quand il le peut : gagner le large pour de longues semaines est l'affaire d'un pilote chevronné. À partir
du niveau 4, le réglage « Route » propose deux choix :
- **La plus rapide** (par défaut) : le Pilote prend le large s'il y gagne du temps. Contre l'alizé, le
  détour peut être énorme : de Nassau à Puerto España, il remonte le canal de Floride, traverse
  l'Atlantique vers l'est, puis redescend.
- **Par les côtes** : le Pilote longe les terres dès qu'il le peut. On peut faire de l'eau et des vivres, et
  l'on se repère plus facilement, mais la route est souvent plus longue en jours. Pour choisir, il compte
  une fois et demie le temps passé en haute mer ; la durée affichée, elle, est la vraie.

La haute mer n'est pas interdite pour autant : entre Kingston et Cartagena, il n'y a pas de côte à suivre, et
tous les pilotes traversent. Un navire interdit de haute mer, comme la pirogue ou la chaloupe, longe toujours les
côtes : le réglage disparaît quand on le choisit.

*Exemple, le Cúchulainn de Nassau à Puerto España, en hiver : 2 180 milles et 40 jours par la route
rapide, 1 404 milles et 50 jours par les côtes.*

### 1.2 Le vent

Le **vent varie selon les régions** : chaque case de la grille de navigation porte son propre vent,
tiré des moyennes climatiques modernes (réanalyse NCEP/NCAR, 1991-2020). Il en existe deux
versions : **hiver** (novembre à avril, saison sèche, alizés plus forts et plus au nord-est) et
**été** (mai à octobre, saison des pluies et des ouragans, vents plus à l'est ou à l'est-sud-est).
On choisit la saison dans le Pilote à partir du **niveau de Navigation 4**. En dessous, c'est celle
de la campagne, l'hiver pour l'instant. Seule la direction du vent compte : sa force ne change pas la vitesse, sauf par calme, où le navire
n'avance qu'aux avirons, ou à la progression minimale. Sa direction est exprimée en
**provenance** : un vent d'ENE vient de l'ENE et souffle vers l'OSO — ce n'est pas la direction
vers laquelle il pousse.

En pratique, faire route vers l'ouest est rapide, revenir vers l'est est long. Un aller et un
retour très inégaux sont donc normaux.

Le vent n'entre dans le calcul qu'à partir du **niveau de Navigation 2**. En dessous, le navire
utilise sa **vitesse moyenne** (§3.2), constante quel que soit le cap.

**Remonter au vent.** Aucun voilier ne peut faire route droit face au vent : il **louvoie**, en
tirant des bords de part et d'autre. Le Pilote tient compte du temps perdu, mais il trace la
route **en ligne droite** : la distance affichée est celle de la route, pas celle des bords.
Elle est mesurée sur la carte de Jaillot, qui n'est pas toujours juste (voir l'annexe).

**Progression minimale.** Si le vent ou le courant arrêtent presque le navire, le Pilote compte
au moins **0,5 nœud**, soit 12 milles par jour : on attend une saute de vent, on profite de la
brise de terre, on se fait touer. Une route existe donc presque toujours, mais elle peut être
très longue.

### 1.3 Les courants

Le Pilote Automatique calcule l'effet des **courants marins** sur la route, en décomposant le
courant en deux composantes par rapport au cap suivi :
- une composante qui pousse ou freine le navire dans l'axe de sa route ;
- une composante de **dérive latérale**, que le navire doit "compenser" en sacrifiant une partie
  de sa vitesse propre. Si la dérive dépasse ce que le navire peut compenser, il n'avance plus
  qu'à la progression minimale (§1.2).

Près de certaines côtes, un **contre-courant** longe le rivage pendant que le courant principal
passe plus au large. Le Pilote suit alors celui des deux qui avantage le plus le navire. Même
faible, un contre-courant compte : il abrite d'un courant principal contraire.

Les courants n'entrent dans le calcul qu'à partir du **niveau de Navigation 2**, comme le vent. En dessous, le
Pilote calcule "à l'estime" : il ignore purement et simplement tout courant marin, comme s'il
naviguait en eau calme. L'aller et le retour suivent alors pratiquement la même route.

Les courants viennent de relevés réels : la climatologie Copernicus, en moyenne sur l'année, placée
sur la carte de Jaillot d'après deux cents ports, caps et îles. Ils ne changent donc pas avec la saison.
Dans le canal de Floride, ils portent au nord à 1,5 à 2,6 nœuds ; dans les Caraïbes, le plus souvent
vers l'ouest, à 0,2 à 0,7 nœud. Les contre-courants côtiers, plus fins que ces relevés, sont ajoutés à la main.

### 1.4 Les hauts-fonds

Un **haut-fond** est une zone de mer peu profonde ou dangereuse. Deux notions bien distinctes s'y
appliquent, et il ne faut pas les confondre :

- **La visibilité** détermine si le haut-fond *apparaît sur la carte* — elle dépend du niveau de
  Navigation du pilote (un haut-fond peut rester invisible pour un pilote débutant). À partir du
  niveau 1, le bouton « Hauts-fonds » les affiche (sous la carte, ou dans « Calques » sur téléphone) ;
  un clic sur l'un d'eux ouvre sa fiche, avec le tirant d'eau que ton niveau permet d'y engager.
- **Le franchissement** détermine si le navire *a le droit d'y entrer* — il dépend uniquement de
  son **tirant d'eau**, et parfois d'un niveau de Navigation *spécifique à ce haut-fond*, distinct
  du seuil de visibilité.

**Un haut-fond visible n'est jamais automatiquement franchissable.** Exemple concret : au niveau
de Navigation 1, le **Banc des Bahamas** et le **Banc de Caicos** sont révélés sur la carte. Cela ne signifie *pas* que ton navire peut les traverser au niveau 1 :
- jusqu'à **2,5 m** de tirant d'eau, on les franchit toujours librement, sans compétence
  particulière ;
- de 2,5 à **3,5 m**, on ne peut franchir le premier qu'à partir du niveau de Navigation 3, et le
  second qu'à partir du niveau 4 — bien après le niveau qui les a rendus visibles ;
- au-delà de 3,5 m, il n'y a aucune exception : le passage reste interdit.

Chaque haut-fond a ainsi ses propres réglages (tirant d'eau maximal libre / tirant d'eau maximal
avec expérience / niveau de Navigation requis pour cette exception). Sans indication spécifique, la
limite par défaut est de 3,5 m.

| Haut-fond | Visible dès | Passage libre | Avec expérience |
|---|---|---|---|
| Banc des Bahamas | Nav 1 | 2,5 m | 3,5 m à Nav 3 |
| Banc de Caicos ; les Martyrs et les Tortugas | Nav 1 | 2,5 m | 3,5 m à Nav 4 |
| Banc de Cajadzal | Nav 1 | 5 m | — |
| Banc de Batabano ; Las Cavezas | Nav 2 | 1,5 m | 2,5 m à Nav 3 |
| Récifs de la pointe Morant ; Banc de Saona | Nav 2 | 2,5 m | 3,5 m à Nav 3 |
| Jardines de la Reina ; Los Colorados ; Banc de Campêche ; Banc de Porto Rico ; bancs du cap Tiburon | Nav 2 | 3,5 m | 5 m à Nav 4 |
| Banc de Catumal | Nav 3 | 1,5 m | 2,5 m à Nav 3 |
| Vasières de Paria ; barre de Gracias a Dios ; cayes des Perles et de Manglares | Nav 3 | 2,5 m | 3,5 m à Nav 3 |
| Bancs de Cozumel ; cayes de Margarita ; banc de Coro ; banc des îles des Perles | Nav 3 | 3,5 m | 5 m à Nav 4 |

**Campêche et Manzanillo** (Cuba) se trouvent dans un haut-fond. Un navire qui cale trop ne peut pas
entrer à Manzanillo. Campêche a une passe pilotée : un gros navire chargé y mouille en fait au large, à
six ou sept lieues, et des allèges portent sa cargaison jusqu'au port.

**Dérives relevables.** Le poon de Hollande et le petit flibot relèvent leurs dérives pour passer :
c'est leur tirant d'eau dérives relevées qui compte, sur les hauts-fonds comme sur les fleuves. Le Pilote
le fait de lui-même, que la case « Dérive relevée » de la fiche soit cochée ou non. La case sert à table :
elle montre le malus de 1 en Manœuvrabilité, dans tous les régimes de navigation.

**Les passes pilotées.** Un port situé à l'intérieur d'un haut-fond peut avoir une passe. Un navire
qui n'a pas le droit de franchir le haut-fond y entre et en sort quand même, par cette passe où le
guide un pilote du port : le Pilote trace alors la route port → passe → large, ou
l'inverse, à la vitesse habituelle en mer. Les navires autorisés sur le haut-fond n'en ont pas
besoin et gardent leur route. Une passe ne sert qu'à rejoindre ou quitter son port, jamais à
traverser le haut-fond. Seul Campêche s'en sert actuellement : Kingston, San Juan et Charlotte
Amalie, qui en ont une aussi, ne sont plus dans un haut-fond.

### 1.5 Les fleuves et les lacs

Le Pilote passe librement de la mer à un fleuve ou à un lac, et inversement.

**L'accès dépend du tirant d'eau du navire**, comme pour les hauts-fonds, à partir du niveau de
Navigation 1. Au niveau 0, le pilote ignore ces limites et engagerait un galion dans un bayou. Par défaut, un cours d'eau est ouvert jusqu'à **2,5 m**. Les exceptions actuelles :

| Accès | Cours d'eau |
|---|---|
| Libre | rade de Charles Town, lacs de Maracaibo et de Nicaragua, Laguna de Términos, port de Zacatula, Veracruz, Panuco jusqu'à Tampico |
| 5 m au maximum | Mississippi |
| 3,5 m au maximum | Orénoque, Madalena, Essequibo, Suriname, Corretine, Marrawini, Commewijne, Dulce |
| 1,5 m au maximum | petits bras de la côte de Caroline : Stono, Green Creek, Folly, Wando, Five Fathom Creek, Rat Island Creek ; les deux petits bras du delta du San Juan |

- Le lac de Nicaragua est libre, mais on ne l'atteint depuis la mer que par le San Juan, ouvert
  jusqu'à 2,5 m.
- La limite peut changer en cours de route : le Panuco est libre jusqu'à Tampico, puis limité à
  2,5 m.
- Un navire qui cale trop reçoit le message « Tirant d'eau trop fort pour les cours d'eau à
  emprunter ».
- Quelques navires (flûte, galion, grands vaisseaux, lougre) ne vont jamais en rivière (§3.7).

**La vitesse n'y dépend pas du vent**, qui porte mal entre les rives. À partir du niveau de
Navigation 2 :

| Navire | Vitesse propre sur un fleuve |
|---|---|
| **Navire fluvial** | la moitié de sa vitesse moyenne (on ne navigue guère que de jour) |
| Navire à avirons | les deux tiers de sa vitesse à l'aviron |
| Autre navire | 0,5 nœud (halage, perche, touage) |

Le courant s'ajoute à la descente et se retranche à la montée, sans jamais faire descendre la
progression sous 0,5 nœud. Sa force dépend du cours d'eau et de la saison choisie (§1.2) :

| Cours d'eau | Basses eaux | Hautes eaux |
|---|---|---|
| Grand fleuve (Mississippi, Orénoque, Madalena…) | 2 nœuds | 3 nœuds |
| Fleuve moyen (Panuco, Suriname, Atoyac…) | 1,5 nœud | 2,2 nœuds |
| Rivière (San Juan, Chagres, Dulce…) | 1 nœud | 1,5 nœud |
| Estuaire, bras de marée | marée, voir plus bas | marée, voir plus bas |
| Lac | nul | nul |

- Le courant faiblit près de la mer et forcit vers l'amont.
- Les hautes eaux tombent en **été** presque partout ; en **hiver** dans le nord de la Floride, sur
  la Belle Rivière et l'Ouachita. La Madalena, le Mississippi et le San Juan gardent un courant moyen toute
  l'année.

**La marée.** Dans les estuaires, le courant s'inverse environ toutes les six heures. Un navire lent
avance quand la marée le porte et jette l'ancre quand elle est contraire : la pratique est décrite dès
1627. Un navire plus rapide qu'elle avance sans s'arrêter. Le Pilote retient la meilleure des deux
façons, avec le même gain à l'aller et au retour.

| Lieu | Force moyenne de la marée |
|---|---|
| Golfe de San Miguel, au Darién, et embouchures de ses rivières | 2,2 nœuds |
| Baie de Charleston, rivière de May, Ovarabiche, Caño Bariquen | 1,3 nœud |
| Stono | 1,2 nœud |
| Entrées de la Laguna de Términos | 1,1 nœud |
| Folly | 1 nœud |
| Ashley | 0,9 nœud |
| Cooper, Wando et petits bras voisins | 0,8 nœud |

Un sloop, halé à 0,5 nœud, passe ainsi à 0,9 nœud sur la rivière de May : 2 jours au lieu de 3,7 sur
toute sa longueur. Une barge ou une pirogue, plus rapides que la marée, n'y gagnent rien.

Le golfe de San Miguel se navigue comme la mer, à la voile : la marée y aide surtout les navires
ralentis par un vent contraire.

Exemple de fleuve, sur la Madalena entre Baranca de Malambo et Mopox :

| Navire | Montée | Descente |
|---|---|---|
| Cúchulainn | 10,8 j | 2,1 j |
| Pirogue | 4,7 j | 1,0 j |
| Barge | 10,8 j | 1,5 j |

En dessous du niveau de Navigation 2, le Pilote compte la vitesse moyenne pour tout le monde.

**Les navires fluviaux** — barge ou chaland, petit et grand flibot, hourque, poon de Hollande —
calent peu : tous entrent dans les cours d'eau ordinaires, sauf le grand flibot (3 m), fait pour les
rivières profondes comme l'Orénoque ou la Madalena. La barge (0,9 m), le petit flibot (1 m) et le
poon (1,5 m) vont jusque dans les petits bras.

**Les lacs de Maracaibo et de Nicaragua** se naviguent comme la mer, vent compris.

Tous les cours d'eau de la carte, avec leur nom moderne et leurs coordonnées, sont en annexe :
[Index des cours d'eau](Index_Fleuves.md).

---

## 2. Le niveau de Navigation

### 2.1 Un niveau individuel, pas collectif

**Le niveau de Navigation est personnel à chaque joueur**, pas une valeur unique pour le groupe.
Chaque pilote a le sien, sur une échelle de **0 à 5**, et calcule ses propres routes avec les
informations et mécaniques que son niveau débloque. C'est précisément ce qui permet à plusieurs
PJ de comparer leurs itinéraires pour un même trajet, et de mettre en valeur la compétence du
pilote attitré du navire face à un membre d'équipage moins expérimenté.

### 2.2 Ce que chaque niveau débloque

> Tableau cumulatif : un niveau supérieur garde tous les avantages des niveaux inférieurs.

**Niveau 0 — Aucune compétence**
- **Pilote Automatique ouvert à tous** : calcul à l'estime, en eau calme et sans vent, le long des
  côtes quand c'est possible (§1.1).
- Aucun haut-fond n'est connu : le Pilote trace tout droit au travers, même quand le navire n'a
  pas le droit de les franchir (§1.4). Une route trop courte peut donc mener à l'échouage.
- Les limites des **cours d'eau** ne le sont pas davantage : le Pilote y engage n'importe quel
  navire, même un galion (§1.5).
- Fiche navire limitée aux informations publiques : modèle, vitesse moyenne par jour,
  zones interdites (§3.7).

**Niveau 1 — Notions de base**
- Les hauts-fonds les plus connus (Bahamas, Caicos, Martyrs, Cajadzal) deviennent visibles sur la
  carte, et le Pilote les fait contourner aux navires qui n'ont pas le droit de les franchir (§1.4).
- Les **cours d'eau** trop peu profonds pour le navire lui sont fermés (§1.5).
- Fiche navire : **tirant d'eau**, tonnage total et occupé, équipage maximal, Manœuvrabilité.
- Sept navires courants s'ajoutent à celui des PJ dans le catalogue.

**Niveau 2 — Lecture du vent et de la mer**
- Le **vent** et les **allures** entrent dans le calcul (§1.2).
- Les **courants** aussi, en mer comme sur les fleuves (§1.3, §1.5).
- Les hauts-fonds de Cuba, de la Jamaïque, de Saint-Domingue, de Porto Rico et de Campêche apparaissent sur la carte (§1.4).
- Les **avirons** et les règles de vitesse sur les **fleuves** entrent en jeu (§1.5, §3.2).
- Le modificateur d'**encombrement** devient actif (§3.3).
- Fiche navire : tonnage utile, encombrement, équipage minimal, voilure, vitesses détaillées par
  allure.

**Niveau 3 — Connaissance du navire et des bancs**
- Le modificateur de **carénage** devient actif (§3.4).
- Les derniers hauts-fonds apparaissent : Yucatan, côte des Mosquitos, Terre Ferme, Panama (§1.4).
- Un navire calant jusqu'à 3,5 m peut franchir le **Banc des Bahamas**, les récifs de la pointe
  Morant et le banc de Saona ; jusqu'à 2,5 m, les lagons
  de Batabano, de Las Cavezas et de Catumal (§1.4).
- Fiche navire : carénage, malus de zone (§3.7).

**Niveau 4 — Expérience confirmée**
- **Le calcul est complet** : vents, courants, hauts-fonds et état du navire. Le Pilote Automatique
  mérite pleinement son nom à partir de ce niveau (voir §1.1).
- Le **choix de la route** s'ouvre : la plus rapide, au besoin par le large, ou par les côtes (§1.1).
- Le **choix de la saison** aussi : hiver ou été (§1.2).
- Un navire calant jusqu'à 3,5 m peut franchir le **Banc de Caicos** et les Martyrs ; jusqu'à 5 m,
  les hauts-fonds semés d'écueils, comme les Jardines (§1.4).
- Le réglage de la **voilure** devient accessible (§3.5).
- Le catalogue de navires reconnaissables s'élargit (certains navires ne sont identifiables qu'à
  partir de ce niveau).

**Niveau 5 — Maîtrise complète**
- **La durée du trajet est réduite de 10 %**, sur la même route qu'au niveau 4. Le calcul du niveau 4
  est celui d'un professionnel compétent, qui suit scrupuleusement les règles de l'art. Mais les
  cartes de l'époque sont trompeuses : le maître pilote connaît les trajets et corrige leurs erreurs.
- Les derniers navires du catalogue, dont plusieurs exotiques, deviennent identifiables.
- Accès à toutes les informations, y compris les notes contextuelles/historiques sur les navires.

### 2.3 Comment le niveau est défini (détail technique, secondaire)

- **Mot de passe individuel** : chaque joueur se voit révéler, à titre personnel, le mot de passe
  correspondant à son niveau actuel ; le mot de passe suivant lui est communiqué quand ce niveau
  progresse. Ce n'est pas un mot de passe partagé pour tout le groupe. Il se tape dans la recherche de
  la carte, une seule fois par appareil : le niveau y reste mémorisé. Taper `nav0` l'efface.
- **Mode public / Mode MJ** : le site distingue simplement deux modes. En **mode public**, chaque
  pilote calcule avec son propre niveau. En **mode MJ**, l'accès est total et immédiat : tout est
  toujours visible et pris en compte dans les calculs, sans restriction, indépendamment du niveau
  réel de chaque PJ. Les durées y sont celles du calcul de référence, **sans** la réduction de 10 %
  du niveau 5.
- **Test MJ** : en mode MJ, un encadré dédié permet de *simuler* temporairement un niveau de
  Navigation et un **tirant d'eau** différents, pour voir exactement ce qu'un
  pilote donné verrait — sans rien changer aux valeurs réelles. Au niveau 5, la case « Maître pilote »
  applique la réduction de 10 %.

---

## 3. Les navires

### 3.1 Catégorie de taille

Chaque navire a une **catégorie de taille**, de 1 à 5 :

| Catégorie | Type |
|---|---|
| 1 | Chaloupe |
| 2 | Sloop |
| 3 | Goélette |
| 4 | Frégate |
| 5 | Vaisseau de ligne |

La catégorie classe les navires par gabarit et règle le **carénage** (§3.4). Elle ne décide plus de
l'accès aux **hauts-fonds** (§1.4) ni aux **cours d'eau** (§1.5) : c'est le **tirant d'eau**, la
hauteur de coque sous l'eau, en mètres. En mode MJ, le **Test MJ** permet de simuler un autre tirant
d'eau, sans changer le navire réellement actif des PJ.

### 3.2 Vitesse

**Deux sortes de vitesse, à ne pas confondre :**

- Les **vitesses tactiques** sont celles de la fiche navire, allure par allure. Elles servent en
  combat et en manœuvre, sur un temps court.
- Les **vitesses de voyage** sont celles du Pilote Automatique. Aucun navire ne tient sa vitesse
  de pointe jour et nuit pendant des semaines : le Pilote part donc de la **vitesse moyenne**, et
  l'ajuste selon l'allure. Ces réglages ont été calés sur des durées de traversées de l'époque.

Deux régimes, selon le niveau de Navigation actif :

- **En dessous du niveau de Navigation 2** : le navire utilise sa **vitesse moyenne**, une valeur
  constante en nœuds, quel que soit le cap suivi.
- **À partir du niveau de Navigation 2** : la vitesse dépend de l'**allure** — l'angle entre la
  route suivie et la provenance du vent.

| Allure | Angle par rapport au vent | Vitesse de voyage |
|---|---|---|
| Bout au vent | 0–44° | nulle en ligne droite : il faut louvoyer |
| Près | 45–66° | 15 % de la vitesse moyenne + 19 % du près de la fiche |
| Petit largue (près bon plein) | 67–89° | à mi-chemin entre le près et le largue |
| Largue | 90–134° | 60 % de la vitesse moyenne |
| Grand largue | 135–179° | 85 % de la vitesse moyenne |
| Vent arrière | 180° | 85 % de la vitesse moyenne |

Au près, la vitesse ne dépasse jamais celle du largue. Le près de la fiche y compte pour garder
l'écart entre bons et mauvais remonteurs.

*Exemple : le Cúchulainn, sans bonus ni malus.*

| Allure | Fiche (tactique) | Pilote (voyage) |
|---|---|---|
| Vitesse moyenne | 3,54 nd | — |
| Près | 3,5 nd | 1,2 nd |
| Petit largue | — | 1,7 nd |
| Largue | 9,5 nd | 2,1 nd |
| Grand largue | 7 nd | 3,0 nd |
| Vent arrière | 4 nd | 3,0 nd |

**Les avirons.** Un navire qui en possède n'avance jamais, par ses propres moyens, à moins d'**un
tiers** de sa vitesse à l'aviron : on compte environ huit heures de nage par jour. Le vent freine
les rameurs, qui gardent 70 % de cette vitesse face à lui, 75 % au près, 85 % au petit largue, 90 % au
largue, et la totalité au portant ou par calme (estimation, faute de source chiffrée). En mer, c'est un secours pour la plupart des navires ; seuls la galère, la galiote, la
galéasse et la pirogue remontent le vent plus vite à la rame qu'à la voile. Sur les fleuves, les
avirons comptent davantage (§1.5).

**Bonus et malus.** Les règles les expriment en nœuds, et ils s'appliquent tels quels aux vitesses
tactiques. Pour le Pilote, **1 nœud de bonus ou de malus = 10 % de vitesse en plus ou en moins** :
un nœud entier serait disproportionné sur une vitesse de voyage de 3 ou 4 nœuds. Ils s'additionnent
(+1 et −1 s'annulent). La « Moyenne milles/jour » de la fiche suit aussi cette règle.

### 3.3 Encombrement

L'**encombrement** mesure la proportion de la capacité utile du navire occupée par la cargaison,
le sureffectif, les vivres, etc. Réglable dans la fiche navire, il influence la vitesse à partir
du niveau de Navigation 2 :

| Encombrement | Vitesses tactiques | Pilote |
|---|---|---|
| Moins de 25 % | **+1 nœud** | **+10 %** |
| De 25 à 75 % | aucun effet | aucun effet |
| Plus de 75 % | **−1 nœud** | **−10 %** |

Exception : pour quelques navires au lest particulier (Tartane, Chébec, Polacre), c'est l'inverse : ils vont
plus vite pleins que vides.

### 3.4 Carénage

Le **carénage** représente l'état d'entretien de la coque (dernier nettoyage/calfatage).
Modifiable dans la fiche navire, il influence la vitesse à partir du niveau de Navigation 3, pour
les navires de catégorie 2 et plus :

| Dernier carénage | Vitesses tactiques | Pilote |
|---|---|---|
| Moins de deux mois | **+1 nœud** | **+10 %** |
| Entre les deux ("normal") | aucun effet | aucun effet |
| Plus de douze mois | **−1 nœud** | **−10 %** |

Le navire des PJ est actuellement en carénage "ancien" — c'est l'état réel de la campagne en
cours, pas une valeur oubliée par défaut.

### 3.5 Voilure

À partir du niveau de Navigation 4, la fiche navire permet de porter plus ou moins de toile que la
normale. On gagne en vitesse ce qu'on perd en Manœuvrabilité, et inversement :

| Voilure | Vitesses tactiques | Pilote | Manœuvrabilité |
|---|---|---|---|
| Très sous-toilé | −2 nœuds | −20 % | +2 |
| Sous-toilé | −1 nœud | −10 % | +1 |
| Sur-toilé | +1 nœud | +10 % | −2 |
| Très sur-toilé | +2 nœuds | +20 % | −4 |

La voilure n'a aucun effet sur la vitesse à l'aviron.

### 3.6 Équipage et Manœuvrabilité

L'effectif d'équipage se compare à un minimum et un maximum propres à chaque navire.

Un équipage sous-dimensionné inflige une pénalité au score de **Manœuvre** :

| Effectif par rapport au minimum requis | Pénalité de Manœuvre |
|---|---|
| ≥ 100 % du minimum | Aucune |
| ≥ 80 % du minimum | **−1** |
| ≥ 60 % du minimum | **−2** |
| ≥ 50 % du minimum | **−3** |
| < 50 % du minimum | **Navire impossible à manœuvrer** |

La fiche navire affiche le score final de **Manœuvrabilité** : valeur du modèle, pénalité
d'équipage et voilure (§3.5), selon ce que le niveau de Navigation permet de connaître. Le malus de
zone (§3.7) n'y est pas compté : il s'ajoute selon l'endroit où l'on navigue. Ce score sert à table : le Pilote Automatique n'en tient pas compte dans ses calculs.

🛠️ **Sureffectif — conséquences non techniques pour l'instant.** Un équipage en surnombre pose
un problème de place à bord (les vivres et l'eau nécessaires augmentent d'autant), et fait courir
un risque d'épidémie critique — mais cela ne se traduit pas encore par une règle chiffrée. Piste
envisagée pour plus tard : calculer la consommation de vivres par tête (donc le tonnage utile
qu'elle occupe), et faire en sorte que tout effectif au-delà de l'équipage maximum consomme
également du tonnage utile en plus (poids des matelots supplémentaires).

### 3.7 Restrictions du modèle de navire

Certains navires sont, par conception, limités dans leur usage : navigation **fluviale**,
**côtière** ou **hauturière** (haute mer). Ces restrictions sont une propriété du **modèle** de
navire, et le Pilote applique les interdictions à tous les niveaux de Navigation, sauf celle des
fleuves, ignorée au niveau 0.

Deux types de restriction, à ne pas confondre :

- **Interdiction pure et simple** : une chaloupe, une pirogue ou une barge, par exemple, ne peuvent
  pas prendre la haute mer. Le Pilote cherche une route le long des côtes, plus longue ; s'il n'y
  en a pas, il répond qu'aucune route n'est praticable avec ce navire.
- **Malus** : un navire qui *peut* sortir de la navigation côtière mais y est moins à l'aise
  subit un modificateur négatif variable (**−1 à −3**) au score de Manœuvrabilité, plutôt qu'un
  blocage.

La fiche montre les trois régimes côte à côte : fleuves, côtes, haute mer. Un régime interdit est
grisé, à tous les niveaux. Le malus est visible à partir du niveau de Navigation 3 ; il se retranche du
score de Manœuvrabilité affiché. Il ne ralentit pas le navire dans les calculs du Pilote.

---

## Lexique

**Accès (à un cours d'eau)** — Tirant d'eau maximal admis sur un fleuve ou une partie de fleuve ;
2,5 m par défaut (§1.5).

**Allure** — Position du navire par rapport à la direction d'où vient le vent (bout au vent, près,
petit largue, largue, grand largue, vent arrière), qui détermine sa vitesse possible.

**Carénage** — État d'entretien de la coque (nettoyage/calfatage récent ou ancien) ; modifie la
vitesse du navire à partir du niveau de Navigation 3.

**Catégorie de taille** — Classe de gabarit du navire (1 à 5, de la chaloupe au vaisseau de
ligne).

**Compensation de dérive** — Part de la vitesse du navire "consommée" pour contrer la composante
latérale d'un courant et rester sur sa route.

**Encombrement** — Proportion de la capacité utile du navire occupée (cargaison, sureffectif,
provisions...) ; modifie la vitesse à partir du niveau de Navigation 2.

**Franchissement (d'un haut-fond)** — Droit d'un navire à entrer dans un haut-fond donné ; dépend
de son tirant d'eau et, parfois, d'un niveau de Navigation propre à ce haut-fond. À ne pas
confondre avec la *visibilité* du haut-fond sur la carte (§1.4).

**Haut-fond** — Zone de mer peu profonde ou dangereuse, dont le franchissement dépend du tirant
d'eau du navire et, parfois, du niveau de Navigation.

**Louvoyer** — Remonter au vent en zigzag, en alternant des bords de part et d'autre de la route.

**Manœuvrabilité / Manœuvre** — Score affecté par l'effectif d'équipage (§3.6), la voilure (§3.5)
et la zone de navigation (§3.7). Affiché sur la fiche navire, sans effet sur les calculs du Pilote
Automatique.

**Maître pilote** — Pilote de niveau 5. Son expérience des trajets et des défauts des cartes réduit la
durée de 10 % (§2.2).

**Mode public / Mode MJ** — Les deux modes d'accès à la carte. En mode public, chaque pilote
utilise son propre niveau de Navigation. En mode MJ, l'accès est total, sans restriction.

**Naïf / route naïve** — Se dit d'un calcul ou d'une information volontairement incomplète, parce
que conditionnée par un niveau de Navigation insuffisant. Un pilote inexpérimenté ne perçoit pas
l'itinéraire optimal réel : il trace une route d'une grande simplicité et annonce généralement des
temps et distances de trajet particulièrement courts. Découvrir en mer que la traversée est plus
longue et compliquée que prévu peut avoir des conséquences funestes selon l'approvisionnement à
bord — en admettant que la destination soit effectivement atteinte.

**Navire fluvial** — Navire conçu pour les rivières (barge ou chaland, flibots, hourque, poon de
Hollande). Il avance à la moitié de sa vitesse moyenne sur les fleuves (§1.5).

**Niveau de Navigation** — Compétence individuelle d'un pilote (0 à 5), qui conditionne les
informations/mécaniques qu'il prend en compte dans ses calculs.

**Pilote Automatique** — Outil de calcul d'itinéraire de la carte. Ne mérite pleinement ce nom
qu'à partir du niveau de Navigation 4 ; en dessous, c'est un simulateur de projection de route.

**Test MJ** — Encadré réservé au mode MJ permettant de simuler temporairement un niveau de
Navigation et/ou un tirant d'eau différents, sans modifier les valeurs réelles.

**Tirant d'eau** — Hauteur de coque sous l'eau, en mètres, inscrite sur la fiche du navire. Décide
de l'accès aux hauts-fonds et aux cours d'eau (§1.4, §1.5).

**Vitesse moyenne** — Vitesse de croisière du navire. Utilisée telle quelle quand le vent n'est pas
encore pris en compte (niveau de Navigation inférieur à 2), elle sert ensuite de base aux vitesses
de voyage.

**Vitesse tactique / vitesse de voyage** — La première, inscrite sur la fiche, vaut pour un combat ou
une manœuvre ; la seconde, calculée par le Pilote, vaut pour des jours de mer (§3.2).

**Voilure** — Quantité de toile portée par rapport à la normale ; réglable à partir du niveau de
Navigation 4 (§3.5).

---

## Annexe — Distances sur la carte

La carte de Jaillot date de 1708, et ses distances ne sont pas toujours les vraies. Le tableau compare
le plus court chemin en mer sur la carte à une estimation de la distance réelle, en milles nautiques.

| Trajet | Sur la carte | En réalité | Rapport |
|---|---|---|---|
| Cartagena → Kingston | 372 | 488 | 76 % |
| Martinique → Barbade | 97 | 123 | 79 % |
| Barbade → Antigua | 228 | 278 | 82 % |
| Nassau ↔ Charles Town | 390 | 476 | 82 % |
| Kingston → Barbade | 868 | 1 036 | 84 % |
| Saint-Christophe → Kingston | 690 | 811 | 85 % |
| Martinique → Kingston | 793 | 931 | 85 % |
| Kingston → La Havane | 628 | 705 | 89 % |
| Nassau → La Havane | 280 | 298 | 94 % |
| Grenade → Martinique | 147 | 157 | 94 % |
| Kingston → Veracruz | 1 184 | 1 207 | 98 % |
| Veracruz → La Havane | 812 | 827 | 98 % |
| Santo Domingo → Saint-Thomas | 305 | 291 | 105 % |

La carte est donc fidèle vers le golfe du Mexique, et trop courte dans l'est et le sud des Caraïbes.

**Ce sont les durées qui font foi.** Les vitesses de voyage ont été réglées pour retrouver, en moyenne,
le nombre de jours des traversées de l'époque, malgré ces distances. Entre Nassau et Charles Town, le
Pilote reste optimiste à l'aller. Le retour dépend beaucoup de la saison : en été, il se fait contre le
vent et le Gulf Stream.

---

*Les liens directs vers le code (fichier, fonction, bloc précis) ne sont pas encore intégrés à ce
guide — ils viendront dans une prochaine passe, sous forme de paragraphes que tu pourras déplier
ou replier selon que tu veuilles juste la règle, ou aussi son implémentation. Dis-moi quand tu
veux qu'on s'y attaque.*
