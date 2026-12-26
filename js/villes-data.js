// ═══════════════════════════════════════════════════════════
// VILLES & LIEUX NOTABLES — Pavillon Noir
// Coordonnées pixel : référentiel image 8500 × 5320 px
// (même référentiel que carte-data.js)
// Nassau et Carthagène documentées dans carte-data.js.
// ═══════════════════════════════════════════════════════════

const VILLES = [

    // ═══════════════════════════════════════════════════════════
    // SÉRIE CAROLINE DU SUD
    // ═══════════════════════════════════════════════════════════

    // ── CHARLES TOWN ─────────────────────────────────────────────────────────────

    {
        id: 'charles-town',
        nom: 'Charles Town',
        capitale: true,
        type: 'port',
        rade : [4426,491],
        territoire: 'caroline-du-sud',
        coords: [4390, 470],
        tags: ['Charleston'],

        contexte: [
            // ── Situation permanente ───────────────────────────────
            {
                de: 1712,
                texte: `Principal port des colonies britanniques du Sud. Charles Town exporte riz, peaux de cerf et goudron vers l'Angleterre ; elle importe manufactures, rhum des Antilles et esclaves africains. Son port est le seul débouché maritime de la Caroline du Sud et le point de passage de tout le commerce régional.`,
            },
            // ── Commerce interlope ─────────────────────────────────
            {
                de: 1712, a: 1719,
                texte: `Les marchands de Charles Town sont parmi les plus actifs fournisseurs du marché pirate de Nassau — rhum, provisions, outils contre butin revendu discrètement.`,
            },
            // ── Guerre Yamasee ─────────────────────────────────────
            {
                de: 1715, a: 1716,
                texte: `<strong>La guerre yamasee :</strong><br>
                Depuis avril 1715, la guerre Yamasee ravage les arrières de la Caroline du Sud. Les plantations sont brûlées à moins de cinquante kilomètres de Charles Town ; des centaines de colons fuient vers la ville. Le port reste ouvert mais la colonie est au bord de l'effondrement, incapable de défendre ses frontières sans renforts extérieurs.`,
            },
            {
                de: 1716, a: 1717,
                texte: `<strong>La guerre yamasee (depuis avril 1715) :</strong><br>
                La coalition yamasee s'effrite : les Cherokees basculent du côté britannique au début de 1716, retournant la situation militaire. Charles Town respire, mais la reconstruction est lente et les plantations du nord restent exposées. La méfiance envers toutes les nations autochtones s'est profondément installée dans la mentalité coloniale.`,
            },
            {
                de: 1717, a: 1718,
                texte: `<strong>La guerre yamasee (avril 1715 - novembre 1717) :</strong><br>
                La guerre Yamasee s'achève sans traité formel. Charles Town sort épuisée du conflit : dettes coloniales, milices décimées, commerce intérieur désorganisé. C'est dans ce contexte de faiblesse militaire structurelle que la menace pirate commence à peser sérieusement sur le port.`,
            },
            // ── Blocus de Barbe-Noire ──────────────────────────────
            {
                de: 1719, a: 1721,
                texte: `<strong>Le blocus de Barbe-Noire (mai 1718) :</strong><br>
                    À la fin de mai 1718, Barbe-Noire bloque le port avec quatre navires, prend des otages parmi les notables et impose ses conditions sans rencontrer la moindre résistance navale — épisode révélateur de l'impuissance militaire de la colonie au sortir de la guerre yamasee.`,
            },
        ],

        population: `~4 000 habitants intra-muros (dont ~1 500 esclaves) ; ~18 000 dans toute la province`,

        note_mj: `✅ Guerre Yamasee: Verner Crane, <em>The Southern Frontier</em> ; Alan Gallay, <em>The Indian Slave Trade</em>.<br>
✅ Blocus de Barbe-Noire, fin mai 1718 : établi (Johnson, <em>General History</em> ; Woodard, <em>Republic of Pirates</em>).<br>
✅ Commerce interlope avec Nassau : <em>Calendar of State Papers Colonial</em>.<br>
La ville est ceinte de murs et de bastions depuis 1704, et Fort Johnson (1708) garde l'entrée du port. En 1718, aucun navire de guerre ne la protège. (à sourcer)<br>
L'indigo n'est cultivé en grand qu'à partir des années 1740 (à sourcer).`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE FLORIDE
    // ═══════════════════════════════════════════════════════════

    // ── SAN AGUSTÍN ─────────────────────────────────────────────────────────────

    {
        id: 'san-agustin',
        nom: 'San Agustín',
        capitale: true,
        type: 'port',
        rade : [4004, 1081],
        territoire: 'floride',
        coords: [3967, 1087],
        tags: ['Saint-Augustin', 'San Agustín', 'Saint Augustine'],

        contexte: [
            { de: 1712, texte: `Unique ville permanente de Floride. San Agustín est d'abord un presidio — une garnison avec une ville autour — dont la valeur est stratégique plutôt qu'économique. Le Castillo de San Marcos, fort en coquina (pierre corallienne locale résistant aux boulets), domine la baie depuis 1695. La ville accueille les esclaves fugitifs des plantations caroliniennes à qui Madrid accorde la liberté contre le baptême et le service militaire — pratique qui attise les tensions avec Charles Town. La garnison ne dépasse pas 300 hommes, chroniquement sous-payés et mal équipés ; les missions franciscaines de l'arrière-pays ont été détruites par les raids anglais de 1704.` },
        ],

        population: `~1 500 habitants (garnison et civils) ; quelques centaines d'Indiens alliés`,

        garnison: `~300 hommes — infanterie espagnole régulière, complétée par une milice de colons et d'affranchis noirs (les negros libres constituent une unité distincte). Effectif confirmé par TePaske, The Governorship of Spanish Florida (1964).`,

        note_mj: `✅ Garnison ~300 hommes : TePaske (1964) ; AGI SD 843.
✅ Castillo de San Marcos en coquina, achevé 1695 : établi — il résistera sans dommage au bombardement anglais de 1702.
✅ Affranchissement des esclaves fugitifs contre baptême et service : édit de 1693, confirmé par Landers, Black Society in Spanish Florida (1999).
⚠️ Situation exacte en 1712–1714 : situado intercepté par les Anglais, famine documentée dans la correspondance de Córcoles (AGI).`,
    },

    // ── PENSACOLA ─────────────────────────────────────────────────────────────

    {
        id: 'pensacola',
        nom: 'Pensacola',
        type: 'fort',
        rade: [1728, 880],
        rang: '1',
        territoire: 'floride',
        coords: [1718, 864],
        // ⚠️ Absent de la carte Jaillot 1708 — coordonnées à placer manuellement.
        // À l'embouchure du río Escambia (probable "R. Snelo" sur la Jaillot),
        // entre les fleuves Perdido, Escambia et Blackwater, côte nord du Golfe.

        contexte: [
            {
                de: 1712, a: 1719,
                texte: `Presidio espagnol fondé en 1698 sur la baie du même nom, pour contrer l'expansion française depuis Mobile — les deux établissements ne sont séparés que d'une centaine de kilomètres de côte marécageuse. Pensacola est moins une ville qu'un fort avec quelques maisons autour : une garnison, une petite chapelle, des entrepôts rudimentaires. Sa valeur est entièrement stratégique : tenir la côte entre la Floride et la Louisiane, affirmer la présence espagnole face aux Français.`,
            },
            {
                de: 1719,
                texte: `Presidio espagnol fondé en 1698, pris par Bienville en mai 1719 avec une force navale française — épisode lié à la guerre de la Quadruple-Alliance (1718–1720). La ville est rendue, reprise, rendue à nouveau au fil des négociations diplomatiques. Ces allers-retours illustrent la fragilité de tout établissement sur cette côte contestée.`,
            },
        ],

        population: `~500 habitants (garnison et civils)`,

        garnison: `Fort San Carlos de Austria (ou Fort San Carlos de Pensacola) : ~200 soldats. Estimation d'après Boyd, <em>History of Pensacola</em> (1929) et Coker & Watson, <em>Indian Traders of the Southeastern Spanish Borderlands</em> (1986).`,

        note_mj: `✅ Fondation 1698, objectif stratégique anti-français : établi (Boyd, 1929).
✅ Prise par Bienville en mai 1719, puis rendue, puis reprise — guerre de la Quadruple-Alliance (1718–1720) : établi (Wikipedia EN, Pensacola).
⚠️ Population et garnison : estimations — sources précises pour 1712–1718 fragmentaires.
⚠️ Identification du "R. Snelo" de la Jaillot avec l'Escambia : hypothèse plausible géographiquement, non confirmée par source cartographique directe.
Absent de la carte Jaillot 1708 — l'établissement existait mais n'a pas été intégré par le cartographe.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE LOUISIANE
    // ═══════════════════════════════════════════════════════════

    // ── MOBILE ─────────────────────────────────────────────────────────────

    {
        id: 'mobile',
        nom: 'Mobile',
        capitale: [
            { de: 1712, a: 1718, texte: true },
            { de: 1718, texte: false },
        ],
        type: 'fort',
        rade : [1515, 975],
        territoire: 'louisiane',
        coords: [1495, 935],

        contexte: [
            {
                de: 1718,
                texte: `Mobile est un comptoir plus qu'une ville — quelques centaines d'habitants autour d'un fort en bois sur la rive de la baie du même nom. Son rôle est d'ancrer l'alliance avec les Choctaws et d'affirmer la présence française entre la Floride espagnole et les colonies caroliniennes. Le commerce des peaux est la seule ressource notable. En 1718, Bienville fonde La Nouvelle-Orléans sur le Mississippi : la primauté de Mobile est comptée. Le siège de la colonie passe à Biloxi en 1720, puis à La Nouvelle-Orléans.`
            },
            {
                de: 1712, a: 1718,
                texte: `Mobile est la capitale de la Louisiane française — mais elle n'est pas pour autant un centre de pouvoir incontesté. La présence française dans la région est fragile, et les autorités de Mobile doivent composer avec les chefs choctaws, les colons indépendants, et les commerçants de passage. La ville est un point d'ancrage symbolique plus qu'une véritable métropole administrative ou militaire.`
            },
        ],

        population: `~250 habitants (soldats, colons, engagés) ; Choctaws alliés en transit permanent`,

        garnison: `~150 soldats au Fort Louis de la Mobile — estimation : la garnison louisianaise totale ne dépasse pas 300 hommes sur toute la période (Giraud, Histoire de la Louisiane française, 1953), dont la moitié environ stationnée à Mobile.`,

        note_mj: `⚠️ Effectif précis de la garnison de Mobile : non établi par source directe. Estimation par extrapolation depuis l'effectif total louisianais (Giraud).
⚠️ Mobile capitale jusqu'en 1720, puis Biloxi, puis La Nouvelle-Orléans vers 1722-1723 (à sourcer).`,
    },

    // ── NOUVELLE-ORLÉANS ─────────────────────────────────────────────────────────────

    {
        id: 'la-nouvelle-orleans',
        nom: 'La Nouvelle-Orléans',
        capitale: true,
        type: 'port',
        rade : [1322, 1332],
        territoire: 'louisiane',
        coords: [1297, 1314],
        tags: ['New Orleans'],
        visible_de: 1718,

        contexte: [
            { de: 1718, texte: `Fondée par Bienville en 1718 sur un méandre du Mississippi à quelques kilomètres du lac Pontchartrain. En 1718–1720, c'est un chantier dans un marais : quelques dizaines de maisons en bois, une palissade, des ouvriers qui meurent de fièvre. La Compagnie des Indes y déverse des colons recrutés parfois de force. Sa vocation est de devenir le nœud entre le bassin du Mississippi et le Golfe du Mexique — ambition que la géographie justifie, mais que les conditions de 1718 rendent difficilement crédible.` },
        ],

        population: `Quelques centaines en 1718, croissance rapide et chaotique jusqu'à ~1 500 vers 1720`,

        note_mj: `✅ Fondation 1718, conditions précaires : établi (DCB, 64 Parishes/LSU).
Pour la campagne : La Nouvelle-Orléans n'existe pas avant 1718 — tout événement antérieur dans la région se situe à Mobile ou dans les postes du Mississippi.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE PANUCO
    // ═══════════════════════════════════════════════════════════

    // ── TAMPICO ─────────────────────────────────────────────────────────────

    {
        id: 'tampico',
        nom: 'Tampico',
        type: 'port',
        rade : [1175, 2044],
        rang: '2',
        territoire: 'panuco',
        coords: [1153, 2032],

        contexte: [
            { de: 1712, texte: `Port modeste à l'embouchure du río Pánuco sur le Golfe du Mexique — seul débouché maritime entre Veracruz au sud et la Floride au nord. Saccagé par les pirates en 1684, le traumatisme reste présent dans les mémoires locales. Le commerce interlope avec des navires anglais de la Nouvelle-Angleterre est une réalité tolérée faute de moyens de surveillance. Aucun fort permanent en état.` },
        ],

        population: `~2 000 habitants`,

        note_mj: `✅ Saccage par les pirates en 1684 : sources locales concordantes (Herrera Casasús, UAT, 1988).
⚠️ Population : estimation.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE NOUVELLE-ESPAGNE
    // ═══════════════════════════════════════════════════════════

    // ── MEXICO ─────────────────────────────────────────────────────────────────

    {
        id: 'mexico',
        nom: 'Mexico (Ciudad de México)',
        label: 'Mexico',
        capitale: true,
        type: 'ville',
        rang: '1',
        territoire: 'nouvelle-espagne',
        coords: [677, 2152],

        contexte: [
            {
                de: 1712,
                texte: `Capitale de la vice-royauté de Nouvelle-Espagne et première ville du continent américain — son seul rival en population est Lima, sur le Pacifique. Mexico est bâtie sur les ruines de Tenochtitlán, l'ancienne capitale aztèque détruite par Cortés en 1521, au centre d'un système de lacs aujourd'hui partiellement asséché par deux siècles de travaux. Le Palais des vice-rois occupe l'emplacement du palais de Moctezuma ; la cathédrale métropolitaine, en construction depuis 1573, domine la Plaza Mayor.
<br><br>
C'est ici que convergent toutes les décisions administratives, judiciaires et fiscales de la Nouvelle-Espagne : la <strong>Real Audiencia</strong> y siège, le vice-roi y réside, les grandes familles créoles y font valoir leurs intérêts. L'argent extrait des mines de Zacatecas et Guanajuato transite par Mexico avant de descendre vers Veracruz et les flottes du roi. La ville est aussi un centre intellectuel : l'université — fondée en 1551, la même année que celle de Lima — forme les lettrés et les clercs de tout le vice-royauté.
<br><br>
Loin des côtes, Mexico n'est pas une cible pirate directe. Mais tout ce qui arrive ou repart des Caraïbes passe par ses douanes, ses négociants, ses caisses royales.`,
            },
        ],

        population: `~100 000 habitants — la plus grande ville des Amériques`,

        note_mj: `✅ Mexico comme capitale vice-royale et première ville d'Amérique : établi.
✅ Cathédrale en construction depuis 1573, achevée en 1813 : établi.
✅ Universidad Real y Pontificia de México, fondée 1551 : établi.
✅ Vice-rois de la période : Linares (1711–1716), Valero (1716–1722), Casafuerte (1722–1734) — voir carte-data.js (nouvelle-espagne).
⚠️ Population ~100 000 : estimation couramment citée pour le début du XVIIIe siècle — recensements précis postérieurs.`,
    },

    // ── PUEBLA ─────────────────────────────────────────────────────────────────

    {
        id: 'los-angeles',
        nom: 'Puebla de los Ángeles',
        label: 'Puebla',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-espagne',
        coords: [790, 2342],

        contexte: [
            {
                de: 1712,
                texte: `Deuxième ville de la Nouvelle-Espagne, fondée en 1531 dans une vallée fertile entre Mexico et Veracruz. Puebla occupe une position charnière : toute marchandise montant de la côte vers la capitale, et tout convoi d'argent descendant vers les flottes, passe par ici. La ville est un centre manufacturier actif — ses ateliers produisent textiles de laine et céramiques de faïence (la <em>talavera poblana</em>), exportées dans tout le vice-royauté. L'évêché de Puebla est l'un des plus riches et des plus influents de la Nouvelle-Espagne, parfois en tension ouverte avec le vice-roi de Mexico.`,
            },
        ],

        population: `~50 000 habitants`,

        note_mj: `✅ Fondation 1531, position sur la route Mexico–Veracruz : établi.
✅ Talavera poblana et manufactures textiles : établi.
⚠️ Population : estimation courante pour le début du XVIIIe siècle.
✅ Pas d'accès par bateau : l'Atoyac, qui passe près de Puebla, fait tourner des moulins, et le Balsas qu'il devient est coupé de rapides. Le « Río de los Yopes » de la Jaillot est un tracé erroné. D'où une ville, et non un port (vérifié le 26/12/2026).`,
    },

    // ── XALAPA ────────────────────────────────────────────────────────────────
    // RÉVISION COLLABORATIVE (avec Ronan) : la Jaillot porte bien « Xalapa »
    // (confirmé par lecture directe) — la graphie « Jalapa » retenue dans une
    // version antérieure de cette fiche n'avait pas de fondement sur la carte
    // elle-même ; la parenthèse historique X→J (XVIe-XXe s.) est réelle mais
    // sans objet ici puisqu'aucune divergence carte/moderne n'existe.

    {
        id: 'xalapa',
        nom: 'Xalapa',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-espagne',
        coords: [975, 2531],

        contexte: [
            {
                de: 1712,
                texte: `Bourg de montagne sur les contreforts de la Sierra Madre orientale, à mi-chemin entre Veracruz et Puebla. On y monte pour fuir la fièvre qui décime les Européens sur la côte ; muletiers et voyageurs s'y arrêtent sur la route de Mexico. Quand une flotte arrive d'Espagne, ses marchands ne font que passer : ils vont vendre à Mexico.`,
            },
        ],

        population: `~8 000 habitants`,

        note_mj: `✅ La foire de Xalapa n'existe pas en 1712 : décidée en 1718, tenue pour la première fois en 1720 (Carrera Stampa et Real Díaz, <em>Las ferias comerciales de Nueva España</em>).
✅ Avant cela, les marchands de la flotte montent vendre à Mexico : représentation du Consulado de Mexico, qui cite la flotte de 1706.
🎲 À partir de 1720, la foire attire en quelques semaines les marchands de toute la vice-royauté et des millions de pesos.
⚠️ Population : estimation, sans doute trop forte pour 1712.`,
    },

    // ── OAXACA / ANTEQUERA ──────────────────────────────────────────────────── !!!

    {
        id: 'antequera',
        nom: 'Antequera',
        type: 'ville',
        rang: '1',
        territoire: 'nouvelle-espagne',
        coords: [1233, 2795],
        tags: ['Guaxaca', 'Oaxaca'],

        contexte: [
            {
                de: 1712,
                texte: `Capitale de la province de Oaxaca, connue à l'époque coloniale sous son nom espagnol d'Antequera. La ville est le centre administratif et épiscopal d'une province dont la richesse repose sur un produit unique : la <strong>cochenille</strong> (<em>Dactylopius coccus</em>), insecte parasite du nopal élevé par les communautés indiennes zapotèques et mixtèques. Son corps séché produit le carmin — le rouge le plus intense et le plus stable disponible en Europe, utilisé pour teindre les draps de laine des manufactures anglaises, hollandaises et françaises. La cochenille d'Oaxaca est, avec l'argent, l'une des exportations les plus précieuses de la Nouvelle-Espagne.
<br><br>
La province est administrée par des <em>alcaldes mayores</em> qui contrôlent le commerce de la cochenille via le système du <em>repartimiento</em> : ils avancent des fournitures aux villages indiens en échange de leur production à prix fixé, maintenant les communautés dans une dépendance structurelle. Les Dominicains, implantés depuis le XVIe siècle, gèrent les missions et les couvents de l'arrière-pays.`,
            },
        ],

        population: `~20 000 habitants dans la ville et ses environs immédiats`,

        note_mj: `✅ Cochenille d'Oaxaca comme exportation majeure, repartimiento : établi (Hamnett, <em>Politics and Trade in Southern Mexico</em>, 1971).
✅ Dominicains en Oaxaca depuis le XVIe siècle : établi.
⚠️ Population : estimation.`,
    },


    // ── ACAPULCO ──────────────────────────────────────────────────────────────

    {
        id: 'acapulco',
        nom: 'Acapulco',
        type: 'port',
        rade : [948, 3045],
        rang: '1',
        territoire: 'nouvelle-espagne',
        coords: [930, 3027],

        contexte: [
            {
                de: 1712,
                texte: `Le seul grand port pacifique de la Nouvelle-Espagne — et la tête de l'une des routes commerciales les plus extraordinaires du monde. Chaque année, le <strong>Galion de Manille</strong> (la <em>Nao de China</em>) relie Acapulco aux Philippines : trois mois à l'aller, quatre à six au retour : il emporte l'argent mexicain vers Manille, et revient chargé de soie de Chine, d'épices des Moluques, de porcelaines, de coton indien. Ces marchandises remontent ensuite vers Mexico avant de rejoindre, pour certaines, Veracruz et l'Atlantique.
<br><br>
La ville elle-même est modeste — une rade exceptionnelle dans un climat meurtrier. La fièvre décime régulièrement les équipages et les résidents fraîchement arrivés. En dehors des semaines d'arrivée et de départ du galion, Acapulco retourne à sa torpeur tropicale. Le <strong>Fort San Diego</strong>, présent sous une forme antérieure dès 1617, commande la baie depuis un promontoire.`,
            },
        ],

        population: `~4 000 habitants permanents ; plusieurs milliers lors des escales du galion`,

        garnison: `Fort San Diego : ~100 soldats. Estimation d'après le rang et l'importance du site.`,

        note_mj: `✅ Galion de Manille (Nao de China), route annuelle Acapulco–Philippines : établi.
✅ Fort San Diego : présent dès 1617 sous une forme initiale — la structure actuelle date de 1776 (reconstruction après séisme). Caractéristiques précises en 1712 incertaines.
⚠️ Population et garnison : estimations.
En décembre 1709, le corsaire anglais Woodes Rogers, futur gouverneur des Bahamas, a pris l'un des galions de Manille au large de la Basse-Californie (à sourcer). Le galion reste hors de portée des pirates des Caraïbes — mais son calendrier structure les flux commerciaux qui transitent ensuite par Veracruz.`,
    },

    // ── VILLA RICA ───────────────────────────────────────────────────────────
    // RÉVISION COLLABORATIVE (avec Ronan) : cette entrée s'appelait auparavant
    // « La Antigua (Villa Rica de la Vera Cruz) », amalgamant deux sites
    // coloniaux réels et distincts. La Jaillot porte ici « Villa Rica », et la
    // position correspond au site de 1519-1525 (face à Quiahuiztlán, municipe
    // d'Actopan) — pas à La Antigua sur le río Huitzilapan, occupée à partir de
    // 1525 (voir entrée séparée ci-dessous, « La Antigua (Huitzilapan) »). Les
    // coordonnées ne changent pas : c'est le nom/contenu qui était erroné.

    {
        id: 'villa-rica',
        nom: 'Villa Rica de la Vera Cruz',
        label: 'Villa Rica',
        type: 'site_hist',
        rang: '3',
        territoire: 'nouvelle-espagne',
        coords: [1166, 2436],

        contexte: [
            {
                de: 1712,
                texte: `Premier établissement permanent fondé par Hernán Cortés, le 22 avril 1519, sur la plage de Chalchihuecan (près du site actuel de Veracruz) ; dès juin de la même année, la colonie se déplace ici, face au promontoire fortifié de <strong>Quiahuiztlán</strong>, sous le nom de <em>Villa Rica de la Vera Cruz</em> — c'est à cet endroit que Cortés scelle son alliance avec les Totonaques de Cempoala contre les Mexicas. Le site reste le siège de la colonie jusqu'en 1524-1525, date à laquelle celle-ci est de nouveau déplacée, vers l'embouchure du río Huitzilapan (aujourd'hui La Antigua). En 1712, il ne subsiste ici qu'un modeste hameau côtier, sans fonction commerciale ni militaire — un nom de mémoire plus qu'une étape utile.`,
            },
        ],

        population: `Quelques dizaines d'habitants, probablement des pêcheurs — non documenté`,

        note_mj: `✅ Fondation par Cortés le 22 avril 1519 à Chalchihuecan, puis relocalisation en juin 1519 face à Quiahuiztlán sous le nom de Villa Rica de la Vera Cruz : établi.
✅ Alliance avec les Totonaques de Cempoala/Quiahuiztlán contre les Mexicas : établi.
✅ Siège de la colonie jusqu'en 1524-1525, puis déplacement vers le río Huitzilapan (La Antigua, voir entrée séparée) : établi.
⚠️ État exact du site en 1712 : non documenté. Un hameau nommé Villa Rica existe toujours aujourd'hui dans la municipalité d'Actopan, mais rien ne permet d'affirmer une continuité d'occupation depuis le XVIe siècle — population estimée par analogie avec d'autres sites coloniaux tombés en désuétude (cf. Nombre de Dios).
❌ La Casa de Cortés et l'église coloniale mentionnées dans une version antérieure de cette fiche appartiennent en réalité au site de La Antigua (voir entrée séparée), pas à Villa Rica.
🎲 Intérêt de jeu : lieu symbolique — un PJ cultivé qui aborde à Villa Rica sait qu'il foule le tout premier sol espagnol du Mexique continental.`,
    },

    // ── LA ANTIGUA (HUITZILAPAN) ────────────────────────────────────────────
    // RÉVISION COLLABORATIVE (avec Ronan) : entrée nouvellement créée pour
    // séparer ce site (occupé 1525-1599, sur le río Huitzilapan) de Villa Rica
    // (voir ci-dessus). Coordonnées positionnées par Ronan par lecture directe
    // de la carte Jaillot. Rang 3 : n'apparaît qu'en mode MJ.

    {
        id: 'antigua-huitzilapan',
        nom: 'La Antigua (Huitzilapan)',
        label: 'La Antigua',
        type: 'site_hist',
        rang: '3',
        territoire: 'nouvelle-espagne',
        coords: [1157, 2564],

        contexte: [
            {
                de: 1712,
                texte: `Second emplacement de la colonie fondée par Cortés, occupé à partir de 1524-1525 après l'abandon de Villa Rica (voir entrée séparée) : la ville s'installe alors à l'embouchure du río Huitzilapan, sur un site qui prend le nom de <em>La Antigua</em> une fois le port définitivement transféré, en 1599, vers son emplacement actuel (face à San Juan de Ulúa). Le site conserve la <strong>« Casa de Cortés »</strong>, une construction en pierre de rivière et corail du XVIe siècle — très probablement un bâtiment de douane plutôt qu'une résidence du conquistador, mais l'une des plus anciennes structures espagnoles conservées au Mexique. En 1712, La Antigua est un bourg résiduel, agricole, sur la rive du fleuve.`,
            },
        ],

        population: `~500 habitants — estimation à revérifier`,

        note_mj: `✅ Second siège de la colonie de Veracruz, 1525-1599, sur le río Huitzilapan : établi.
✅ « Casa de Cortés » : bâtiment du XVIe siècle encore debout à La Antigua actuelle, à ~60 m du fleuve, à côté de la paroisse — vraisemblablement un poste de douane plutôt qu'une résidence de Cortés lui-même.
✅ Transfert définitif du port vers l'emplacement actuel de Veracruz en 1599/1600 : établi.
🎲 Intérêt de jeu : lieu symbolique concurrent de Villa Rica — un PJ qui connaît son histoire coloniale saura que c'est ici, et non à Villa Rica, que se trouve la véritable relique du XVIe siècle.`,
    },

    // ── VILLAHERMOSA ──────────────────────────────────────────────────────────

    {
        id: 'espiritu-santo',
        nom: 'Espíritu Santo (Coatzacoalcos)',
        label: 'Spirito Santo',
        type: 'port',
        rang: '3',
        territoire: 'nouvelle-espagne',
        coords: [1660, 2858],
        rade: [1675, 2840],
        tags: ['Coatzacoalcos', 'Guazacoalco'],
        // "Spirito Santo" sur la Jaillot, à l'embouchure du R. Guazacoalco. Confondu avec
        // Villahermosa jusqu'au 26/12/2026.

        contexte: [
            {
                de: 1712,
                texte: `Embouchure du río Guazacoalco, au fond du golfe du Mexique. Gonzalo de Sandoval, lieutenant de Cortés, y fonda en 1522 la Villa del Espíritu Santo. Les raids venus de la mer et le climat l'ont vidée au profit de l'intérieur ; il reste un nom sur les cartes, un beau fleuve et des forêts où l'on coupe du bois.`,
            },
        ],

        population: `Inconnue, très faible`,

        note_mj: `✅ Identification : la Jaillot place « Spirito Santo » à l'embouchure du Guazacoalco, comme la Villa del Espíritu Santo.
⚠️ Fondation de 1522 et abandon au XVIIe siècle : à sourcer. État en 1712 inconnu.`,
    },
    {
        id: 'villahermosa',
        nom: 'Villahermosa (Villa de Mose)',
        label: 'Villa de Mose',
        type: 'port',
        rade: [1866, 3008],
        rang: '2',
        territoire: 'nouvelle-espagne',
        coords: [1856, 3001],
        tags: ['Villa de Mose', 'San Juan de Villahermosa'],
        // « Villa de Mose » sur la Jaillot, au bord du R. Tabasco.

        contexte: [
            {
                de: 1712,
                texte: `Port et marché de la province de Tabasco, accessible depuis le Golfe du Mexique via le río Grijalva — une navigation fluviale d'une centaine de kilomètres depuis la côte, ce qui lui confère une protection naturelle tout en la gardant ouverte au commerce. Le Tabasco exporte cacao, bois de teinture et roucou (<em>achiote</em>). Ces richesses en ont fait une cible des flibustiers du XVIIe siècle : la ville a été saccagée à plusieurs reprises. Après le raid de 1677, le gouvernement de la province s'est réfugié à Tacotalpa, dans la sierra. La mémoire de ces raids est vive — et la méfiance envers tout navire étranger remontant le Grijalva, structurelle.`,
            },
        ],

        population: `~3 000 habitants`,

        note_mj: `✅ Accessible par le río Grijalva : établi.
✅ Raids flibustiers sur le Tabasco au XVIIe siècle : établis (sources locales concordantes).
✅ Productions : cacao, bois de teinture, achiote : établi.
⚠️ Population en 1712 : estimation.
⚠️ Gouverneur précis du Tabasco en 1712 : non identifié depuis les sources accessibles.
✅ Capitale jusqu'en 1677, puis de nouveau à partir de 1795 : entre les deux, le gouvernement est à Tacotalpa (INAH ; Gobierno de Tabasco).
⚠️ « Villa de Mose » sur la Jaillot, au bord du R. Tabasco : très probablement Villahermosa. La fiche était placée par erreur sur « Spirito Santo ».`,
    },

    // ── TEHUACÁN ─────────────────────────────────────────────────────────

    {
        id: 'guaxaca',
        nom: 'Tehuacán (Santa María de la Concepción Tehuacán)',
        label: 'Tehuacán',
        type: 'ville',
        territoire: 'nouvelle-espagne',
        coords: [1155, 2738],
        // ⚠️ "Guaxaca" sur la Jaillot — la Jaillot utilise le nom de la province
        // (Guaxaca/Oaxaca) pour désigner Tehuacán, ville majeure du bassin supérieur
        // du río Papaloapan ("R. de Medelin" sur la Jaillot, nommé d'après Medellín
        // de Bravo à son embouchure). Oaxaca de Juárez elle-même apparaît sous le
        // nom "Antequera" (son nom officiel espagnol) plus à l'est-sud-est.
        // "Capotitlan" sur la Jaillot désigne un village nahuatl mineur distinct.

        contexte: [
            {
                de: 1712,
                texte: `Ville des hautes terres entre Puebla et Oaxaca, sur la route commerciale qui relie les deux provinces. Tehuacán possède en 1712 un statut unique dans toute la Nouvelle-Espagne : celui de <strong>Ciudad de Indios</strong> (<em>Cité des Indiens</em>) — titre acheté à la Couronne espagnole le 16 mars 1660, au terme d'une enchère où les caciques indigènes ont surenchéri sur les colons espagnols qui convoitaient le même statut. Ce choix délibéré — préférer la "Ciudad de Indios" à la "Villa de Españoles" — a préservé des privilèges exceptionnels : les autorités municipales sont nommées parmi les naturels et caciques indigènes ; les Espagnols ne peuvent légalement s'installer dans la ville sans permission ; la communauté dispose de son propre blason royal et de procurateurs à Mexico pour défendre ses droits.
<br><br>
Ces privilèges sont l'objet d'un conflit permanent avec les hacendados espagnols et les autorités coloniales qui cherchent à les rogner — et la Couronne, pragmatiquement, maintient l'élite indienne dans ses droits pour préserver la stabilité de la province. La vallée de Tehuacán est aussi un centre de production de <strong>sel</strong> (salines de Zapotitlán) et un nœud de la route commerciale entre Puebla, Oaxaca et Veracruz. Ses eaux thermales sont réputées dans toute la Nouvelle-Espagne.`,
            },
        ],

        population: `~15 000 habitants dans la ville et sa juridiction`,

        note_mj: `✅ Titre de "Ciudad de Indios" acheté le 16 mars 1660 — les indigènes ont surenchéri sur les Espagnols : établi (Wikipedia ES, Tehuacán ; Arango Puerta, <em>Anuario de Historia Regional y de las Fronteras</em>, 2023).
✅ Privilèges : autorités indigènes, exclusion des Espagnols de la cabecera, blason royal, accès à la justice royale : établi (ibid.).
✅ Conflit permanent avec les hacendados espagnols sur ces privilèges, 1660–1808 : établi.
✅ Salines de Zapotitlán dans la juridiction de Tehuacán : établi.
✅ Tehuacán dans le bassin supérieur du río Papaloapan (R. de Medelin sur la Jaillot) : cohérent géographiquement.
⚠️ Identification "Guaxaca" (Jaillot) = Tehuacán : la Jaillot utilise le nom de la province oaxacane pour désigner cette ville du bassin du Papaloapan. Oaxaca de Juárez apparaît sous son nom officiel "Antequera" plus à l'est-sud-est. "Capotitlan" sur la Jaillot désigne un village mineur distinct, non identifié.
⚠️ Population en 1712 : estimation — Wikipedia ES cite 2 080 familles pour 1745.
🎲 Une ville où les autorités sont indiennes et où un Espagnol ne peut légalement s'établir sans permission — contexte inhabituel et narrativement riche pour un groupe de PJ qui arrive dans cette ville.`,
    },

    // ── VERACRUZ ─────────────────────────────────────────────────────────

    {
        id: 'veracruz',
        nom: 'Veracruz',
        type: 'port',
        rade : [1195, 2631],
        territoire: 'nouvelle-espagne',
        coords: [1172, 2628],

        contexte: [
            {
                de: 1712,
                texte: `Premier port de la Nouvelle-Espagne sur l'Atlantique et unique débouché légal de tout le commerce entre Mexico et l'Espagne. L'argent des mines de Zacatecas et de Guanajuato passe par Veracruz avant d'embarquer pour Cadix — ce qui en fait la cible la plus convoitée du Golfe du Mexique.
<br><br>
Le <strong>Fort San Juan de Ulúa</strong> n'est pas sur la côte mais sur un îlot corallien à quelques centaines de mètres du rivage, commandant l'entrée de la rade. Son rôle est double : défense contre les attaques maritimes, et entrepôt sécurisé pour le trésor avant embarquement. La Jaillot distingue le fort insulaire ("Château de l'Isle de St. Jean Delua") d'un faubourg portuaire côtier au sud-est ("St Juan de Lua") — zone d'entrepôts, de chantiers et d'habitations de travailleurs liés au port, distincte de Veracruz intra-muros.
<br><br>
En 1683, les flibustiers Lorencillo (Laurent de Graff) et Grammont s'emparent de la ville pendant plusieurs jours — pillage mémorable qui a laissé des traces durables dans la mémoire collective. Le fort n'avait pas été pris, mais la ville fut rançonnée. Depuis lors, les défenses terrestres ont été renforcées.`,
            },
        ],

        population: `~6 000 à 8 000 habitants permanents ; peut doubler lors des arrivées de flottes`,

        garnison: `Fort San Juan de Ulúa : ~400 soldats et artilleurs. Garnison de la ville : ~200 soldats supplémentaires.`,

        note_mj: `✅ Raid de Lorencillo et Grammont, 1683 : établi.
✅ Fort San Juan de Ulúa sur îlot corallien : établi.
⚠️ Garnison : estimation d'après Archer, <em>The Army in Bourbon Mexico (1977)</em> — données postérieures aux réformes, couvre la période bourbonienne tardive — effectifs de 1712 probablement inférieurs.`,
    },

    // ── VILLADOLID (MICHOACÁN) ───────────────────────────────────────────────

    {
        id: 'villadolid-nouvelle-espagne',
        nom: 'Valladolid',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-espagne',
        coords: [640, 2285],
        // ⚠️ "Villadolid" sur la Jaillot, province de Mechoacan.
        // À ne pas confondre avec Valladolid du Yucatán (id: 'valladolid-yucatan').

        contexte: [
            {
                de: 1712,
                texte: `Capitale de la province de Michoacán, fondée en 1541 dans une vallée tempérée à l'ouest de Mexico. Siège épiscopal depuis 1580 — l'évêché, créé en 1536 et d'abord installé à Pátzcuaro, de Michoacán est l'un des plus anciens et des plus étendus de la Nouvelle-Espagne, couvrant un territoire qui s'étire jusqu'aux côtes du Pacifique. Valladolid est une ville d'Église et de propriétaires terriens créoles : ses grandes familles tirent leur richesse de l'élevage extensif et des haciendas céréalières du Bajío, le grenier de la Nouvelle-Espagne. Les mines d'argent de Guanajuato, au nord, font partie de sa sphère d'influence économique.`,
            },
        ],

        population: `~15 000 habitants`,

        note_mj: `⚠️ Fondation 1541 ; évêché créé en 1536, transféré de Pátzcuaro en 1580 (à sourcer).
✅ Bajío comme grenier de la Nouvelle-Espagne, haciendas et élevage : établi.
⚠️ Population en 1712 : estimation.
La ville prendra le nom de Morelia en 1828, en hommage à José María Morelos, héros de l'indépendance mexicaine natif de la ville.`,
    },

    // ── PÁTZCUARO (MECHOACAN) ────────────────────────────────────────────

    {
        id: 'patzcuaro',
        nom: 'Pátzcuaro (Mechoacan)',
        label: 'Mechoacan',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-espagne',
        coords: [492, 2347],
        // ⚠️ La Jaillot indique "Mechoacan" pour ce lieu — nom de la province
        // plutôt que de la ville. Pátzcuaro est l'identification la plus
        // plausible : ancienne capitale purépecha, première capitale espagnole
        // du Michoacán, sur le lac du même nom.
        // À distinguer de Valladolid/Michoacán (id: 'valladolid-michoacan'),
        // qui a supplanté Pátzcuaro comme capitale provinciale.

        contexte: [
            {
                de: 1712,
                texte: `Ville lacustre sur les rives du lac Pátzcuaro, dans les hautes terres du Michoacán. Grand centre religieux de l'empire purépecha (tarasque), dont la capitale était Tzintzuntzan, sur le même lac — la seule grande civilisation mésoaméricaine que les Aztèques n'ont jamais réussi à soumettre — Pátzcuaro a été choisie comme première capitale espagnole du Michoacán avant d'être supplantée par Valladolid. Elle doit sa singularité à <strong>Vasco de Quiroga</strong>, dit "Tata Vasco" — évêque juriste qui, inspiré par l'<em>Utopie</em> de Thomas More, a organisé au XVIe siècle les villages indiens des rives du lac en communautés artisanales spécialisées : chaque village produit un seul artisanat (cuivre de Santa Clara, bois laqué de Uruapan, poterie de Tzintzuntzan...), assurant à chacun une spécialité et une interdépendance pacifique.
<br><br>
En 1712, ce système survit dans ses grandes lignes — les villages du lac Pátzcuaro maintiennent leurs spécialités artisanales, et la basilique de la Vierge de la Salud, fondée par Quiroga, reste le principal lieu de pèlerinage du Michoacán. Le lac lui-même, à 2 000 mètres d'altitude dans un paysage de volcans et de forêts de pins, est l'un des plus beaux sites de la Nouvelle-Espagne.`,
            },
        ],

        population: `~10 000 habitants dans la ville et les villages du lac`,

        note_mj: `⚠️ Capitale purépecha à la conquête : Tzintzuntzan ; Pátzcuaro en était un centre religieux et l'ancien siège (à sourcer).
✅ Vasco de Quiroga ("Tata Vasco"), organisation des villages artisanaux du lac : établi (Warren, <em>Vasco de Quiroga and his Pueblo-Hospitals</em>, 1963).
✅ Résistance purépecha aux Aztèques : établi.
✅ Basilique de la Vierge de la Salud, fondée par Quiroga : établi.
⚠️ Population en 1712 : estimation pour la ville et l'ensemble des villages lacustres.
La spécialisation artisanale des villages du lac Pátzcuaro est encore vivante aujourd'hui — l'une des rares réussites durables du projet de Quiroga.`,
    },

    // ── MANZANILLO ───────────────────────────────────────────────────────────────

    {
        id: 'xiopa',
        nom: 'Manzanillo (Xiopa)',
        type: 'port',
        rade: [248, 2549],
        rang: '2',
        territoire: 'nouvelle-espagne',
        coords: [268, 2524],
        // ⚠️ "Xiopa" sur la Jaillot — identification avec Manzanillo (Colima)
        // d'après la position : baie fermée par un banc de sable ("a Alimcingo")
        // avec un fleuve à l'embouchure, au nord-ouest de Zacatula/Lázaro Cárdenas,
        // sur la côte du Colima. Comparaison carte Jaillot / carte moderne confirmée.

        contexte: [
            {
                de: 1712,
                texte: `Mouillage naturel sur la côte du Colima, dans une baie bien abritée fermée par des hauts-fonds et des îlots au large. Manzanillo est connu des navigateurs côtiers depuis la conquête — Hernán Cortés y a établi un chantier naval au XVIe siècle pour construire les navires destinés à l'exploration du Pacifique. En 1712, ce n'est pas encore un port formel mais un mouillage fréquenté par les navires de cabotage qui relient Acapulco aux ports du nord, et par les pêcheurs locaux. L'arrière-pays produit du coton et de l'indigo, acheminés vers Acapulco ou vers les ports du Golfe par la route terrestre.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ "Xiopa" sur la Jaillot : identification avec Manzanillo (Colima) proposée d'après la position et la description de la baie — comparaison Jaillot/carte moderne cohérente.
✅ Chantier naval de Cortés à Manzanillo au XVIe siècle : établi.
⚠️ Manzanillo ne devient un port formel qu'au XIXe siècle — en 1712, c'est un mouillage informel.`,
    },

    // ── ZACATULA ─────────────────────────────────────────────────────────────────

    {
        id: 'zacatula',
        nom: 'Zacatula',
        type: 'port',
        rade : [543, 2729],
        rang: '2',
        territoire: 'nouvelle-espagne',
        coords: [568, 2716],
        // ⚠️ À l'embouchure du río Balsas (plus grand fleuve côtier du Pacifique
        // mexicain), marquant la frontière entre l'Audience de Mexico et Tlascala
        // sur la Jaillot. Correspond à la zone de l'actuelle Lázaro Cárdenas
        // (Michoacán/Guerrero).

        contexte: [
            {
                de: 1712,
                texte: `Port à l'embouchure du río Balsas — le plus grand fleuve côtier du Pacifique mexicain — marquant la frontière entre les provinces de Mexico et de Tlascala. Fondé dès 1523, Zacatula est l'un des premiers établissements espagnols de la côte Pacifique : Cortés y a fait construire des navires dès 1522 pour explorer la "Mar del Sur". Le bois des forêts tropicales du Balsas alimentait ces chantiers navals improvisés, et les premiers voyages d'exploration vers le nord du Pacifique mexicain sont partis de cette rade.
<br><br>
En 1712, Zacatula est retombée dans une modestie provinciale — le grand port Pacifique de la Nouvelle-Espagne est Acapulco, et Zacatula n'est plus qu'une escale de cabotage. Mais la barre du río Balsas, dangereuse par gros temps, reste un repère incontournable pour les navigateurs longeant la côte.`,
            },
        ],

        population: `~1 000 habitants`,

        note_mj: `✅ Fondation dès 1523, chantier naval de Cortés : établi (Herrera, <em>Historia General</em>).
✅ Embouchure du río Balsas, frontière provinciale sur la Jaillot : établi géographiquement.
✅ Correspondance avec la zone de Lázaro Cárdenas (Michoacán/Guerrero) : confirmée par comparaison Jaillot/carte moderne.
⚠️ Population en 1712 : estimation.`,
    },

    // ── PUERTO ESCONDIDO ─────────────────────────────────────────────────────────

    {
        id: 'puerto-escondido',
        nom: 'Puerto Escondido',
        type: 'port',
        rade : [1221, 3089],
        rang: '2',
        territoire: 'nouvelle-espagne',
        coords: [1227, 3065],

        contexte: [
            {
                de: 1712,
                texte: `"Port caché" — son nom dit tout. Puerto Escondido est une crique naturelle encaissée dans les falaises de la côte oaxacane, invisible depuis le large jusqu'à ce qu'on en soit à quelques encablures. Ce type de mouillage discret est précieux sur la côte Pacifique mexicaine, peu pourvue en abris naturels entre Acapulco et l'isthme de Tehuantepec. Les rares navires qui longent la côte peuvent s'y arrêter pour faire de l'eau et réparer loin des regards des autorités d'Acapulco. Un mouillage de contrebande autant que de nécessité.`,
            },
        ],

        population: `Aucune population attestée`,

        note_mj: `✅ Puerto Escondido sur la côte oaxacane, mouillage naturel encaissé : établi géographiquement.
🎲 Le nom "port caché" est lui-même un indice narratif — un lieu que les autorités ne surveillent pas, sur une côte que personne ne contrôle vraiment entre Acapulco et Tehuantepec.
⚠️ Aucun établissement connu en 1712 : le port moderne date du XXe siècle (à sourcer).`,
    },

    // ── TEHUANTEPEC ──────────────────────────────────────────────────────────────

    {
        id: 'tehuantepec',
        nom: 'Tehuantepec (Santo Domingo Tehuantepec)',
        label: 'Tehuantepec',
        type: 'ville',
        rang: '1',
        territoire: 'nouvelle-espagne',
        coords: [1439, 3235],
        // ⚠️ "Salinas" sur la Jaillot désigne les salines côtières à l'embouchure
        // du río Tehuantepec — le port de Salina Cruz. Tehuantepec elle-même est
        // dans les terres, à quelques kilomètres de la côte Pacifique.

        contexte: [
            {
                de: 1712,
                texte: `Ville zapotèque et coloniale au cœur de l'isthme de Tehuantepec — le point le plus étroit du continent nord-américain, où les deux océans ne sont séparés que de deux cents kilomètres. Ancienne capitale d'un puissant royaume zapotèque qui avait résisté aux Aztèques, Tehuantepec a été conquise par les Espagnols en 1521 et attribuée en encomienda à Hernán Cortés lui-même, qui y possédait l'une de ses plus grandes propriétés. Les Dominicains y ont fondé un couvent dès 1544, dont la bibliothèque est l'une des plus riches de la région.
<br><br>
L'isthme de Tehuantepec est une route de transit entre le Pacifique et le golfe du Mexique depuis des siècles — les marchandises venant d'Acapulco ou des Philippines peuvent traverser ici pour rejoindre Veracruz sans passer par Mexico. Cette route, active au XVIe siècle, est tombée en décadence au XVIIe : raison de plus pour qui veut passer discrètement. Les salines côtières ("Salinas" sur la Jaillot), à l'embouchure du río Tehuantepec, produisent le sel qui approvisionne toute la région.
<br><br>
La société téhuantepecaine est dominée par les femmes zapotèques — les <em>tehuana</em> — qui contrôlent les marchés locaux et le commerce de détail, une particularité sociale qui frappe tous les voyageurs européens qui traversent l'isthme.`,
            },
        ],

        population: `~8 000 habitants`,

        note_mj: `✅ Isthme de Tehuantepec comme point le plus étroit du continent nord-américain : établi.
✅ Ancien royaume zapotèque résistant aux Aztèques, conquête 1521 : établi.
✅ Encomienda de Cortés à Tehuantepec : établi (Cortés y possédait des propriétés importantes).
✅ Couvent dominicain fondé en 1544 : établi.
✅ Route de transit Pacifique–Golfe via l'isthme comme alternative au Camino Real : établi.
✅ Rôle commercial dominant des femmes zapotèques (tehuana) dans les marchés : établi — observé par tous les voyageurs depuis la conquête.
⚠️ "Salinas" sur la Jaillot = salines côtières de Salina Cruz, port maritime de Tehuantepec : établi géographiquement.
⚠️ Population en 1712 : estimation.
✅ Route de l'isthme en décadence dès le XVIIe siècle : Machuca, CIESAS.
✅ Pas de port : en 1685, les flibustiers de Townley débarquent sur une plage battue par le ressac et ne trouvent ni rivière ni passage (Burney).
⚠️ En 1660, les Zapotèques se soulèvent et tuent l'alcalde mayor ; la révolte gagne toute la région (à sourcer).`,
    },

    // ── POPOCATÉPETL ────────────────────────────────────────────────────────

    {
        id: 'popocatepetl',
        nom: 'Popocatépetl',
        type: 'site_geo',
        rang: '2',
        territoire: 'nouvelle-espagne',
        coords: [1230, 2881],
        // ⚠️ La Jaillot indique "Les Vulcans ou Papa Catepec" — le Popocatépetl
        // et l'Iztaccíhuatl, les deux volcans jumeaux entre Mexico et Puebla.
        // "Papa Catepec" est une déformation de "Popocatépetl".

        contexte: [
            {
                de: 1712,
                texte: `Le Popocatépetl — "la montagne qui fume" en nahuatl — et son compagnon l'Iztaccíhuatl ("la femme blanche") forment le duo volcanique le plus célèbre de la Nouvelle-Espagne. Le Popocatépetl culmine à 5 426 mètres, l'Iztaccíhuatl à 5 230 mètres — tous deux couverts de neiges éternelles, visibles depuis Mexico par temps clair et depuis les côtes du golfe de Mexique par beau temps. Entre les deux volcans passe le col de Cortés, emprunté par le conquistador en 1519 lors de sa marche vers Tenochtitlán.
<br><br>
Le Popocatépetl est actif en 1712 — il fume quasi en permanence, et ses éruptions périodiques couvrent de cendres Mexico et Puebla. Les Mexicas lui rendaient un culte ; les Espagnols ont tenté d'en descendre le soufre pour fabriquer de la poudre à canon dès 1519. En 1712, un sanctuaire chrétien sur ses flancs accueille les pèlerins.`,
            },
        ],

        note_mj: `✅ Popocatépetl (5 426 m) et Iztaccíhuatl (5 230 m) : établi.
✅ Col de Cortés entre les deux volcans, marche vers Tenochtitlán en 1519 : établi.
✅ Extraction de soufre par les Espagnols dès 1519 : établi.
✅ Activité volcanique continue en 1712 : établi — le Popocatépetl est en éruption fréquente tout au long de la période coloniale.
⚠️ La Jaillot le dessine au sud d'Antequera, loin de sa vraie place entre Mexico et Puebla. L'icône suit la carte.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE YUCATÁN
    // ═══════════════════════════════════════════════════════════

    // ── LAGUNA DE TÉRMINOS ────────────────────────────────────────────────────

    {
        id: 'laguna-de-terminos',
        nom: 'Laguna de Términos',
        type: 'site_geo',
        rade: [2075, 2882],
        rang: '2',
        territoire: 'yucatan',
        coords: [2074, 2889],
        // ⚠️ Apparaît sur la Jaillot comme "Laguna Termina" à la limite du Yucatán et de Tabasco.

        contexte: [
            {
                de: 1712, a: 1717,
                texte: `Vaste lagon côtier à la frontière du Yucatán et du Tabasco, accessible depuis le Golfe par plusieurs passes. La Laguna de Términos est l'un des points chauds de la confrontation entre l'Espagne et les Anglais sur la côte du Golfe : depuis les années 1650, des <em>Baymen</em> — coupeurs de bois anglais, souvent d'anciens flibustiers — y vivent pour couper le bois de campêche (<em>palo de tinte</em>). L'île de Tris (aujourd'hui Ciudad del Carmen), qui ferme le lagon du côté de la mer, est leur base principale : les Anglais y ont établi un petit établissement semi-permanent que les Espagnols ont tenté d'expulser à plusieurs reprises sans succès durable. La lagune est un espace de friction permanente, fréquenté par des navires qui préfèrent ne pas être vus.`,
            },
            {
                de: 1717,
                texte: `En décembre 1716, une expédition armée à Veracruz sur ordre du vice-roi Valero détruit l'établissement anglais de l'île de Tris et expulse les Baymen. Un fort de pieux, San Felipe, est planté sur l'île, rebaptisée du nom de la Vierge du Carmen. Le 16 juillet 1717, jour de sa fête, environ deux cents Anglais attaquent le fort ; ils sont repoussés, mais Alonso Felipe de Andrade, qui commandait, est tué. La lagune est désormais espagnole ; les coupeurs de bois chassés se regroupent au Belize.`,
            },
        ],

        population: `Aucune population permanente espagnole — présence anglaise flottante de quelques dizaines à quelques centaines de Baymen selon la saison`,

        note_mj: `✅ Présence des Baymen à la Laguna de Términos depuis le XVIIe siècle : établi.
✅ Expédition d'Alonso Felipe de Andrade, armée à Veracruz, en route le 7 décembre 1716 ; contre-attaque anglaise du 16 juillet 1717 et fort de l'île (INAH, <em>Glifos</em>) ; repli des Anglais au Belize (UNAM). Expulsion : établi (Bolland, <em>Colonialism and Resistance in Belize</em>, 1988 ; Wikipedia EN, Laguna de Términos).
✅ Bois de campêche comme enjeu : établi — voir aussi entrée Campeche.
🎲 Terrain de jeu idéal : eaux peu profondes, passes connues des seuls locaux, Baymen armés, patrouilles espagnoles irrégulières.`,
    },

    // ── LINCHANCHY ───────────────────────────────────────────────────────────

    {
        id: 'linchanchy',
        nom: 'Linchanchy',
        type: 'ville',
        rang: '3',
        territoire: 'yucatan',
        coords: [2546, 2370],

        contexte: [
            {
                de: 1712,
                texte: `Bourg maya de l'intérieur du Yucatán, dont le nom sur la Jaillot est une translittération approximative d'un toponyme maya non identifié avec certitude. Comme la plupart des localités de la péninsule, il s'organise autour d'une ancienne communauté maya convertie et encadrée par les Franciscains, vivant de maïs, de coton et d'une production artisanale locale. La péninsule du Yucatán est en 1712 une des régions les plus densément peuplées en Indiens christianisés de toute la Nouvelle-Espagne.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ Identification précise incertaine — toponyme maya translittéré approximativement sur la Jaillot. Aucune source primaire directe pour cet établissement spécifique.`,
    },

    // ── CONIL ────────────────────────────────────────────────────────────────

    {
        id: 'conil-yucatan',
        nom: 'Conil',
        type: 'ville',
        rang: '3',
        territoire: 'yucatan',
        coords: [2776, 2349],

        contexte: [
            {
                de: 1712,
                texte: `Village côtier sur la côte nord du Yucatán, connu des cartographes depuis les premières explorations espagnoles du XVIe siècle. Conil était une importante ville maya, où Francisco de Montejo s'arrêta au début de la conquête, vers 1528. En 1712, c'est un village de pêcheurs, réduit à une fraction de son importance ancienne après un siècle et demi de colonisation et d'épidémies.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ Le débarquement de Hernández de Córdoba en 1517 eut lieu au cap Catoche, plus à l'est, et non à Conil ; passage de Montejo vers 1528 (à sourcer).
✅ Ville maya importante avant la conquête : établi.
⚠️ État en 1712 : déclin certain, détails peu documentés.`,
    },

    // ── VALLADOLID (YUCATÁN) ─────────────────────────────────────────────────

    {
        id: 'valladolid-yucatan',
        nom: 'Valladolid',
        type: 'ville',
        rang: '2',
        territoire: 'yucatan',
        coords: [2747, 2562],
        // ⚠️ À ne pas confondre avec Valladolid du Michoacán (id: 'valladolid-michoacan').

        contexte: [
            {
                de: 1712,
                texte: `Ville fondée en 1543, puis déplacée en 1545 sur le site de la cité maya de Zaci, dans l'est du Yucatán. Valladolid est le chef-lieu de la région orientale de la péninsule — point de passage obligé entre Mérida et la côte Caraïbe, à la limite des terres tenues par les Espagnols. La ville est entourée de <em>cenotes</em> — puits naturels dans le calcaire karstique — dont dépend tout l'approvisionnement en eau de la région. Les couvents franciscains encadrent les communautés mayas des environs, spécialisées dans le coton et la cire d'abeille.`,
            },
        ],

        population: `~5 000 habitants (dont une forte majorité de Mayas)`,

        note_mj: `⚠️ Fondation 1543, transfert à Zaci en 1545 (à sourcer).
✅ Rôle de chef-lieu de la région orientale, route vers la côte Caraïbe : établi.
✅ Cenotes comme source d'eau unique : établi — caractéristique géologique fondamentale du Yucatán.
⚠️ Population en 1712 : estimation.`,
    },

    // ── SALAMANCA DE BACALAR ─────────────────────────────────────────────────

    {
        id: 'salamanca',
        nom: 'Salamanca de Bacalar',
        type: 'site_hist',
        rade: [2293, 3002],
        rang: '2',
        territoire: 'yucatan',
        coords: [2273, 2970],
        // ⚠️ Mentionné dans carte-data.js (yucatan, note Casafuerte) comme
        // "Salamanca sur la carte". Côte du Belize, face à l'atoll de Turneffe.

        contexte: [
            {
                de: 1712,
                texte: `Une lagune aux sept bleus, des murs mangés par la forêt : Salamanca de Bacalar, fondée en 1544, n'est plus qu'une ruine. Pillée en 1652, elle a été évacuée ; ses habitants vivent depuis dans l'intérieur, à Pachá puis à Chunhuhub. Plus aucun soldat espagnol ne garde cette côte. Les coupeurs de bois anglais y passent à leur guise.`,
            },
            {
                de: 1722,
                texte: `On reparle à Mexico et à Mérida de reprendre Bacalar pour tenir tête aux Anglais. Rien ne se fera avant 1727 : le gouverneur Figueroa y ramènera alors des colons et bâtira le fort San Felipe.`,
            },
        ],


        note_mj: `✅ Pillage du 29 mai 1652, évacuation vers Pachá puis Chunhuhub : Wikipedia EN (1638 Tipu rebellion). Villa « abandonnée au XVIIe siècle » : Redalyc 15264516006.
✅ Repeuplement et fort San Felipe, 1727-1733 : <em>Vegueta</em> 16, 2016. Pas de garnison en 1712.
⚠️ Projet de Casafuerte en 1722 : carte-data.js (yucatan).
🎲 Un mouillage abrité, de l'eau douce, des ruines, personne : une cachette parfaite.`,
    },

    // ── CAMPECHE ───────────────────────────────────────────────────────────

    {
        id: 'campeche',
        nom: 'Campeche',
        type: 'port',
        rade : [2283, 2616],
        territoire: 'yucatan',
        coords: [2314, 2607],

        contexte: `Port d'exportation du bois de teinture — le <em>palo de tinte</em> (bois de campêche, *Haematoxylum campechianum*) dont la sève rouge-violet teint les draps de laine des manufactures européennes. Cette richesse en fait depuis le XVIIe siècle une cible récurrente des flibustiers : Myngs en 1663, Laurent de Graff et Grammont en 1685. La ville porte les cicatrices de ces raids — et les murailles construites en réponse.

L'enceinte fortifiée de Campeche, commencée en 1686 précisément après les raids répétés, est en 1712 l'une des rares villes entièrement ceintes de murailles dans toute l'Amérique espagnole. Huit bastions ponctuent l'enceinte, en forme d'hexagone irrégulier. Les Anglais de la Laguna de Términos coupent du bois de campêche au sud — tension permanente que les autorités du Yucatán n'ont pas les moyens de résoudre.`,

        population: `~6 000 habitants`,

        garnison: `Garnison de l'enceinte : ~300 soldats répartis sur les huit bastions. `,

        note_mj: `⚠️ Raids flibustiers (Myngs 1663, Lorencillo et Grammont 1685) : établis. L'Olonnais fit seulement naufrage près de la ville (à sourcer). Morgan n'est pas encore commandant en 1663 — le raid sur Campeche est conduit par Christopher Myngs.
✅ Enceinte fortifiée commencée en 1686, huit bastions : établi — aujourd'hui classée à l'UNESCO.
✅ Bois de campêche comme richesse principale : établi.
✅ Accès au port (Juan de Dios González, 1766) : les grands navires chargés mouillent à 6 ou 7 lieues ; déchargés, ils approchent à une lieue ou trois quarts de lieue. Deux chenaux mènent au port, avec un pilote. On décharge par 2 brasses et demie à 4 brasses d'eau, soit 4 à 7 m (derrotero de Valderrama, fin XVIIIe siècle). Un navire de 1 270 tonneaux y a déchargé en 1755 : le port reçoit tout le monde, mais les gros restent au large.
✅ Passe pilotée du Pilote Automatique : de la rade vers l'ouest, jusqu'au bord du banc, à une vingtaine de milles de la ville, soit le mouillage des grands navires chargés (6 à 7 lieues). Elle sert aux navires de plus de 5 m de tirant d'eau (3,5 m sous Navigation 4).
⚠️ En jeu, le trajet s'affiche jusqu'au port ; un gros navire chargé s'arrête en fait au bout de la passe, et sa cargaison finit la route sur des allèges. Compter le transbordement en plus.
⚠️ Garnison : estimation d'après Calderón Quijano, <em>Historia de las Fortificaciones en Nueva España (1984)</em> → couvre l'ensemble de la période coloniale — extrapolation pour 1712.
⚠️ Le fort San Miguel, sur la hauteur, date de la fin du XVIIIe siècle : il n'existe pas en 1712 (à sourcer).`,
    },

    {
        id: 'merida',
        nom: 'Mérida',
        capitale: true,
        type: 'ville',
        territoire: 'yucatan',
        coords: [2613, 2435],

        contexte: [
            {
                de: 1712, texte: `Capitale de la capitainerie générale du Yucatán, à l'intérieur de la péninsule, loin de la côte Caraïbe. Ville administrative et épiscopale fondée en 1542 sur les ruines de la cité maya de T'ho.<br>
                Mérida n'est pas un port — son accès à la mer passe par Campeche, à plus de cent cinquante kilomètres au sud-ouest, et par la plage de Sisal, plus proche. C'est depuis Mérida que le gouverneur-capitaine général administre le Yucatán, une capitainerie distincte de la vice-royauté de Mexico.` },
        ],

        population: `~8 000 habitants<br>(dont ~6 000 Mayas)`,

        note_mj: `Mérida n'a pas de fort militaire notable — la défense du Yucatán côté Caraïbe repose sur l'enceinte de Campeche. Entrée présente pour compléter la carte administrative ; faible intérêt narratif direct pour la campagne.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE GUATEMALA
    // ═══════════════════════════════════════════════════════════

    // ── TOCOTALPA ────────────────────────────────────────────────────────────

    {
        id: 'tocotalp-de-ciera',
        nom: 'Tacotalpa de la Sierra',
        label: 'Tacotalpa',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-espagne',
        coords: [1811, 3061],
        // ⚠️ Apparaît sur la Jaillot comme "Tocatalp de Cieria" dans la province de Chiapa.

        contexte: [
            {
                de: 1712,
                texte: `Capitale de la province de Tabasco depuis 1677. Cette année-là, les pirates ont pillé Villahermosa ; l'alcalde mayor et les notables sont venus s'abriter ici, au pied de la sierra, hors de portée des navires. L'église neuve de l'Assomption vient d'être achevée, en 1710. Le cacao des plantations voisines fait vivre la province, mais il descend toujours vers Villahermosa pour embarquer.`,
            },
        ],

        population: `Inconnue`,

        note_mj: `✅ Capitale du Tabasco de 1677 à 1795, à cause des pirates : INAH ; Wikipedia EN (Tacotalpa).
✅ Église de l'Assomption achevée en 1710 (Wikipedia EN).
✅ Le Tabasco relève de la Nouvelle-Espagne, non du Guatemala (FAMSI, dossiers de la révolte de 1712).
🎲 À la fin de 1712, la révolte tzeltale fait rage juste au sud, dans les montagnes du Chiapas.`,
    },

    // ── SOCONUSCO (VILLE) ────────────────────────────────────────────────────

    {
        id: 'sosonusco',
        nom: 'Soconusco',
        type: 'ville',
        rang: '2',
        territoire: 'guatemala',
        coords: [1457, 3299],
        // ⚠️ Distinction importante : la ville de Soconusco apparaît dans la juridiction
        // Guatemala sur la Jaillot, bien que la province de Soconusco soit rattachée
        // administrativement à la Nouvelle-Espagne. Cas symétrique à Chiapa de Corzo
        // (ville dans Nouvelle-Espagne, province dans Guatemala).

        contexte: [
            {
                de: 1712,
                texte: `Bourg côtier sur la côte pacifique méso-américaine, à la frontière entre la Nouvelle-Espagne et la capitainerie générale de Guatemala. La province de Soconusco est réputée pour produire le cacao le plus fin de toute la Nouvelle-Espagne — un produit d'exception, réservé aux tables royales et aux chocolatières des grands d'Espagne, expédié vers Mexico puis Veracruz. Ce statut d'excellence lui vaut une attention particulière de l'administration coloniale, qui surveille étroitement les exportations pour éviter la contrebande vers la Jamaïque ou les comptoirs hollandais.`,
            },
        ],

        population: `~2 000 habitants`,

        note_mj: `✅ Cacao du Soconusco comme production d'excellence : établi (MacLeod, <em>Spanish Central America</em>, 1973).
⚠️ Population en 1712 : estimation.
⚠️ La province dépend de l'Audiencia de Guatemala (à sourcer), comme la dessine la Jaillot.`,
    },

    // ── SANTIAGO DE GUATEMALA ────────────────────────────────────────────────

    {
        id: 'st-iago-de-guatemala',
        nom: 'Santiago de Guatemala',
        capitale: true,
        type: 'ville',
        rang: '1',
        territoire: 'guatemala',
        coords: [1723, 3355],
        // ⚠️ Connue aujourd'hui sous le nom d'Antigua Guatemala.
        // Détruite par les séismes de 1773 et abandonnée — la nouvelle capitale
        // sera transférée à Nueva Guatemala de la Asunción (Guatemala City).

        contexte: [
            {
                de: 1712,
                texte: `Capitale de la capitainerie générale de Guatemala — l'une des plus belles villes coloniales des Amériques, et l'une des plus dangereuses à habiter. Santiago de Guatemala s'étend dans la vallée de Panchoy, dominée par trois volcans : le <strong>Volcán de Agua</strong> au sud, dont une coulée de boue a détruit la première capitale en 1541, et les volcans de Fuego et d'Acatenango à l'ouest, dont les éruptions périodiques couvrent la ville de cendres. Les tremblements de terre sont constants — la ville a été reconstruite plusieurs fois.
<br><br>
Siège de la Real Audiencia de Guatemala, de l'évêché et du capitaine général, Santiago administre un territoire immense : du Chiapas au Nicaragua. Ses rues sont bordées de couvents, d'églises baroques et de palais créoles bâtis en tuf volcanique. La ville exporte indigo, cacao et cochenille vers Veracruz ; elle importe par le Golfo Dulce (le lac Izabal), sur la côte Caraïbe.<br><br>
Toribio de Cosío préside l'Audiencia. À la fin de l'été 1712, il doit quitter la ville pour aller mater la révolte tzeltale du Chiapas.`,
            },
        ],

        population: `~25 000 habitants`,

        note_mj: `✅ Capitale de la capitainerie générale de Guatemala, siège de la Real Audiencia : établi.
✅ Destruction de la première capitale par le Volcán de Agua en 1541 : établi.
✅ Volcans de Agua, Fuego et Acatenango dominant la vallée : établi.
✅ Séismes de 1773 → abandon et transfert à Guatemala City : établi — horizon postérieur à la campagne mais connu des joueurs.
⚠️ Population en 1712 : estimation.
✅ Président en 1712 : Toribio de Cosío (FAMSI, dossiers de la révolte de Cancuc).
⚠️ Évêché seulement : l'archevêché date de 1743 (à sourcer).
🎲 Horizon : le grand séisme de septembre 1717 ruine la ville, et l'on parle déjà de la déplacer (à sourcer).`,
    },

    // ── VOLCÁN DE AGUA (GUATEMALA) ──────────────────────────────────────────

    {
        id: 'vulcan',
        nom: 'Volcán de Agua',
        type: 'site_geo',
        rang: '2',
        territoire: 'guatemala',
        coords: [1757, 3329],
        // ⚠️ La Jaillot indique simplement "Vulcan" à proximité de Santiago
        // de Guatemala. Le Volcán de Agua (3 760 m) est le plus proche de la
        // capitale et le plus chargé d'histoire — c'est lui qui a détruit la
        // première capitale en 1541.

        contexte: [
            {
                de: 1712,
                texte: `Stratovolcan de 3 760 mètres dominant la vallée de Panchoy au sud de Santiago de Guatemala — visible depuis la capitale et depuis toute la plaine environnante. Le Volcán de Agua doit son nom à la catastrophe de 1541 : après des jours de pluies diluviennes, une coulée de boue et de débris dévale ses pentes et engloutit la première capitale du Guatemala (Ciudad Vieja) en quelques minutes, tuant plusieurs centaines de personnes dont Beatriz de la Cueva, gouverneure depuis deux jours seulement.
<br><br>
En 1712, le Volcán de Agua dort : aucune éruption n'est connue — mais ses voisins, le Fuego et l'Acatenango, fument régulièrement. La population de Santiago vit sous le regard de ces trois volcans, habituée aux tremblements de terre qui secouent la vallée plusieurs fois par an.`,
            },
        ],

        note_mj: `✅ Catastrophe de 1541, destruction de Ciudad Vieja par coulée de débris : établi.
✅ Beatriz de la Cueva, gouverneure tuée dans la catastrophe : établi.
⚠️ 1541 fut une coulée de boue, non une éruption ; le Volcán de Agua n'a pas d'éruption historique connue. Fuego actif (à sourcer).
✅ Volcán de Fuego et Acatenango visibles depuis Santiago : établi.`,
    },

    // ── SAN SALVADOR ─────────────────────────────────────────────────────────

    {
        id: 'st-salvador',
        nom: 'San Salvador',
        type: 'ville',
        rang: '1',
        territoire: 'guatemala',
        coords: [1970, 3596],

        contexte: [
            {
                de: 1712,
                texte: `Chef-lieu de l'alcaldía mayor de San Salvador, dans les hautes terres volcaniques du Salvador actuel. Fondée en 1525, la ville a été déplacée plusieurs fois à cause des tremblements de terre — une réalité permanente de cette région sismique. San Salvador est le centre administratif d'une province dont la richesse principale est l'<strong>indigo</strong> (<em>añil</em>) — la teinture bleue produite par les communautés indiennes pipiles sous le régime du repartimiento et exportée vers Veracruz puis l'Europe. L'indigo du Salvador est, au début du XVIIIe siècle, l'une des principales sources de colorant bleu pour les manufactures textiles européennes.`,
            },
        ],

        population: `~8 000 habitants`,

        note_mj: `✅ Fondation 1525, déplacements successifs dus aux séismes : établi.
✅ Indigo (añil) comme richesse principale de la province : établi (MacLeod, <em>Spanish Central America</em>, 1973).
⚠️ Population en 1712 : estimation.`,
    },

    // ── LA TRINIDAD ─────────────────────────────────────────────

    {
        id: 'la-trinidad-guatemala',
        nom: 'Sonsonate (La Trinidad)',
        type: 'port',
        rang: '2',
        territoire: 'guatemala',
        coords: [1936, 3613],
        rade: [1938, 3640],
        population: `Inconnue`,
        tags: ['Acajutla', 'Santísima Trinidad de Sonsonate'],
        // ⚠️ Identification incertaine. Apparaît sur la Jaillot juste en aval de San Salvador,
        // à l'embouchure du fleuve non nommé qui traverse la province — probablement le río Lempa
        // ou un cours d'eau côtier proche. Pourrait correspondre à l'emplacement actuel
        // de La Libertad ou de Sonsonate. Position côtière Pacifique.

        contexte: [
            {
                de: 1712,
                texte: `Villa de la Santísima Trinidad de Sonsonate, fondée vers 1552 au milieu des cacaoyers. Son alcalde mayor tient aussi <strong>Acajutla</strong>, la plage où mouillent les navires de la mer du Sud : c'est le grand port de la région sur le Pacifique. Le cacao, l'indigo et le baume y embarquent ; le vin du Pérou y débarque, souvent sans que le roi en sache rien.`,
            },
        ],

        note_mj: `✅ « La Trinidad » = Santísima Trinidad de Sonsonate, fondée en 1552-1553, alcaldía mayor dont dépend Acajutla, principal port de la région sur le Pacifique : Universitat de Barcelona (diposit.ub.edu, 566794) ; Wikipedia.
✅ La Jaillot écrit d'ailleurs « Acaxutla » juste à l'ouest. L'ancienne fiche y voyait un fort inconnu.
⚠️ La ville réelle est à quelques lieues de la mer ; la Jaillot la pose sur la côte. La rade tient lieu d'Acajutla.
⚠️ Nature exacte des marchandises et de la fraude en 1712 : à sourcer.`,
    },

    // ── SAN MIGUEL ───────────────────────────────────────────────────────────

    {
        id: 'st-michel',
        nom: 'San Miguel de la Frontera',
        label: 'San Miguel',
        type: 'ville',
        rang: '3',
        territoire: 'guatemala',
        coords: [2124, 3733],

        contexte: [
            {
                de: 1712,
                texte: `Chef-lieu de la province orientale du Salvador, à la frontière avec le Honduras. Fondée en 1530 comme poste avancé de la conquête espagnole vers le Nicaragua, San Miguel de la Frontera — "de la Frontière" — garde les routes terrestres entre le Guatemala, le Honduras et le Nicaragua. La ville vit de l'élevage et d'un commerce de transit ; elle est aussi le point de départ des routes vers le golfe de Fonseca et ses ports Pacifique.`,
            },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Fondation 1530, rôle de poste frontière : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── AMAPALA (GOLFE DE FONSECA) ───────────────────────────────────────────

    {
        id: 'amapal',
        nom: 'Amapala',
        type: 'port',
        rade : [2191, 3773],
        rang: '2',
        territoire: 'guatemala',
        coords: [2189, 3768],
        // ⚠️ Apparaît sur la Jaillot comme "Amapal". Port sur l'île volcanique
        // del Tigre, dans le golfe de Fonseca (côte Pacifique, Honduras actuel).

        contexte: [
            {
                de: 1712,
                texte: `Port naturel sur l'île volcanique del Tigre, dans le golfe de Fonseca — la seule baie Pacifique partagée entre le Honduras, le Nicaragua et le Salvador actuel. Aucune ville espagnole : quelques hameaux indiens, et des souvenirs de flibustiers. De 1684 à 1688, les Anglais puis les Français ont fait de cette baie leur repaire, à l'abri des vents et des Espagnols. Les derniers y ont brûlé leurs navires en janvier 1688, avant de rejoindre la mer des Caraïbes à pied. Île volcanique aux pentes abruptes, elle offre un mouillage protégé et de l'eau douce.`,
            },
        ],

        population: `Quelques hameaux indiens ; aucune ville`,

        note_mj: `✅ Île del Tigre dans le golfe de Fonseca, repaire de flibustiers de 1684 à 1688, navires brûlés en janvier 1688 : établi (Burney, <em>History of the Buccaneers of America</em>).
⚠️ La ville d'Amapala ne date que de 1833 (à sourcer).
⚠️ Population en 1712 : non documentée.
🎲 Une baie immense, vide et abritée : le repaire est à reprendre.`,
    },

    // ── CHOLUTECA (XERES) ────────────────────────────────────────────────────

    {
        id: 'xeres',
        nom: 'Choluteca (Jerez)',
        label: 'Choluteca',
        type: 'ville',
        rang: '3',
        territoire: 'guatemala',
        coords: [2338, 3808],
        tags: ['Xeres'],
        // ⚠️ Apparaît sur la Jaillot comme "Xeres" dans le sud du Honduras.
        // Choluteca est la ville la mieux documentée de cette région pour la période —
        // "Jerez" ou "Xerez" est le nom alternatif porté par plusieurs bourgs d'Amérique centrale.

        contexte: [
            {
                de: 1712,
                texte: `Bourg du Honduras méridional, dans la plaine côtière Pacifique à l'est du golfe de Fonseca. Fondée en 1535 sous le nom de Villa de Jerez de la Frontera de Choluteca, la ville est le centre administratif de la région méridionale du Honduras. Son économie repose sur l'élevage extensif — les grandes haciendas de la vallée du río Choluteca approvisionnent en bétail les ports et les mines de toute l'Amérique centrale. Éloignée des côtes Caraïbes, elle n'entre dans les circuits de la piraterie qu'indirectement.`,
            },
        ],

        population: `~3 000 habitants`,

        note_mj: `⚠️ Identification de "Xeres" avec Choluteca : hypothèse la plus plausible géographiquement — Choluteca est la ville principale du Honduras méridional pour cette période. Une autre localité nommée Jerez pourrait correspondre, mais n'est pas identifiée avec certitude.
⚠️ Population en 1712 : estimation.`,
    },

    // ── CIUDAD REAL (CHIAPAS) ─────────────────────────────────────────────────

    {
        id: 'chiapa-ciudad-real',
        nom: 'Chiapa (Ciudad Real)',
        label: 'Chiapa',
        type: 'ville',
        rang: '2',
        territoire: 'guatemala',
        coords: [1615, 3016],
        // ⚠️ La province de Chiapas est dans le bloc Guatemala (carte-data.js).
        // La carte Jaillot indique "Chiapa ou Ciudad Real" — deux noms pour la même ville.
        // À ne pas confondre avec Chiapa de Corzo (ville indienne plus au nord,
        // qui donne son nom à la province mais apparaît dans la juridiction Nouvelle-Espagne).

        contexte: [
            {
                de: 1712,
                texte: `Capitale de la province de Chiapas dans les hautes terres mayas, à plus de 2 000 mètres d'altitude. Fondée en 1528 par Diego de Mazariegos — connue aujourd'hui sous le nom de San Cristóbal de las Casas, qu'elle prendra en 1848 en hommage à l'évêque dominicain Bartolomé de las Casas, qui en fit sa base pour défendre les droits des Indiens au XVIe siècle. Le diocèse de Chiapas, créé en 1539, est l'un des plus anciens du continent — et l'un des plus pauvres. L'économie repose sur le travail forcé des communautés mayas tzotziles et tzeltales dans les <em>obrajes</em> textiles et les haciendas d'élevage.<br><br>
<strong>La révolte de 1712 :</strong> à l'été, une jeune Indienne de Cancuc dit avoir vu la Vierge. Les villages tzeltals se soulèvent, chassent les prêtres et marchent contre les Espagnols. Ciudad Real tremble jusqu'à ce que le président du Guatemala reprenne Cancuc, le 21 novembre.`,
            },
        ],

        population: `~5 000 habitants (dont une majorité d'Indiens mayas)`,

        note_mj: `✅ Fondation 1528, nom Ciudad Real : établi.
✅ Las Casas et création du diocèse de Chiapas en 1539 : établi.
✅ Population maya tzotzile et tzeltale, obrajes textiles : établi.
⚠️ Population précise en 1712 : estimation.
✅ Révolte tzeltale de Cancuc, été-automne 1712, brisée le 21 novembre par Toribio de Cosío : FAMSI ; Wikipedia EN.`,
    },

    // ── COBÁN (VERA PAZ) ─────────────────────────────────────────────────────

    {
        id: 'coban-vera-pax',
        nom: 'Cobán (Vera Pax)',
        label: 'Cobán',
        type: 'ville',
        rang: '2',
        territoire: 'guatemala',
        coords: [1794, 3172],
        // ⚠️ La province de Vera Paz n'est pas nommée sur la Jaillot — frontières
        // dessinées sans toponyme. Cobán est la capitale historique de la Vera Paz dominicaine.

        contexte: [
            {
                de: 1712,
                texte: `Capitale de la Vera Paz — "la vraie paix" — province créée au XVIe siècle comme expérience de colonisation sans violence sous l'impulsion de Bartolomé de las Casas : les Dominicains s'installeraient seuls parmi les Mayas Q'eqchi' pour les convertir par la seule persuasion, sans soldats. L'expérience tient pendant dix ans (1537–1547). Cobán, fondée en 1538, en devient le centre administratif.
<br><br>
En 1712, l'idéal fondateur est lointain : les Dominicains gèrent leurs missions comme n'importe quelle province coloniale. Cobán reste une ville profondément maya, enclavée dans les hautes terres du Guatemala, sans accès maritime ni ressources minières — trop éloignée et trop pauvre pour figurer souvent dans les archives de Madrid.`,
            },
        ],

        population: `~3 000 habitants (population majoritairement maya Q'eqchi')`,

        note_mj: `✅ Expérience de colonisation pacifique de Las Casas 1537–1547 : établi (Las Casas, <em>Historia de las Indias</em> ; Wagner & Parish, 1967).
✅ Fondation de Cobán en 1538 : établi.
⚠️ Situation en 1712 : peu documentée — province marginale dans les archives coloniales.
⚠️ Population : estimation très approximative.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE HONDURAS
    // ═══════════════════════════════════════════════════════════

    // ── AMALIGUA ─────────────────────────────────────────────────────────────

    {
        id: 'amaligua',
        nom: 'Santo Tomás de Castilla',
        label: 'Santo Tomás',
        type: 'port',
        rade : [2267, 3209 ],
        rang: '2',
        territoire: 'honduras',
        coords: [2251, 3219],
        tags: ['Amaligua'],

        contexte: [
            {
                de: 1712,
                texte: `Port de la baie d'Amatique, près de l'embouchure du río Dulce. Le président Alonso Criado de Castilla, dont il porte le nom, le fonde en 1604 pour remplacer Puerto Caballos. L'espoir dure peu : le terrain est pauvre, et les navires préfèrent entrer dans le Golfo Dulce, où les entrepôts des Bodegas sont gardés par le château de San Felipe.
<br><br>
En 1712, il reste une belle rade profonde, quelques cases et des entrepôts en ruine. Les navires qui attendent d'entrer dans le río Dulce y mouillent parfois.`,
            },
        ],

        population: `Quelques dizaines d'habitants au plus`,

        note_mj: `✅ Fondation de Santo Tomás de Castilla en 1604 par le gouverneur Alonso Criado de Castilla : établi (Thompson, 1958 ; cité dans CEMCA).
✅ Port vite éclipsé par le Golfo Dulce et ses Bodegas (<em>Yaxkin</em>). ⚠️ État exact en 1712 : non documenté.
⚠️ Territoire corrigé en 'guatemala' — le port est géographiquement en territoire guatémaltèque bien que la Jaillot le place dans la zone Honduras.
✅ « Amaligua » sur la Jaillot = Amatique, le nom de la baie.
⚠️ "P. de Higneras" sur la Jaillot : désignation cartographique du même mouillage — étymologie et origine du nom "Higüeras" pour cette côte non confirmées par source primaire.`,
    },


    // ── PORTA DOMAS (PUERTO CABALLOS ?) ──────────────────────────────────────

    {
        id: 'porta-domos',
        nom: 'Puerto Caballos',
        label: 'Porta Domos',
        type: 'port',
        rade : [2327, 3243],
        rang: '2',
        territoire: 'honduras',
        coords: [2316, 3270],
        tags: ['Porta Domos', 'Puerto Cortés'],
        // ⚠️ "Porta Domos" sur la Jaillot — identification confirmée avec Puerto Cortés
        // (Puerto Caballos colonial) : principal port Caraïbe du Honduras, débouché
        // maritime de San Pedro Sula. La phonétique reste inexpliquée.

        contexte: [
            {
                de: 1712,
                texte: `Ancien grand port de la côte Caraïbe hondurienne, débouché maritime de la vallée de la Sula et de San Pedro Sula. Connu sous le nom colonial de Puerto Caballos — "port des chevaux", en référence aux premiers débarquements de montures espagnoles sur cette côte — c'est par ici que passait au XVIe siècle le commerce du Guatemala. Trop exposé aux corsaires, il a été délaissé à partir de 1604 pour Santo Tomás, puis pour le Golfo Dulce. Il n'y vient plus que des caboteurs et des contrebandiers. Le port est protégé par le cap Tres Puntas au nord-est, qui lui offre un abri naturel contre les houles caraïbes.`,
            },
        ],

        population: `Quelques dizaines d'habitants (estimation)`,

        note_mj: `✅ Puerto Caballos (Puerto Cortés) comme principal port Caraïbe du Honduras au XVIe siècle, délaissé après 1604 : établi.
✅ Identification confirmée par la position sur la Jaillot (en amont du cap Tres Puntas) et par la présence de San Pedro Sula dans les terres comme ville de l'arrière-pays.
⚠️ Phonétique "Porta Domos" → "Puerto Caballos" : non expliquée — déformation cartographique importante.`,
    },

    // ── PORTA DE SAL ─────────────────────────────────────────────────────────

    {
        id: 'porta-de-sal',
        nom: 'La Ceiba (Porta de Sal)',
        label: 'Porta de Sal',
        type: 'port',
        rade: [2484, 3270],
        rang: '3',
        territoire: 'honduras',
        coords: [2478, 3296],
        // ⚠️ "Sal River" sur la Jaillot = probable río Cangrejal (La Ceiba actuelle).
        // Identification cohérente avec la position entre Puerto Cortés et Trujillo.

        contexte: [
            {
                de: 1712,
                texte: `Mouillage côtier à l'embouchure d'une rivière descendant des montagnes honduriennes vers la Caraïbe — le "Sal River" de la Jaillot, probablement le río Cangrejal. Ce point de la côte offre un abri modeste aux petits navires de cabotage entre Puerto Cortés à l'ouest et Trujillo à l'est. L'arrière-pays montagneux est peu colonisé — quelques missions et villages lencas dans les vallées intérieures. La plage de La Ceiba sera un port plus actif au XIXe siècle avec le développement des bananeries, mais en 1712 c'est un simple mouillage de passage.`,
            },
        ],

        population: `Quelques dizaines d'habitants`,

        note_mj: `⚠️ Identification "Sal River" = río Cangrejal (La Ceiba) : plausible d'après la position sur la Jaillot entre Puerto Cortés et Trujillo. "Sal" pourrait être une déformation ou une traduction partielle du nom local.
⚠️ La Ceiba ne devient un port notable qu'au XIXe siècle — en 1712, simple mouillage de passage.`,
    },

    // ── COMAYAGUA ────────────────────────────────────────────────────────────

    {
        id: 'valladolid-o-comayagua',
        nom: 'Comayagua',
        capitale: true,
        type: 'ville',
        rang: '1',
        territoire: 'honduras',
        coords: [2535, 3515],
        // ⚠️ La Jaillot indique "Valladolid o Comayagua" — les deux noms désignent
        // la même ville : fondée sous le nom de Valladolid en 1537, rebaptisée
        // Comayagua peu après.

        contexte: [
            {
                de: 1712,
                texte: `Capitale de la province du Honduras, fondée en 1537 dans une vallée de l'intérieur à mi-chemin entre les deux côtes. Rebaptisée rapidement Comayagua après sa fondation sous le nom de Valladolid, elle est le siège de l'évêché du Honduras depuis 1561 et le centre administratif de la province. La ville vit de l'élevage extensif, de quelques mines d'argent en activité décroissante, et du commerce avec les ports des deux côtes.
<br><br>
Comayagua est éloignée de la mer — de longues journées de mule, vers la côte Caraïbe au nord comme vers le golfe de Fonseca au sud. Cette position centrale en fait un nœud administratif, mais lui confère une provincialité tranquille, loin des turbulences de la côte Caraïbe et de la piraterie qui l'anime.`,
            },
        ],

        population: `~6 000 habitants`,

        note_mj: `✅ Fondation 1537, siège épiscopal depuis 1561 : établi.
✅ Double nom Valladolid/Comayagua sur les sources anciennes : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── SAINT-GEORGES (RÍO AGUÁN) ────────────────────────────────────────────

    {
        id: 'st-georges-honduras',
        nom: 'Olanchito (San Jorge)',
        label: "St Georges",
        type: 'ville',
        rang: '3',
        territoire: 'honduras',
        coords: [2839, 3388],
        // ⚠️ Sur la "Xagua River" de la Jaillot — probablement le río Aguán
        // (aussi orthographié Xagua, Aguan sur les cartes anciennes),
        // qui se jette dans la mer des Caraïbes près de Trujillo.
        // Présence anglaise probable — le nom "Saint-George's" suggère un établissement
        // britannique ou une désignation anglaise d'un mouillage utilisé depuis la Jamaïque.

        contexte: [
            {
                de: 1712,
                texte: `San Jorge de Olanchito, petit bourg d'éleveurs dans la vallée de l'Aguán, sur la route de Trujillo. Il a été peuplé par les survivants de San Jorge de Olancho, la ville de l'or engloutie en 1611 au pied du mont Boquerón. On raconte que ses habitants avaient préféré mettre leur or sur leurs mules que sur la couronne de la Vierge.`,
            },
        ],

        population: `Quelques centaines d'habitants (estimation)`,

        note_mj: `✅ « St Georges » sur la Jaillot = San Jorge de Olanchito, bourg de l'intérieur à une vingtaine de lieues de Trujillo : Wikipedia EN (Olanchito) ; EcuRed. L'ancienne fiche y voyait un mouillage anglais, sans source.
✅ Repeuplement après la destruction de San Jorge de Olancho en 1611 : mêmes sources.
⚠️ Pas de rade : la ville est dans les terres, et rien n'atteste qu'on y montait par le fleuve.
⚠️ L'histoire de la couronne est une légende locale (à sourcer).`,
    },

    // ── SAN JORGE DE OLANCHO ─────────────────────────────────────────────────

    {
        id: 'comajagua-st-iago-de-olancho',
        nom: 'Olancho (Juticalpa)',
        type: 'ville',
        rang: '2',
        territoire: 'honduras',
        coords: [2852, 3499],
        // ⚠️ La Jaillot indique "Comajagua ou St Iago de Olancho" — la Jaillot
        // amalgame deux villes distinctes : Comayagua (capitale, voir entrée dédiée)
        // et San Jorge de Olancho (vallée d'Olancho, à l'est).

        contexte: [
            {
                de: 1712,
                texte: `La vallée d'Olancho, dans les hautes terres à l'est de Comayagua. Sa capitale, San Jorge de Olancho, vivait de l'or des rivières jusqu'à ce que la montagne la détruise, en 1611. Une partie des survivants s'est regroupée à Juticalpa, bourg d'éleveurs. On lave encore un peu d'or. La vallée est enclavée, et personne à Comayagua ne sait bien ce qui s'y passe. Les Indiens jicaques et pech des forêts voisines n'obéissent à personne.`,
            },
        ],

        population: `Inconnue`,

        note_mj: `✅ Mines d'or d'Olancho : établi — exploitées depuis le XVIe siècle, en déclin au XVIIIe.
⚠️ La Jaillot amalgame Comayagua et Olancho sous un même nom — deux villes distinctes dans la réalité.
⚠️ Population en 1712 : estimation.
✅ San Jorge de Olancho détruite en 1611 (mont Boquerón) ; survivants à Olanchito et Juticalpa : Wikipedia EN (Olanchito) ; EcuRed. La ville n'existe donc plus en 1712.`,
    },

    // ── NUEVA SEGOVIA ────────────────────────────────────────────────────────

    {
        id: 'nueva-segovia',
        nom: 'Nueva Segovia',
        type: 'ville',
        rang: '2',
        territoire: 'honduras',
        coords: [2912, 3686],
        // ⚠️ Nueva Segovia apparaît dans la juridiction Honduras sur la Jaillot.
        // Fondée dans le nord du Nicaragua actuel (aujourd'hui Ocotal),
        // elle relève administrativement de la province du Nicaragua
        // mais sa position cartographique la place dans la zone Honduras.
        // territoire: 'honduras' retenu pour coller à la Jaillot.

        contexte: [
            {
                de: 1712,
                texte: `Bourg minier fondé en 1543 dans les hautes terres de la frontière Honduras-Nicaragua. Nueva Segovia a été fondée pour exploiter les mines d'or et d'argent de la région — une richesse qui a décliné depuis le XVIe siècle mais qui justifie encore la présence d'un poste administratif. Enclavée dans la sierra, loin des côtes et des routes commerciales principales, elle est une des villes les plus isolées de toute l'Amérique centrale espagnole.<br><br>
Le río Coco naît tout près et descend jusqu'au cap Gracias a Dios. En janvier 1688, des flibustiers français et anglais venus du Pacifique passent par ici, puis rejoignent la mer des Caraïbes en radeau par ce fleuve.`,
            },
        ],

        population: `~2 000 habitants`,

        note_mj: `✅ Fondation 1543, vocation minière : établi.
⚠️ La Jaillot la place dans la zone Honduras bien qu'elle relève du Nicaragua administrativement — territoire: 'honduras' retenu pour la cohérence cartographique.
⚠️ Population en 1712 : estimation.
✅ Passage des flibustiers le 11 janvier 1688, puis descente du fleuve : Burney, <em>History of the Buccaneers of America</em>.
🎲 C'est la route de fuite idéale entre les deux mers.`,
    },

    // ── SAN PEDRO SULA ───────────────────────────────────────────────────────────

    {
        id: 'san-pedro',
        nom: 'San Pedro Sula',
        label: 'San Pedro',
        type: 'ville',
        rang: '2',
        territoire: 'honduras',
        coords: [2411, 3378],

        contexte: [
            {
                de: 1712,
                texte: `Ville fondée en 1536 dans la fertile vallée de la Sula, entre les montagnes honduriennes et la côte Caraïbe. Pillée et brûlée par L'Olonnais dans les années 1660, San Pedro Sula n'est plus qu'un petit bourg. Ses marchés redistribuent encore l'indigo, le cacao et le bois précieux de l'arrière-pays vers Puerto Cortés (Puerto Caballos), à quelques lieues au nord. La vallée de la Sula est l'une des plus productives du Honduras colonial : ses rivières irriguent des cultures de maïs, de cacao et de cannes à sucre, et ses forêts fournissent le bois de construction et de teinture exporté vers l'Espagne.`,
            },
        ],

        population: `Quelques centaines d'habitants (estimation)`,

        note_mj: `✅ Fondation 1536 dans la vallée de la Sula : établi.
✅ Rôle de centre commercial de l'arrière-pays hondurien, débouché sur Puerto Cortés : établi géographiquement.
✅ Sac par L'Olonnais dans les années 1660 : Exquemelin.
⚠️ Population en 1712 : inconnue.`,
    },

    // ── LAC IZABAL / EL GOLFETE ──────────────────────────────────────────────────

    {
        id: 'lac-izabal',
        nom: 'Lac Izabal',
        type: 'site_geo',
        rang: '2',
        territoire: 'guatemala',
        coords: [2028, 3209],
        rade : [2028, 3209], // repère fluvial (étape 3d, 20/12/2026)
        // ⚠️ Dessiné sans nom sur la Jaillot mais représenté sans ambiguïté.
        // Le lac Izabal est le plus grand lac du Guatemala actuel, relié à la
        // mer des Caraïbes par El Golfete et le río Dulce.

        contexte: [
            {
                de: 1712,
                texte: `Le plus grand lac du Guatemala, relié à la mer des Caraïbes par une succession de plans d'eau — El Golfete d'abord, puis le canyon du río Dulce, avant d'atteindre la côte dans la baie d'Amatique. Ce système lacustre est la principale voie d'accès maritime à l'intérieur de la capitainerie générale de Guatemala depuis la Caraïbe : les marchandises débarquées à la côte remontent par pirogue le río Dulce, traversent El Golfete, puis le lac Izabal, avant d'être chargées sur des mules pour la route terrestre vers Santiago de Guatemala.
<br><br>
À l'entrée du lac, là où le chenal se resserre, le petit <strong>Castillo de San Felipe</strong> barre la route aux pirates. Les rives sont peu peuplées par les Espagnols — quelques haciendas d'élevage et des missions parmi les Mayas q'eqchi' de l'arrière-pays. Le canyon du río Dulce, aux parois calcaires de trente mètres de hauteur couvertes de végétation tropicale, est l'un des paysages les plus spectaculaires de toute l'Amérique centrale. Les pirates et les flibustiers qui connaissent cette route y trouvent un refuge presque impénétrable, tant qu'ils restent en aval du château.`,
            },
        ],

        note_mj: `✅ Lac Izabal comme plus grand lac du Guatemala, relié à la Caraïbe par le río Dulce et El Golfete : établi géographiquement.
✅ Route fluviale vers l'intérieur du Guatemala via le río Dulce : établi.
⚠️ Castillo de San Felipe, au resserrement du lac, bâti vers 1651 (à sourcer). Garnison de 1712 inconnue.
🎲 Le canyon du río Dulce est un terrain de jeu narratif exceptionnel — étroit, impossible à surveiller, bordé de falaises, fréquenté par des pirogues indiennes et des navires qui cherchent à ne pas être vus.`,
    },

    // ── GRACIAS (PRIMERA CAPITAL DE HONDURAS) ────────────────────────────────────

    {
        id: 'gratios-o-dios',
        nom: 'Gracias (Villa de Gracias a Dios)',
        label: 'Gracias',
        type: 'ville',
        rang: '2',
        territoire: 'honduras',
        coords: [2235, 3430],
        // ⚠️ "Gratios o Dios" sur la Jaillot, en remontant le "R. Pech" (río Patuca)
        // depuis la côte, non loin de la frontière avec l'Audience de Guatemala.
        // Identification avec Gracias (Lempira) confirmée par la position.

        contexte: [
            {
                de: 1712,
                texte: `Ville fondée en 1536 dans les montagnes de Lempira — la première capitale du Honduras colonial et siège de la première Audiencia d'Amérique centrale (1544). Son nom complet, "Villa de Gracias a Dios", commémore le soulagement des conquistadors lorsqu'ils ont enfin trouvé une plaine propice à l'établissement après des mois d'errance dans les sierras honduriennes. La Real Audiencia de los Confines, installée ici en 1544, administrait alors toute l'Amérique centrale — avant d'être transférée à Santiago de Guatemala en 1549, laissant Gracias à son isolement montagnard.
<br><br>
En 1712, Gracias est une ville de second rang — chef-lieu d'une province montagneuse productrice d'élevage et de quelques mines d'argent, sur la route entre Comayagua et les provinces du Guatemala. Sa gloire passée de capitale est lointaine, mais son couvent franciscain et sa cathédrale témoignent encore de cette période fondatrice.`,
            },
        ],

        population: `~3 000 habitants`,

        note_mj: `✅ Fondation 1536, première capitale du Honduras : établi.
✅ Siège de la Real Audiencia de los Confines en 1544, transférée à Santiago de Guatemala en 1549 : établi.
✅ Étymologie du nom — soulagement des conquistadors après leur errance dans la sierra : établi (tradition documentée).
⚠️ Population en 1712 : estimation.`,
    },

    // ── TRUJILLO (HONDURAS) ───────────────────────────────────────

    {
        id: 'trujillo',
        nom: 'Trujillo',
        type: 'port',
        rade : [2930, 3253],
        territoire: 'honduras',
        coords: [2949, 3278],

        contexte: [
            { de: 1712, texte: `Un beau port, un fort en ruine, une ville presque vide. Trujillo fut l'un des premiers ports du Honduras. Les corsaires hollandais et anglais l'ont ravagée entre 1633 et 1643, et ses habitants sont partis dans les terres. En 1712, on n'y croise guère que des Indiens, des pêcheurs de tortues, des coupeurs de bois et des sloops de la Jamaïque. Au-delà vers l'est, c'est la côte Miskito.` },
        ],

        population: `Presque déserte`,

        note_mj: `✅ Ville abandonnée après les attaques de 1633-1643, réoccupée par l'Espagne seulement en 1780 : Library of Congress (countrystudies.us).
⚠️ Présences exactes en 1712 : non documentées.
🎲 De l'eau, un mouillage excellent et aucune autorité : un lieu de rendez-vous évident.`,
    },

    // ═══════════════════════════════════════════════════════════
    // CÔTE MISKITO
    // ═══════════════════════════════════════════════════════════

    // ── CAP GRACIAS A DIOS ───────────────────────────────────────

    {
        id: 'cap-gracias-a-dios',
        nom: 'Cap Gracias a Dios',
        capitale: true,
        type: 'port',
        rade : [3559, 3436],
        territoire: 'cote-miskito',
        coords: [3568, 3452],

        contexte: [
            { de: 1712, texte: `Pointe extrême orientale de la côte hondurienne, où le littoral s'infléchit vers le sud. Siège de fait du roi Miskito, investi à Spanish Town (Jamaïque) mais résidant ici. Le Cap est le nœud de toute navigation sur la côte Miskito : les sloops jamaïcains qui viennent troquer armes et rhum contre bois et tortues y font escale. Pas d'établissement européen permanent — quelques cases, un mouillage, et la présence du roi avec ses guerriers.` },
        ],

        population: `Quelques centaines de Miskitos autour du cap.`,

        note_mj: `✅ Cap Gracias a Dios comme siège du roi Miskito : établi (Wikipedia EN, Miskito people).
✅ Investiture du roi à Spanish Town, Jamaïque : établi.
⚠️ Roi en 1712 : sans doute Jeremy Ier, donné comme régnant d'environ 1687 à 1718 (à sourcer).
✅ Le río Coco, qui débouche ici, a servi de sortie aux flibustiers venus du Pacifique en 1688 (Burney).`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE NICARAGUA
    // ═══════════════════════════════════════════════════════════

    // ── LA POSSESSION ───────────────────────────────────────

    {
        id: 'la-possession',
        nom: 'El Realejo (La Possession)',
        label: 'La Possession',
        type: 'port',
        rang: '2',
        territoire: 'nicaragua',
        coords: [2392, 3887],
        rade: [2377, 3881],
        tags: ['Realejo', 'Ria Lexa', 'Puerto de la Posesión', 'Chinandega'],
        // "La Possession" sur la Jaillot = Puerto de la Posesión, premier nom d'El Realejo.
        // La carte écrit d'ailleurs « …alejo » dans l'eau, devant la ville.

        contexte: [
            {
                de: 1712,
                texte: `Principal port du Nicaragua sur la mer du Sud, au fond d'un dédale de criques et de marécages réputé malsain. Andrés Niño en prend possession pour la Couronne en 1522, d'où son premier nom, <em>Puerto de la Posesión</em> ; la ville est fondée peu après, en 1534. On y construit et on y répare des navires.
<br><br>
El Realejo est aussi la porte de León, à une vingtaine de milles dans les terres. Les flibustiers le savent : en août 1685, Edward Davis y laisse ses canots pour aller brûler León, puis des flibustiers incendient la ville contre son avis. Les Anglais l'appellent <em>Ria Lexa</em>.`,
            },
        ],

        note_mj: `✅ Puerto de la Posesión = El Realejo, nommé par Andrés Niño en 1522, villa fondée en 1534 : établi (UNAN Managua ; Noguera, <em>Archivalia</em>, 2009).
✅ Principal port et chantier naval du Nicaragua sur le Pacifique : établi (INAH, <em>Boletín de Monumentos</em>).
✅ Raid de 1685 sur León par Ria Lexa, puis incendie des deux villes : établi (Burney, <em>History of the Buccaneers of America</em>).
⚠️ État du port vers 1712 : non documenté. L'envasement et les raids le font décliner, sans date précise.
⚠️ Population : inconnue. L'ancienne fiche identifiait La Possession à Chinandega, bourg voisin.`,
    },

    // ── LEÓN ─────────────────────────────────────────────────────────────────

    {
        id: 'leon-nicaragua',
        nom: 'León',
        capitale: true,
        type: 'ville',
        rang: '2',
        territoire: 'nicaragua',
        coords: [2533, 3898],
        // ⚠️ La première León (León Viejo) a été détruite par l'éruption du Momotombo
        // en 1610. La ville a été reconstruite à son emplacement actuel, à ~30 km à l'ouest.
        // En 1712, "León" désigne la ville reconstruite.

        contexte: [
            {
                de: 1712,
                texte: `Capitale du Nicaragua espagnol, siège de l'évêché et de l'administration provinciale. La première León, fondée en 1524 au pied du Momotombo, a été abandonnée en 1610 après les éruptions et les tremblements de terre qui l'ont rendue inhabitable — un déplacement traumatique dont la mémoire reste vive. La ville reconstruite s'organise autour de sa cathédrale et de ses couvents dans une plaine ouverte, à une vingtaine de milles du Pacifique. León vit de l'élevage et de la production d'indigo et de cacao, embarqués à El Realejo. En août 1685, les flibustiers d'Edward Davis ont remonté cette même route et incendié la ville.`,
            },
        ],

        population: `~8 000 habitants`,

        note_mj: `✅ Fondation de León Viejo en 1524, abandon en 1610 suite aux éruptions du Momotombo : établi.
✅ Siège épiscopal : établi.
⚠️ Population en 1712 : estimation.
✅ Incendie d'août 1685 : Burney, <em>History of the Buccaneers of America</em>.`,
    },

    // ── GRANADA (NICARAGUA) ─────────────────────────────────────────────────────

    {
        id: 'granada-nicaragua',
        nom: 'Granada',
        type: 'port',
        rade : [2802, 3997],
        territoire: 'nicaragua',
        coords: [2772, 4009],

        contexte: [
            { de: 1712, texte: `Ville la plus riche du Nicaragua espagnol, sur la rive occidentale du lac Nicaragua. Sa vulnérabilité structurelle est géographique : le río San Juan relie le lac à la mer des Caraïbes — une voie navigable depuis la côte atlantique jusqu'au cœur de la ville. Morgan l'a remontée en 1665 pour saccager Granada. D'autres flibustiers sont revenus en 1670 ; en avril 1686, c'est du Pacifique que Français et Anglais sont arrivés. Le <strong>Castillo de la Inmaculada Concepción</strong>, établi sur les rapides à mi-parcours du río San Juan (à ~80 km de la côte), est censé barrer cette route — mais la garnison est insuffisante et le fort en mauvais état permanent.` },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Saccage de Granada par Morgan via le río San Juan, 1665 : établi.
✅ Castillo de la Inmaculada Concepción sur les rapides du San Juan, à mi-parcours — distinct de l'embouchure maritime : établi (voir entrée dédiée 'castillo-san-juan').
⚠️ La description initiale plaçait le fort "à l'embouchure" — corrigé : El Castillo est à ~80 km de la côte, sur les rapides qui bloquent la navigation. L'embouchure maritime elle-même n'est pas fortifiée de façon permanente en 1712.
✅ Prise d'avril 1686, depuis le Pacifique : Burney. ⚠️ Raid de 1670 : à sourcer.`,
    },

    // ── NICARAGUA (VILLE) ─────────────────────────────────────────────────────

    {
        id: 'nicaragua-ville',
        nom: 'Nicaragua (Rivas)',
        type: 'ville',
        rang: '2',
        territoire: 'nicaragua',
        coords: [2899, 4048],
        // ⚠️ Ville indiquée sur la Jaillot à l'est de Granada, entre le lac Nicaragua
        // et la frontière avec le Costa Rica, à la même longitude approximative que
        // Nueva Segovia. Pourrait correspondre à Rivas ou à un bourg aujourd'hui disparu
        // portant le nom de la province. Identification incertaine.

        contexte: [
            {
                de: 1712,
                texte: `Bourg de l'isthme de Rivas, entre le lac Nicaragua et le Pacifique — la partie la plus étroite du Nicaragua, où les deux côtes ne sont séparées que d'une vingtaine de kilomètres. Ce couloir naturel est la route la plus courte entre l'Atlantique et le Pacifique en Amérique centrale, empruntée depuis la conquête par les convois transportant les marchandises entre Granada et les ports du Pacifique. En 1712, c'est un bourg agricole vivant de l'élevage et du transit des marchandises.`,
            },
        ],

        population: `~2 000 habitants`,

        note_mj: `⚠️ Identification incertaine : la Jaillot place "Nicaragua" comme ville distincte de Granada, à l'est de celle-ci entre le lac et la frontière Costa Rica. Correspond probablement à Rivas ou à un bourg de l'isthme portant ce nom générique.
⚠️ Population : estimation très approximative.
⚠️ Rivas n'obtient le titre de villa, et son nom, que vers 1720 (à sourcer) : en 1712, on dit encore « Nicaragua ».`,
    },

    // ── MOMBACHO ─────────────────────────────────────────────────────────────

    {
        id: 'mombacho',
        nom: 'Volcan Mombacho',
        label: 'Monbache',
        type: 'site_geo',
        rang: '2',
        territoire: 'nicaragua',
        coords: [2764, 4091],
        // ⚠️ La Jaillot indique "Monbache" pour ce volcan côté Pacifique,
        // au sud de Granada — c'est le vrai Mombacho (dominant le lac Nicaragua).
        // "Le Grand Vulcan de Munbacho" sur la Jaillot désigne en réalité
        // le Momotombo (volcan de León) — confusion cartographique signalée
        // dans l'entrée dédiée 'momotombo'.

        contexte: [
            {
                de: 1712,
                texte: `Volcan dominant la rive ouest du lac Nicaragua, juste au sud de Granada. Le Mombacho culmine à environ 1 300 mètres — visible depuis Granada et depuis le lac sur une grande distance, il sert de repère de navigation aux pirogues et aux brigantins qui sillonnent le lac. Ses flancs sont couverts d'une forêt dense entrecoupée de fumerolles ; la dernière éruption majeure remonte à 1570. En 1712, le volcan est en activité fumerolienne modérée — assez pour inquiéter les habitants de Granada à chaque tremblement de terre.`,
            },
        ],

        note_mj: `✅ Mombacho, volcan dominant Granada et le lac Nicaragua : établi.
✅ Dernière éruption majeure 1570 : établi (Wikipedia EN, Mombacho).
⚠️ La Jaillot l'indique comme "Monbache" et nomme "Le Grand Vulcan de Munbacho" le Momotombo de León — double confusion cartographique. Voir entrée 'momotombo'.
⚠️ État précis en 1712 : activité fumerolienne probable, sans éruption documentée pour la période.`,
    },

    // ── LA TRINIDAD (NICARAGUA) ──────────────────────────────────────────────

    {
        id: 'lastrinidad-nicaragua',
        nom: 'La Trinidad',
        type: 'ville',
        rang: '3',
        territoire: 'nicaragua',
        coords: [3123, 3916],
        // ⚠️ Distinct de la Trinidad du Salvador. Bourg minier
        // du Nicaragua septentrional, dans le département d'Estelí actuel.

        contexte: [
            {
                de: 1712,
                texte: `Bourg minier du nord du Nicaragua, dans les hautes terres entre León et Nueva Segovia. La Trinidad doit son existence aux filons d'or et d'argent de la sierra nicaraguayenne — une richesse modeste mais qui justifie le maintien d'un petit poste colonial dans une région autrement peu peuplée par les Espagnols. Les Indiens sumu et miskito des forêts voisines maintiennent une indépendance de fait que les autorités de León n'ont pas les moyens de contester.`,
            },
        ],

        population: `~1 000 habitants`,

        note_mj: `⚠️ Identification avec La Trinidad (Estelí actuel) : plausible géographiquement, non confirmée par source primaire directe.
⚠️ Population : estimation.`,
    },

    // ── MENA ─────────────────────────────────────────────────────────────────

    {
        id: 'mena-nicaragua',
        nom: 'Mena',
        type: 'ville',
        rang: '3',
        territoire: 'nicaragua',
        coords: [3126, 3952],

        contexte: [
            {
                de: 1712,
                texte: `Bourg de l'intérieur nicaraguayen, non identifié avec certitude dans les sources coloniales. Probablement un petit poste agricole ou minier de l'arrière-pays, mentionné sur la Jaillot sans plus de précision. La région est peu documentée pour le début du XVIIIe siècle.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ Identification incertaine — "Mena" non retrouvé avec certitude dans les sources coloniales nicaraguayennes. Pourrait être un bourg aujourd'hui disparu ou connu sous un autre nom.`,
    },

    // ── CASTILLO DE LA INMACULADA (EL CASTILLO) ──────────────────────────────

    {
        id: 'castillo-san-juan',
        nom: 'Castillo de la Inmaculada Concepción',
        label: 'El Castillo',
        type: 'fort',
        rang: '2',
        territoire: 'nicaragua',
        coords: [3234, 3973],
        // ⚠️ Situé à mi-parcours du río San Juan, sur les rapides qui bloquent
        // la navigation — à ~80 km de l'embouchure maritime et ~130 km de Granada.
        // Correspond au fort indiqué sur la Jaillot "à mi-chemin" du lac et de la mer.
        // L'entrée granada-nicaragua a été corrigée en conséquence.

        contexte: [
            {
                de: 1712,
                texte: `Fort bâti en 1673 sur un promontoire rocheux dominant les rapides du río San Juan, à mi-parcours entre le lac Nicaragua et la mer des Caraïbes. C'est la clé de toute la route fluviale : les rapides rendent la navigation impossible sans débarquement et portage — ce point de rupture de charge est le seul endroit où le trafic entre l'Atlantique et le lac peut être stoppé. Le fort commande ce passage depuis un éperon rocheux de 40 mètres de hauteur.
<br><br>
En 1712, El Castillo est mal entretenu et sous-doté en hommes — le lot commun des postes isolés de la frontière nicaraguayenne. Sa valeur symbolique dépasse sa valeur réelle : il suffit à dissuader les raids improvisés, mais ne résisterait pas à une attaque sérieuse. Trop de ses soldats meurent de fièvre avant d'avoir vu un ennemi.`,
            },
        ],

        garnison: `~60 à 80 soldats. Estimation d'après l'importance stratégique du site et par analogie avec les postes nicaraguayens comparables.`,

        note_mj: `✅ Fondation du Castillo de la Inmaculada Concepción en 1673 : établi.
✅ Position sur les rapides à mi-parcours du río San Juan, ~80 km de la côte : établi — c'est précisément ce qui en fait le verrou de la route fluviale.
⚠️ Hors période : en 1780, les Anglais, dont le jeune Nelson, prennent le fort, puis l'abandonnent, décimés par la maladie. Nelson y tombe malade ; il n'y est pas blessé (à sourcer).
⚠️ Garnison en 1712 : estimation.
Correction connexe : l'entrée granada-nicaragua plaçait incorrectement le fort "à l'embouchure" — corrigé dans villes-data.js.`,
    },

    // ── VILLE AU CONFLUENT SAN JUAN / RÍO FRÍO ───────────────────────────────

    {
        id: 'confluent-san-juan-frio',
        nom: 'Confluent du San Juan',
        type: 'site_geo',
        rang: '3',
        territoire: 'nicaragua',
        coords: [3273, 3944],
        // ⚠️ La Jaillot indique une ville non nommée au confluent du San Juan
        // et du "Rio Cambitto" — probablement le río Frío (frontière actuelle
        // Costa Rica/Nicaragua), point de départ de la navigation vers le lac.
        // Ce confluent est le nœud de la route fluviale San Juan.

        contexte: [
            {
                de: 1712,
                texte: `Point de confluence entre le río San Juan et un affluent majeur venant du sud — probablement le río Frío, qui descend des hautes terres du Costa Rica. Ce confluent marque le début de la portion navigable du San Juan depuis la côte Caraïbe : c'est ici que les embarcations choisissent leur route, vers le lac Nicaragua en remontant le San Juan, ou vers le sud en suivant l'affluent. Un poste de surveillance ou un simple relais de pirogues à cet endroit est plausible, sans qu'un établissement colonial formel soit documenté.`,
            },
        ],

        note_mj: `⚠️ Ville non nommée sur la Jaillot à ce confluent — probablement un simple relais ou poste de surveillance, pas un établissement colonial notable. Identification du "Rio Cambitto" avec le río Frío : hypothèse géographique, non confirmée.`,
    },

    // ── GRACIAS A DIOS (NICARAGUA) ───────────────────────────────────────────

    {
        id: 'gratates-iuo-dedios-nicaragua',
        nom: 'Gracias a Dios',
        type: 'ville',
        rang: '3',
        territoire: 'nicaragua',
        coords: [3264, 4004],
        // ⚠️ "Gratades Iuo Dedios" sur la Jaillot — déformation probable de
        // "Gracias a Dios". Distinct du cap Gracias a Dios hondurien (déjà documenté).
        // Position nicaraguayenne, probablement dans la région de la côte Miskito
        // ou dans l'arrière-pays septentrional du Nicaragua.

        contexte: [
            {
                de: 1712,
                texte: `Bourg ou poste portant le nom de "Gracias a Dios" dans le nord du Nicaragua — distinct du cap Gracias a Dios hondurien qui marque l'extrémité orientale de la côte. Ce type de doublon toponymique est fréquent dans les colonies espagnoles, où plusieurs établissements portent le même nom de dévotion. La région est à la frontière de l'influence espagnole et du territoire miskito — une zone de friction permanente où l'autorité de León est nominale.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ "Gratades Iuo Dedios" : déformation de "Gracias a Dios" probable. Identification et position précises incertaines — à distinguer du cap Gracias a Dios hondurien (entrée cap-gracias-a-dios).`,
    },

    // ── MOMOTOMBO ───────────────────────────────────────────────────────────

    {
        id: 'momotombo',
        nom: 'Momotombo',
        label: 'Le Grand Vulcan de Munbacho',
        type: 'site_geo',
        rang: '2',
        territoire: 'nicaragua',
        coords: [2561, 3812],
        // ⚠️ La Jaillot désigne ce volcan "Le Grand Vulcan de Munbacho" — confusion
        // avec le Mombacho de Granada (entrée 'mombacho', "Monbache" sur la Jaillot).
        // Le vrai Momotombo domine le lac Managua au nord-ouest de León.

        contexte: [
            {
                de: 1712,
                texte: `Volcan conique de 1 297 mètres dominant la rive nord-ouest du lac Managua, à l'est de León. Le Momotombo est l'un des volcans les plus actifs d'Amérique centrale — et l'un des plus meurtriers pour les Espagnols : son éruption de 1610, combinée à des séismes violents, a contraint les habitants de León Viejo à abandonner la première capitale du Nicaragua et à la refonder à son emplacement actuel, à une trentaine de kilomètres. Le volcan fume en permanence, visible depuis León et depuis le lac à grande distance. Du Pacifique aussi, les marins qui cherchent El Realejo se guident sur la file de volcans dont il est le dernier.`,
            },
        ],

        note_mj: `✅ Éruption de 1610 et abandon de León Viejo : établi — voir entrée 'leon-nicaragua'.
✅ Momotombo, volcan actif dominant le lac Managua : établi.
⚠️ Confusion sur la Jaillot : "Le Grand Vulcan de Munbacho" désigne le Momotombo (León), tandis que "Monbache" désigne le Mombacho (Granada). Double erreur cartographique — les deux noms sont proches et les deux volcans sont nicaraguayens.`,
    },

    // ── LAC NICARAGUA ───────────────────────────────────────────────────────

    {
        id: 'lac-nicaragua',
        nom: 'Lac Nicaragua (Cocibolca)',
        label: 'Lac Nicaragua',
        type: 'site_geo',
        rang: '2',
        territoire: 'nicaragua',
        coords: [2877, 3931],

        contexte: [
            {
                de: 1712,
                texte: `Le plus grand lac d'Amérique centrale — environ 160 km de long sur 70 km de large, parsemé d'îles dont la principale, Ometepe, porte deux volcans. Le lac Nicaragua est un plan d'eau d'eau douce mais qui communique avec la mer des Caraïbes par le río San Juan — une voie navigable de près de 200 km qui relie Granada à la côte Atlantique. Cette géographie en fait la cible stratégique de toute expédition cherchant à traverser l'isthme par voie d'eau.
<br><br>
Morgan l'a remontée en 1665 pour saccager Granada. La Royal Navy y enverra des expéditions au XVIIIe siècle. Le lac abrite des requins bouledogues (<em>Carcharhinus leucas</em>) — les seuls requins d'eau douce des Amériques — dont les attaques sur les pêcheurs sont documentées depuis la conquête et alimentent les récits des voyageurs.`,
            },
        ],

        note_mj: `✅ Plus grand lac d'Amérique centrale, communication avec la Caraïbe via le San Juan : établi.
✅ Requins bouledogues dans le lac Nicaragua : établi — phénomène documenté, les requins remontent le San Juan depuis la mer.
✅ Raid de Morgan en 1665 via le San Juan : établi — voir entrée 'granada-nicaragua'.
✅ Île Ometepe et ses deux volcans (Concepción et Maderas) : établi.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE COSTA RICA
    // ═══════════════════════════════════════════════════════════

    // ── NICOYA ───────────────────────────────────────────────────────────────

    {
        id: 'st-lucar-nicoya',
        nom: 'Nicoya (San Lucas de Nicoya)',
        label: 'St Lucar Nicoya',
        capitale: true,
        type: 'port',
        rang: '2',
        territoire: 'costa-rica',
        coords: [2952, 4133],
        rade: [2944, 4149],

        contexte: [
            {
                de: 1712,
                texte: `Chef-lieu de la province de Nicoya, sur la péninsule du même nom baignée par le golfe de Nicoya. Visitée par Gil González Dávila dès 1522, Nicoya est le centre administratif d'une région d'élevage extensif sur les savanes de la péninsule. La ville a donné son nom à la province et, plus largement, à toute la région côtière Pacifique du Costa Rica septentrional. Sa population est majoritairement indigène chorotega, convertie et encadrée par des religieux. En février 1687, des flibustiers ont brûlé la ville.`,
            },
        ],

        population: `~3 000 habitants (dont une forte majorité d'Indiens chorotegas)`,

        note_mj: `⚠️ Passage de Gil González Dávila en 1522 : c'est un bourg indien christianisé, non une fondation espagnole (à sourcer).
✅ Incendie de février 1687 : Burney.
✅ Population chorotega, établi. ⚠️ Ordre religieux en charge (mercédaires ou franciscains) : à vérifier.
⚠️ Population en 1712 : estimation.`,
    },

    // ── CASTILLO DE AUSTRIA (MATINA) ─────────────────────────────────────────

    {
        id: 'chateau-de-austria',
        nom: 'Castillo de Austria',
        type: 'site_hist',
        rang: '2',
        territoire: 'costa-rica',
        coords: [3385, 4203],
        // ⚠️ Fort espagnol sur la côte Caraïbe du Costa Rica, probablement
        // à l'embouchure du río Matina ou dans ses environs immédiats.
        // Distinct du Fort San Carlos de Austria de Pensacola.

        contexte: [
            {
                de: 1712,
                texte: `Il n'y a plus de château, et il n'y en a peut-être jamais eu. Le prêtre Juan de Estrada Rávago fonde ici une petite colonie vers 1560, puis la déplace ; on la relève en 1574 comme port, à l'embouchure du Suerre, et on l'abandonne encore. Les cartes ont gardé le nom.
<br><br>
La vraie richesse est à côté : les cacaoyères de <strong>Matina</strong>, que personne ne protège. Chaque récolte attire les pirogues des Miskitos et les sloops de la Jamaïque, les uns pour piller, les autres pour acheter en fraude. Cartago, la capitale, est à plusieurs jours de mule, de l'autre côté des montagnes.`,
            },
        ],


        note_mj: `✅ Fondation vers 1560-1561 par Juan de Estrada Rávago, refondation en 1574 par Anguciana de Gamboa comme port du Suerre, puis abandon : Dialnet 5075845. Ni fort ni garnison en 1712.
✅ Le premier fort de la côte, San Fernando de Matina, date de 1742.
✅ Raids miskitos et commerce interlope du cacao de Matina : Fernández Guardia, 1905 ; MacLeod, <em>Spanish Central America</em>, 1973.`,
    },

    // ── ARRANGUES ────────────────────────────────────────────────────────────

    {
        id: 'arrangues',
        nom: 'Arrangues',
        type: 'ville',
        rang: '3',
        territoire: 'costa-rica',
        coords: [3305, 4366],
        // ⚠️ Déformation probable d'Aranjuez ou d'un nom local du golfe de Nicoya.
        // Identification incertaine.

        contexte: [
            {
                de: 1712,
                texte: `Village côtier du golfe de Nicoya ou de ses environs, sans doute l'ancienne Aranjuez, fondée en 1568 puis abandonnée. La région du golfe de Nicoya est parcourue par des pêcheurs, des commerçants locaux et quelques navires de cabotage qui relient les petits ports Pacifiques de l'Amérique centrale. Peu documenté pour 1712.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ Identification probable avec Aranjuez, fondée en 1568 sur la rive continentale du golfe de Nicoya (à sourcer). La Jaillot la dessine bien trop à l'est.`,
    },

    // ── CHIRIQUÍ ─────────────────────────────────────────────────────────────

    {
        id: 'chiriqui',
        nom: 'Alanje (Chiriquí)',
        type: 'port',
        rang: '2',
        territoire: 'costa-rica',
        coords: [3461, 4403],
        tags: ['Santiago de Alanje'],
        rade: [3467, 4415],
        // ⚠️ La province de Chiriquí relève du Costa Rica colonial à cette période —
        // elle sera intégrée au Panama lors de la réorganisation administrative
        // du XIXe siècle.

        contexte: [
            {
                de: 1712,
                texte: `Santiago de Alanje, chef-lieu de la région de Chiriquí, sur la côte Pacifique à la frontière de la province de Veragua. La plaine de Chiriquí est l'une des zones d'élevage les plus productives de l'Amérique centrale — ses troupeaux approvisionnent Panama City en viande et en cuir. La région est aussi un point de passage sur la route côtière Pacifique entre le Costa Rica et l'isthme de Panama. En janvier 1686, les flibustiers l'ont pillée. Le volcan Barú (près de 3 500 m), visible depuis la côte et depuis le versant Caraïbe, domine toute la région.`,
            },
        ],

        population: `~3 000 habitants`,

        note_mj: `✅ Plaine de Chiriquí comme zone d'élevage productive, approvisionnant Panama City : établi.
✅ Volcan Barú dominant la région : établi.
⚠️ Population en 1712 : estimation.
✅ Chiriquí relève du gouvernement de Veragua et de l'Audiencia de Panama ; chef-lieu Santiago de Alanje (Alcedo).
✅ Raid de janvier 1686 : Burney.`,
    },

    // ── PUEBLA (ALANJE) ──────────────────────────────────────────────────────

    {
        id: 'puebla-costa-rica',
        nom: 'Pueblo Nuevo (Los Remedios)',
        label: 'Puebla',
        type: 'port',
        rang: '3',
        territoire: 'costa-rica',
        coords: [3524, 4365],
        tags: ['Pueblo Nuevo', 'Nuestra Señora de los Remedios'],
        rade: [3532, 4375],
        // ⚠️ Côte Pacifique à l'est de Chiriquí, à la frontière avec Veragua.
        // Identification probable avec Alanje ou David, deux bourgs de la plaine
        // de Chiriquí fondés au XVIIe siècle. "Puebla" est peut-être un nom
        // générique ("la ville") plutôt qu'un nom propre.

        contexte: [
            {
                de: 1712,
                texte: `Pueblo Nuevo, ou Nuestra Señora de los Remedios : un bourg de la province de Veragua, à quelques lieues de la mer par la rivière. On y élève du bétail et on y a longtemps construit des navires.
<br><br>
Les flibustiers s'en souviennent. En mai 1680, Richard Sawkins y est tué en menant l'assaut contre les palissades ; les siens repartent sans la ville. D'autres reviennent la prendre en 1685.`,
            },
        ],

        population: `Quelques centaines d'habitants (estimation)`,

        note_mj: `✅ « Puebla » = Pueblo Nuevo / Remedios : attaque de 1680 et mort de Sawkins, nouvelle attaque en 1685, chantier naval au XVIIe siècle (Wikipedia ; Firelock Games).
⚠️ Identification par la position et le nom, à la frontière de Veragua. L'ancienne fiche la donnait pour Alanje, qui est en fait « Chiriquí ».
⚠️ État du bourg en 1712 : non documenté.`,
    },


    // ═══════════════════════════════════════════════════════════
    // SÉRIE PANAMA / VERAGUA
    // ═══════════════════════════════════════════════════════════

    // ── FORT SAN LORENZO ─────────────────────────────────────

    {
        id: 'fort-san-lorenzo',
        nom: 'Castillo de San Lorenzo el Real de Chagres',
        label: 'Fort San Lorenzo',
        type: 'fort',
        rang: '2',
        territoire: 'panama',
        coords: [3900, 4259],
        rade : [3889, 4266], // repère fluvial (étape 3d, 20/12/2026)

        contexte: [
            {
                de: 1712,
                texte: `Position isolée à l'embouchure du río Chagres sur la côte Caraïbe de l'isthme, à quelques dizaines de kilomètres à l'ouest de Portobelo. San Lorenzo est le verrou de la traversée de l'isthme : le Chagres remonte vers l'intérieur sur plus de cent kilomètres, permettant d'approcher Panama City à une journée de marche. Qui tient San Lorenzo tient la seule route rapide à travers la jungle — c'est ce qu'avait compris Morgan en envoyant son lieutenant Joseph Bradley l'enlever, fin 1670, avec pertes sévères, avant de remonter lui-même le fleuve et de traverser l'isthme jusqu'à Panama City.
        <br><br>
Reconstruit et renforcé après ce raid, le fort occupe un promontoire de 60 mètres au-dessus du fleuve, offrant une vue dégagée sur la mer et sur l'embouchure. En 1712, c'est un poste isolé en forêt tropicale, tenu par une garnison clairsemée dans un climat meurtrier — les maladies déciment régulièrement les soldats fraîchement arrivés d'Espagne avant même qu'ils aient vu l'ennemi.`,
            },
        ],

        population: `Garnison uniquement — aucun civil permanent`,

        garnison: `~100 à 150 soldats. Le fort est réputé difficile à tenir : les maladies tropicales déciment régulièrement les garnisons fraîchement arrivées d'Espagne. Effectif réel souvent inférieur à l'effectif théorique. Estimation d'après la taille et l'importance stratégique du fort, comparable aux sources sur Portobelo (AGI Panama).`,

        note_mj: `✅ Prise par Bradley, lieutenant de Morgan, fin décembre 1670 (début janvier 1671 en calendrier grégorien), combat violent : établi (Exquemelin ; Earle, The Sack of Panama, 1981).<br>
✅ Position sur promontoire à 60 m, vue sur mer et fleuve : établi.<br>
✅ Reconstruction post-Morgan, plan en étoile : établi.<br>
⚠️ Garnison 1712 : estimation — les sources primaires (AGI Panama) donnent des effectifs théoriques peu fiables pour cette période.<br>
🎲 San Lorenzo est un lieu en soi, pas une dépendance de Panama City : on n'y arrive pas par hasard.`,
    },

    // ── PORTOBELO ─────────────────────────────────────

    {
        id: 'portobelo',
        nom: 'Portobelo',
        type: 'port',
        rade : [3978, 4206],
        territoire: 'panama',
        coords: [3985, 4230],

        contexte: [
            {
                de: 1712,
                texte: `Portobelo est une contradiction permanente : l'un des ports les plus importants de l'empire espagnol sur le papier, une ville à moitié vide en pratique, dans une baie réputée mortelle pour les Européens non acclimatés. Depuis 1708, les foires sont interrompues — aucun galion espagnol n'est attendu, aucun ne vient. Portobelo est un fort et un poste douanier, pas un marché.
<br><br>
Trois forts commandent la baie : le <strong>Fort San Felipe de Todo Fierro</strong> sur la rive nord à l'entrée, le <strong>Fort Santiago de la Gloria</strong> sur la rive sud, avant la ville, et le petit <strong>San Jerónimo</strong>, au ras de l'eau devant les quais. Aucun des trois n'est redoutable isolément — Morgan les prend tous en 1668 en quelques heures en débarquant à l'est et les attaquant à revers par voie terrestre. Le souvenir de ce raid hante les garnisons.`,
            },
            {
                de: 1722, a: 1724,
                texte: `La foire de 1722 est la première depuis 1708. Elle tourne court : voir le bloc Panama (Tierra Firme) pour le détail. Portobelo reprend nominalement son rôle de port des galions, mais le système ne se remet pas.`,
            },
        ],

        population: `~500 habitants permanents hors période de foire. La population décuplait lors des grandes foires — mais celles-ci sont interrompues.`,

        garnison: `Fort San Felipe : ~80 soldats<br>
Fort Santiago : ~60 soldats.<br>
San Jerónimo : ~80 soldats.<br>
Total en temps ordinaire : ~220 hommes, renforcés depuis Panama City et Carthagène lors des foires.`,

        note_mj: `✅ Prise par Morgan en 1668 — attaque terrestre de nuit, forts pris à revers : établi (Exquemelin ; Earle, <em>The Sack of Panama</em>).<br>
⚠️ Forts de 1712 : San Felipe, Santiago, San Jerónimo. Le Fort San Fernando est bâti après la destruction de 1739 (à sourcer).<br>
✅ Interruption des foires 1708–1722 : établi — voir sources dans le bloc Panama (Tierra Firme).<br>
✅ Foire de 1722 : fiasco documenté — voir bloc Panama (Tierra Firme).<br>
✅ Vernon 1739 : établi — hors période, mais connu des joueurs comme horizon.<br>
⚠️ Garnison : estimation d'après Lane, <em>Pillaging the Empire</em> (1998).<br>
🎲 Portobelo hors foire est une ville fantôme malsaine. Portobelo en foire est le plus grand marché du monde atlantique — et le plus dangereux pour la santé.`,
    },

    // ── PANAMA-CITY ─────────────────────────────────────

    {
        id: 'panama-city',
        nom: 'Panama City',
        capitale: true,
        type: 'port',
        rade : [4038, 4379],
        territoire: 'panama',
        coords: [4020, 4370],

        contexte: [
            {
                de: 1712,
                texte: `Capitale de l'isthme, sur la côte pacifique.
Panama City est la tête des deux routes qui font de l'isthme sa valeur : vers le nord, le Camino Real qui traverse la jungle jusqu'à Portobelo sur la côte Caraïbe ; vers le sud, la liaison maritime avec Callao, le port de Lima, d'où arrive l'argent péruvien. C'est ici que les lingots et les pièces de huit déchargés du Pacifique sont reconditionnés avant de traverser l'isthme. La ville reconstruite après le sac de Morgan (1671) est mieux fortifiée, mais sa vulnérabilité structurelle demeure : accessible depuis les deux côtes, elle ne peut être défendue que si les deux routes sont tenues simultanément. En 1712, c'est une ville de transit et d'administration — tout ce qui vaut quelque chose y passe, rien n'y reste.`,
            },
        ],

        population: `~8 000 habitants`,

        garnison: `~300 soldats d'infanterie régulière, plus une milice de colons.`,

        note_mj: `✅ Sac par Morgan 1671, reconstruction sur nouveau site : établi (Earle, <em>The Sack of Panama</em>, 1981).<br>
✅ Panama dépend du vice-roi du Pérou (Lima) pour l'essentiel — distinction essentielle avec Mexico.<br>
⚠️ Entre 1717 et 1723, le vice-royauté de Nouvelle-Grenade (Santafé) s'intercale nominalement dans la chaîne de commandement, mais cette structure est instable et de courte durée — supprimée dès 1723, non rétablie avant 1739. Dans les faits, Panama traite souvent directement avec Lima.<br>
⚠️ Garnison : estimation d'après le rang et l'importance de la place.`,
    },

    // ── TRINIDAD (VERAGUA, CÔTE CARAÏBE) ─────────────────────────────────────

    {
        id: 'trinidad-veragua',
        nom: 'Trinidad',
        type: 'port',
        rade : [3727,4207],
        rang: '3',
        territoire: 'panama',
        coords: [3706, 4240],
        // ⚠️ Au nord de Santa Fe de Veraguas, côte Caraïbe de Veragua.
        // À distinguer de la Trinidad vénézuélienne et de la Trinidad nicaraguayenne.

        contexte: [
            {
                de: 1712,
                texte: `Petit port sur la côte Caraïbe de la province de Veragua, au nord de Santa Fe. La côte Caraïbe de Veragua est une des plus sauvages et des moins fréquentées de tout l'isthme — jungle dense, rivières encaissées, pas de route praticable vers l'intérieur. Trinidad est moins un port qu'un mouillage protégé accessible aux pirogues et aux petits sloops, servant de débouché maritime précaire à la province de Veragua. L'or et le cacao de l'arrière-pays y transitent avant d'embarquer vers Portobelo ou vers des navires de commerce interlope.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ Identification probable d'après la position sur la Jaillot (nord de Santa Fe, côte Caraïbe). Peu documenté pour 1712 — la côte Caraïbe de Veragua est l'une des zones les moins couvertes par les archives coloniales espagnoles.`,
    },

    // ── SANTA FÉ DE VERAGUA ──────────────────────────────────────────────────

    {
        id: 'santa-fe-veragua',
        nom: 'Santa Fe de Veraguas',
        label: 'Santa Fé',
        type: 'ville',
        rang: '2',
        territoire: 'panama',
        coords: [3668, 4299],

        contexte: [
            {
                de: 1712,
                texte: `Chef-lieu de la province de Veragua, fondé en 1559 dans les hautes terres montagneuses de l'isthme occidental. Veragua est la province que Christophe Colomb avait explorée lors de son quatrième voyage (1502–1503), convaincu d'y avoir trouvé les mines du roi Salomon — une promesse qui a hanté plusieurs générations d'aventuriers. L'or existe bien dans les rivières de Veragua, mais en quantité décevante par rapport aux espoirs initiaux.
<br><br>
Santa Fe est une ville de l'intérieur, enclavée entre deux versants — Caraïbe au nord, Pacifique au sud — sans accès maritime direct. Son économie repose sur l'extraction aurifère artisanale et l'élevage. La province est réputée difficile à gouverner : ses Indiens ngäbe résistent sporadiquement à l'autorité coloniale depuis deux siècles.`,
            },
        ],

        population: `~3 000 habitants`,

        note_mj: `✅ Quatrième voyage de Colomb en Veragua, 1502–1503 : établi.
✅ Fondation de Santa Fe de Veraguas en 1559 : établi.
✅ Or alluvionnaire dans les rivières de Veragua : établi — en quantité modeste, jamais à la hauteur des espoirs.
⚠️ Résistance des Ngäbe : établie sur la longue durée, épisodes précis en 1712 non documentés.
⚠️ Population : estimation.`,
    },

    // ── LAVELIA ──────────────────────────────────────────────────────────────

    {
        id: 'lavelia',
        nom: 'La Villa de Los Santos (Lavelia)',
        label: 'Lavelia',
        type: 'port',
        rang: '2',
        territoire: 'panama',
        coords: [3834, 4513],
        rade: [3848, 4507],
        tags: ['La Villa', 'Los Santos'],
        // "Lavelia" = La Villa de Los Santos, rive ouest du golfe de Panama (Burney, 1686).

        contexte: [
            {
                de: 1712,
                texte: `Bourg de la rive ouest du golfe de Panama, face à Natá, dans un pays d'élevage. Ses barques portent à Panama du maïs, du bœuf salé et des volailles.
<br><br>
On y monte par une rivière large mais peu profonde : une barque de quarante tonneaux la remonte sur une lieue et demie, et il reste autant à faire jusqu'au débarcadère, à deux pas de la ville. En juin 1686, les flibustiers de Townley la surprennent de nuit, attirés par le trésor de la flotte de Lima qu'on y avait débarqué l'année précédente.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `✅ Lavelia = La Villa (de Los Santos), sa rivière, ses barques et la prise de juin 1686 : établi (Burney, <em>History of the Buccaneers of America</em>).
⚠️ La Jaillot la place sur la côte ; la rade est donc devant la ville, pas dans la rivière.`,
    },

    // ── VENTA DE CRUCES ───────────────────────────────────────────────────────
    // NOTE : "ChagreChat~" sur la Jaillot = "Chagre Château" = Fort San Lorenzo
    // (déjà documenté dans villes-data.js). "Venta de Cruzes" apparaît séparément
    // plus en amont sur le río Chagres — identification sans ambiguïté.

    {
        id: 'venta-de-cruzes',
        nom: 'Venta de Cruces',
        type: 'port',
        rang: '3',
        territoire: 'panama',
        coords: [4011, 4330],
        rade : [4014, 4321], // repère fluvial (étape 3d, 20/12/2026)

        contexte: [
            {
                de: 1712,
                texte: `Relais fluvial sur le río Chagres, à mi-chemin entre l'embouchure (Fort San Lorenzo) et Panama City. C'est ici que s'effectue le transbordement obligatoire : les marchandises descendant vers la côte Caraïbe passent de la pirogue au sloop à Venta de Cruces ; celles montant vers le Pacifique passent de la pirogue aux mules du <em>Camino Real</em>. Ce nœud logistique est fréquenté en permanence — négociants, soldats, esclaves porteurs, mules chargées d'argent ou de marchandises.
<br><br>
C'est par Venta de Cruces que transitait l'argent péruvien lors du sac de Morgan en 1671 — et c'est en remontant le Chagres depuis San Lorenzo que ses hommes sont arrivés jusqu'ici avant de traverser l'isthme à pied jusqu'à Panama City.`,
            },
        ],

        population: `~500 habitants permanents ; plusieurs milliers en transit lors des grandes foires`,

        note_mj: `✅ Venta de Cruces comme point de transbordement sur le Chagres : établi (Earle, <em>The Sack of Panama</em>, 1981).
✅ Passage de Morgan en 1671 : établi.
⚠️ Identification de "Chagrechat" avec Venta de Cruces : probable d'après la position sur le Chagres — la déformation du nom est cohérente avec les pratiques cartographiques de l'époque.`,
    },

    // ── CAPIRA ───────────────────────────────────────────────────────────────

    {
        id: 'capira',
        nom: 'Capira',
        type: 'ville',
        rang: '3',
        territoire: 'panama',
        coords: [3938, 4353],

        contexte: [
            {
                de: 1712,
                texte: `Bourg des collines à l'ouest de Panama City, sur le chemin qui mène à Natá et à la Veragua. Les troupeaux des savanes de l'ouest y passent avant d'aller nourrir la capitale. L'argent du Pérou n'y passe pas : le <em>Camino Real</em> part dans l'autre direction, vers Portobelo.`,
            },
        ],

        population: `Inconnue`,

        note_mj: `✅ Capira est à l'ouest de Panama City, donc hors du Camino Real de Portobelo, contrairement à l'ancienne fiche.
⚠️ Activité et population en 1712 : non documentées.`,
    },

    // ── NATÁ DE LOS CABALLEROS ───────────────────────────────────────────────

    {
        id: 'nata',
        nom: 'Natá de los Caballeros',
        label: 'Nata',
        type: 'port',
        rang: '3',
        territoire: 'panama',
        coords: [3899, 4503],
        rade: [3899, 4519],

        contexte: [
            {
                de: 1712,
                texte: `L'une des plus anciennes villes d'Amérique continentale, fondée en 1522 sur la côte Pacifique de l'isthme central — un an après la chute de Mexico, quarante ans avant Cartago. Natá de los Caballeros doit son surnom à la cavalerie espagnole qui a participé à sa fondation. En 1712, c'est une ville de propriétaires terriens créoles, vivant de l'élevage extensif dans les savanes de Coclé. Éloignée des grandes routes commerciales de l'isthme (le Camino Real passe plus au nord), Natá mène une existence provinciale et tranquille.`,
            },
        ],

        population: `~3 000 habitants`,

        note_mj: `✅ Fondation en 1522 — l'une des premières villes d'Amérique continentale : établi.
✅ Élevage dans les savanes de Coclé : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── NOMBRE DE DIOS ───────────────────────────────────────────────────────

    {
        id: 'nombre-de-dios',
        nom: 'Nombre de Dios',
        type: 'site_hist',
        rang: '3',
        territoire: 'panama',
        coords: [4099, 4229],

        contexte: [
            {
                de: 1712,
                texte: `Site de l'ancien premier port de l'isthme, fondé en 1510 par Diego de Nicuesa — l'un des premiers établissements européens du continent. Pendant près d'un siècle, Nombre de Dios a été le terminus caraïbe du Camino Real et le point de départ des flottes vers Carthagène et Cadix. Sir Francis Drake l'a attaqué en 1572 et en 1596 — lors de cette dernière expédition, il est mort de dysenterie au large de Portobelo, où on l'a immergé dans un cercueil de plomb.
<br><br>
En 1597, Madrid a déplacé le port vers Portobelo, mieux défendable. En 1712, Nombre de Dios est quasi-abandonnée — quelques cases de pêcheurs sur les ruines d'un empire. La jungle a repris ses droits sur les entrepôts et les fortifications. Les cartographes continuent de la marquer par tradition, mais il n'y a plus rien à voir.`,
            },
        ],

        population: `Quelques dizaines d'habitants — pêcheurs`,

        note_mj: `✅ Fondation 1510 par Diego de Nicuesa : établi.
✅ Premier port Caraïbe de l'isthme, terminus du Camino Real : établi.
✅ Raids de Drake en 1572 et 1596 : établis.
✅ Mort de Drake dans la baie de Portobelo (pas à Nombre de Dios) en janvier 1596 : ✅ établi — enterrement en mer dans un cercueil de plomb au large de Portobelo.
✅ Abandon au profit de Portobelo en 1597 : établi.
⚠️ État exact en 1712 : quasi-abandon confirmé, détails sur les résidents résiduels non documentés.
🎲 Un PJ qui cherche le cercueil de plomb de Drake dans la baie de Portobelo — et non à Nombre de Dios — suit la bonne piste.`,
    },

    // ── BOCAS DEL TORO / CONCEPCIÓN ──────────────────────────────────────────

    {
        id: 'concepcion-bocas',
        nom: 'Concepción',
        type: 'port',
        rade : [3674, 4223],
        rang: '3',
        territoire: 'panama',
        coords: [3647, 4231],
        // ⚠️ Au fond de la "Bocca del Toro" sur la Jaillot, face à l'Escuada de Veragua.
        // Correspond à la zone de l'archipel de Bocas del Toro (côte Caraïbe du Panama
        // occidental actuel). "Concepción" est un poste espagnol documenté dans cette zone.

        contexte: [
            {
                de: 1712,
                texte: `Poste espagnol au fond de la baie de Bocas del Toro, sur la côte Caraïbe de la province de Veragua. La baie est fermée par un labyrinthe d'îles. Plus à l'est, isolé au large, l'Escudo de Veraguas. Ces eaux peu profondes et labyrinthiques sont difficiles pour les grands navires mais parfaitement adaptées aux pirogues et aux sloops légers.
<br><br>
Concepción est moins une ville qu'un relais : quelques maisons, un débarcadère, et la présence nominale de l'autorité espagnole sur une côte que personne ne contrôle vraiment. Les Indiens ngäbe et les Miskitos circulent librement dans ces eaux ; les navires jamaïcains y font escale pour le cacao et les écailles de tortue. L'Escudo de Veraguas, visible depuis la côte, sert de repère de navigation pour tous les marins de la côte Caraïbe occidentale.`,
            },
        ],

        population: `Quelques dizaines d'habitants permanents`,

        note_mj: `✅ Bocas del Toro et Escudo de Veraguas : identifiables sur les cartes historiques.
✅ Présence espagnole nominale, fréquentation par les Ngäbe et les Jamaïcains : cohérent avec les sources sur la côte Caraïbe de Veragua.
⚠️ "Concepción" comme poste espagnol : probable, non confirmé par source primaire directe pour 1712 spécifiquement.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE DARIÉN
    // ═══════════════════════════════════════════════════════════

    // ── SANTA MARÍA LA ANTIGUA DEL DARIÉN ────────────────────────────────────

    {
        id: 'santa-maria-darien',
        nom: 'Santa María la Antigua del Darién',
        type: 'site_hist',
        rang: '3',
        territoire: 'darien',
        // Sans coordonnées, donc absente de la carte (24/12/2026) : le symbole « Sta Maria »
        // de Jaillot est El Real de Santa María (voir 'el-real-santa-maria'). Celle-ci serait
        // à placer sur la rive ouest du golfe d'Urabá.

        contexte: [
            {
                de: 1712,
                texte: `Site de la première ville européenne permanente fondée sur le continent américain — Santa María la Antigua del Darién, établie en 1510 par Enciso et Vasco Núñez de Balboa sur la rive occidentale du golfe d'Urabá. C'est depuis ici que Balboa a traversé l'isthme et "découvert" le Pacifique en 1513. En janvier 1519, le gouverneur Pedrarias Dávila fait décapiter Balboa à Acla, plus au nord, puis fonde Panama City. Santa María se vide et disparaît en 1524.
<br><br>
En 1712, il ne reste rien de Santa María sinon la mémoire et quelques ruines englouties par la jungle darienite. Les cartographes continuent de la marquer par tradition historique. Pour un navigateur ou un aventurier qui connaît son histoire, le site est chargé : premier évêché du continent, premier tribunal, premier cimetière européen en Amérique — et lieu de naissance de la conquête du Pacifique.`,
            },
        ],

        note_mj: `✅ Fondation de Santa María la Antigua del Darién en 1510 par Balboa : établi.
✅ Première ville permanente d'Amérique continentale (avant Natá, avant Panama City) : établi.
✅ Traversée de l'isthme et "découverte" du Pacifique par Balboa en 1513 : établi.
⚠️ Exécution de Balboa à Acla en janvier 1519 ; abandon de la ville en 1524 (à sourcer).
⚠️ Ne pas confondre avec El Real de Santa María, côté Pacifique : c'est elle que Jaillot dessine.
État en 1712 : ruines recouvertes par la jungle, site non habité.`,
    },

    // ── EL REAL DE SANTA MARÍA ───────────────────────────────────────────────

    {
        id: 'el-real-santa-maria',
        nom: 'El Real de Santa María',
        label: 'Santa Maria',
        type: 'port',
        rang: '2',
        territoire: 'darien',
        coords: [4282, 4618],
        rade: [4282, 4603],
        tags: ['Santa Maria', 'Real de Santa María'],

        contexte: [
            {
                de: 1712,
                texte: `Bourg minier et dépôt d'or espagnol, sur la rive sud du río Tuira, au fond du golfe de San Miguel. Fondé vers 1665, il reçoit l'or lavé dans les rivières du Darién et celui de la grande mine d'<strong>Espíritu Santo de Cana</strong>, plus haut dans la montagne. Des esclaves l'extraient ; deux ou trois fois par an, une barque l'emporte vers Panama.
<br><br>
L'endroit est bas, boisé et malsain, cerné de mangroves et de boue. Une palissade et une garnison le gardent, sans murailles. Quiconque s'en prend à l'or a deux chemins : remonter le Tuira depuis le Pacifique, ou traverser l'isthme à pied, avec l'aide des Kunas, qui n'aiment pas les Espagnols.`,
            },
            {
                de: 1712,
                texte: `<strong>Une cible connue des flibustiers :</strong><br>
En avril 1680, environ 330 hommes menés par Coxon, Sharp et Sawkins traversent l'isthme avec des guides kunas et enlèvent la palissade en une matinée. Ils arrivent trois jours trop tard : <strong>trois cents livres d'or</strong> viennent de partir pour Panama. Ils brûlent le fort, l'église et la ville. En 1702, des Anglais atteignent la mine de Cana et l'incendient. Elle est de nouveau attaquée en 1712.`,
            },
        ],

        garnison: `Environ 200 soldats en 1681 (Wafer), derrière une palissade. Effectif de 1712 inconnu.`,

        note_mj: `✅ Identification : Wafer (<em>A New Voyage</em>, 1699) place la ville sur la rive sud de la « River of Santa Maria », au nord de la « Gold River » et au sud du Congo, comme Jaillot. Remplace l'ancienne attribution à Santa María la Antigua, qui était sur le golfe d'Urabá.
✅ Fondation vers 1665 ; mine de Cana attaquée en 1702, 1712 et 1724 ; ville prise en 1680 et 1684 : Redwood, <em>Boletín de la Sociedad Geológica Mexicana</em> 72 (3), 2020.
✅ Attaque de 1680 et or parti trois jours plus tôt : Ringrose et Dampier. La garnison varie selon les récits (200 à 400 hommes).
⚠️ La ville réelle est au confluent du Tuira et du Chucunaque ; Jaillot la dessine un peu en aval.
⚠️ Mois et auteurs de l'attaque de 1712 non trouvés, état exact du bourg en 1712 non plus.
🎲 L'attaque de 1712 est libre : les PJ peuvent en être, la devancer ou en trouver les restes. Le départ de la barque pour Panama est le vrai secret à acheter.
🎲 Accès par le fleuve : jusqu'à 2,5 m de tirant d'eau à partir du Nav 1.`,
    },

    // ── SAINT-SÉBASTIEN DE BONNE-VUE ─────────────────────────────────────────

    {
        id: 'saint-sebastien-darien',
        nom: 'San Sebastián de Buena Vista',
        type: 'site_hist',
        rang: '2',
        territoire: 'darien',
        coords: [4465, 4424],

        contexte: [
            {
                de: 1712,
                texte: `Un nom sur la carte, et rien dessous. Des Espagnols ont tenté plusieurs fois de s'installer sur ces rives au XVIe siècle : Ojeda d'abord, en 1510, chassé par les flèches empoisonnées, puis Alonso de Heredia, frère du fondateur de Carthagène. Tout a été abandonné. En 1712, la côte appartient aux Kunas.`,
            },
        ],


        note_mj: `⚠️ Sans doute San Sebastián de Buena Vista, fondée vers 1535 par Heredia dans le golfe d'Urabá et abandonnée vers 1552 (à sourcer). Ni fort ni garnison en 1712.
⚠️ La Jaillot la dessine sur la côte ouest du golfe ; la vraie était à l'est.
✅ Résistance des Kunas dans le Darién : voir territoire 'darien' dans carte-data.js.`,
    },

    // ── NEW EDINBURG (NOUVELLE CALEDONIE) ────────────────────────────────────────

    {
        id: 'new-edinburg',
        nom: 'New Edinburg',
        type: 'site_hist',
        rang: '3',
        territoire: 'darien',
        coords: [4348, 4369],
        // ⚠️ Absent de la carte Jaillot comme symbole de ville — mais la région
        // est nommée "Nouvelle Calidonia" et le fort "N. Edinburg" y est indiqué.
        // Coordonnées à placer sur la côte Caraïbe du Darién occidental,
        // baie de Caledonia (golfe de Urabá).

        contexte: [
            {
                de: 1712,
                texte: `Ruines d'une colonie écossaise abandonnée douze ans plus tôt — et blessure nationale encore vive pour tout sujet britannique en 1712. La <strong>Compagnie d'Écosse</strong> avait envoyé ici deux expéditions successives (1698 et 1699) pour établir une colonie commerciale à l'entrée des deux océans : New Edinburgh devait devenir le pivot d'un empire commercial écossais, une tête de pont entre l'Atlantique et le Pacifique que l'Angleterre et l'Espagne ne pourraient pas ignorer.
<br><br>
Les deux expéditions se sont soldées par un désastre total : fièvre jaune, dysenterie, famine, mauvaise organisation, hostilité espagnole et indifférence anglaise. Près de <strong>2 000 Écossais</strong> sont morts dans la jungle du Darién ou en tentant de rentrer. En avril 1700, les survivants de la deuxième expédition se rendent aux Espagnols. Les structures de bois de New Edinburgh ont disparu sous la végétation en quelques années — les Kunas ont récupéré ce que la forêt n'avait pas englouti.
<br><br>
L'échec financier de la Compagnie d'Écosse a précipité l'<strong>Acte d'Union de 1707</strong> : ruinée, l'Écosse n'avait plus les moyens de refuser la fusion avec l'Angleterre. Pour un personnage écossais en 1712, le Darién n'est pas un lieu abstrait — c'est peut-être là qu'un père, un oncle ou un voisin est mort cinq ou dix ans avant sa naissance. La carte Jaillot de 1708 porte encore les noms <em>Nouvelle Calédonie</em> et <em>New Edinburgh</em> comme si la colonie existait encore — témoignage d'un monde que le cartographe n'a pas eu le temps ou l'envie d'effacer.`,
            },
        ],

        note_mj: `✅ Compagnie d'Écosse, expéditions de 1698 et 1699–1700, ~2 000 morts : établi (Prebble, <em>The Darien Disaster</em>, 1968 ; Wikipedia EN, Darien scheme).
✅ Lien direct entre la ruine de la Compagnie d'Écosse et l'Acte d'Union de 1707 : établi — débattu dans ses proportions exactes, mais le lien causal est reconnu par les historiens.
✅ Kunas comme témoins de l'effondrement écossais, récupération des ruines : cohérent avec les sources sur la présence kuna dans la région (Howe, 1998).
✅ Carte Jaillot (1708) portant encore les noms Nouvelle Calédonie et New Edinburgh : établi — anachronisme cartographique documenté.
🎲 Un PJ écossais, un PJ qui a perdu de la famille dans l'expédition, ou simplement un navigateur qui aborde cette côte et reconnaît les noms sur sa carte — chacun a une raison différente d'être ému ou intrigué par ces ruines.`,
    },

    // ── GOLFE D'URABÁ (DARIÉN) ──────────────────────────────────────────────────

    {
        id: 'golfe-uraba',
        nom: "golfe d'Urabá",
        type: 'site_geo',
        rang: '2',
        territoire: 'darien',
        coords: [4472, 4614],
        // ⚠️ Le golfe d'Urabá s'enfonce si profondément dans les terres
        // qu'il constitue une route maritime intérieure vers le Darién —
        // traitement analogue à un fleuve plutôt qu'à une baie ouverte.

        contexte: [
            {
                de: 1712,
                texte: `Vaste golfe s'enfonçant profondément dans les terres du Darién — accessible depuis la mer des Caraïbes mais si encaissé qu'il constitue une route maritime intérieure vers le cœur de l'isthme. Le golfe d'Urabá est connu des pirates et des flibustiers comme voie d'accès discrète vers le Darién, loin des garnisons de Portobelo et de Carthagène.
<br><br>
C'est sur ces rives que Balboa a fondé Santa María la Antigua del Darién en 1510 — premier établissement permanent du continent. Plus au nord-ouest, hors du golfe, la Compagnie d'Écosse a tenté d'établir sa colonie de Caledonia en 1698–1700 — catastrophe humaine dont le souvenir est encore vif en 1712. Les Kunas de l'intérieur connaissent chaque crique de ces rives et se méfient de tout navire étranger qui s'aventure dans le golfe.`,
            },
        ],

        note_mj: `✅ Golfe d'Urabá comme route maritime intérieure vers le Darién : établi géographiquement.
✅ Fondation de Santa María la Antigua del Darién en 1510 sur ces rives : établi — voir entrée 'santa-maria-darien'.
✅ Colonie écossaise de Caledonia en 1698–1700 sur la côte au nord-ouest du golfe : établi.
✅ Résistance des Kunas dans le Darién : établi.
🎲 Un navire qui entre dans Caret Bay s'engage dans un cul-de-sac entouré de jungle et de Kunas — entrée facile, sortie beaucoup moins.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE NOUVELLE-GRENADE
    // ═══════════════════════════════════════════════════════════

    // ── TOLÚ ─────────────────────────────────────────────────────────────────

    {
        id: 'telu',
        nom: 'Tolú',
        type: 'port',
        rade : [4645, 4273],
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [4667, 4275],

        contexte: [
            {
                de: 1712,
                texte: `Port modeste sur le golfe de Morrosquillo, côte Caraïbe de la Nouvelle-Grenade, à l'ouest de Carthagène. Tolú exporte bois précieux, résines et quelques produits locaux vers Carthagène et l'Espagne. La ville est connue pour le <em>bálsamo de Tolú</em> — une résine aromatique tirée d'un arbre local (<em>Myroxylon balsamum</em>), utilisée en pharmacopée européenne comme expectorant et cicatrisant, exportée vers l'Espagne et de là vers toute l'Europe. Une des rares spécialités médicales du Nouveau Monde reconnues par la médecine académique européenne.`,
            },
        ],

        population: `~2 000 habitants`,

        note_mj: `✅ Bálsamo de Tolú comme export pharmaceutique reconnu en Europe : établi (Monardes, <em>Historia Medicinal</em>, 1565 ; pharmacopées européennes du XVIIe–XVIIIe s.).
⚠️ Population en 1712 : estimation.`,
    },

    // ── BOCACHICA ────────────────────────────────────────────────────────────

    {
        id: 'bocachica',
        nom: 'Castillo de San Luis de Bocachica',
        label: 'Fort San Luis (Bocachica)',
        type: 'fort',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [4790, 4116],

        contexte: [
            {
                de: 1712, texte: `Le Fort Bocachica contrôle l'unique chenal navigable donnant accès à la baie intérieure de Carthagène ; les murailles de la ville, renforcées après le sac de Francis Drake (1586) et celui du baron de Pointis (1697), forment une enceinte quasi continue. La garnison est la plus nombreuse de toute la côte Caraïbe espagnole. Toute attaque navale sur Carthagène doit d'abord forcer ce passage.
                <br><br>
                En 1712, le fort est en état de fonctionnement, armé de canons commandant le chenal. À quelques kilomètres de la ville, c'est une position autonome avec sa propre garnison. Francisco de Meneses, président-gouverneur renversé par ses propres <em>oidores</em> (juges de la Real Audiencia) en 1715, y sera emprisonné après sa destitution.` },
        ],

        population: `Garnison uniquement`,

        garnison: `~80 à 120 soldats. De petites batteries le complètent sur l'autre rive du chenal.`,

        note_mj: `✅ Bocachica comme verrou de la baie de Carthagène : établi — rôle confirmé lors du siège de Vernon en 1741.<br>
✅ Emprisonnement de Meneses à Bocachica après 1715 : carte-data.js (nouvelle-grenade).<br>
⚠️ Le Fort San Fernando n'existe pas encore : il remplace San Luis, détruit en 1741 (à sourcer).<br>
⚠️ Garnison : estimation d'après McFarlane, <em>Colombia before Independence (1993)</em>.`,
    },

    // ── CARTAGENA ────────────────────────────────────────────────────────────

    {
        id: 'cartagena',
        nom: 'Carthagène de Indias',
        label: 'Carthagène',
        type: 'port',
        rade : [4799, 4090],
        territoire: 'nouvelle-grenade',
        coords: [4840, 4097],
        tags: ['Cartagena'],

        contexte: [
            {
                de: 1712,
                texte: `Principal port de sortie de l'empire espagnol sur la côte Caraïbe de Terre Ferme — l'or d'Antioquia, les émeraudes de Muzo, le cacao du Venezuela y transitent avant d'embarquer pour Cadix via La Havane. Carthagène est aussi l'une des têtes de pont de l'Asiento : depuis 1713, la South Sea Company y maintient une factorerie pour le commerce des esclaves africains, qui constitue autant un prétexte légal à la pénétration commerciale anglaise qu'un négoce en lui-même.
<br><br>
En 1683, Laurens de Graaf et Michel de Grammont paraissent devant Carthagène avec sept navires et y demeurent près d'un mois. Les flibustiers tiennent la rade mais ne prennent pas la ville : les fortifications tiennent, et la garnison ne cède pas. Ils repartent avec trois navires capturés, et Carthagène survit au blocus, humiliée mais intacte.
<br><br>
En 1697, c'est une tout autre affaire : le baron de Pointis arrive avec 22 vaisseaux, 500 canons et 4 000 soldats, auxquels s'ajoutent les 7 navires et 1 200 flibustiers de Du Casse. Les Français débarquent à Boca-Chica, emportent le château de San Luis qui barre l'entrée de la baie, et la ville se rend rapidement, versant une rançon de neuf millions de livres. Pointis appareille ensuite directement pour la France en escamotant la part promise aux flibustiers. Furieux, ces derniers reviennent piller la ville une seconde fois. Le bilan est catastrophique pour Carthagène : deux sacs successifs en moins d'un mois.
<br><br>
Le <strong>Château de Bocachica</strong>, renforcé après 1697, contrôle désormais l'unique chenal d'accès à la baie intérieure. Prendre Carthagène de force est hors de portée d'un équipage pirate — mais la contourner, la renseigner, ou en corrompre les douaniers est une autre affaire.`,
            },
        ],

        population: `~20 000 habitants(dont une forte proportion d'esclaves africains et d'affranchis)`,

        garnison: `Fort San Luis de Bocachica : ~100 soldats. Castillo San Felipe de Barajas (1657), sur la hauteur qui domine la ville : ~100 soldats. Garnison de la ville intra - muros : ~300 soldats supplémentaires.Total estimé : ~500 hommes.Estimation d'après McFarlane, Colombia before Independence (1993).`,

        note_mj: `✅ Sac de Pointis 1697 — dernier grand assaut réussi contre Carthagène avant Vernon en 1741 : établi.<br>
        ✅ Asiento anglais (South Sea Company) depuis Utrecht 1713 : établi.<br>
        ⚠️ Gouverneur militaire 1712 : non identifié depuis les sources accessibles. AGI (Audiencia de Santa Fe) : source primaire.\nCarthagène est une alcaldía mayor et place militaire distincte de la Présidence de Santafé — son gouverneur militaire propre n'est pas subordonné au gouverneur civil de la Nouvelle-Grenade pour les affaires militaires.
⚠️ San Felipe de Barajas, bâti en 1657, est pris par Pointis en 1697 ; le Fort San Fernando de Bocachica est postérieur à 1741 (à sourcer).`,
    },

    // ── ANTIOQUIA ────────────────────────────────────────────────────────────

    {
        id: 'antiochia',
        nom: 'Santa Fe de Antioquia',
        label: 'Antiochia',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [4756, 4570],

        contexte: [
            {
                de: 1712,
                texte: `Capitale de la province d'Antioquia, dans les vallées du río Cauca et de ses affluents. Fondée en 1541, Santa Fe de Antioquia est le centre d'une des régions aurifères les plus riches de la Nouvelle-Grenade — l'or d'Antioquia est extrait par des esclaves africains dans les <em>placers</em> des rivières (gisements alluvionnaires), puis acheminé vers Carthagène avant d'embarquer pour Cadix. La ville est une cité de mineurs créoles et de négociants, dominée par ses couvents et par les maisons des grandes familles qui contrôlent les concessions minières.`,
            },
        ],

        population: `~5 000 habitants`,

        note_mj: `✅ Or d'Antioquia comme richesse principale, <em>placers</em> exploités par des esclaves africains : établi (McFarlane, <em>Colombia before Independence</em>, 1993).
✅ Fondation 1541 : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── 57. SANTA FÉ DE ANTIOQUIA (PROVINCE) ─────────────────────────────────────
    // Note : "Santa Fé" en colonne 1 entre Tolú et Antioquia correspond à
    // Santa Fe de Antioquia elle-même — c'est la même ville que l'entrée 56.
    // La Jaillot la mentionne deux fois ou la place légèrement différemment.
    // → Pas d'entrée séparée, mention dans note_mj de 'antioquia'.

    // ── SINÚ / SAINT-MARIE ───────────────────────────────────────────────────

    {
        id: 'cenu',
        nom: 'Sinú',
        label: 'Cenu / St Maria',
        type: 'port',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [4760, 4305],
        rade: [4744, 4313], // sur le río Sinú
        // ⚠️ "Cenu" désigne la région du río Sinú et la nation zenú (sinú) ;
        // "St Maria" sur un affluent du Magdalena à mi-chemin Tolú–Tamalameque
        // correspond à un bourg fluvial du Sinú moyen, probablement Ayapel
        // ou un établissement voisin. Regroupé en une entrée de zone.

        contexte: [
            {
                de: 1712,
                texte: `La région du río Sinú et de ses affluents, entre la côte Caraïbe et le bas Magdalena. Les Zenús (Cenús) sont une nation indigène dont les orfèvres préhispaniques produisaient les plus belles pièces en or tumbaga de toute la Colombie — leurs tombes ont été pillées par les Espagnols depuis le XVIe siècle, alimentant la légende d'El Dorado. En 1712, la région est peu colonisée : quelques missions franciscaines, des bourgades fluviales modestes vivant de pêche, d'élevage et d'un commerce de bois et de résines vers Carthagène.`,
            },
        ],

        population: `Population dispersée — quelques milliers d'Indiens zenús et de colons sur l'ensemble de la région`,

        note_mj: `✅ Orfèvrerie zenú préhispanique, pillage des tombes depuis le XVIe siècle : établi.
⚠️ "St Maria" sur la Jaillot : bourg fluvial du Sinú moyen, identification précise incertaine — Ayapel est la candidate la plus probable mais non confirmée.
⚠️ Regroupement "Cenu" et "St Maria" en une entrée de zone : choix éditorial justifié par la proximité géographique et le faible niveau de documentation pour chacun séparément.`,
    },

    // ── BARRANCAS DE MALAMBO ─────────────────────────────────────────────────

    {
        id: 'baranca-de-malambo',
        nom: 'Barrancas de Malambo',
        type: 'port',
        rade : [4982, 3985],
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [4996, 4025],

        contexte: [
            {
                de: 1712,
                texte: `Poste fluvial sur le río Magdalena, à quelques lieues en amont de son embouchure dans la mer des Caraïbes. Barrancas de Malambo est le premier relais de la navigation remontant le Magdalena depuis la côte — le point où les marchandises débarquées à Carthagène commencent leur long voyage vers l'intérieur du continent. Le fleuve est ici large et lent, navigable par des chaloupes et des pirogues à fond plat chargées de marchandises.`,
            },
        ],

        population: `~1 000 habitants`,

        note_mj: `✅ Position à l'entrée de la navigation fluviale du Magdalena : établie géographiquement.
⚠️ Population en 1712 : estimation.`,
    },

    // ── TENERIFE ─────────────────────────────────────────────────────────────

    {
        id: 'tenerifa-magdalena',
        nom: 'Tenerife',
        type: 'port',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [4943, 4254],
        rade: [4931, 4260],

        contexte: [
            {
                de: 1712,
                texte: `Bourg sur la rive du río Magdalena, étape de la navigation fluviale entre la côte Caraïbe et Mompox. Fondé au XVIe siècle, Tenerife est un point de relais pour les pirogues et les chaloupes qui remontent le fleuve chargées de marchandises européennes ou qui le descendent avec l'or, le tabac et les cuirs de l'intérieur. La vie du bourg est rythmée par les crues saisonnières du Magdalena, qui peuvent isoler ou inonder les rives basses pendant des semaines.`,
            },
        ],

        population: `~1 500 habitants`,

        note_mj: `✅ Tenerife comme étape fluviale sur le Magdalena : établi géographiquement.
⚠️ Population en 1712 : estimation.`,
    },


    // ── MOMPOX ───────────────────────────────────────────────────────────────

    {
        id: 'mopox',
        nom: 'Mompox (Santa Cruz de Mompox)',
        label: 'Mopox',
        type: 'port',
        rade : [4990, 4356],
        rang: '1',
        territoire: 'nouvelle-grenade',
        coords: [4970, 4356],

        contexte: [
            {
                de: 1712,
                texte: `Ville fluviale sur un bras secondaire du río Magdalena, plaque tournante du commerce intérieur entre Carthagène et le cœur du Nuevo Reino de Granada. Fondée en 1537, Mompox est la ville la plus prospère du Magdalena moyen : ses marchands contrôlent le transit des marchandises entre la côte et l'intérieur, et ses orfèvres — héritiers d'une tradition qui remonte aux Zenús préhispaniques — produisent une filigrane en or réputée dans tout l'empire espagnol.
<br><br>
Tous les convois d'or descendant d'Antioquia vers Carthagène passent par Mompox ; toutes les marchandises européennes montant vers Bogotá y transitent. La ville est riche, marchande et relativement autonome — ses élites créoles négocient avec les autorités de Carthagène et de Bogotá d'égal à égal. Les crues du Magdalena, qui durent plusieurs mois par an, transforment ses rues en canaux navigables et isolent la ville du monde terrestre.`,
            },
        ],

        population: `~8 000 habitants`,

        note_mj: `✅ Fondation 1537, rôle de plaque tournante commerciale sur le Magdalena : établi (McFarlane, <em>Colombia before Independence</em>, 1993).
✅ Filigrane de Mompox, orfèvrerie réputée : établi.
✅ Crues saisonnières du Magdalena inondant la ville : établi — caractéristique géographique permanente.
⚠️ Population en 1712 : estimation.`,
    },

    // ── TAMALAMEQUE ──────────────────────────────────────────────────────────

    {
        id: 'tamalameque',
        nom: 'Tamalameque',
        type: 'port',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5006, 4370],
        rade: [4988, 4366],

        contexte: [
            {
                de: 1712,
                texte: `Bourg sur le río Magdalena, en amont de Mompox, à la jonction des routes fluviales vers l'intérieur du continent. Tamalameque est une étape sur la voie d'eau qui remonte vers Bogotá et vers les provinces andines — un poste de relais où les pirogues chargent vivres et eau douce avant de longs jours de remontée contre le courant, jusqu'aux rapides de Honda. La région est connue pour la pêche et pour le tabac des rives du Magdalena.`,
            },
        ],

        population: `~1 500 habitants`,

        note_mj: `✅ Tamalameque comme étape fluviale sur le Magdalena moyen : établi géographiquement.
⚠️ Population en 1712 : estimation.`,
    },

    // ── 63. APUERTO / EL DESEMBARCADERO / PLASENCIA / TRINIDAD (MAGDALENA) ───────
    // Ces quatre toponymes de la colonne 3 désignent des relais fluvials modestes
    // sur le Magdalena moyen-supérieur, peu ou pas documentés individuellement.
    // Regroupés en une note de zone plutôt qu'en entrées séparées.
    // → Si la carte les place clairement à des positions distinctes et espacées,
    //    des entrées minimales pourront être créées à l'occasion.

    // ── MARIQUITA ──────────────────────────────────────────────────────────────

    {
        id: 'mariquita',
        nom: 'Mariquita',
        type: 'port',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5113, 5021],
        rade: [5087, 5001], // embarquement sur le Magdalena, par Honda
        // ⚠️ "Mariguetta" sur la Jaillot — identification avec Mariquita
        // confirmée par la position sur la carte moderne par rapport à Bogotá.
        // Plus importante que les relais fluviaux en aval (Trinidad, Plasencia,
        // El Desembarcadero) — entrée dédiée justifiée.

        contexte: [
            {
                de: 1712,
                texte: `Ville du Magdalena supérieur, fondée en 1551 au pied de la cordillère centrale, sur la route fluviale entre Bogotá et Carthagène. Mariquita est l'étape clé de la navigation entre la capitale du Nuevo Reino et la côte Caraïbe : son port, Honda, est tout près. Voyageurs et marchandises venus de Bogotá y rejoignent le fleuve, sous les rapides, avant de s'embarquer sur les pirogues qui les porteront vers Mompox et Carthagène. La ville est aussi un centre d'exploitation minière — ses mines d'or et d'argent ont été parmi les plus actives du XVIe siècle, aujourd'hui en déclin mais encore en activité partielle.
<br><br>
Mariquita est entourée de forêts tropicales d'altitude où pousse le quinquina (<em>Cinchona</em>) — l'écorce dont on tire la quinine, remède contre la fièvre paludéenne. La plante est encore peu exploitée systématiquement en 1712, mais les Jésuites en ont compris la valeur médicale depuis le siècle précédent et la "poudre des Jésuites" commence à circuler en Europe.`,
            },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Fondation 1551, position sur la route Bogotá–Carthagène via le Magdalena : établi.
✅ Mines d'or et d'argent actives au XVIe siècle, en déclin au XVIIIe : établi (McFarlane, <em>Colombia before Independence</em>, 1993).
✅ Quinquina dans les forêts environnantes, "poudre des Jésuites" : établi — la quinine de cette région sera systématiquement étudiée par la mission botanique de Mutis à la fin du XVIIIe siècle.
⚠️ Population en 1712 : estimation.`,
    },

    // ── SANTA MARTA ──────────────────────────────────────────────────────────

    {
        id: 'santa-marthe',
        nom: 'Santa Marta',
        type: 'port',
        rade: [5145, 3939],
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5163, 3960],

        contexte: [
            {
                de: 1712,
                texte: `La plus ancienne ville de Nouvelle-Grenade encore debout, fondée en 1525 — avant Carthagène, avant Lima, avant Bogotá. Santa Marta n'a jamais dépassé Carthagène dans la hiérarchie commerciale de la côte Caraïbe : son port est moins bien abrité, son arrière-pays moins accessible, et les autorités de Madrid ont systématiquement favorisé Carthagène pour les grands convois. En 1712, Santa Marta est une ville de second rang — chef-lieu d'une province côtière vivant d'un commerce de bois, de coton et de tabac, et d'une contrebande structurelle avec les navires anglais et hollandais.
<br><br>
La Sierra Nevada de Santa Marta, visible depuis la mer à grande distance, est le plus haut massif côtier du monde — ses sommets enneigés à 5 700 mètres dominent une côte tropicale. Les Arhuacos et les Kogis qui habitent ses versants ont résisté à toute colonisation durable.`,
            },
        ],

        population: `~5 000 habitants`,

        note_mj: `✅ Fondation 1525 — premier établissement permanent sur le continent sud-américain : établi.
✅ Sierra Nevada de Santa Marta — plus haut massif côtier du monde : établi.
✅ Commerce interlope avec navires anglais et hollandais : cohérent avec les pratiques documentées sur la côte néogrenadine.
⚠️ Population en 1712 : estimation.`,
    },

    // ── SIERRA NEVADA DE SANTA MARTA ────────────────────────────────────────

    {
        id: 'sierra-nevada-santa-marta',
        nom: 'Sierra Nevada de Santa Marta',
        type: 'site_geo',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5225, 3958],

        contexte: [
            {
                de: 1712,
                texte: `Le massif le plus haut du monde directement accessible depuis la mer — ses sommets jumeaux, le Pico Cristóbal Colón et le Pico Simón Bolívar, culminent à 5 775 mètres à moins de 50 kilomètres de la côte Caraïbe. Leurs neiges éternelles sont visibles depuis la mer à plus de 150 kilomètres, par temps clair, depuis les navires naviguant entre Carthagène et Riohacha. Pour tout marin longeant la côte néogrenadine, la Sierra Nevada est l'amers de navigation le plus fiable et le plus spectaculaire des Caraïbes — une muraille de neige au-dessus d'une côte tropicale.
<br><br>
La Sierra abrite les Kogi, les Arhuaco et les Wiwa — nations indiennes qui ont fui vers les hauteurs lors de la conquête et maintenu leur indépendance depuis deux siècles. Aucune expédition espagnole n'a jamais soumis durablement ces communautés de montagne. Les versants inférieurs portent des plantations de cacao et quelques haciendas créoles, mais au-dessus de 2 000 mètres, l'autorité coloniale cède à celle des nations indigènes.`,
            },
        ],

        note_mj: `✅ Sierra Nevada de Santa Marta — plus haut massif côtier du monde (5 775 m à ~50 km de la mer) : établi.
✅ Visibilité depuis la mer à plus de 150 km : établi — repère de navigation historique.
✅ Résistance des Kogi, Arhuaco, Wiwa à la colonisation espagnole depuis le XVIe siècle : établi.
🎲 Pour un navigateur entrant dans la Caraïbe depuis l'est, apercevoir les neiges de la Sierra Nevada au-dessus de la ligne de côte tropicale est un moment saisissant — et un point de positionnement fiable avant l'arrivée à Riohacha ou Santa Marta.`,
    },

    // ── VALLEDUPAR (CIUDAD DE LOS REYES) ─────────────────────────────────────

    {
        id: 'ciuidad-de-los-reyes',
        nom: 'Ciudad de los Reyes de Valledupar',
        label: 'Ciudad de los Reyes',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5390, 4173],
        // ⚠️ Fondée en 1550 sous le nom complet de "Ciudad de los Reyes de Valledupar".
        // Au confluent du río César et d'un affluent, entre la Sierra Nevada de Santa Marta
        // et la Guajira. À ne pas confondre avec Ciudad de los Reyes = Lima (Pérou).

        contexte: [
            {
                de: 1712,
                texte: `Ville fondée en 1550 dans la vallée du río César, entre la Sierra Nevada de Santa Marta et la Guajira. Son nom complet — Ciudad de los Reyes de Valledupar — la distingue de Lima (aussi fondée sous le nom de Ciudad de los Reyes). Valledupar est le centre administratif d'une région d'élevage extensif et de quelques mines d'or alluvionnaire. La ville est un poste avancé face aux Wayuus de la Guajira — nation indigène qui n'a jamais été véritablement soumise à l'autorité espagnole et qui contrôle de facto la péninsule entière.`,
            },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Fondation 1550 sous le nom "Ciudad de los Reyes de Valledupar" : établi.
✅ Distinction avec Lima (Ciudad de los Reyes du Pérou) : établi — même nom officiel, deux villes distinctes.
✅ Résistance des Wayuus de la Guajira à la colonisation espagnole : établi sur la longue durée.
⚠️ Population en 1712 : estimation.`,
    },

    // ── OCAÑA ────────────────────────────────────────────────────────────────

    {
        id: 'ocana',
        nom: 'Ocaña',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5244, 4568],

        contexte: [
            {
                de: 1712,
                texte: `Ville coloniale sur les contreforts andins de la Nouvelle-Grenade, sur la route entre Santa Marta et Bogotá. Fondée en 1570, Ocaña contrôle un col stratégique entre la vallée du Magdalena et les plaines côtières du nord. La ville vit de l'agriculture andine — blé, élevage — et d'un commerce de transit entre la côte Caraïbe et l'intérieur du Nuevo Reino. Son nom reviendra dans l'histoire : c'est à Ocaña que Simón Bolívar tentera en 1828 de faire adopter une nouvelle constitution pour la Grande Colombie.`,
            },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Fondation 1570, position sur la route Santa Marta–Bogotá : établi.
⚠️ Population en 1712 : estimation.`,
    },


    // ── VÉLEZ ────────────────────────────────────────────────────────────────

    {
        id: 'velez-colombia',
        nom: 'Vélez',
        type: 'ville',
        rang: '3',
        territoire: 'nouvelle-grenade',
        coords: [5361, 4896],

        contexte: [
            {
                de: 1712,
                texte: `Ville coloniale de la province de Santander, fondée en 1539 dans un paysage de collines tempérées entre le Magdalena et les Andes orientales. Vélez est l'une des plus anciennes villes de la Nouvelle-Grenade — elle suit Bogotá d'un an. Sa situation sur la route entre Mompox et Bogotá en fait une étape commerciale modeste mais régulière. La région produit du tabac, du coton et de la cire — des marchandises qui descendent vers Mompox et Carthagène.`,
            },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Fondation 1539 — une des plus anciennes villes de Nouvelle-Grenade : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── SANTA FÉ DE BOGOTÁ ───────────────────────────────────────────────────

    {
        id: 'bogota',
        nom: 'Santafé de Bogotá',
        capitale: true,
        type: 'ville',
        rang: '1',
        territoire: 'nouvelle-grenade',
        coords: [5364, 5083],

        contexte: [
            {
                de: 1712,
                texte: `Capitale du Nuevo Reino de Granada, fondée en 1538 par Gonzalo Jiménez de Quesada sur le plateau de la Sabana de Bogotá, à 2 600 mètres d'altitude. Santafé est le siège de la Real Audiencia de Santa Fe — instance judiciaire et administrative qui gouverne un territoire immense s'étendant de la côte Caraïbe aux llanos de l'Orénoque. La ville est froide, brumeuse, ecclésiastique — une capitale de lettrés et de juristes, à cinq semaines de marche de Carthagène par le Magdalena.
<br><br>
Son éloignement des côtes la préserve de la piraterie directe, mais les décisions prises dans ses palais déterminent les flux commerciaux, les politiques fiscales et les garnisons de tout le littoral Caraïbe de la Nouvelle-Grenade. L'or d'Antioquia, les émeraudes de Muzo, le tabac des vallées andines — tout est taxé, enregistré et redistribué depuis Santafé.`,
            },
            {
                de: 1717, a: 1723,
                texte: `Depuis 1717, Santafé est la capitale d'une vice-royauté propre, la Nouvelle-Grenade : Madrid veut mieux contrôler le nord de l'Amérique du Sud.`,
            },
            {
                de: 1723,
                texte: `La vice-royauté de Nouvelle-Grenade, créée en 1717, est supprimée en 1723. Santafé redevient le siège d'une simple présidence.`,
            },
        ],

        population: `~20 000 habitants`,

        note_mj: `✅ Fondation 1538 par Jiménez de Quesada : établi.
✅ Siège de la Real Audiencia de Santa Fe : établi.
✅ Vice-royauté de Nouvelle-Grenade 1717–1723, supprimée, rétablie 1739 : établi — voir aussi carte-data.js (nouvelle-grenade) et entrée panama-city (correction note_mj).
✅ Émeraudes de Muzo, or d'Antioquia : établis.
⚠️ Population en 1712 : estimation.`,
    },

    // ── RIOHACHA (RÍO DE LA HACHA) ───────────────────────────────────────────

    {
        id: 'riohacha',
        nom: 'Riohacha (Río de la Hacha)',
        label: 'Río de la Hacha',
        type: 'port',
        rade: [5483, 3893],
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5482, 3926],

        contexte: [
            {
                de: 1712,
                texte: `Port sur la côte de la Guajira, à l'embouchure du río Ranchería. Riohacha est le centre du commerce des perles de la côte — les bancs d'huîtres perlières de la côte alimentent depuis le XVIe siècle un trafic que les autorités espagnoles tentent de réguler sans grand succès. La ville est aussi un nœud de la contrebande : les Wayuus de la Guajira vendent leurs perles directement aux navires hollandais et anglais sans passer par les douanes espagnoles.
<br><br>
Drake est venu devant Riohacha en 1568, puis l'a prise et brûlée en décembre 1595, pour ses perles. En 1712, la ville reste exposée — peu fortifiée, gouvernée par une garnison insuffisante, à la merci de tout navire de guerre qui se présenterait devant la rade.`,
            },
        ],

        population: `~3 000 habitants`,

        note_mj: `✅ Commerce des perles, bancs d'huîtres perlières : établi.
✅ Contrebande des Wayuus avec navires hollandais et anglais : établi (Klooster, <em>Illicit Riches</em>, 1998).
⚠️ Drake à Riohacha en 1568 et en 1595 (à sourcer).
⚠️ Population en 1712 : estimation.
La Ranchería (colonne 5) désigne la zone de pêche aux perles au large — pas un établissement séparé. Regroupé avec Riohacha.`,
    },

    // ── LA RAMADA ────────────────────────────────────────────────────────────

    {
        id: 'la-ramada',
        nom: 'La Ramada',
        type: 'port',
        rang: '3',
        territoire: 'nouvelle-grenade',
        coords: [5452, 3958],
        rade: [5442, 3940],

        contexte: [
            {
                de: 1712,
                texte: `Bourg côtier entre Riohacha et Santa Marta, sur la côte de la Guajira occidentale. La Ramada est mentionnée dans les sources cartographiques et les chroniques de pirates comme escale sur la côte entre les deux villes principales. La région est dominée par les Wayuus — la présence espagnole y est nominale, et les navires étrangers qui longent la côte font souvent escale dans les anses sans rencontrer d'autorité coloniale.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ Sans doute Nueva Salamanca de la Ramada, fondée au XVIe siècle et déjà déchue (à sourcer). Peu documenté pour 1712. Existence attestée sur les cartes, détails incertains.`,
    },

    // ── GUATAPORI ────────────────────────────────────────────────────────────

    {
        id: 'guatapori',
        nom: 'Guatapurí',
        type: 'ville',
        rang: '3',
        territoire: 'nouvelle-grenade',
        coords: [5574, 4024],
        // ⚠️ Probablement un bourg ou mission de l'intérieur de la Guajira,
        // sur un affluent du río Ranchería ou du río César. Non identifié
        // avec certitude dans les sources coloniales.

        contexte: [
            {
                de: 1712,
                texte: `Bourg de l'intérieur de la Guajira ou de la dépression du César, qui porte le nom du río Guatapurí, la rivière de Valledupar. La région est une zone de contact entre l'autorité espagnole de Riohacha et l'espace autonome des Wayuus — des missions sporadiques ont tenté de s'implanter ici sans succès durable.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ Le nom est celui du río Guatapurí, qui descend de la Sierra Nevada à Valledupar (à sourcer). Aucun bourg de ce nom n'est attesté : la Jaillot a sans doute pris la rivière pour un village.`,
    },

    // ── SAN CRISTÓBAL ────────────────────────────────────────────────────────

    {
        id: 'san-cristobal-tachira',
        nom: 'San Cristóbal',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5584, 4561],
        // ⚠️ Ville andine du Táchira (Venezuela actuel), dans la juridiction
        // de la Nouvelle-Grenade à cette époque. Sur la route entre Bogotá
        // et Maracaibo via Pamplona.

        contexte: [
            {
                de: 1712,
                texte: `Ville andine fondée en 1561 dans la vallée du Táchira, sur la route commerciale reliant Bogotá et Pamplona à Maracaibo et à la côte vénézuélienne. San Cristóbal est le principal centre de la région du Táchira — une zone agricole productive spécialisée dans le blé, le maïs et les pâturages d'altitude. Ses marchés redistribuent les marchandises entre les Andes néogrenadines et les plaines vénézuéliennes.`,
            },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Fondation 1561, position sur la route Bogotá–Maracaibo via Pamplona : établi.
⚠️ Population en 1712 : estimation.
Appartenance à la Nouvelle-Grenade pour cette période : établi — la province du Táchira relève de la Real Audiencia de Santa Fe, non de Caracas.`,
    },

    // ── PAMPLONA ─────────────────────────────────────────────────────────────

    {
        id: 'pamplona-colombia',
        nom: 'Pamplona',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5606, 4698],

        contexte: [
            {
                de: 1712,
                texte: `Ville andine fondée en 1549 dans les hautes terres de la cordillère orientale, sur la route entre Bogotá et les provinces vénézuéliennes. Pamplona est un centre minier et agricole — ses mines d'or et d'argent, exploitées depuis le XVIe siècle, sont en déclin en 1712 mais pas épuisées. La ville est un nœud routier important : les routes vers Santa Marta au nord, Bogotá au sud, et Maracaibo à l'est se croisent dans ses environs. Ses grandes familles créoles contrôlent les haciendas d'élevage de la région.`,
            },
        ],

        population: `~5 000 habitants`,

        note_mj: `✅ Fondation 1549, mines d'or et d'argent : établi.
✅ Nœud routier entre Bogotá, Santa Marta et Maracaibo : établi géographiquement.
⚠️ Population en 1712 : estimation.`,
    },

    // ── SERRANÍA DE OPÓN ─────────────────────────────────────────────────────

    {
        id: 'mont-opon',
        nom: 'Serranía de Opón',
        label: 'Mont de Opon',
        type: 'site_geo',
        rang: '1',
        territoire: 'nouvelle-grenade',
        coords: [5499, 4752],

        contexte: [
            {
                de: 1712,
                texte: `Massif montagneux boisé entre le río Magdalena et les Andes orientales — une zone de collines et de forêts denses que les Espagnols n'ont jamais vraiment colonisée. La serranía de Opón est réputée inaccessible et habitée par des nations indiennes non soumises. Les chroniques de la conquête rapportent que Jiménez de Quesada a traversé ces montagnes en 1536–1538 lors de son expédition depuis Santa Marta vers Bogotá — une marche épuisante dans la boue et la jungle qui a décimé son armée avant même qu'elle atteigne les plaines de la Sabana.`,
            },
        ],

        note_mj: `✅ Serranía de Opón traversée par Jiménez de Quesada lors de la conquête du Nuevo Reino (1536–1538) : établi.
✅ Zone non colonisée en 1712, nations indiennes non soumises : cohérent avec les sources sur la région.`,
    },

    // ── PORTETE / CÔTE DE LA GUAJIRA ─────────────────────────────────────────

    {
        id: 'portete',
        nom: 'Portete (Coquibacoa)',
        label: 'Portete',
        type: 'site_geo',
        rang: '1',
        territoire: 'nouvelle-grenade',
        coords: [5725, 3758],
        // ⚠️ Regroupe "Portete" et "Conquibaco" de la Jaillot — deux noms
        // pour la même zone côtière de la Guajira orientale.
        // "Conquibacoa" est le nom préhispanique de la région (utilisé par les
        // premiers explorateurs espagnols pour désigner la zone du lac Maracaibo
        // et de la Guajira).

        contexte: [
            {
                de: 1712,
                texte: `Baie naturelle sur la côte orientale de la péninsule de la Guajira — l'un des rares mouillages protégés de cette côte venteuse et peu peuplée. Portete est fréquentée par les navires hollandais de Curaçao et les contrebandiers de toutes nations qui viennent acheter des perles et des écailles de tortue aux Wayuus sans passer par les douanes de Riohacha. Les autorités espagnoles tentent périodiquement d'y établir un poste de surveillance — sans succès durable.
<br><br>
"Conquibacoa" est le nom ancien donné par les premiers explorateurs espagnols à toute la région entre la Guajira et le lac Maracaibo, depuis l'expédition d'Alonso de Ojeda en 1499.`,
            },
        ],

        note_mj: `✅ Portete comme mouillage de contrebande sur la Guajira : établi (Klooster, <em>Illicit Riches</em>, 1998).
✅ "Conquibacoa" comme nom ancien de la région — expédition d'Ojeda 1499 : établi.
✅ Résistance wayuu à toute présence espagnole permanente : établi.`,
    },

    // ── MÉRIDA (ANDES VÉNÉZUÉLIENNES) ────────────────────────────────────────

    {
        id: 'merida-venezuela',
        nom: 'Mérida',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5901, 4369],
        // ⚠️ Mérida des Andes vénézuéliennes — à ne pas confondre avec Mérida
        // du Yucatán (id: 'merida', déjà dans villes-data.js).
        // Relève de la Nouvelle-Grenade à cette époque, non du Venezuela
        // (Caracas), malgré sa position géographique.

        contexte: [
            {
                de: 1712,
                texte: `Ville andine fondée en 1558 dans la sierra Nevada de Mérida, à plus de 1 600 mètres d'altitude. Mérida est le centre administratif des Andes vénézuéliennes — une région froide et fertile, spécialisée dans le blé, l'élevage et la fabrication de textiles de laine. La ville dépend administrativement de la Real Audiencia de Santa Fe (Bogotá) plutôt que de Caracas, malgré sa proximité géographique avec le Venezuela. La Sierra Nevada de Mérida, qui culmine au Pico Bolívar, est visible depuis les plaines du lac Maracaibo.`,
            },
        ],

        population: `~6 000 habitants`,

        note_mj: `✅ Fondation 1558, altitude ~1 600 m : établi.
✅ Dépendance administrative de Santa Fe (Bogotá) et non de Caracas en 1712 : établi — la frontière entre les juridictions de Caracas et de Santa Fe dans cette zone est l'objet de tensions récurrentes.
⚠️ Population en 1712 : estimation.
À ne pas confondre avec Mérida du Yucatán (id: 'merida' dans villes-data.js).`,
    },

    // ── MARACAIBO ────────────────────────────────────────────────────────

    {
        id: 'maracaibo',
        nom: 'Maracaibo',
        type: 'port',
        rade : [5950, 4011],
        territoire: 'nouvelle-grenade',
        coords: [5932, 4020],

        contexte: `Maracaibo s'étend sur la rive occidentale du lac du même nom, accessible depuis la mer par un chenal étroit gardé par le <strong>Fort San Carlos de la Barra</strong>. Cette géographie en fait une position structurellement difficile à attaquer et facile à bloquer — elle a pourtant été pillée trois fois : par L'Olonnais en 1666, par Morgan en 1669, qui brûla la flotte espagnole barrant sa retraite, et par Grammont en 1678.

La ville vit du cacao de la région — l'un des meilleurs des Caraïbes — exporté en contrebande vers Curaçao et les Antilles hollandaises autant que légalement. La province a son propre gouverneur et relève de Santa Fe, non de Caracas ; l'éloignement lui laisse une autonomie considérable.`,

        population: `~5 000 habitants`,

        garnison: `Fort San Carlos de la Barra (entrée du lac) : ~80 soldats.`,

        note_mj: `✅ L'Olonnais (1666), Morgan (1669, flotte espagnole détruite), Grammont (1678) : établi (Exquemelin pour les deux premiers).<br>
✅ Fort San Carlos de la Barra : établi.<br>
✅ Commerce interlope cacao → Curaçao : établi (carte-data.js, venezuela).<br>
⚠️ Garnison : estimation par analogie avec les places secondaires vénézuéliennes.`,
    },

    // ── RELAIS FLUVIAUX DU MAGDALENA MOYEN-SUPÉRIEUR ─────────────────────

    {
        id: 'relais-magdalena',
        nom: 'Relais du Magdalena',
        tags: ['Apuerto', 'El Desembarcadero', 'Plasencia', 'Trinidad'],
        type: 'port',
        rang: '2',
        territoire: 'nouvelle-grenade',
        coords: [5112, 4850],
        rade: [5102, 4850],
        // ⚠️ Quatre toponymes de la colonne 3 (Jaillot) sur le Magdalena
        // moyen-supérieur, entre Tamalameque et l'intérieur du Nuevo Reino.
        // Aucun n'est identifié avec certitude comme ville majeure dans les
        // sources coloniales — regroupés en entrée de zone.

        contexte: [
            {
                de: 1712,
                texte: `Le río Magdalena entre Tamalameque et Honda est jalonné de relais, embarcadères et bourgades fluviales dont les noms varient selon les cartes et les sources. Ces postes — "Apuerto", "El Desembarcadero" (le débarquement), "Plasencia", "Trinidad" — sont moins des villes que des fonctions : points de transbordement, de ravitaillement en eau douce, d'attente entre deux sections du fleuve. Le Magdalena est ici un fleuve de méandres et de bancs de sable changeants, navigable seulement par des pirogues et des chaloupes à fond plat conduites par des bateliers locaux qui connaissent chaque passe.
<br><br>
Ces relais constituent l'épine dorsale du commerce intérieur de la Nouvelle-Grenade : tout ce qui monte de Carthagène vers Bogotá, et tout ce qui descend des provinces andines vers la côte, passe par ces embarcadères entre lesquels les marchandises sont transbordées, les mules remplacées par des pirogues, et les voyageurs rançonnés par des bateliers indispensables.`,
            },
        ],

        note_mj: `⚠️ Apuerto, El Desembarcadero, Plasencia, Trinidad (Magdalena) : aucun de ces quatre toponymes n'est identifié avec certitude comme établissement colonial notable dans les sources accessibles. Présents sur la Jaillot comme jalons de la navigation fluviale — regroupés en entrée de zone faute de documentation individuelle suffisante.
Si la carte les place à des positions clairement espacées et distinctes, des entrées minimales individuelles pourront être créées ultérieurement.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE VENEZUELA
    // ═══════════════════════════════════════════════════════════

    // ── LAC MARACAIBO ───────────────────────────────────────────────────────

    {
        id: 'lac-maracaibo',
        nom: 'Lac Maracaibo',
        type: 'site_geo',
        rang: '2',
        territoire: 'venezuela',
        coords: [5985, 4128],

        contexte: [
            {
                de: 1712,
                texte: `Vaste étendue d'eau saumâtre reliée à la mer des Caraïbes par un détroit resserré gardé par le Fort San Carlos de la Barra — en réalité moins un lac qu'un golfe intérieur de 13 000 km², accessible depuis la mer par un chenal de quelques kilomètres de large. Ses rives portent les cacaoyers et les élevages qui font la richesse des provinces de Mérida, Trujillo et Maracaibo. La navigation sur le lac est assurée par des pirogues indiennes et des barques à fond plat qui relient les bourgades côtières.
<br><br>
L'Olonnais a pillé Maracaibo en 1666, Morgan en 1669, Grammont en 1678. Morgan a brûlé la flotte espagnole qui lui barrait la retraite, forçant le passage sous les canons du fort en une manœuvre audacieuse. Le souvenir de ces raids est vif en 1712 — et le Fort San Carlos, renforcé depuis, est la seule défense du lac contre toute attaque venue de la mer.`,
            },
        ],

        note_mj: `✅ L'Olonnais 1666, Morgan 1669 et destruction de la flotte espagnole : établi (Exquemelin). Grammont 1678 : Wikipedia EN (Gibraltar, Venezuela).
✅ Fort San Carlos de la Barra comme unique accès depuis la mer : établi — voir entrée 'maracaibo'.
✅ Nature saumâtre du lac (golfe intérieur) : établi géographiquement.`,
    },

    // ── CORO ─────────────────────────────────────────────────────────────────

    {
        id: 'coro',
        nom: 'Coro (Santa Ana de Coro)',
        label: 'Coro o Venezuela',
        type: 'port',
        rang: '2',
        territoire: 'venezuela',
        coords: [6025, 3997],
        rade: [6037, 3979], // par La Vela, son port
        // ⚠️ La Jaillot indique "Coro o Venezuela (aux Hollandois)" —
        // mention remarquable de l'influence hollandaise de facto sur la ville.

        contexte: [
            {
                de: 1712,
                texte: `Première capitale du Venezuela colonial, fondée en 1527 — la plus ancienne ville permanente du Venezuela actuel. Coro a perdu sa primauté au profit de Caracas depuis 1578, mais elle reste le chef-lieu de la province de Coro et un point d'ancrage sur la côte. La mention de la Jaillot — "<em>aux Hollandois</em>" — dit l'essentiel : Coro est à portée de Curaçao, et la ville entretient des relations commerciales si étroites avec les marchands hollandais que son appartenance espagnole est en partie nominale. Marchandises européennes, esclaves africains, cacao vénézuélien — tout transite par ces canaux informels sans que les autorités de Caracas y puissent grand chose.`,
            },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Fondation 1527, première capitale du Venezuela : établi.
✅ Commerce hollandais structurel via Curaçao : établi (Klooster, <em>Illicit Riches</em>, 1998).
✅ Mention "aux Hollandois" sur la Jaillot : donnée cartographique primaire — reflet de la réalité commerciale perçue par un cartographe français de 1708.
⚠️ Population en 1712 : estimation.`,
    },

    // ── CARACAS ──────────────────────────────────────────────────────────────

    {
        id: 'caraccos',
        nom: 'Caracas (Santiago de León de Caracas)',
        label: 'Caraccos',
        capitale: true,
        type: 'ville',
        rang: '2',
        territoire: 'venezuela',
        coords: [6460, 4156],
        tags: ['Caraccos'],
        // ⚠️ La Jaillot distingue "Caraccos" (zone côtière / La Guaira)
        // et "St Iago de Leon" (la ville proprement dite, au sud dans la vallée,
        // sur le lac de Tocarigua). La Guaira est déjà documentée dans villes-data.js
        // (entrée 'la-guaira'). Cette entrée couvre la ville de Caracas elle-même.

        contexte: [
            {
                de: 1712,
                texte: `Capitale de la province du Venezuela, fondée en 1567 dans une vallée à 900 mètres d'altitude, séparée de la côte Caraïbe par une muraille de montagnes que seul un chemin de montagne raide relie à La Guaira. Cette géographie isole Caracas des attaques maritimes — mais pas toutes : en 1595, l'Anglais Amyas Preston a franchi la sierra par un sentier oublié et brûlé la ville. Caracas est le siège du gouverneur de la province du Venezuela.
<br><br>
L'économie de Caracas repose sur le cacao des vallées côtières, acheminé vers La Guaira puis vers Veracruz ou directement vers l'Espagne. Le commerce interlope avec Curaçao est structurel — les autorités le tolèrent faute de moyens pour l'interdire.`,
            },
        ],

        population: `~6 000 habitants`,

        note_mj: `✅ Fondation 1567, capitale de la province du Venezuela : établi.
✅ Séparation géographique de la côte par la sierra — protection naturelle : établi.
✅ Commerce du cacao, contrebande avec Curaçao : établi (Klooster, 1998).
✅ Real Compañía Guipuzcoana : fondée en 1728 — hors période mais dans l'horizon du jeu.
⚠️ Population en 1712 : estimation.
La Guaira (port de Caracas) est documentée séparément dans villes-data.js (entrée 'la-guaira').
⚠️ Raid d'Amyas Preston en 1595 (à sourcer).
🎲 Le sentier de Preston existe toujours, pour qui sait à qui le demander.`,
    },

    // ── CARABALLEDA ──────────────────────────────────────────────────────────

    {
        id: 'caraballeda',
        nom: 'Nuestra Señora de Caraballeda',
        label: 'N.S. de Caraballeda',
        type: 'port',
        rade : [6505, 4032],
        rang: '3',
        territoire: 'venezuela',
        coords: [6495, 4103],

        contexte: [
            {
                de: 1712,
                texte: `Ancien port de Caracas sur la côte Caraïbe, fondé vers 1567 — le premier débarcadère espagnol de la région avant que La Guaira ne le supplante définitivement. En 1712, Caraballeda n'est plus qu'un village de pêcheurs sur une plage exposée, sans défense ni commerce notable. Son intérêt est historique : c'est ici que débarquaient les colons et les marchandises à destination de Caracas avant la construction du chemin muletier vers La Guaira. Ses habitants l'ont quittée dès les années 1580, et La Guaira a pris sa place.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ Ancien port de Caracas, supplanté par La Guaira. Fondation par Losada vers 1567-1568, abandon vers 1586 (à sourcer).
⚠️ État précis en 1712 : déclin confirmé, détails peu documentés.`,
    },

    // ── OCUMARE / CÔTE CENTRALE ──────────────────────────────────────────────

    {
        id: 'otchierado',
        nom: 'Higuerote (Otchierado)',
        label: 'Otchierado',
        type: 'port',
        rade : [6643, 4057],
        rang: '3',
        territoire: 'venezuela',
        coords: [6636, 4088],
        // ⚠️ "Otchierado" — déformation probable d'Ocumare ou d'un village
        // côtier entre Caraballeda et Barcelona. Identification incertaine.

        contexte: [
            {
                de: 1712,
                texte: `Village côtier sur la côte centrale du Venezuela, entre La Guaira et Cumaná, près du cap Codera. La côte vénézuélienne entre Caracas et Cumaná est une succession de baies et de caps peu peuplés, fréquentés par les pêcheurs locaux et les navires de contrebande qui évitent La Guaira. Cacao et écailles de tortue sortent par ces anses discrètes vers Curaçao et les Antilles françaises.`,
            },
        ],

        population: `Quelques centaines d'habitants`,

        note_mj: `⚠️ « Otchierado » : sans doute Higuerote. La Jaillot le place à l'est de La Guaira ; Ocumare de la Costa, ancienne identification, est à l'ouest. À confirmer.`,
    },

    // ── BARCELONA (COMANAGOTTA) ───────────────────────────────────────────────

    {
        id: 'barcelona-venezuela',
        nom: 'Barcelona',
        label: 'Comanagotta',
        type: 'port',
        rade : [6719, 4066],
        rang: '2',
        territoire: 'venezuela',
        coords: [6711, 4098],
        // ⚠️ Position sur la Jaillot entre Caraballeda et Cumaná, côte centrale.
        // Identification probable avec Barcelona de Anzoátegui (fondée 1671).

        contexte: [
            {
                de: 1712,
                texte: `Port de la côte centrale vénézuélienne, fondé en 1671 sur la baie de Pozuelos. Barcelona est encore une ville jeune en 1712 — à peine quarante ans d'existence, une communauté de colons créoles et de pêcheurs autour d'une rade commode. Sa position entre La Guaira et Cumaná en fait une escale naturelle sur la navigation côtière. Le cacao des vallées de l'arrière-pays commence à transiter par son port, annonçant une prospérité future.`,
            },
        ],

        population: `~2 000 habitants`,

        note_mj: `⚠️ « Comanagotta » = Cumanagoto, du nom des Indiens cumanagotos et de l'ancienne ville voisine, dont Barcelona prit la suite (à sourcer).
✅ Fondation de Barcelona en 1671 : établi.`,
    },


    // ── TRUJILLO (ANDES) ─────────────────────────────────────────────────────

    {
        id: 'trujillo-andes',
        nom: 'Trujillo (Nuestra Señora de la Paz)',
        type: 'ville',
        rang: '2',
        territoire: 'venezuela',
        coords: [5994, 4602],
        // ⚠️ Trujillo andin — zone montagneuse sur l'axe San Cristóbal–Tucuyo.
        // À distinguer de "Truxillo" (rive sud du lac Maracaibo, entrée séparée).
        // La Jaillot distingue deux établissements portant ce nom à des latitudes
        // très différentes.

        contexte: [
            {
                de: 1712,
                texte: `Ville andine fondée en 1557 dans les hauteurs de la cordillère vénézuélienne, sous le nom complet de Trujillo de Nuestra Señora de la Paz. La ville a été déplacée et refondée plusieurs fois avant de trouver son emplacement définitif — une instabilité due aux tremblements de terre et aux raids des nations indiennes non soumises. Trujillo est le centre administratif d'une région de montagne productrice de blé et d'élevage, sur la route entre San Cristóbal au sud-ouest et El Tocuyo au nord-est. En 1678, le flibustier Grammont est monté du lac jusqu'ici et l'a brûlée. Son altitude lui vaut un climat tempéré apprécié dans cette Amérique tropicale.`,
            },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Fondation 1557, déplacements multiples, nom complet incluant "de la Paz" : établi.
⚠️ À distinguer de "Truxillo" lacustre (rive sud du lac Maracaibo) — la Jaillot semble distinguer les deux, mais les deux noms créent une confusion persistante dans les sources cartographiques.
⚠️ Population en 1712 : estimation.
✅ Raid de Grammont, 1678 : Wikipedia EN (Gibraltar, Venezuela).`,
    },

    // ── TRUXILLO (LAC MARACAIBO) ─────────────────────────────────────────────

    {
        id: 'truxillo-maracaibo',
        nom: 'San Antonio de Gibraltar',
        label: 'Gibraltar',
        type: 'port',
        rade : [6040, 4272],
        rang: '2',
        territoire: 'venezuela',
        coords: [6056, 4291],
        // Gibraltar de Venezuela — port lacustre de la rive méridionale du lac
        // Maracaibo. Désigné "Truxillo" sur la Jaillot : confusion due
        // à l'expédition de Grammont (1678).

        contexte: [
            {
                de: 1712,
                texte: `Port lacustre fondé en février 1592 sur la rive méridionale du lac Maracaibo, à l'embouchure des rivières descendant des Andes de Mérida et de Trujillo. Ce poste collecte le cacao, le blé et les produits andins avant de les acheminer par barque vers Maracaibo et la mer Caraïbe. C'est par ce port que transitent les richesses agricoles des provinces de Mérida et de Trujillo — une route fluviale lacustre qui supplée l'absence de route terrestre praticable entre les Andes et la côte.
<br><br>
Gibraltar fut prise et pillée en 1666 par François L'Olonnais, puis en 1669 par Henry Morgan. En 1678, Michel de Grammont s'empara de la petite ville et la pilla, pénétrant jusqu'à Trujillo à l'intérieur des terres. Les dégâts furent si importants qu'en 1680, la ville avait presque entièrement disparu. Quelques maisons et des entrepôts à cacao s'y sont relevés depuis.`,
            },
        ],

        population: `Quelques centaines d'habitants (estimation)`,

        note_mj: `✅ Identification "Truxillo" (Jaillot) = Gibraltar de Venezuela : établi — confusion cartographique due au raid de Grammont (1678), qui débarqua à Gibraltar avant de marcher sur Trujillo andin.
✅ Grammont à Gibraltar et raid sur Trujillo, 1678 : établi (Wikipedia EN, Gibraltar, Venezuela).
✅ Morgan au lac Maracaibo en 1669, exploration des rives méridionales : établi (Exquemelin).
⚠️ Population en 1712 : estimation.`,
    },

    // ── CARORA ───────────────────────────────────────────────────────────────

    {
        id: 'portilla-de-carrora',
        nom: 'Carora (Ciudad del Portillo de Carora)',
        label: 'Portilla de Carrora',
        type: 'ville',
        rang: '2',
        territoire: 'venezuela',
        coords: [6101, 4317],

        contexte: [
            {
                de: 1712,
                texte: `Ville coloniale fondée en 1569 dans une vallée semi-aride des contreforts andins, à mi-chemin entre Maracaibo et Barquisimeto. Carora contrôle un col important — son "portillo" (passage étroit) — sur la route entre le lac Maracaibo et l'intérieur du Venezuela. La ville vit d'un élevage caprin adapté aux conditions sèches de la région, et d'un commerce de transit. Sa position lui vaut un rôle de relais pour les marchandises circulant entre Coro, Maracaibo et El Tocuyo.`,
            },
        ],

        population: `~3 000 habitants`,

        note_mj: `✅ Fondation 1569, nom complet "Ciudad del Portillo de Carora" : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── VALENCIA ─────────────────────────────────────────────────────────────

    {
        id: 'valencia-venezuela',
        nom: 'Nueva Valencia del Rey',
        type: 'ville',
        rang: '2',
        territoire: 'venezuela',
        coords: [6287, 4181],
        // ⚠️ "Tieujo" dans le nom sur la Jaillot pourrait désigner le lago de
        // Tacarigua (lac de Valencia) qui borde la ville à l'est.

        contexte: [
            {
                de: 1712,
                texte: `Deuxième ville du Venezuela colonial, fondée en 1555 dans la vallée de Carabobo, entre le lac de Tacarigua et les contreforts andins. Nueva Valencia del Rey est un centre agricole et d'élevage prospère, sur la route principale reliant Caracas à l'ouest du pays. Sa position dans une vallée fertile et tempérée lui vaut une population plus dense que bien des villes côtières. Le lac de Tacarigua, visible depuis la ville, alimente une pêcherie locale et sert de réservoir pour les terres agricoles environnantes.`,
            },
        ],

        population: `~6 000 habitants`,

        note_mj: `✅ Fondation 1555, deuxième ville du Venezuela colonial : établi.
✅ Lago de Tacarigua (lac de Valencia) à proximité : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── LAC DE TACARIGUA ─────────────────────────────────────────────────────

    {
        id: 'lac-tacarigua',
        nom: 'Lac de Tacarigua (lac de Valencia)',
        label: 'Lac de Tocarigua',
        type: 'site_geo',
        rang: '2',
        territoire: 'venezuela',
        coords: [6368, 4192],

        contexte: [
            {
                de: 1712,
                texte: `Situé dans la vallée de Carabobo, à l'ouest de Caracas, le lac de Tacarigua — nom indigène carib, "Valencia" dans les sources espagnoles — est le plus grand lac d'eau douce du Venezuela. Ses eaux poissonneuses nourrissent les communautés riveraines ; ses rives basses et fertiles portent des cultures irriguées. Le lac n'a aucun débouché maritime — les navires ne peuvent y accéder — mais il structure la géographie humaine de toute la région centrale du Venezuela.`,
            },
        ],

        note_mj: `✅ Lac de Tacarigua = lac de Valencia, lac endoréique (sans exutoire vers la mer) : établi.
✅ Plus grand lac d'eau douce du Venezuela : établi.`,
    },

    // ── LA GUAIRA ─────────────────────────────────────────────────

    {
        id: 'la-guaira',
        nom: 'La Guaira',
        type: 'port',
        rade : [6505, 4037],
        territoire: 'venezuela',
        coords: [6501, 4065],

        contexte: [
            { de: 1712, texte: `Unique débarcadère de Caracas sur la mer des Caraïbes, à quelques kilomètres de la capitale par un chemin de montagne raide. La Guaira est moins une ville qu'un entrepôt portuaire : tout ce qui entre ou sort du Venezuela passe par ses quais. Le cacao de Caracas, les produits manufacturés européens importées — tout transite ici. La douane de La Guaira est un point de friction permanent entre les marchands et l'administration coloniale. En 1680, le flibustier Grammont a surpris le port de nuit.` },
        ],

        population: `~2 000 habitants permanents`,

        note_mj: `⚠️ La Guaira est peu documentée pour 1712 spécifiquement. Toutes les données sont des estimations.<br>
Pas de fort notable en état de fonctionnement à cette date — la défense côtière est assurée par des batteries légères.
<br>⚠️ Raid de Grammont en 1680 (à sourcer).`,
    },

    // ── NIRGUA (NUEVA XERTZ) ─────────────────────────────────────────────────

    {
        id: 'nueva-xertz',
        nom: 'Nirgua (Nueva Jerez)',
        label: 'Nueva Jerez',
        type: 'ville',
        rang: '2',
        territoire: 'venezuela',
        coords: [6297, 4329],
        // ⚠️ Latitude de Carora, longitude du lac de Tacarigua,
        // contreforts des "Monts de St Pedro". Identification avec Nirgua
        // (fondée 1628 sous le nom Nueva Jerez de la Frontera) : solide.

        contexte: [
            {
                de: 1712,
                texte: `Ville fondée en 1628 sous le nom de Nueva Jerez de la Frontera, dans les contreforts des Andes au sud-ouest du lac de Tacarigua. Nirgua est un poste frontière — comme son nom l'indique — à la limite entre les terres colonisées de la côte et les territoires des nations indiennes de l'intérieur. La ville vit d'un élevage extensif et d'une agriculture vivrière, sur une route secondaire reliant Valencia à El Tocuyo. Sa particularité : elle est peuplée et gouvernée par des Noirs libres et des <em>zambos</em>, à qui le roi a laissé leurs charges en échange de la garde du pays. Ses habitants font régulièrement face aux raids des Jirajara et des Ayamán, nations indiennes qui résistent à la colonisation dans les montagnes voisines.`,
            },
        ],

        population: `~2 000 habitants`,

        note_mj: `✅ Fondation 1628 sous le nom Nueva Jerez de la Frontera : établi.
✅ Résistance des Jirajara et Ayamán dans la région : établi.
⚠️ Population en 1712 : estimation.
⚠️ Ville gouvernée par des zambos et mulâtres libres : attesté au XVIIIe siècle (à sourcer). 🎲 Un refuge possible pour un marin noir ou métis.`,
    },

    // ── BARQUISIMETO (NUEVA SEGOVIA) ─────────────────────────────────────────

    {
        id: 'barquisimeto',
        nom: 'Barquisimeto (Nueva Segovia)',
        label: 'Nueva Segovia',
        type: 'ville',
        rang: '2',
        territoire: 'venezuela',
        coords: [6302, 4504],
        // ⚠️ À distinguer de Nueva Segovia hondurienne (id: 'nueva-segovia')
        // et nicaraguayenne. Fondée en 1552 sous le nom Nueva Segovia,
        // rebaptisée Barquisimeto. La Jaillot la désigne encore par son
        // nom de fondation.

        contexte: [
            {
                de: 1712,
                texte: `Fondée en 1552 sous le nom de Nueva Segovia, troisième ville du Venezuela colonial en ancienneté après Coro et El Tocuyo. La ville — connue aujourd'hui sous le nom de Barquisimeto — est le centre d'une région agricole productive dans la vallée du río Turbio. Carrefour des routes entre Coro au nord, Valencia à l'est, El Tocuyo au sud et Maracaibo à l'ouest, Barquisimeto est un nœud commercial de l'intérieur vénézuélien. Ses marchés redistribuent les marchandises entre la côte et les provinces andines.`,
            },
        ],

        population: `~5 000 habitants`,

        note_mj: `✅ Fondation 1552 sous le nom Nueva Segovia, rebaptisée Barquisimeto : établi.
✅ Troisième ville en ancienneté au Venezuela, après Coro et El Tocuyo : établi.
⚠️ Population en 1712 : estimation.
À ne pas confondre avec Nueva Segovia hondurienne (id: 'nueva-segovia') ni nicaraguayenne.`,
    },

    // ── EL TOCUYO ────────────────────────────────────────────────────────────

    {
        id: 'tucuyo',
        nom: 'El Tocuyo',
        type: 'ville',
        rang: '2',
        territoire: 'venezuela',
        coords: [6239, 4578],

        contexte: [
            {
                de: 1712,
                texte: `Deuxième capitale de la province du Venezuela après Coro, fondée en 1545 — la plus ancienne ville de l'intérieur vénézuélien. El Tocuyo a joué un rôle fondateur dans la colonisation du Venezuela : c'est depuis ici que sont parties la plupart des expéditions qui ont fondé Caracas, Valencia, Barquisimeto et Mérida. La ville a perdu sa primauté politique au profit de Caracas depuis 1578, mais elle reste un centre agricole important — ses vignes, ses oliviers et ses cultures céréalières en font le "grenier" de la province de Lara. L'évêché itinérant du Venezuela y a longtemps résidé avant de s'établir définitivement à Caracas.`,
            },
        ],

        population: `~5 000 habitants`,

        note_mj: `⚠️ Fondation 1545 ; capitale après Coro et avant Caracas (à sourcer).
✅ Rôle de base de départ pour les fondations de Caracas, Valencia, Barquisimeto, Mérida : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── MONTS DE SAN PEDRO ───────────────────────────────────────────────

    {
        id: 'monts-san-pedro',
        nom: 'Monts de San Pedro',
        type: 'site_geo',
        rang: '2',
        territoire: 'venezuela',
        coords: [6287, 4400],

        contexte: [
            {
                de: 1712,
                texte: `Ensemble de reliefs modestes courant entre Carora à l'ouest et Nirgua à l'est — ce que la géographie moderne appelle le <strong>macizo de Nirgua</strong> et les serranías de Falcón-Lara. Ces collines et sierras d'altitude modeste (500 à 1 700 mètres) forment la transition entre la dépression de Barquisimeto-Carora au sud et la cordillère de la Costa au nord. Repère topographique pour les muletiers et voyageurs qui traversent l'intérieur vénézuélien — la route entre Carora, Barquisimeto et Valencia serpente à travers ces reliefs avant de descendre vers le lac de Tacarigua.
<br><br>
Ces montagnes sont le territoire des <strong>Jirajara</strong> et des <strong>Ayamán</strong> — deux nations indiennes de chasseurs-cueilleurs organisées en bandes sous l'autorité de caciques, qui ont résisté à la colonisation espagnole depuis le XVIe siècle. Les Ayamán occupent le sud de Falcón et une grande partie du Lara ; les Jirajara les montagnes de Nirgua et du Yaracuy. Leurs raids sur les bourgades espagnoles voisines — Nirgua en particulier — sont une réalité permanente que les autorités de Caracas n'ont jamais réussi à endiguer durablement.`,
            },
        ],

        note_mj: `✅ Macizo de Nirgua et serranías de Falcón-Lara comme relief entre Carora et Nirgua : établi.
✅ Jirajara et Ayamán dans les montagnes de Nirgua et du Lara : établi (sources vénézuéliennes concordantes).
✅ Raids sur Nirgua, résistance à la colonisation : établi — voir entrée 'nirgua'.
⚠️ Britannica signale les Jirajara comme "éteints dès le milieu du XVIIe siècle" — en contradiction avec les sources vénézuéliennes qui les mentionnent jusqu'au XVIIIe siècle. La réalité est probablement un déclin sévère plutôt qu'une extinction totale ; les Ayamán sont mieux documentés pour la période 1712.
⚠️ "Monts de San Pedro" : présent sur la Jaillot, non retrouvé sous ce nom dans les sources modernes — désigne probablement une partie des serranías Falcón-Lara.`,
    },

    // ═══════════════════════════════════════════════════════════
    // CURAÇAO
    // ═══════════════════════════════════════════════════════════

    // ── CURAÇAO ────────────────────────────────────────────────────────────────

    {
        id: 'willemstad',
        nom: 'Willemstad',
        capitale: true,
        type: 'port',
        rade : [6122, 3779],
        territoire: 'curaçao',
        coords: [6138, 3769],

        contexte: `Plaque tournante du commerce hollandais dans les Caraïbes — un entrepôt neutre où transitent marchandises européennes, esclaves africains et produits coloniaux de toutes provenances.<br>
Willemstad s'organise autour de la baie de Sint Anna : le quartier de Punda abrite les entrepôts et les comptoirs des marchands ; le <strong>Fort Amsterdam</strong> (1635) domine l'entrée du chenal depuis la rive est, celle de Punda.
<br><br>
Tout navire avec quelque chose à vendre ou à acheter sans qu'on lui pose de questions trouve ici un interlocuteur. Le cacao de Caracas arrive à Willemstad illégalement et repart légalement ; les produits manufacturés européens font le chemin inverse. En février 1713, l'escadre française de Jacques Cassard débarque sur l'île et ne repart qu'avec une rançon — épisode humiliant pour la WIC.`,

        population: `~8 000 habitants<br>(dont ~5 000 à 6 000 esclaves)`,

        garnison: `Fort Amsterdam : ~120 soldats hollandais`,

        note_mj: `✅ Occupation française de février 1713 : WorldStatesmen.org ; Klooster (1998).<br>
✅ Commerce interlope cacao vénézuélien → Willemstad : Klooster (1998).<br>
✅ Fort Amsterdam (1635) : établi.<br>
⚠️ Garnison : Klooster donne des données économiques — estimation d'après Klooster, <em>Illicit Riches</em> (1998).
<br>✅ Rançon versée à Cassard : Wikipedia EN (Cassard expedition).`,
    },

    // ═══════════════════════════════════════════════════════════
    // MARGUERITA
    // ═══════════════════════════════════════════════════════════

    // ── PAMPATAR ────────────────────────────────────────────────────────────────

    {
        id: 'pampatar',
        nom: 'Pampatar',
        type: 'port',
        rade : [6980, 3927],
        territoire: 'marguerita',
        coords: [6967, 3919],

        contexte: [
            { de: 1712, texte: `Port principal de l'île Marguerita, sur la côte est. Le <strong>Castillo San Carlos Borromeo</strong> (1662–1684) est la seule fortification notable de l'île — construit après les pillages français du XVIIe siècle (1576, 1593, 1677). Fort et port sont sur le même site, gardant l'entrée de la baie de Pampatar. La capitale administrative officielle est La Asunción à l'intérieur, mais les gouverneurs préfèrent souvent résider à Pampatar.` },
        ],

        population: `~2 000 habitants`,

        garnison: `Castillo San Carlos Borromeo : ~60 à 80 soldats.`,

        note_mj: `✅ Castillo San Carlos Borromeo, construit 1662–1684 après les pillages français : établi.<br>
✅ Pillages français 1576, 1593, 1677 : établis.<br>
⚠️ Garnison et population : estimations par analogie avec les forts des provinces marginales vénézuéliennes..`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE NOUVELLE-ANDALOUSIE
    // ═══════════════════════════════════════════════════════════

    // ── CUMANA ────────────────────────────────────────────────────────────────

    {
        id: 'cumana',
        nom: 'Cumaná',
        capitale: true,
        type: 'port',
        rade : [6777, 4075],
        territoire: 'nouvelle-andalousie',
        coords: [6782, 4094],

        contexte: [
            { de: 1712, texte: `L'une des plus vieilles villes permanentes des Amériques, fondée en 1515 sur la côte nord-est du Venezuela actuel. Point de départ traditionnel des expéditions vers l'Orénoque et les Llanos, Cumaná est aussi le chef-lieu d'une province dont l'économie repose sur le cacao, la pêche et une contrebande structurelle avec les Hollandais du Surinam et les Français de la Martinique. Le <strong>Castillo San Antonio de la Eminencia</strong> domine la ville depuis une colline — fort en étoile commandant le port et ses approches.` },
        ],

        population: `~8 000 habitants`,

        garnison: `Castillo San Antonio de la Eminencia : ~100 à 120 soldats.`,

        note_mj: `✅ Fondation 1515 : établi.<br>
✅ Castillo San Antonio de la Eminencia : établi — fort en étoile sur promontoire.<br>
⚠️ Garnison : estimation d'après le rang de Cumaná comme chef-lieu de province.<br>
Trinidad dépend nominalement de la province de Cumaná jusqu'en 1731.`,
    },

    // ── ARAYA ────────────────────────────────────────────────────────────────

    {
        id: 'santiago-de-araya',
        nom: 'Santiago de Araya',
        type: 'port',
        rang: '2',
        territoire: 'nouvelle-andalousie',
        coords: [6890, 4048],
        rade: [6878, 4044],
        // ⚠️ Position des actuelles Araya — péninsule et salines.

        contexte: [
            {
                de: 1712,
                texte: `Péninsule aride à l'entrée du golfe de Cariaco, en face de Cumaná — et site des plus grandes salines naturelles des Caraïbes. Les salines d'Araya ont été au cœur d'un conflit commercial et militaire majeur au XVIIe siècle : les navires hollandais venaient y charger du sel en masse sans payer de droits, défiant le monopole espagnol. Madrid a construit le <strong>Castillo de Santiago de Araya</strong> en 1625 pour les en empêcher — une forteresse massive et coûteuse, délibérément démantelée en 1762 par les Espagnols eux-mêmes pour éviter qu'elle ne tombe aux mains des Anglais.
<br><br>
En 1712, le château est encore debout et partiellement en service, bien que la grande époque du conflit hollandais sur le sel soit révolue. La péninsule reste un repère de navigation incontournable à l'entrée du golfe de Cariaco.`,
            },
        ],

        garnison: `Castillo de Santiago de Araya : ~60 soldats. Effectif réduit par rapport au XVIIe siècle — la menace hollandaise s'est atténuée.`,

        note_mj: `✅ Salines d'Araya, conflit hollandais au XVIIe siècle, construction du Castillo de Santiago en 1625 : établi (Goslinga, <em>The Dutch in the Caribbean</em>, 1971).
✅ Démantèlement du château par les Espagnols en 1762 : établi — hors période mais dans l'horizon du jeu.
⚠️ Garnison en 1712 : estimation réduite par rapport aux effectifs du XVIIe siècle.`,
    },

    // ── MACURO ───────────────────────────────────────────────────────────────

    {
        id: 'macuro',
        nom: 'Macuro (anse de Colomb)',
        type: 'port',
        rade : [7299, 3999],
        rang: '2',
        territoire: 'nouvelle-andalousie',
        coords: [7262, 4019],
        // ⚠️ Pointe extrême orientale de la péninsule de Paria.

        contexte: [
            {
                de: 1712,
                texte: `Anse à la pointe extrême orientale de la péninsule de Paria — le premier point du continent américain où Christophe Colomb a débarqué, lors de son troisième voyage en août 1498. Colomb a compris qu'il touchait un continent (et non une île) en observant le débit d'eau douce de l'Orénoque dans le golfe de Paria. En 1712, il n'y a là qu'une plage et quelques Indiens, ignorants de sa place dans l'histoire — mais tout navigateur lettré qui mouille dans cette anse sait qu'il pose l'ancre là où l'Europe a découvert l'Amérique du Sud.`,
            },
        ],

        population: `Aucun village espagnol`,

        note_mj: `✅ Débarquement de Colomb à Macuro en août 1498, premier contact européen avec le continent sud-américain : établi.
✅ Déduction de Colomb sur le débit de l'Orénoque comme preuve d'un continent : établi (journaux de Colomb, troisième voyage).
⚠️ La mission de San José de Macuro n'est fondée qu'en 1738 (à sourcer).`,
    },

    // ── AROMAIA (ORÉNOQUE) ────────────────────────────────────────────────────

    {
        id: 'aromaia',
        nom: 'Aromaia',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-andalousie',
        coords: [7326, 4462],

        contexte: [
            {
                de: 1712,
                texte: `Territoire et nation arawak de l'Orénoque moyen, connu depuis l'expédition de Walter Raleigh en 1595. C'est ici que régnait le vieux cacique Topiawari, oncle et successeur de Morequito, que les Espagnols avaient fait exécuter. Raleigh l'a rencontré et a recueilli ses récits sur El Dorado et la cité de Manoa. Aromaia est moins un lieu précis qu'une région — les méandres et les îles de l'Orénoque dans ce secteur forment un labyrinthe que les Arawaks connaissent par cœur et que les Espagnols ne maîtrisent pas. En 1712, la présence espagnole dans cette zone se limite à quelques missions jésuites précaires.`,
            },
        ],

        note_mj: `✅ Expédition Raleigh 1595, rencontre avec Topiawari ; Morequito était déjà mort : établi (Raleigh, <em>The Discoverie of the Large, Rich, and Bewtiful Empyre of Guiana</em>, 1595).
✅ Légende d'El Dorado liée à cette région : établi comme tradition, non comme fait historique.
⚠️ Missions jésuites dans la région en 1712 : présence probable, détails peu documentés.`,
    },

    // ── ARIACOA ──────────────────────────────────────────────────────────────

    {
        id: 'ariacoa',
        nom: 'Ariacoa',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-andalousie',
        coords: [7043, 4475],

        contexte: [
            {
                de: 1712,
                texte: `Village ou mission sur l'Orénoque, dans la région de la Nouvelle-Andalousie. La zone entre Cumaná et l'Orénoque inférieur est en 1712 une frontière mouvante entre l'autorité espagnole — représentée par quelques missions capucines et jésuites — et les nations indiennes de l'Orénoque qui n'ont jamais été soumises. Ariacoa est l'un de ces postes précaires, dont l'existence dépend de la tolérance des nations locales.`,
            },
        ],

        note_mj: `⚠️ Ariacoa : peu documenté — village ou mission de l'Orénoque inférieur, identification précise incertaine.`,
    },

    // ── SANTO TOMÉ DE GUAYANA ────────────────────────────────────────────────

    {
        id: 'st-thomas-guayana',
        nom: 'Santo Tomé de Guayana',
        label: 'St Thomas',
        type: 'port',
        rade : [7123, 4729],
        rang: '2',
        territoire: 'nouvelle-andalousie',
        coords: [7173, 4736],

        contexte: [
            {
                de: 1712,
                texte: `Poste espagnol à la confluence de l'Orénoque et du río Caroní, fondé en 1595 — l'année même où Raleigh remontait l'Orénoque à la recherche d'El Dorado. Santo Tomé est la porte d'entrée vers l'Orénoque supérieur et les llanos vénézuéliens. C'est ici que transitent les quelques marchandises qui descendent de l'intérieur — peaux, résines, quelques grammes d'or alluvionnaire — et que les missions jésuites et capucines de l'Orénoque s'approvisionnent.
<br><br>
La ville a été prise et brûlée en janvier 1618 par les hommes de Raleigh, menés par Lawrence Keymis ; lui-même, malade, était resté à Trinidad. Son fils y a été tué, on n'a trouvé ni or ni El Dorado, et Raleigh a été décapité à son retour en Angleterre. Le souvenir de ce raid marque encore les habitants.`,
            },
        ],

        population: `~1 000 habitants`,

        note_mj: `✅ Fondation 1595, position au confluent Orénoque–Caroní : établi.
⚠️ Raid de janvier 1618 mené par Keymis, mort du fils de Raleigh, décapitation de Raleigh à Londres (à sourcer).
⚠️ Population en 1712 : estimation.`,
    },

    // ── MACUREVOARI ──────────────────────────────────────────────────────────

    {
        id: 'macurevoari',
        nom: 'Macurevoari',
        type: 'ville',
        rang: '2',
        territoire: 'nouvelle-andalousie',
        coords: [7224, 4634],
        // ⚠️ Nord-nord-est de Santo Tomé, sur le lac de Caslipa
        // (probablement le lac Capanaparo ou un lac des llanos de l'Orénoque).

        contexte: [
            {
                de: 1712,
                texte: `Village ou mission sur les rives d'un lac des llanos de l'Orénoque, au nord-nord-est de Santo Tomé de Guayana. Les llanos sont en 1712 une zone quasi-inexplorée par les Espagnols : une immensité de savanes inondables en saison des pluies, peuplée de nations indiennes indépendantes — Achaguas, Sálivas, Guahibos — que les missions jésuites tentent de rassembler dans des <em>reducciones</em>. Les lacs des llanos sont des réservoirs de poissons et de caïmans, et des repères de navigation pour les pirogues indiennes.`,
            },
        ],

        note_mj: `⚠️ Macurevoari : non identifié avec certitude dans les sources coloniales. Village ou mission des llanos de l'Orénoque — existence probable, détails inconnus.
⚠️ "Lac de Caslipa" sur la Jaillot : identification incertaine — pourrait correspondre au lac Capanaparo ou à un lac des llanos aujourd'hui asséché ou renommé.`,
    },

    // ── MOREQUITO PORTUS ─────────────────────────────────────────────────────

    {
        id: 'morequito-portus',
        nom: 'Porto Morequito',
        type: 'port',
        rade: [7111, 4871],
        rang: '3',
        territoire: 'nouvelle-andalousie',
        coords: [7086, 4870],

        contexte: [
            {
                de: 1712,
                texte: `Mouillage de l'Orénoque associé au souvenir du cacique Morequito — chef d'Aromaia exécuté par les Espagnols peu avant la venue de Walter Raleigh, en 1595. C'est ici que Raleigh a jeté l'ancre, et que le vieux Topiawari, oncle du mort, est venu lui parler des peuples de l'intérieur. Le "porto" désigne probablement un méandre ou un bras mort de l'Orénoque utilisé comme mouillage protégé.
<br><br>
En 1712, le nom survit sur les cartes comme souvenir d'une rencontre qui a changé la perception européenne de l'Orénoque — mais le mouillage lui-même n'est qu'une rive de fleuve tropical sans établissement permanent.`,
            },
        ],

        note_mj: `✅ Morequito, déjà exécuté ; rencontre de Raleigh avec Topiawari en 1595 : établi (Raleigh, <em>Discoverie of Guiana</em>, 1595).
✅ L'informateur de Raleigh est donc Topiawari, et non Morequito.
Le nom survit sur les cartes du XVIIIe siècle par tradition cartographique héritée de Raleigh.`,
    },

    // ── TUTERITONA ───────────────────────────────────────────────────────────

    {
        id: 'tuteritona',
        nom: 'Tuteritona',
        type: 'site_geo',
        rang: '3',
        territoire: 'nouvelle-andalousie',
        coords: [7130, 4780],

        contexte: [
            {
                de: 1712,
                texte: `Village ou mission de l'Orénoque supérieur ou des llanos orientaux, dont le nom est une translittération d'un nom arawak ou carib non identifié avec certitude. La région est en 1712 une frontière active entre les missions jésuites de l'Orénoque et les nations indiennes non contactées de l'intérieur du continent. Ces postes précaires disparaissent et réapparaissent selon les violences, les épidémies et les retraits missionnaires.`,
            },
        ],

        note_mj: `⚠️ Tuteritona : non identifié dans les sources coloniales accessibles. Village ou mission de l'Orénoque — existence présumée d'après la Jaillot, détails inconnus.`,
    },

    // ── VERINA (CARIACO) ─────────────────────────────────────────────────

    {
        id: 'verina',
        nom: 'Verina (Cariaco)',
        label: 'Verina',
        type: 'port',
        rade : [6889, 4070],
        rang: '2',
        territoire: 'nouvelle-andalousie',
        coords: [6884, 4103],
        // ⚠️ Position sur la Jaillot : rive sud du golfe de Cariaco,
        // au sud d'Araya et à l'est de Cumaná. Identification avec Cariaco
        // (bourg colonial sur la côte intérieure du golfe) : probable d'après
        // la géométrie cartographique — le golfe de Cariaco tire d'ailleurs
        // son nom de cet établissement.

        contexte: [
            {
                de: 1712,
                texte: `Bourg sur la rive méridionale du golfe de Cariaco, eaux calmes et abritées à l'est de Cumaná. Le golfe de Cariaco — dont ce bourg a probablement donné le nom — est un plan d'eau encaissé entre la péninsule d'Araya au nord et la côte continentale au sud, à l'abri des vents et des houles de la Caraïbe ouverte. Ses eaux poissonneuses nourrissent les communautés côtières ; ses rives portent du cacao et un tabac fameux, que toute l'Europe a fumé sous le nom de « Verina ». Un mouillage tranquille, loin des circuits commerciaux principaux, apprécié des navires qui veulent réparer ou attendre sans être vus depuis le large.`,
            },
        ],

        population: `~1 500 habitants`,

        note_mj: `⚠️ Identification de "Verina" avec Cariaco : probable d'après la position géographique sur la Jaillot — le golfe de Cariaco est la seule étendue d'eau cohérente avec le triangle Cumaná–Verina–Araya décrit par la carte. La phonétique "Verina" ne correspond pas directement à "Cariaco" — pourrait désigner un village distinct sur la même rive, aujourd'hui disparu ou renommé.
⚠️ Population en 1712 : estimation.
⚠️ Le tabac de « Verina » (ou Varinas) est plus souvent rattaché à Barinas, dans les llanos ; Dampier et d'autres le placent près de Cumaná (à sourcer).`,
    },

    // ═══════════════════════════════════════════════════════════
    // TRINIDAD
    // ═══════════════════════════════════════════════════════════

    // ── PUERTO ESPAÑA ────────────────────────────────────────────────────

    {
        id: 'puerto-espana',
        nom: 'Puerto España',
        tags: [`Port of Spain`, "Port-d'Espagne"],
        type: 'port',
        territoire: 'trinidad',
        coords: [7387, 3989],
        rade: [7384, 4001],

        contexte: [
            { de: 1712, texte: `La capitale officielle de Trinidad est San José de Oruña (Saint Joseph), mais les gouverneurs résident en pratique à Puerto España, mieux située pour surveiller le trafic maritime du golfe de Paria. Puerto España est un bourg de quelques centaines de maisons sans défense organisée, dont la principale activité est un commerce de contrebande avec les Hollandais, les Français et les Anglais des îles voisines. Le cacao de Trinidad sort la nuit dans les criques du nord-ouest ; les manufactures européennes entrent de la même façon.` },
        ],

        population: `~800 à 1 000 habitants`,

        note_mj: `✅ Préférence des gouverneurs pour Puerto España sur San José de Oruña : carte-data.js (trinidad).<br>
⚠️ Population : estimation.<br>
Pas de fort à Puerto España en 1712 — la défense de Trinidad est quasi inexistante. Coordonnées Saint-Joseph de Oruña : [7410, 3990].`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE SURINAME / GUYANE HOLLANDAISE
    // ═══════════════════════════════════════════════════════════

    // ── PARAMARIBO ────────────────────────────────────────────────────

    {
        id: 'paramaribo',
        nom: 'Paramaribo',
        capitale: true,
        type: 'port',
        rade : [8280, 4575],
        territoire: 'suriname',
        coords: [8218, 4616],

        contexte: `Capitale de la colonie hollandaise du Suriname, sur la rive gauche du fleuve Suriname. Paramaribo est un hub commercial prospère — ses plantations de sucre, exploitées par une main-d'œuvre servile massive, en font l'une des colonies les plus productives des Caraïbes. Le <strong>Fort Zeelandia</strong> (1667) occupe la pointe nord de la ville.
<br><br>
En octobre 1712, le corsaire français <strong>Jacques Cassard</strong> remonte le fleuve avec son escadre et rançonne la colonie. Pendant l'attaque, des planteurs envoient leurs esclaves se cacher en forêt : beaucoup n'en reviendront pas.<br><br>
La guerre des Marrons est la réalité permanente de la colonie : des milliers d'esclaves africains fuient les plantations pour la forêt intérieure, où ils forment des communautés autonomes résistant efficacement aux expéditions militaires hollandaises depuis les années 1690. Cette guerre absorbe des ressources considérables et inquiète toutes les colonies à main-d'œuvre servile des Caraïbes.`,

        population: `~5 000 à 8 000`,

        garnison: `Fort Zeelandia : ~150 soldats hollandais.<br>Les expéditions contre les Marrons mobilisent des effectifs supplémentaires variables.`,

        note_mj: `✅ Fort Zeelandia (1667) : établi.<br>
✅ Guerre des Marrons depuis les années 1690 : Price (1973).<br>
✅ Gestion tripartite Société du Surinam depuis 1683 : établi.<br>
⚠️ Garnison : estimation d'après Price, <em>Maroon Societies</em> (1973) — Price donne des données sur les expéditions militaires plutôt que sur la garnison fixe.<br>
Note toponymique : "Paragotos" sur la carte Jaillot désigne probablement le même site que "Suriname" — deux sources compilées sans recoupement par le cartographe.
<br>✅ Cassard débarque le 10 octobre 1712 et repart le 27 avec une rançon : Wikipedia EN (Cassard expedition). ⚠️ Esclaves cachés en forêt puis enfuis : à sourcer.<br>
⚠️ Le café n'arrive au Suriname que vers 1720 (à sourcer).`,
    },

    // ── NIEUW MIDDELBURG + FORT NIEUW ZEELAND ───────────────────────────────

    {
        id: 'nieuw-middelburg',
        nom: 'Nieuw Middelburg',
        type: 'site_hist',
        rade : [7831, 4452],
        rang: '2',
        territoire: 'suriname',
        coords: [7817, 4513],
        // ⚠️ Sur le fleuve Pomeroon (Poumaron sur la Jaillot), côte de la
        // Guyane hollandaise occidentale — géographiquement dans ce qui est
        // aujourd'hui le Guyana, mais dans le bloc cartographique Suriname.
        // Un fort associé, Fort Nieuw Zeeland, est indiqué en amont sur le
        // même fleuve — distinct du Fort Zeelandia de Paramaribo ("Fort Funda"
        // sur la Jaillot).

        contexte: [
            {
                de: 1712,
                texte: `Ruines d'une colonie hollandaise sur le fleuve Pomeroon. Les Anglais l'occupent en 1666 ; relevée ensuite par les Hollandais, elle est détruite par des corsaires français en 1689. On ne l'a pas rebâtie. La Compagnie des Indes occidentales y entretient un petit poste, pour marquer sa frontière et commercer avec les Arawaks. Les plantations les plus proches sont sur l'Essequibo.`,
            },
        ],

        population: `Quelques gardiens`,

        garnison: `Un simple poste de garde : quelques soldats de la WIC.`,

        note_mj: `✅ Occupation anglaise en 1666, destruction par des corsaires français en 1689, puis simple poste de garde : Wikipedia EN ; Atlas of Mutual Heritage.
✅ « Suriname, aux Anglois et Hollandois » sur la Jaillot : souvenir de la colonie anglaise, cédée aux Hollandais en 1667 (Breda).
⚠️ Le Fort Nieuw Zeeland, en amont, est tombé avec la colonie : aucune garnison attestée en 1712.`,
    },

    // ── FORT KYK-OVER-AL ────────────────────────────────────────────────────

    {
        id: 'fort-kyk-over-al',
        nom: 'Fort Kyk-Over-Al',
        type: 'fort',
        rang: '2',
        territoire: 'suriname',
        coords: [7824, 4602],
        rade : [7827, 4626], // repère fluvial (étape 3d, 20/12/2026)
        // ⚠️ Sur un îlot au confluent de l'Essequibo et du Mazaruni,
        // dans ce qui est aujourd'hui le Guyana — dans le bloc cartographique
        // Suriname de la Jaillot.

        contexte: [
            {
                de: 1712,
                texte: `Premier fort hollandais de Guyane, fondé en 1616 sur un îlot rocheux au confluent de l'Essequibo et du Mazaruni — position qui lui vaut son nom : <em>Kyk-Over-Al</em>, "regarde partout" en hollandais. Du haut de ses murs, la vue porte sur les trois cours d'eau qui convergent au même point. Le fort est la tête de la colonie d'Essequibo depuis près d'un siècle : c'est depuis ici que les marchands hollandais organisent le commerce avec les nations arawaks de l'intérieur — coton, rocou, bois de teinture contre haches, couteaux et perles de verre.
<br><br>
En 1712, le fort est en service mais son rôle décline : les plantations côtières de cacao et de sucre, plus accessibles et plus rentables, déplacent le centre de gravité de la colonie vers l'aval. Kyk-Over-Al reste un symbole et une position de surveillance, mais les grandes décisions de la colonie se prennent désormais plus près de la côte.`,
            },
        ],

        garnison: `~30 à 50 soldats. Estimation d'après Hartsinck, <em>Beschryving van Guiana</em> (1770) — source postérieure mais couvrant l'histoire coloniale de la période.`,

        note_mj: `✅ Fondation 1616, position au confluent Essequibo–Mazaruni : établi (Hartsinck, 1770 ; Wikipedia EN, Fort Kyk-Over-Al).
✅ Nom hollandais "Kyk-Over-Al" — vue panoramique sur les trois confluents : établi.
✅ Rôle central dans la colonie d'Essequibo depuis le XVIIe siècle : établi.
⚠️ Garnison en 1712 : estimation — Hartsinck donne des données générales, pas des effectifs précis par année.`,
    },

    // ── VILLAGES DU DELTA (MARAWALLI, MAPUETA, MACHARIBI, VAPERON) ──────────

    {
        id: 'villages-delta-suriname',
        nom: 'Villages du delta du Suriname',
        tags: ['Marawalli', 'Mapueta', 'Macharibi', 'Vaperon'],
        type: 'ville',
        rang: '2',
        territoire: 'suriname',
        coords: [7975, 4691],
        // ⚠️ Quatre villages arawaks ou caribs représentés sur la Jaillot
        // dans le delta du Suriname et des fleuves voisins.
        // Identifications approximatives :
        // · Marawalli → probablement sur le Marowijne (Maroni) ou un distributaire
        // · Mapueta → probablement sur le Coppename ou le Saramacca
        // · Macharibi → non identifié, fleuve occidental du Suriname
        // · Vaperon → pourrait correspondre à Warapicou ou village carib du bas Maroni

        contexte: [
            {
                de: 1712,
                texte: `Villages arawaks et caribs dans le delta surinamais et sur les fleuves côtiers de la Guyane hollandaise. Ces communautés indigènes sont les intermédiaires indispensables du commerce hollandais avec l'intérieur : elles fournissent vivres, pirogues, guides et informations sur les routes fluviales vers les forêts de l'arrière-pays. Les marchands de Paramaribo et d'Essequibo entretiennent avec elles des relations commerciales stables depuis plusieurs générations — échanges de coton, de rocou et de bois contre outils de métal, perles et eau-de-vie.
<br><br>
Ces mêmes villages sont aussi des refuges potentiels pour les esclaves marrons qui fuient les plantations hollandaises — tension permanente que les autorités de Paramaribo tentent de gérer en maintenant des traités distincts avec chaque communauté. La guerre des Marrons qui absorbe une part croissante des ressources militaires de la colonie oppose précisément les Hollandais aux esclaves fugitifs qui ont trouvé refuge dans la forêt avec l'aide, parfois, de ces villages côtiers.`,
            },
        ],

        note_mj: `⚠️ Identifications individuelles incertaines — noms translittérés approximativement par les cartographes hollandais puis français. Les quatre toponymes correspondent à des villages réels en 1712 mais leur identification précise avec des lieux actuels est hasardeuse.
✅ Rôle des communautés arawaks et caribs comme intermédiaires commerciaux dans la colonie d'Essequibo et du Suriname : établi (Price, <em>Maroon Societies</em>, 1973).
✅ Guerre des Marrons et tensions avec les villages indigènes côtiers : établi.`,
    },

    // ── MATUNERE MONTAGNES (TUMUC-HUMAC) ────────────────────────────────────

    {
        id: 'matunere-montagnes',
        nom: 'Matunere Montagnes (Tumuc-Humac)',
        type: 'site_geo',
        rang: '2',
        territoire: 'suriname',
        coords: [7618, 4967],
        // ⚠️ Massif à la frontière entre le Suriname, la Guyane française
        // et le Brésil. La Jaillot les place comme limite méridionale du
        // Suriname — au-delà commence la "Guiane" sans établissement.

        contexte: [
            {
                de: 1712,
                texte: `Massif montagneux formant la ligne de partage des eaux entre les fleuves côtiers du Suriname au nord et les affluents de l'Amazone au sud — frontière naturelle entre le monde connu des colonies hollandaises et la forêt amazonienne inexplorée. Les Hollandais n'ont jamais franchi ces montagnes ; les Amérindiens qui les habitent — Tiriyós, Wayanas — n'ont jamais été contactés par les Européens. Au-delà commence la <em>Guiane</em> que la Jaillot représente comme un blanc sur la carte, sans nom ni établissement.
<br><br>
C'est depuis ces hauteurs que naissent les fleuves où les esclaves marrons du Suriname établissent leurs communautés autonomes — Saramaka, Ndyuka — à l'abri des expéditions militaires hollandaises qui peinent à pénétrer dans ces forêts.`,
            },
        ],

        note_mj: `✅ Tumuc-Humac comme ligne de partage des eaux Suriname–Amazone : établi géographiquement.
✅ Communautés marrons (Saramaka, Ndyuka) dans les fleuves intérieurs du Suriname : établi (Price, <em>Maroon Societies</em>, 1973).
✅ Tiriyós et Wayanas dans les hauteurs — non contactés par les Européens en 1712 : établi.
La "Guiane" au sud des Matunere est hors carte pour les établissements — Cayenne est hors cadre de la Jaillot.`,
    },

    // ═══════════════════════════════════════════════════════════
    // BAHAMAS
    // ═══════════════════════════════════════════════════════════

    // ── BAHAMAS ─────────────────────────────────────────────

    {
        id: 'harbour-island',
        nom: 'Harbour Island',
        type: 'port',
        rade : [4722, 1605],
        territoire: 'eleuthera',
        coords: [4719, 1610],

        contexte: [
            {
                de: 1712,
                texte: `Îlot de quelques kilomètres au nord-est de la pointe septentrionale d'Eleuthera, Harbour Island est le centre le plus actif de l'archipel des Bahamas hors Nassau. Sa baie naturelle, protégée par un banc de sable, offre un mouillage abrité accessible aux sloops et aux goélettes — mais difficile pour les grands bâtiments, ce qui constitue une protection naturelle.

La communauté résidente compte une trentaine de familles — descendants des fondateurs puritains de 1648, protestants républicains hostiles par tradition à la monarchie. <!--Cette mémoire les range sans hésitation dans le camp hanovrien en 1718 quand la question du pardon royal divise Nassau. -->

Harbour Island est le sas entre Nassau et le monde légal. Des marchands de Boston et de Charles Town y traitent avec les pirates sans se compromettre directement à Nassau. Les familles Darvill et Stillwell fournissent vivres, eau douce et rhum ; Richard Thompson et John Cockram importent depuis Curaçao et les colonies continentales les marchandises manufacturées que les pirates ne peuvent obtenir ailleurs.

La batterie côtière construite par le vice-gouverneur Walker vers 1710 — quatre canons et quelques pierriers commandant l'entrée du port — change de mains selon les circonstances.`,
            },
            {
                de: 1717, a: 1718,
                texte: `Les pirates occupent la batterie côtière avec une cinquantaine d'hommes.`,
            },
        ],

        population: `~150 à 200 résidents permanents ; population flottante variable — un seul navire pirate représente 60 à 100 hommes supplémentaires`,

        garnison: `Batterie Walker (~1710) : 4 canons, quelques pierriers. Pas de garnison régulière — occupée selon les circonstances par des civils armés, des pirates, ou laissée à l'abandon.`,

        note_mj: `✅ Une trentaine de familles, 150 à 200 résidents : chiffres de 1717. Rapport Musson 1717 (deux navires de Boston) : Calendar of State Papers Colonial.
✅ Personnages attestés : Jonathan Darvill, Daniel Stillwell, Richard Thompson, John Cockram — B.C. Brooks, Bahamas Shipping Records 1721–1725 ; Wikipedia EN (John Cockram).
✅ Batterie Walker ~1710, 4 canons, occupation pirate 1717 : Calendar of State Papers ; Rogers rapports 1718.
✅ Recensement Rogers 1722 : 124 blancs + 5 noirs à Harbour Island, 28 hommes en âge de porter les armes.
Sources : Codex Eleuthera (document de campagne) ; Calendar of State Papers Colonial ; Woodard (2008).`,
    },

    // ── NEW-PROVIDENCE ─────────────────────────────────────────────

    {
        id: 'nassau',
        nom: 'Nassau',
        type: 'port',
        rade : [4534, 1734],
        territoire: 'new-providence',
        coords: [4542, 1739],

        capitale: [
            { de: 1712, a: 1718, texte: 'pirate' },
            { de: 1718, texte: true },
        ],

        population: [
            {
                de: 1712, a: 1714,
                texte: `• 150 à 200 colons résidents<br>• Population pirate flottante, pouvant atteindre 300 à 500 hommes en période de forte activité.`,
            },
            {
                de: 1714, a: 1718,
                texte: `• ~100 colons résidents<br>• Jusqu'à 1 000 pirates en escale`,
            },
            {
                de: 1718,
                texte: `800 à 1 000 personnes :<br>• 300 à 500 colons résidents<br>• 200 à 300 repentis installés<br>• 150 à 200 esclaves<br>• ~100 soldats réguliers`,
            },
        ],

        garnison: [
            {
                de: 1712, a: 1718,
                texte: `Fort Nassau : 4 canons en 1712. Garnison nulle — le fort est aux mains des pirates.`,
            },
            {
                de: 1718, a: 1720,
                texte: `Fort Nassau en reconstruction sous Rogers.<br>~100 soldats réguliers, chroniquement décimés par la fièvre.`,
            },
            {
                de: 1720,
                texte: `Reconstruction de Fort Nassau achevée en janvier 1720.<br>~100 soldats réguliers.`,
            },
        ],

        contexte: [
            {
                de: 1712,
                texte: `Port naturel bien protégé au nord de New Providence. Nassau est le cœur physique de la République Pirate : tavernes, entrepôts de butin, chantiers de carénage improvisés. Le fort surplombe l'entrée du port.`,
            },
            {
                de: 1712, a: 1714,
                texte: `Nassau est un port de refuge pour les pirates depuis la fin du XVIIe siècle. En 1712, c'est une petite communauté de quelques dizaines de colons, principalement des planteurs et des pêcheurs, qui vivent dans des huttes de bois autour d'un fort en ruines, dévasté par un raid franco-espagnol en octobre 1703 — le Fort Nassau, construit par les Anglais en 1697 mais jamais achevé ni entretenu. Port naturel bien protégé par un banc de sable, il s'agit du seul véritable havre de l'archipel des Bahamas — idéal pour les navires rapides comme les sloops et les goélettes. Les pirates y trouvent un refuge sûr, une base d'opérations pour leurs raids, et un marché pour leur butin. La population pirate peut atteindre plusieurs centaines en période de forte activité.`,
            },
            {
                de: 1714, a: 1718,
                texte: `<strong>La République Pirate</strong><br>
                À partir de 1715, la population pirate de Nassau explose — jusqu'à 1 000 hommes en escale à la fois. Les pirates contrôlent effectivement le port et le fort, qui devient leur quartier général de facto. Ils y organisent des raids contre les colonies britanniques et espagnoles, y vendent leur butin à des intermédiaires, et y vivent dans une anarchie relative. La République Pirate est un mélange de camaraderie, de violence, de commerce illicite, et de défiance envers les autorités coloniales. C'est aussi un lieu de refuge pour les pirates en fuite, les mutins, et les marginaux de toutes sortes — une société à part entière avec ses propres règles et sa propre culture.`,
            },
            {
                de: 1718,
                texte: `<strong>Rétablissement de l'autorité britannique</strong><br>
                En 1718, Woodes Rogers, fraîchement nommé Gouverneur royal des Bahamas, arrive à Nassau avec trois navires de guerre et deux cents soldats pour reprendre le contrôle de l'île. Il offre un pardon royal aux pirates qui se rendent, mais une part significative refuse et choisit de se battre ou de fuir. Rogers rétablit l'ordre, reconstruit le Fort Nassau, et tente de redynamiser l'économie locale.`,
            },
        ],

        note_mj: `✅ Coordonnées : nord de New Providence, entrée ouest du port — à caler sur la carte.<br>
        ✅ Fort Nassau reconstruit sous Rogers, achevé janvier 1720 : <em>Calendar of State Papers</em> .<br>
        ✅ Garnison pré-1718 : inexistante en pratique — Walker n'a ni soldats ni budget.<br>
        ✅ Décomposition population post-1718 et milice de 500 lors du raid espagnol de 1720 : <em>Calendar of State Papers Colonial</em> ; <em>Woodard, Republic of Pirates</em>. Les 600 combattants incluent ~100 soldats réguliers + ~500 miliciens (repentis, colons, esclaves armés en crise).
<br>⚠️ Raid franco-espagnol d'octobre 1703, ville et fort détruits (à sourcer).`,
    },

    // ═══════════════════════════════════════════════════════════
    // SÉRIE GRANDES ANTILLES
    // ═══════════════════════════════════════════════════════════

    // ── LA HAVANE ─────────────────────────────────────────

    {
        id: 'la-havane',
        nom: 'La Havane',
        capitale: true,
        type: 'port',
        rade : [3716,2059],
        territoire: 'cuba',
        coords: [3695, 2084],
        tags: ['Havana', 'La Habana'],

        contexte: `Pivot logistique de l'empire espagnol dans les Caraïbes occidentales. La Havane est le point de rassemblement des flottes du Trésor avant leur traversée vers Cadix — tous les galions chargés d'argent péruvien ou mexicain y font escale, s'y ravitaillent, y attendent la saison favorable. Ce statut en fait la ville la plus active et la mieux défendue du monde caraïbe hispanique.

Deux fortifications commandent l'entrée du port : le <strong>Castillo de los Tres Reyes del Morro</strong> à la pointe est du chenal (1589–1630), dominant le passage depuis une falaise de 35 mètres, et le <strong>Castillo de la Real Fuerza</strong> à l'intérieur même de la ville (1558), qui sert davantage de résidence au gouverneur et d'entrepôt que de position défensive face à une attaque navale. En face du Morro, le petit <strong>Castillo de la Punta</strong> croise ses feux avec lui ; une chaîne peut barrer le chenal entre les deux.

<!-- La principale richesse locale est le tabac de la Vuelta Abajo, cultivé par de petits planteurs — les <em>vegueros</em> — sous un monopole royal imposé en 1717 qui déclenche la première révolte cubaine documentée. Les vegueros se soulèvent trois fois (1717, 1720, 1723), chaque fois réprimés, jamais convaincus. En 1723, onze meneurs sont pendus le long des routes de la Vuelta Abajo. -->`,

        population: `~12 000 à 15 000 habitants`,

        garnison: `Castillo del Morro : ~200 soldats. Real Fuerza : ~80 soldats (fonction résidentielle et d'entrepôt autant que militaire). Garnison totale de La Havane : ~500 à 600 hommes en temps ordinaire, pouvant monter à plusieurs milliers lors des escales de la flotte. Estimation d'après Kuethe & Marchena, Soldados del Rey (2005).`,

        note_mj: `⚠️ Castillo del Morro (1589–1630) et Real Fuerza (1558) — deux forts distincts : établi. Troisième fort, San Salvador de la Punta (à sourcer).
✅ Révolte des vegueros 1717, 1720, 1723 — pendaisons 1723 : Wikipedia EN (Vegueros Revolt).
✅ Monopole tabacier imposé 1717 : établi.
⚠️ Garnison : Kuethe & Marchena couvrent la période bourbonienne tardive — extrapolation pour 1712–1724, antérieure aux grandes réformes militaires.`,
    },

    // ── SANTIAGO DE CUBA ─────────────────────────────────────────

    {
        id: 'santiago-de-cuba',
        nom: 'Santiago de Cuba',
        type: 'port',
        rade : [4824, 2544],
        territoire: 'cuba',
        coords: [4824, 2522],

        contexte: [
            { de: 1712, texte: `Second port de Cuba, sur la côte sud orientale — à l'opposé de La Havane tant géographiquement qu'économiquement. Santiago vit dans l'orbite de la Jamaïque britannique voisine autant que dans celle de La Havane : le commerce interlope avec Kingston est structurel, toléré par des gouverneurs locaux qui y trouvent leur compte. Le <strong>Castillo del Morro de Santiago</strong> (San Pedro de la Roca, 1638–1700) domine l'entrée de la baie depuis un promontoire à 60 mètres de hauteur — l'une des positions les mieux conservées de l'architecture militaire espagnole en Amérique.` },
        ],

        population: `~6 000 habitants`,

        garnison: `Castillo del Morro de Santiago : ~150 soldats. Estimation par analogie avec les places secondaires de la Caraïbe espagnole — aucune source primaire directe pour 1712.`,

        note_mj: `✅ Castillo del Morro de Santiago (San Pedro de la Roca), 1638–1700 : établi — classé au patrimoine mondial de l'UNESCO.
✅ Commerce interlope avec la Jamaïque : inféré de la géographie et des pratiques documentées.
⚠️ Garnison et population : estimations.`,
    },

    // ── SANTA CRUZ DEL NORTE (CUBA) ─────────────────────────────────────────

    {
        id: 'santa-cruz-cuba',
        nom: 'Santa Cruz del Norte',
        type: 'port',
        rang: '3',
        territoire: 'cuba',
        coords: [3845, 2076],
        rade: [3861, 2070],
        // ⚠️ Côte nord de Cuba, à l'est de La Havane.

        contexte: [
            {
                de: 1712,
                texte: `Bourg côtier sur la côte nord de Cuba, à l'est de La Havane. Santa Cruz del Norte est une escale sur la navigation côtière entre La Havane et Santiago — un point de relâche pour les navires qui longent la côte cubaine, avec un abri modeste et des provisions. La région produit du tabac et de la mélasse ; quelques petits ingenios (moulins à sucre) commencent à s'établir dans l'arrière-pays.`,
            },
        ],

        population: `~1 000 habitants`,

        note_mj: `⚠️ Santa Cruz del Norte : identification d'après la position sur la Jaillot (côte nord, à l'est de La Havane). Peu documenté pour 1712 spécifiquement.
⚠️ Population : estimation.`,
    },

    // ── SANCTI SPÍRITUS ─────────────────────────────────────────────────────

    {
        id: 'sancti-spiritus',
        nom: 'Sancti Spíritus',
        type: 'ville',
        rang: '2',
        territoire: 'cuba',
        coords: [4149, 2370],

        contexte: [
            {
                de: 1712,
                texte: `L'une des sept villas fondées par Diego Velázquez lors de la conquête de Cuba (1514), dans les plaines du centre de l'île. Sancti Spíritus est une ville agricole tranquille — élevage extensif, culture du tabac, quelques petits moulins à sucre — loin des turbulences des ports de La Havane et de Santiago. Sa position à mi-chemin entre les deux extrémités de l'île en fait un relais commercial sur la route terrestre qui traverse Cuba d'ouest en est.`,
            },
        ],

        population: `~3 000 habitants`,

        note_mj: `✅ Fondation 1514 par Diego Velázquez, l'une des sept villas originelles de Cuba : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── MANZANILLO ──────────────────────────────────────────────────────────

    {
        id: 'mancanilla-cuba',
        nom: 'Manzanillo',
        type: 'port',
        rade : [4539, 2476],
        rang: '2',
        territoire: 'cuba',
        coords: [4556, 2500],

        contexte: [
            {
                de: 1712,
                texte: `Une plage, un mouillage de sable au fond du golfe de Guacanayabo, quelques cabanes : Manzanillo n'est pas une ville, mais l'embarcadère de Bayamo, à une dizaine de lieues dans les terres. On n'y voit presque personne, sauf quand un navire étranger jette l'ancre. Alors descendent de Bayamo les cuirs, le tabac et le bétail, échangés contre des étoffes, des outils et des esclaves venus de la Jamaïque ou de Saint-Domingue. Le commerce est interdit, ancien, et tout le monde y trouve son compte.`,
            },
        ],

        population: `quelques dizaines d'habitants`,

        note_mj: `✅ Pas de ville en 1712 : la fondation date de la fin du XVIIIe siècle (1784 ou 1792 selon les sources), le classement en « puerto menor » de 1794. En 1761, on ne trouve au « Monte de Manzanillo » qu'un caporal et quatre soldats, postés contre la contrebande. D'où une fiche d'embarcadère, et non de port habité.
✅ Contrebande de Bayamo : ancienne et massive. En 1603, la ville se soulève contre l'envoyé du gouverneur venu enquêter. Manzanilla figure parmi les ports de Cuba fréquentés par les Anglais et les Hollandais au XVIIIe siècle.
⚠️ Marchandises échangées et aspect du lieu : reconstitution plausible, sans source directe pour 1712.
✅ Accès (rapport de Domingo Vivero, vers 1767) : mouillage à portée de fusil de terre, fond de sable, pour des navires de dix canons au plus. Voisins : Niquero, quatorze canons, avec carénage ; Ensenada de las Playas, seize canons, avec carénage.
⚠️ Population : estimation. L'ancienne valeur (1 500 habitants) ne correspondait à aucune source.`,
    },

    // ── SPANISH TOWN ─────────────────────────────────────────────────────────────

    {
        id: 'spanish-town',
        nom: 'Spanish Town',
        capitale: true,
        type: 'ville',
        territoire: 'jamaique',
        coords: [4795, 2882],

        contexte: [
            { de: 1712, texte: `Capitale administrative de la Jamaïque. Spanish Town abrite le gouverneur, l'Assemblée coloniale et les tribunaux. Ville de papiers et de fonctionnaires, sans port, à une vingtaine de kilomètres à l'intérieur des terres depuis la baie de Kingston.` },
        ],

        population: `~2 000 habitants`,

        note_mj: `Pas de fort ni de garnison propre — la défense de la Jamaïque est assurée depuis Port Royal. Spanish Town est mentionnée pour compléter la carte administrative, sans intérêt narratif direct pour la campagne.`,
    },

    // ── KINGSTON & PORT ROYAL ─────────────────────────────────────────────────────────────

    {
        id: 'kingston',
        nom: 'Kingston & Port Royal',
        label: 'Kingston',
        type: 'port',
        rade : [4819, 2891],
        territoire: 'jamaique',
        coords: [4833, 2890],

        contexte: [
            {
                de: 1712, a: 1714,
                texte: `<strong>L'ouragan du 28 août 1712 :</strong><br>
Il frappe de nuit, et tout est joué avant l'aube. Dans le havre de Port Royal, une quarantaine de navires coulent ou sont jetés à la côte, vaisseaux de la Reine compris ; beaucoup seront relevés. À Kingston, plus un quai ne tient debout, et presque toutes les barques ont disparu. Deux navires de Londres, le <em>Joseph</em> et l'<em>Amy</em>, sombrent avec tous leurs hommes, sauf les capitaines. Le <em>Joseph</em> était un négrier : plus de cent captifs s'y noient, enchaînés dans la cale.`,
            },
            {
                de: 1712, texte: `<strong>Port Royal</strong> occupait avant 1692 l'angle d'un long banc de sable fermant la baie de Kingston — ville de négoce et de plaisir surnommée "la plus riche et la plus impie du Nouveau Monde". Le tremblement de terre du 7 juin 1692 a englouti les deux tiers de la ville en deux minutes, noyant entre 2 000 et 5 000 personnes. Port Royal n'a pas disparu — la péninsule a été reconsolidée, une partie des bâtiments reconstruits — mais la population civile ne s'y est jamais réinstallée massivement, d'autant qu'un incendie l'a ravagée en 1703. Ce qui reste est militaire et pénal : la base navale de la Royal Navy, les entrepôts d'avitaillement, et le Gallows Point.
<br>
<strong>Le Gallows Point</strong> est le lieu d'exécution des pirates condamnés à Kingston. Les corps sont ensuite exposés en cage de fer à l'entrée du port — pour l'exemple, disent les ordonnances — visibles de tout navire entrant dans la baie.
<br>
<strong>Kingston</strong>, fondée en 1693 sur la rive nord de la baie en face de Port Royal, est le centre marchand de fait. C'est là que les négociants jamaïcains ont leurs entrepôts, leurs comptoirs, leurs tavernes. Le butin pirate revendu par des intermédiaires discrets transite par Kingston avant de disparaître dans le circuit du commerce légal. Le sucre et le rhum jamaïcains partent de ses quais vers l'Angleterre et les colonies du Nord.
<br>
<strong>Fort Charles</strong>, à Port Royal, est la pièce maîtresse de la défense de la baie. Il commande l'entrée depuis la pointe de la péninsule.`,
            },
            { de: 1720, a: 1721, texte: `Le 18 novembre 1720, le capitaine pirate Calico Jack Rackham est exécuté à Port Royal. Il est jugé et pendu à Gallows Point, où son corps est exposé en cage de fer pendant plusieurs mois.` },
            { de: 1721, texte: `Le 29 mars 1721, Charles Vane, l'un des chefs pirates les plus notoires de Nassau, est capturé et pendu à Gallows Point. Son corps est exposé en cage de fer à l'entrée du port pendant plusieurs mois.` },
        ],
        population: `Port Royal : ~2 000 (garnison, marins, personnels navals)
Kingston : ~8 000 (dont ~6 000 esclaves) — centre de gravité commercial de l'île`,

        garnison: `Fort Charles : ~200 soldats d'infanterie régulière, plus la garnison maritime variable selon la présence de la Royal Navy. La Jamaica Station peut compter 3 à 6 frégates en temps ordinaire, davantage en période de crise. Effectif de terre : estimation d'après Pawson & Buisseret, Port Royal, Jamaica (1975).`,

        note_mj: `✅ Tremblement de terre 1692, mort de 2 000 à 5 000 personnes : établi (Pawson & Buisseret, 1975 ; Dunn, Sugar and Slaves, 1972).
✅ Fondation de Kingston 1693 : établi.
✅ Gallows Point — exécution de Vane 1721 : Johnson, General History (1724) ; Wikipedia EN (Charles Vane).
✅ Commerce interlope du butin pirate via Kingston : Calendar of State Papers ; Woodard (2008).
⚠️ Effectif exact de Fort Charles : Pawson & Buisseret donnent des données pour la fin du XVIIe — extrapolation pour 1712–1720.
🎲 Kingston est le passage obligé pour tout navire qui veut commercer légalement en Jamaïque. Port Royal est le passage obligé pour tout navire qui veut être inspecté, armé, ou pendu.
✅ Ouragan : lettre du gouverneur Hamilton, 10 octobre 1712, et ses listes de navires (<em>Calendar of State Papers Colonial</em>, vol. 27). Port Royal : 24 navires coulés ou jetés à la côte puis relevés, dont le <em>Weymouth</em> et deux sloops de guerre, et 16 autres perdus. Ce sont deux listes distinctes, sans total : « une quarantaine » est notre addition (un nom, <em>August's prize</em>, figure dans les deux). Kingston : 5 perdus, 3 échoués, tous les quais détruits.
✅ 28 août en calendrier anglais, soit le 8 septembre pour les Français et les Espagnols.
✅ Pas d'épidémie ensuite, le temps étant resté sec ; Assemblée repoussée au 14 octobre (Hamilton).
⚠️ Heures : de 21 h 30 à minuit selon Hamilton, de 20 h à 2 h selon un article de Purdue.
⚠️ Nombre total de morts inconnu. Les « 400 morts » souvent cités sont ceux de l'ouragan du 28 août <strong>1722</strong>, le même jour dix ans plus tard ; un auteur (Cundall) est ambigu sur ce point.
⚠️ Esclaves noyés du <em>Joseph</em> : Woodard, <em>Republic of Pirates</em>, cité par l'article de Purdue. Le même article croit possible que Charles Vane ait été à bord d'un des sloops touchés.
⚠️ Incendie de Port Royal en 1703 (à sourcer).
🎲 Coques à relever, équipages sans navire, planteurs endettés, vivres chers : l'automne 1712 est bon pour qui a un navire en état. L'ouragan de 1722 est à venir.`,
    },

    // ══════════════════════════════════════════════════════════
    // SAINT-DOMINGUE (PARTIE FRANÇAISE)
    // ══════════════════════════════════════════════════════════

    // ── LÉOGÂNE ──────────────────────────────────────────────────────────────

    {
        id: 'leogane',
        nom: 'Léogâne (Yaguana)',
        label: 'Léogâne',
        type: 'port',
        rade : [5345, 2727],
        rang: '2',
        territoire: 'saint-domingue',
        coords: [5378, 2732],
        // ⚠️ Indiqué "G. de Yaguana" sur la Jaillot — nom de la baie,
        // conservant le souvenir de la ville espagnole Yaguana détruite
        // lors des devastaciones de 1605.

        contexte: [
            {
                de: 1712,
                texte: `Siège d'un Conseil supérieur et ville principale de l'Ouest de Saint-Domingue, à l'entrée du golfe de la Gonâve. Léogâne est fondée sur les ruines de l'ancienne ville espagnole de Yaguana — détruite en 1605 lors des <em>devastaciones</em> ordonnées par Madrid pour priver les interlopes hollandais et français de leurs bases d'approvisionnement. Les Français ont refondé l'établissement sur la même baie, dont le nom taïno "Yaguana" survit sur toutes les cartes.
<br><br>
En 1712, Léogâne est l'une des villes les plus actives de Saint-Domingue : ses plaines côtières portent des habitations sucrières en plein essor, et son port expédie sucre, indigo et coton vers La Rochelle et Nantes. La ville est aussi un souvenir flibustier — c'est depuis Léogâne que plusieurs expéditions contre les côtes espagnoles ont été organisées au XVIIe siècle, et nombre de ses habitants descendent de boucaniers reconvertis en planteurs.`,
            },
        ],

        population: `~5 000 habitants dans la ville et ses environs immédiats`,

        note_mj: `✅ Yaguana détruite lors des devastaciones de 1605 : établi.
✅ Le Conseil de Petit-Goâve devient celui de Léogâne ; la ville est à la pointe de Léogâne depuis novembre 1708 (Manioc). Léogâne est dans la partie de l'Ouest, non du Sud.
✅ Essor sucrier de la plaine de Léogâne au début du XVIIIe siècle : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── PORT-DE-PAIX ──────────────────────────────────────────────────────────

    {
        id: 'port-de-paix',
        nom: 'Port-de-Paix',
        label: 'Port-de-Paix',
        type: 'port',
        rade : [5433, 2553],
        rang: '2',
        territoire: 'saint-domingue',
        coords: [5433, 2563],
        // ⚠️ Indiqué "P. Paix" sur la Jaillot, côte nord-ouest de Saint-Domingue.

        contexte: [
            {
                de: 1712,
                texte: `Premier établissement français permanent d'Hispaniola, fondé en 1664 sur la côte nord-ouest de l'île — une position choisie pour sa proximité avec l'île de la Tortue, base historique des flibustiers français. Port-de-Paix est le berceau de la colonisation française de Saint-Domingue : c'est depuis ce port que les boucaniers de la Tortue ont progressivement étendu leur emprise sur la partie occidentale de l'île, jusqu'à ce que le traité de Ryswick (1697) reconnaisse officiellement la souveraineté française sur Saint-Domingue.
<br><br>
En 1712, Port-de-Paix est dépassé par Le Cap-Français comme premier port de la colonie, mais il conserve une importance stratégique sur la côte nord-ouest. Anglais et Espagnols l'ont prise et saccagée en 1695, et elle ne s'en est jamais vraiment remise. Son histoire flibustière est dans toutes les mémoires — les anciens de la ville se souviennent d'une époque où les frères de la côte y vendaient leurs prises avant de repartir chasser le galion. Aujourd'hui, les planteurs ont remplacé les corsaires, mais l'esprit de la frontière n'est pas tout à fait mort.`,
            },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Fondation en 1664 comme premier établissement français permanent d'Hispaniola : établi.
✅ Lien historique avec la Tortue et les flibustiers français : établi — voir entrée 'tortue'.
✅ Traité de Ryswick 1697, reconnaissance de la souveraineté française sur Saint-Domingue : établi.
⚠️ Population en 1712 : estimation.
⚠️ Prise par une expédition anglo-espagnole en 1695 (à sourcer).`,
    },

    // ── PORT-SAINT-MARC (HISPANIOLA FRANÇAISE) ───────────────────────────────

    {
        id: 'port-saint-marc',
        nom: 'Port-Saint-Marc',
        type: 'port',
        rade : [5321, 2627],
        rang: '3',
        territoire: 'saint-domingue',
        coords: [5348, 2634],

        contexte: [
            {
                de: 1712,
                texte: `Port sur la côte ouest d'Hispaniola, dans la baie de la Gonâve, au nord du golfe de la Gonâve. La double dénomination de la Jaillot — "Port de Guanives ou Port Saint-Marc" — mêle deux lieux voisins, les Gonaïves au nord et Saint-Marc au sud. Port-Saint-Marc est en 1712 un port secondaire de Saint-Domingue, moins actif que Port-de-Paix ou Léogâne mais utile comme escale sur la côte occidentale — sucre et indigo de l'arrière-pays immédiat commencent à transiter par ses quais.`,
            },
        ],

        population: `~1 500 habitants`,

        note_mj: `✅ « Guanives » = Gonaïves, une autre baie, plus au nord : la Jaillot confond les deux.
⚠️ Population en 1712 : estimation — Port-Saint-Marc est encore peu développé à cette date.`,
    },

    // ── XARAGUA (HISPANIOLA FRANÇAISE) ──────────────────────────────────────

    {
        id: 'xaragua',
        nom: 'Xaragua',
        label: 'Xanagua',
        type: 'site_hist',
        rang: '3',
        territoire: 'saint-domingue',
        coords: [5305, 2714],
        // ⚠️ Xaragua est un nom historique taïno — le territoire du cacique
        // Anacaona, dans le sud-ouest d'Hispaniola. En 1712, cette zone est
        // française (Les Cayes, Léogâne). La Jaillot de 1708 peut encore
        // porter ce nom par tradition cartographique.

        contexte: [
            {
                de: 1712,
                texte: `Nom historique du territoire taïno du sud-ouest d'Hispaniola — le caciquat d'Anacaona, la "Fleur d'Or", reine poète qui régna sur Xaragua à la fin du XVe siècle. En 1503, le gouverneur Nicolás de Ovando a convié Anacaona et ses chefs à un festin de paix avant de les massacrer ou de les pendre — l'un des épisodes les plus brutaux de la conquête d'Hispaniola, qui a durablement marqué la mémoire locale.
<br><br>
En 1712, "Xaragua" n'est plus qu'un souvenir cartographique : la région est peuplée de colons français et d'esclaves africains cultivant le sucre et l'indigo dans les plaines des Cayes. Le nom taïno survit sur les cartes anciennes comme trace d'un monde effacé.`,
            },
        ],

        note_mj: `✅ Caciquat de Xaragua, reine Anacaona : établi (Las Casas, <em>Brevísima Relación</em>).
✅ Massacre d'Anacaona par Ovando en 1503 : établi.
✅ Zone française en 1712 malgré la représentation espagnole sur la Jaillot de 1708 : la frontière de Ryswick (1697) place le sud-ouest dans la colonie française — la Jaillot peut être en retard sur cette réalité.`,
    },

    // ── AZUA / SAVANA ───────────────────────────────────────────────────────

    {
        id: 'savana',
        nom: 'Cavaillon (Savana)',
        label: 'Savana',
        type: 'port',
        rang: '3',
        territoire: 'saint-domingue',
        coords: [5236, 2851],
        rade: [5242, 2873],
        // ⚠️ La Jaillot (1708) place ce lieu côté espagnol, mais la position
        // au nord de l'Île-à-Vache ("I. Vaca") est sans ambiguïté française
        // en 1712. Correspond à la zone de Cavaillon / Les Cayes /
        // Saint-Louis-du-Sud sur la côte méridionale de Saint-Domingue français.
        // La Jaillot est en retard sur la frontière réelle issue de Ryswick (1697).

        contexte: [
            {
                de: 1712,
                texte: `Bourg de la côte méridionale de Saint-Domingue, au nord de l'Île-à-Vache — l'île où Morgan a hiverné en 1668–1669 avant son raid sur Maracaibo, et qui lui a servi de base pour organiser ses expéditions. Tout ce rivage appartient à la <strong>Compagnie de Saint-Domingue</strong>, créée en 1698 et installée à Saint-Louis. Elle seule a le droit d'y commercer, et les habitants fraudent avec la Jamaïque. La côte méridionale française est en 1712 moins développée que la côte nord (Cap-Français, Port-de-Paix), mais ses plaines commencent à attirer des colons : sucre, indigo et coton y poussent dans les vallées irriguées par les rivières descendant des montagnes du sud. La région correspond à l'actuelle zone des Cayes — qui deviendra au XVIIIe siècle l'une des plaines sucrières les plus productives de l'île.`,
            },
        ],

        population: `~1 500 habitants`,

        note_mj: `⚠️ Identification avec Cavaillon / zone des Cayes : probable d'après la position au nord de l'Île-à-Vache. La Jaillot (1708) place ce lieu côté espagnol — erreur cartographique ou retard sur la frontière de Ryswick (1697). Territoire corrigé en 'saint-domingue' pour la campagne (1712).
✅ Île-à-Vache comme base de Morgan en 1668–1669 : établi (Exquemelin).
⚠️ Population : estimation.
⚠️ Compagnie royale de Saint-Domingue, 1698-1720, siège à Saint-Louis (à sourcer). 🎲 Des colons privés de navires : des acheteurs de contrebande tout trouvés.`,
    },


    // ── YAQUIMO ─────────────────────────────────────────────────────────────

    {
        id: 'yaquimo',
        nom: 'Yaquimo (Jacmel)',
        label: 'Yaquimo',
        type: 'port',
        rade : [5407, 2898],
        rang: '2',
        territoire: 'saint-domingue',
        coords: [5393, 2884],
        // ⚠️ La Jaillot (1708) place Yaquimo côté espagnol, mais correspond
        // sans ambiguïté à Jacmel (arrondissement de Jacmel) — côté français
        // en 1712. Même décalage cartographique que pour Cavaillon/Savana :
        // la Jaillot est en retard sur la frontière de Ryswick (1697).

        contexte: [
            {
                de: 1712,
                texte: `Port de la côte méridionale de Saint-Domingue, dont le nom taïno — Yaquimo — rappelle l'occupation précolombienne. La baie de Jacmel est l'un des meilleurs mouillages naturels de la côte sud d'Hispaniola : bien abritée, accessible, avec de l'eau douce disponible. En 1712, c'est un port secondaire de la colonie française, moins actif que Port-de-Paix ou Léogâne mais dont la rade accueille les navires de commerce régionaux et quelques corsaires qui préfèrent la discrétion de la côte méridionale à l'animation du nord. Le coton et l'indigo de l'arrière-pays commencent à transiter par ses quais.`,
            },
        ],

        population: `~2 000 habitants`,

        note_mj: `⚠️ La position est celle de Jacmel, mais le nom de Yaquimo a plutôt donné Aquin, plus à l'ouest (à sourcer).
⚠️ La Jaillot (1708) place Yaquimo côté espagnol — erreur cartographique corrigée : territoire 'saint-domingue' retenu pour la campagne (1712).
⚠️ Population : estimation.`,
    },

    // ── CAP-FRANÇAIS ─────────────────────────────────────────────────────────────

    {
        id: 'cap-francais',
        nom: 'Cap-Français (Le Cap)',
        label: 'Cap-Français',
        capitale: true,
        type: 'port',
        rade : [5508, 2548],
        territoire: 'saint-domingue',
        coords: [5497, 2541],

        contexte: [
            { de: 1712, texte: `Capitale de Saint-Domingue et ville la plus active des Antilles françaises. Le Cap s'étend sur une plaine étroite coincée entre la mer et les mornes du nord d'Hispaniola. Ses quais expédient vers Bordeaux et Nantes le sucre, l'indigo et le cacao des grandes habitations de la plaine du Nord. Un Conseil supérieur y siège, le gouverneur y a pris ses quartiers pendant la guerre, et les négociants de toute la Caraïbe y font escale. Les tavernes, maisons closes et entrepôts du port constituent une économie parallèle fréquentée par des marins de toutes nationalités — dont certains n'ont pas de papiers en règle. Un capitaine avec une cargaison d'origine douteuse y trouvera preneur, à condition de ne pas attirer l'attention des autorités.` },
        ],

        population: `~10 000 à 12 000 habitants (dont ~8 000 esclaves)`,

        note_mj: `✅ Capitale à partir de 1711 (Wikipedia). Avant, le gouvernement était à Petit-Goâve et à Léogâne ; il y retourne en partie ensuite (Manioc ; Presses universitaires de Rennes).
⚠️ Le titre est « gouverneur » : le gouverneur général réside à la Martinique jusqu'en 1714 (à sourcer).
✅ Rôle commercial — sucre, indigo, cacao vers Bordeaux : Debien, Les esclaves aux Antilles françaises (1974).
🎲 Le Cap est le décor de Satiété engendre Démesure (janvier 1714, sous Blénac).`,
    },

    // ── PETIT GOÂVE ─────────────────────────────────────────────────────────────

    {
        id: 'petit-goave',
        nom: 'Petit-Goâve',
        type: 'port',
        rade : [5321, 2757],
        territoire: 'saint-domingue',
        coords: [5340, 2769],

        contexte: [
            { de: 1712, texte: `Ancienne capitale des flibustiers français de Saint-Domingue. Dans les années 1660–1690, Petit-Goâve était le point de rassemblement des boucaniers de la côte ouest d'Hispaniola — une ville de planches et de tavernes où les équipages se formaient, les prises se vendaient, et les gouverneurs fermaient les yeux. La ville fut aussi le siège du gouvernement de la colonie, avant Léogâne et Le Cap. En 1712, cette époque est révolue : Petit-Goâve est un bourg modeste en déclin, dont les habitants vivent surtout d'un petit commerce de denrées et de pêche côtière. Il reste un mouillage commode sur la route entre Le Cap et la côte sud, mais plus rien de la turbulence d'antan.` },
        ],

        population: `~1 500 habitants`,

        note_mj: `✅ Rôle boucanier 1660–1690 : Exquemelin, Flibustiers et boucaniers ; Du Tertre, Histoire générale des Antilles.
✅ Ancien siège du gouvernement et du Conseil, transféré à Léogâne (Manioc). ⚠️ Déclin après 1700 : date précise incertaine.
⚠️ Population 1712 : estimation — aucun recensement précis disponible pour cette date.
🎲 Un PJ qui cherche ici l'animation d'antan sera déçu — et c'est précisément ce décalage qui peut être narrativement intéressant.`,
    },

    // ── BASSE-TERRE (LA TORTUE) ─────────────────────────────────────────────────────────────

    {
        id: 'basse-terre-tortue',
        nom: 'Basse-Terre',
        type: 'port',
        rade : [5309, 2539],
        territoire: 'tortue',
        coords: [5310, 2528],

        contexte: [
            { de: 1712, texte: `Bourg principal de l'île de la Tortue, organisé autour du Fort de la Roche — l'unique position défendable de l'île, taillée à même le promontoire rocheux qui domine la rade. En 1712, la Tortue est une dépendance administrative de Saint-Domingue sans gouverneur propre. Le bourg est modeste : quelques centaines d'habitants, des pêcheurs, une garnison squelettique.` },
        ],

        population: `Quelques centaines d'habitants (garnison, pêcheurs, colons)`,

        garnison: `Fort de la Roche : ~30 à 50 soldats. Estimation par analogie avec les petits postes français des Antilles à population et importance comparables. Aucune source primaire directe disponible pour 1712.`,

        note_mj: `✅ Réputation sanitaire (fièvre jaune rare) : attestée dans les sources de l'époque — Du Tertre, Labat. Explication réelle inconnue des contemporains (altitude, absence de zones marécageuses étendues, moins de moustiques Aedes aegypti).
⚠️ Fort de la Roche : bâti par Le Vasseur vers 1640 (à sourcer). ⚠️ État au début du XVIIIe siècle : inconnu, sans doute délabré.
⚠️ Garnison et population : estimations — aucune source directe.
À ne pas confondre avec l'Isla La Tortuga vénézuélienne.`,
    },

    // ── SANTO-DOMINGO ────────────────────────────────────────────────────────

    {
        id: 'santo-domingo',
        nom: 'Santo Domingo',
        capitale: true,
        type: 'port',
        rade : [5810, 2796],
        territoire: 'santo-domingo',
        coords: [5821, 2780],

        contexte: [
            { de: 1712, texte: `Première ville européenne permanente des Amériques, fondée en 1498 sur la rive sud d'Hispaniola. Santo Domingo conserve son prestige historique — siège de la Real Audiencia, première cathédrale, premier palais colonial du Nouveau Monde — mais la ville est en 1712 une cité appauvrie et clairsemée. La Fortaleza Ozama, construite en 1502 sur la rive du fleuve du même nom, est le plus vieux fort européen des Amériques encore debout. La Real Audiencia de Santo Domingo exerce nominalement une juridiction sur Cuba, Porto Rico, la Floride et le Venezuela, mais cette autorité est de plus en plus théorique à mesure que Madrid réorganise son empire.` },
        ],

        population: `~5 000 à 8 000 habitants (dont ~1 500 esclaves)`,

        garnison: `Fortaleza Ozama : ~80 à 120 soldats. Estimation par analogie avec les garnisons des places espagnoles de même rang et de même éloignement des circuits principaux. Aucune source primaire directe pour 1712.`,

        note_mj: `✅ Fortaleza Ozama, 1502 — plus vieux fort européen des Amériques : établi.
✅ Real Audiencia compétente sur Cuba, Porto Rico, Floride, Venezuela : établi.
⚠️ Garnison et population : estimations.
⚠️ Gouverneur de 1712 non identifié avec certitude avant Pedro de Niela y Torres (1713).`,
    },

    // ── MONTE CRISTI ────────────────────────────────────────────────────────

    {
        id: 'monte-cristi',
        nom: 'Monte Cristi',
        type: 'site_hist',
        rade : [5645, 2530],
        rang: '3',
        territoire: 'santo-domingo',
        coords: [5685, 2532],
        // ⚠️ Monte Cristi est sur la côte nord-ouest d'Hispaniola, dans la
        // partie espagnole — mais c'est une zone de tension avec les boucaniers
        // français depuis des décennies. La frontière dans ce secteur est floue
        // en pratique en 1712.

        contexte: [
            {
                de: 1712,
                texte: `Ancien port de la côte nord-ouest d'Hispaniola, dans la partie espagnole — mais si proche de la frontière française que son identité coloniale est équivoque. Monte Cristi est depuis longtemps un point de contact et de friction entre les boucaniers français de Tortue et les autorités espagnoles de Santo Domingo. La ville a été rasée lors des <em>devastaciones</em> ordonnées par Madrid en 1605–1606 — les Espagnols ont délibérément brûlé les villes du nord d'Hispaniola pour priver les interlopes hollandais et français de bases commerciales. Elle n'a jamais été relevée : il reste une rade, des ruines et du bétail sauvage.
<br><br>
Le Morne de Monte Cristi — un piton calcaire caractéristique visible depuis la mer — est l'amers de navigation le plus connu de la côte nord-ouest d'Hispaniola.`,
            },
        ],

        population: `Déserte, sauf quelques éleveurs de passage`,

        note_mj: `✅ Devastaciones de 1605–1606, destruction délibérée des villes du nord d'Hispaniola : établi.
✅ Morne de Monte Cristi comme repère de navigation : établi.
✅ Zone de friction franco-espagnole sur la frontière nord-ouest : établi pour la période 1650–1697 ; en 1712, la frontière est fixée par Ryswick mais peu surveillée.
✅ Ville dépeuplée en 1605-1606 et refondée seulement en 1751 (Gutiérrez Escudero ; <em>Clío</em> 187).`,
    },

    // ── LA ISABELA ──────────────────────────────────────────────────────────

    {
        id: 'la-isabela',
        nom: 'La Isabela',
        type: 'site_hist',
        rang: '3',
        territoire: 'santo-domingo',
        coords: [5774, 2539],

        contexte: [
            {
                de: 1712,
                texte: `Ruines de la première ville européenne des Amériques, fondé par Christophe Colomb en janvier 1494, lors de son deuxième voyage, sur la côte nord d'Hispaniola. La Isabela a été abandonnée dès 1498, trop exposée aux maladies et trop éloignée des mines d'or du Cibao. Colomb lui-même l'a désertée pour fonder Santo Domingo sur la côte méridionale.
<br><br>
En 1712, il ne reste que quelques pans de murs envahis par la végétation sur un promontoire côtier — mais le nom figure encore sur toutes les cartes par tradition. Pour un navigateur cultivé qui longe la côte nord d'Hispaniola, aborder à La Isabela c'est fouler le premier sol colonisé d'un continent entier.`,
            },
        ],

        note_mj: `✅ Fondation en janvier 1494 par Colomb (en 1493, il n'avait laissé que le fort de La Navidad), premier établissement permanent des Amériques : établi.
✅ Abandon dès 1498 au profit de Santo Domingo : établi.
État en 1712 : ruines côtières, site non habité — présent sur les cartes par tradition cartographique.`,
    },

    // ── SAN JUAN DE LA MAGUANA ──────────────────────────────────────────────

    {
        id: 'maguana',
        nom: 'San Juan de la Maguana',
        type: 'site_hist',
        rang: '3',
        territoire: 'santo-domingo',
        coords: [5657, 2691],

        contexte: [
            {
                de: 1712,
                texte: `Ancienne ville de l'intérieur d'Hispaniola, dans la vallée centrale entre les deux chaînes de montagnes qui traversent l'île. San Juan de la Maguana occupe le site d'un ancien caciquat taïno — Maguana était l'un des cinq grands caciquats de l'île avant la conquête. La ville espagnole a été vidée de force en 1606, comme celles du nord. En 1712, la vallée n'est plus qu'une immense pâture, où des éleveurs vendent du bétail aux Français, de l'autre côté de la frontière.`,
            },
        ],

        population: `Quelques éleveurs dispersés`,

        note_mj: `✅ Maguana comme ancien caciquat taïno, l'un des cinq grands caciquats d'Hispaniola : établi.
✅ Ville dépeuplée en 1606, refondée en 1733 (Gutiérrez Escudero ; <em>Clío</em> 187).`,
    },

    // ── LA CONCEPCIÓN DE LA VEGA ────────────────────────────────────────────

    {
        id: 'conception-vega',
        nom: 'La Concepción de la Vega',
        label: 'Concepción',
        type: 'ville',
        rang: '2',
        territoire: 'santo-domingo',
        coords: [5846, 2656],

        contexte: [
            {
                de: 1712,
                texte: `Ville du Cibao, dans la grande plaine centrale d'Hispaniola — la région la plus fertile de l'île. Fondée par Colomb en 1494, La Vega est l'une des plus anciennes villes européennes des Amériques. Elle a été détruite par un séisme en 1562 et reconstruite quelques kilomètres plus loin — la "Vega Vieja" en ruines est encore visible. La plaine du Cibao produit du tabac, du cacao et des vivres ; La Vega en est le centre de redistribution vers Santo Domingo.`,
            },
        ],

        population: `~4 000 habitants`,

        note_mj: `✅ Fondation par Colomb en 1494 : établi.
✅ Séisme de 1562 et reconstruction : établi.
✅ Vega Vieja (ruines) distincte de la ville reconstruite : établi.
⚠️ Population en 1712 : estimation.`,
    },

    // ── SANTIAGO DE LOS CABALLEROS ──────────────────────────────────────────

    {
        id: 'santiago-hispaniola',
        nom: 'Santiago de los Caballeros',
        label: 'St Iago',
        type: 'ville',
        rang: '2',
        territoire: 'santo-domingo',
        coords: [5798, 2588],

        contexte: [
            {
                de: 1712,
                texte: `Principale ville du Cibao et deuxième ville de la colonie espagnole d'Hispaniola, sur la rive du río Yaque del Norte. Fondée en 1495, elle doit son nom aux nobles espagnols (<em>caballeros</em>) qui l'ont établie. Santiago est le centre du commerce du tabac du Cibao — la région produit les feuilles les plus prisées de l'île, exportées vers l'Espagne et, par contrebande, vers les colonies anglaises et françaises voisines. En 1690, les Français de Saint-Domingue l'ont prise et brûlée. La ville est aussi un nœud routier : les chemins vers Monte Cristi au nord, La Vega au sud et Santo Domingo à l'est convergent ici.`,
            },
        ],

        population: `~6 000 habitants`,

        note_mj: `✅ Fondation 1495, tabac du Cibao : établi.
✅ Commerce interlope du tabac avec colonies anglaises et françaises : établi (Moya Pons, <em>Historia del Caribe</em>).
⚠️ Population en 1712 : estimation.
⚠️ Prise par les Français de Cussy en 1690 (à sourcer).`,
    },

    // ── SEIBO / HIGÜEY / SABANA DE HIGÜEY ───────────────────────────────────

    {
        id: 'huguey',
        nom: 'Higüey',
        label: 'Huguey',
        type: 'ville',
        rang: '2',
        territoire: 'santo-domingo',
        coords: [6054, 2779],
        tags: ['Syrbo', 'Hibona', 'Sabialeonde', 'El Seibo', 'Sabana de Higüey'],
        // ⚠️ La Jaillot place 4 noms pour 3 symboles dans le sud-est d'Hispaniola.
        // Identification :
        // · Syrbo → El Seibo, bourg de l'est de l'île
        // · Hibona → Higüey (ville), fondée 1502
        // · Sabialeonde + Huguey → deux noms pour un même symbole :
        //   "Sabana de Higüey" (la plaine) + "Higüey" (la ville)

        contexte: [
            {
                de: 1712,
                texte: `La région orientale d'Hispaniola regroupe plusieurs bourgs dans la plaine de Higüey et ses environs. <strong>Higüey</strong> (fondée en 1502) est le centre religieux de la région — sa basilique Notre-Dame d'Altagracia, bâtie sur le site d'une apparition mariale, est le principal lieu de pèlerinage d'Hispaniola. <strong>El Seibo</strong>, bourg voisin, est un centre d'élevage dans les plaines orientales. La <strong>Sabana de Higüey</strong> — grande plaine côtière au sud — est un territoire d'élevage extensif, les plus grands hatos de l'est de l'île s'y trouvant. Juan Ponce de León, qui partira à la conquête de Porto Rico en 1508 puis cherchera la Fontaine de Jouvence en Floride, était gouverneur de cette région.`,
            },
        ],

        population: `~5 000 habitants pour l'ensemble de la région`,

        note_mj: `✅ Basilique d'Altagracia à Higüey, lieu de pèlerinage : établi.
✅ Juan Ponce de León comme gouverneur de la région de Higüey avant Porto Rico : établi.
⚠️ La Jaillot dédouble Higüey en "Hibona" (ville) et "Sabialeonde/Huguey" (plaine + ville) — confusion cartographique par superposition de deux noms pour le même lieu.
⚠️ Population : estimation pour l'ensemble de la zone.`,
    },

    // ── HATO DEL CABALLERO ──────────────────────────────────────────────────

    {
        id: 'ocoa',
        nom: 'Vallée d\'Ocoa',
        type: 'ville',
        rang: '3',
        territoire: 'santo-domingo',
        coords: [5634, 2797],
        // ⚠️ La Jaillot indique "Hastio de Dom. Cavalgero" comme annotation
        // de propriété (un hato appartenant à un notable) à proximité du
        // nom de ville "Ocoa". C'est Ocoa qui est le nom de l'établissement.

        contexte: [
            {
                de: 1712,
                texte: `Vallée d'élevage, dans les contreforts méridionaux de la cordillère centrale d'Hispaniola — le nom "Hato de Dom Cavalgero" visible sur la carte désigne la propriété d'un notable local. La vallée d'Ocoa est une zone d'élevage extensif — les hatos sont la structure économique dominante de la colonie espagnole d'Hispaniola — d'immenses propriétés d'élevage extensif de bovins et de porcs, dont les cuirs et les graisses sont exportés vers l'Espagne. Les propriétaires de hatos constituent l'oligarchie créole de Santo Domingo ; leurs propriétés couvrent des dizaines de milliers d'hectares. Aucun bourg ici : des enclos, quelques cases et beaucoup de bêtes.`,
            },
        ],

        population: `Quelques éleveurs et leurs esclaves`,

        note_mj: `⚠️ "Hastio de Dom. Cavalgero" sur la Jaillot est une annotation de propriété foncière (hato d'un don Caballero), pas le nom de la ville.<br>⚠️ Hatos comme structure économique dominante de Santo Domingo : établi (Moya Pons).<br>✅ Le bourg de San José de Ocoa n'est fondé qu'au début du XIXe siècle (à sourcer).`,
    },

    // ── SAN JUAN (PORTO RICO) ─────────────────────────────────────────────

    {
        id: 'san-juan',
        nom: 'San Juan',
        capitale: true,
        type: 'port',
        rade : [6555, 2705],
        territoire: 'porto-rico',
        coords: [6551, 2727],

        contexte: `San Juan est bâtie sur un îlot rocheux relié à l'île principale par deux ponts-levis — position qui en fait naturellement une des places les mieux défendues des Antilles. Deux châteaux-forts commandent l'accès : le <strong>Castillo San Felipe del Morro</strong> à la pointe ouest de l'îlot, dominant l'entrée du chenal depuis le XVIe siècle, et le <strong>Castillo San Cristóbal</strong> à l'est, protégeant l'accès terrestre depuis la grande île. L'enceinte de murailles reliant les deux forts est pratiquement continue.

La ville vit du situado — la subvention annuelle de Mexico finançant garnison et administration — et d'un commerce de contrebande que tout le monde pratique et que personne n'avoue. Les marchands anglais et hollandais qui ne peuvent entrer légalement font escale à Vieques (Boreque sur la carte), à 8 km au sud-est, ou dans les anses de la côte nord.`,

        population: `~6 000 habitants intra-muros`,

        garnison: `Castillo San Felipe del Morro : ~300 soldats. Castillo San Cristóbal : ~150 soldats. Total garnison de la place : ~500 hommes, auxquels s'ajoutent les équipages des navires de course d'Enríquez (variables). Estimation d'après Caro Costas, Legislación Municipal Puertorriqueña, et EnciclopediaPR.`,

        note_mj: `✅ Architecture de la défense (Morro + San Cristóbal + murailles continues) : établi.
✅ Miguel Enríquez — biographie, Medalla de oro 1713, flotte de 30 navires : Wikipedia EN (Miguel Enríquez) ; EnciclopediaPR.
✅ Arrivée de Ribera le 23 décembre 1713 à bord du navire d'Enríquez La Gloria : Wikipedia EN.
✅ Vieques (Boreque) — mouillage de substitution pour les navires étrangers : inféré de la géographie et de la pratique documentée.
⚠️ Effectifs de garnison : les listes d'AGI donnent des effectifs théoriques ; les effectifs réels sont structurellement inférieurs (désertions, maladies, postes non pourvus).
🎲 Enríquez est jouable comme PNJ à part entière : mulâtre, fils d'esclave, anobli de fait, le plus riche des Caraïbes espagnoles, en guerre permanente avec les gouverneurs successifs.`,
    },


    // ── SAN GERMÁN (PORTO RICO) ─────────────────────────────────────────────

    {
        id: 'san-german',
        nom: 'San Germán',
        type: 'ville',
        rang: '2',
        territoire: 'porto-rico',
        coords: [6408, 2749],

        contexte: [
            {
                de: 1712,
                texte: `Deuxième ville de Porto Rico, fondée en 1511 à l'extrémité occidentale de l'île. San Germán a été déplacée plusieurs fois avant de trouver son emplacement définitif dans les collines de l'ouest — chaque version précédente ayant été détruite par des raids de Carib ou de flibustiers. En 1712, c'est une ville tranquille de l'intérieur, sur les hauteurs qui dominent la côte méridionale. La région produit du sucre, du coton et du gingembre. San Germán abrite le couvent de Porta Coeli (1609), l'un des plus anciens d'Amérique encore debout.`,
            },
        ],

        population: `~3 000 habitants`,

        note_mj: `✅ Fondation 1511, déplacements multiples dus aux raids : établi.
✅ Couvent de Porta Coeli (1609) : établi — toujours debout aujourd'hui.
⚠️ Population en 1712 : estimation.`,
    },

    // ═══════════════════════════════════════════════════════════
    // SITES DES PETITES ANTILLES
    // ═══════════════════════════════════════════════════════════

    // ── LEEWARD ISLANDS ─────────────────────────────────────────────

    {
        id: 'saint-johns-antigua',
        nom: "Saint-John's",
        capitale: true,
        type: 'port',
        rade : [7226, 2889],
        territoire: 'leeward-islands',
        coords: [7238, 2905],

        contexte: [
            { de: 1712, texte: `Capitale administrative des Leeward Islands et résidence du gouverneur général. Saint-John's est une ville de fonctionnaires et de planteurs — moins active comme port que English Harbour. C'est ici que siège le Conseil et que se règlent les affaires politiques de l'archipel ; c'est ici aussi que Daniel Parke fut lynché en décembre 1710 et que son successeur Douglas monnaya le pardon royal des assassins.` },
        ],

        population: `~3 000 habitants`,

        note_mj: `✅ Assassinat de Parke, décembre 1710 : Calendar of State Papers ; Encyclopedia Virginia.<br>
✅ Extorsion de Douglas — 10 000 livres pour publier la grâce royale : Wikipedia EN (Walter Douglas).`,
    },

    {
        id: 'english-harbour',
        nom: 'English Harbour',
        type: 'port',
        rade : [7270, 2923],
        territoire: 'leeward-islands',
        coords: [7247, 2916],

        contexte: `Base navale de la Royal Navy dans les Petites Antilles, à une vingtaine de kilomètres au sud-est de Saint-John's. English Harbour est un port naturel exceptionnel — une rade quasi-fermée par deux promontoires, abritée des ouragans, avec un fond suffisant pour recevoir les frégates. Le carénage y est possible à l'abri des regards et des vents : les navires sont basculés sur le côté pour gratter et goudronner leurs coques, opération impossible en pleine mer.
        <br><br>
En 1712, les installations permanentes sont encore modestes — les grands arsenaux et corderies de la Nelson's Dockyard seront construits plus tard dans le siècle. Mais la rade est déjà utilisée régulièrement par les frégates de la Jamaica Station et des Leeward Islands. Pour un navire qui veut savoir où se trouve la Royal Navy dans les Petites Antilles, English Harbour est la première réponse.`,

        population: `Quelques centaines — personnel naval, artisans, esclaves employés aux chantiers`,

        garnison: `Batteries côtières aux deux pointes de l'entrée : ~60 à 80 soldats et artilleurs.<br>
Fort Berkeley (1704) garde l'entrée ; aucun fort majeur en 1712 — les défenses seront renforcées progressivement au cours du siècle.`,

        note_mj: `✅ Qualités nautiques d'English Harbour (rade fermée, carénage possible) : établi.<br>
✅ Nelson's Dockyard — installations permanentes majeures construites à partir des années 1740–1780 : établi. En 1712, les infrastructures sont rudimentaires.<br>
⚠️ Garnison et installations précises en 1712 : peu documentés.`,
    },

    // ── SAINT-THOMAS ─────────────────────────────────────────────

    {
        id: 'charlotte-amalie',
        nom: 'Charlotte Amalie',
        capitale: true,
        type: 'port',
        rade : [6753, 2725],
        territoire: 'saint-thomas',
        coords: [6756, 2714],

        contexte: `Port franc danois — la ville où l'on peut tout vendre et tout acheter sans trop de questions. Charlotte Amalie s'organise autour d'une baie profonde et abritée, dominée par le <strong>Fort Christian</strong> (1672) sur son promontoire rouge. La Compagnie des Indes occidentales danoise administre formellement l'île, mais son contrôle est nominal : l'économie du port franc repose précisément sur l'absence de contrôle rigoureux.
<br><br>
La population est délibérément cosmopolite — Danois, Hollandais, Anglais, Juifs séfarades coexistent sans que nul ne pose de questions sur les origines. Les esclaves africains représentent les cinq sixièmes de la population totale, transitant vers les colonies espagnoles ou employés dans les plantations. En 1712, la pression britannique commence à peser sur les Danois, mais l'économie fondamentale du port franc reste intacte.`,

        population: `~3 600 habitants (dont ~3 000 esclaves)`,

        garnison: `Fort Christian : ~80 soldats danois.<br>
Petite garnison pour une île dont la survie repose sur la neutralité commerciale plutôt que sur la force militaire.`,

        note_mj: `✅ Fort Christian (1672) : établi.<br>
✅ Population cosmopolite, commerce sans questions, communauté juive séfarade : Westergaard (1917) ; Wikipedia EN (Danish West Indies).<br>
✅ Colonisation de Saint-John par Bredal en 1718, tension avec Hamilton des Leeward Islands : St. John Historical Society.<br>
⚠️ Garnison : estimation d'après Westergaard, <em>The Danish West Indies under Company Rule</em> (1917).`,
    },

    // ── SAINT-CHRISTOPHE ─────────────────────────────────────────────

    {
        id: 'basseterre',
        nom: 'Basseterre',
        type: 'port',
        rade : [7038, 2873],
        territoire: 'saint-christophe',
        coords: [7044, 2862],

        contexte: [
            { de: 1712, texte: `Ancienne capitale des Français de Saint-Christophe. L'île était partagée : eux aux deux bouts, les Anglais au milieu, autour d'Old Road. Les Anglais ont pris la partie française en 1702. Basseterre s'étend dans une plaine basse ouverte sur la côte sous le vent — position commode pour le commerce mais sans défense naturelle. La défense de l'île repose sur Brimstone Hill, à une dizaine de kilomètres au nord-ouest. Depuis le traité d'Utrecht (1713), la partie française de l'île a été cédée à la Grande-Bretagne — ses anciennes habitations sont rachetées à bas prix par les planteurs anglais, alimentant une spéculation foncière intense.` },
        ],

        population: `~5 000 habitants à Basseterre`,

        note_mj: `✅ Cession de la partie française par Utrecht 1713 : établi.<br>
⚠️ Basseterre, chef-lieu français, ne devient la capitale britannique qu'en 1727 (à sourcer).<br>
✅ Spéculation foncière post-Utrecht : Wikipedia EN (Saint Kitts).<br>
La défense de l'île est assurée depuis Brimstone Hill — voir entrée dédiée.`,
    },

    {
        id: 'brimstone-hill',
        nom: 'Fort Brimstone Hill',
        type: 'fort',
        territoire: 'saint-christophe',
        coords: [7027, 2852],

        contexte: `"Le Gibraltar des Antilles" — surnom mérité pour un fort établi au sommet d'un promontoire volcanique de 240 mètres dominant toute la côte nord-ouest de Saint-Kitts. La position est naturellement imprenable par voie terrestre : les pentes sont raides, le sommet étroit, et la vue dégagée sur mer permet de signaler tout navire approchant avec plusieurs heures d'avance. Les Anglais y ont établi leurs premières batteries dans les années 1690, après le raid français sur l'île.

En 1712, Brimstone Hill est encore en construction dans sa forme définitive — les travaux s'étalent sur tout le XVIIIe siècle — mais les bastions principaux et l'artillerie sont en place. C'est la clé de la défense des Leeward Islands britanniques dans les Petites Antilles.`,

        population: `Garnison uniquement`,

        garnison: `~200 soldats d'infanterie et artilleurs en 1712, effectif en croissance progressive au fil de l'avancée des travaux.`,

        note_mj: `✅ Position sur promontoire volcanique à 240 m : établi.<br>
✅ Construction progressive depuis les années 1690 jusqu'à la fin du XVIIIe : établi — aujourd'hui classé à l'UNESCO.<br>
⚠️ Garnison précise en 1712 : effectif exact non vérifié sur source primaire<br>
⤷ estimation d'après Hartog, History of St. Eustatius, et les archives de Brimstone Hill (St. Kitts National Archives).<br>
🎲 Brimstone Hill est visible depuis la mer à grande distance — point de repère incontournable pour tout navigateur longeant la côte nord de Saint-Kitts.`,
    },

    // ── MARTINIQUE ─────────────────────────────────────────────

    {
        id: 'fort-royal-martinique',
        nom: 'Fort-Royal',
        capitale: true,
        type: 'port',
        rade : [7341, 3310],
        territoire: 'martinique',
        coords: [7349, 3300],

        contexte: [
            {
                de: 1712,
                texte: `Capitale administrative des Îles du Vent françaises et résidence du gouverneur général. Fort-Royal tient son nom du <strong>Fort Saint-Louis</strong> qui en est l'origine et le cœur — une position sur une presqu'île commandant la grande baie de Fort-Royal, l'un des meilleurs mouillages naturels des Petites Antilles. La ville est militaire et administrative plutôt que marchande — le vrai pouls commercial de la Martinique bat à Saint-Pierre, au nord-ouest.`,
            },
            {
                de: 1717, a: 1718,
                texte: `Le Gaoulé de mai 1717 — soulèvement des grands planteurs contre l'intendant Ricouart et le gouverneur La Varenne — déferle sur Fort-Royal : gouverneur et intendant sont arrêtés dans la ville même et renvoyés de force vers la France.`,
            },
        ],

        population: `~4 000 habitants à Fort-Royal ; ~29 000 sur l'ensemble de l'île (dont ~20 000 esclaves)`,

        garnison: `Fort Saint-Louis : ~250 soldats d'infanterie régulière, plus les artilleurs. Estimation d'après Butel, Histoire des Antilles françaises (2002).`,

        note_mj: `✅ Gaoulé du 23 mai 1717, arrestation de La Varenne et Ricouart : établi (Wikipedia FR ; ANOM).<br>
✅ Fort Saint-Louis comme fondement de la ville : établi.<br>
✅ Mort du gouverneur particulier Montigny, tué par Bartholomew Roberts, octobre 1720 : Johnson, General History (1724).<br>
⚠️ Garnison : Butel (2002) — effectifs précis par fort non établis.`,
    },

    {
        id: 'saint-pierre',
        nom: 'Saint-Pierre',
        type: 'port',
        rade : [7312, 3288],
        territoire: 'martinique',
        coords: [7325, 3278],
        garnison: `Un fort modeste au bord de l'eau, quelques dizaines de soldats (estimation).`,

        contexte: [
            {
                de: 1712,
                texte: `Premier port commercial de la Martinique et ville la plus peuplée de l'île — en tout point l'opposé de Fort-Royal. Saint-Pierre s'étend en croissant au pied de la Montagne Pelée sur la côte nord-ouest, face à une rade ouverte mais fréquentée en permanence.<br>
Les comptoirs des négociants bordelais et nantais s'alignent sur le front de mer ; les navires négriers y débarquent leur cargaison ; les rhums et les sucres partent pour la France. Le commerce interlope avec les Hollandais de Curaçao et de Saint-Eustache est structurel — Saint-Pierre est l'endroit où l'on peut acheter ce que le monopole colonial interdit d'importer officiellement.<br>
Tout capitaine avec une cargaison d'origine incertaine y trouvera preneur.`,
            },
            {
                de: 1717,
                texte: `C'est à Saint-Pierre que s'est organisé le Gaoulé de mai 1717, la révolte des planteurs contre le gouverneur et l'intendant.`,
            },
        ],

        population: `~8 000 habitants (dont ~5 000 esclaves) — la ville la plus peuplée des Petites Antilles françaises`,

        note_mj: `✅ Saint-Pierre comme capitale marchande, comptoirs bordelais : Butel (2002) ; Debien (1974).<br>
✅ Rôle dans le Gaoulé 1717 : ANOM ; Wikipedia FR.<br>
Saint-Pierre sera détruite le 8 mai 1902 par l'éruption de la Montagne Pelée — en 1712 le volcan est au repos, mais les tremblements de terre sont réguliers et la population en a conscience.<br>
⚠️ Un fort existe près de la rade depuis le XVIIe siècle (à sourcer) ; effectif inconnu.`,
    },

    // ── LA PELÉE (MARTINIQUE) ────────────────────────────────────────────────

    {
        id: 'montagne-pelee',
        nom: 'Montagne Pelée',
        type: 'site_geo',
        rang: '2',
        territoire: 'martinique',
        coords: [7322, 3267],

        contexte: [
            {
                de: 1712,
                texte: `Volcan actif dominant le nord de la Martinique depuis 1 397 mètres. La Montagne Pelée est en 1712 un volcan qui fume par intermittence — des colonnes de vapeur et de soufre s'échappent du cratère, visibles depuis Fort-Royal et depuis les navires au large. Les habitants de Saint-Pierre, au pied du volcan, vivent depuis un siècle avec ce voisinage volcanique sans que jamais une éruption majeure ne se soit produite. Le volcan est considéré comme un repère et une curiosité plutôt que comme une menace réelle.
<br><br>
Cette tranquillité prendra fin le 8 mai 1902, lorsqu'une nuée ardente détruira Saint-Pierre en quelques minutes et tuera 30 000 personnes — l'éruption la plus meurtrière du XXe siècle. En 1712, rien ne laisse présager cette catastrophe.`,
            },
        ],

        note_mj: `✅ Montagne Pelée, volcan dominant le nord de la Martinique : établi.
✅ Activité fumerolienne en 1712 : probable — le volcan a des épisodes d'activité modérée tout au long de la période coloniale.
✅ Éruption de 1902 et destruction de Saint-Pierre : établi — hors période mais connue des joueurs.
🎲 Un joueur qui connaît 1902 et visite Saint-Pierre en 1712 a une connaissance que son personnage n'a pas — tension narrative intéressante.`,
    },

    // ── GUADELOUPE ─────────────────────────────────────────────

    {
        id: 'basse-terre-guadeloupe',
        nom: 'Basse-Terre',
        capitale: true,
        type: 'port',
        rade : [7236, 3094],
        territoire: 'guadeloupe',
        coords: [7246, 3090],

        contexte: [
            {
                de: 1712, texte: `Capitale administrative de la Guadeloupe, sur la côte sous le vent de la partie volcanique de l'île. Le <strong>Fort Saint-Charles</strong> domine la ville et le mouillage.<br>
Centre gouvernemental et militaire, Basse-Terre est aussi la seule vraie ville de l'île ; Grande-Terre n'a encore que des bourgs. C'est là que réside le gouverneur particulier de Guadeloupe, sous l'autorité du gouverneur général des Îles du Vent à Fort-Royal.` },
        ],

        population: `~3 000 habitants à Basse-Terre ; ~25 000 sur l'ensemble de l'île (dont ~18 000 esclaves)`,

        garnison: `Fort Saint-Charles : ~150 soldats.`,

        note_mj: `✅ Basse-Terre comme capitale administrative, Fort Saint-Charles : établi.<br>
⚠️ Garnison : estimation par analogie avec Fort-Royal, compte tenu du rang secondaire de Basse-Terre dans la hiérarchie des Îles du Vent.
<br>⚠️ Pointe-à-Pitre n'est fondée que dans les années 1760 (à sourcer).`,
    },

    // ── LA SOUFRIÈRE (GUADELOUPE) ───────────────────────────────────────────

    {
        id: 'soufriere-guadeloupe',
        nom: 'La Soufrière',
        type: 'site_geo',
        rang: '2',
        territoire: 'guadeloupe',
        coords: [7249, 3088],

        contexte: [
            {
                de: 1712,
                texte: `Volcan actif dominant la Basse-Terre de la Guadeloupe depuis 1 467 mètres — le point culminant de l'arc des petites Antilles. La Soufrière est un repère de navigation incontournable : sa silhouette fumante est visible depuis la mer à grande distance, et son panache de soufre se sent par vent favorable bien avant de voir la côte. L'éruption de 1690 est dans toutes les mémoires — elle a couvert l'île de cendres et provoqué des tremblements de terre qui ont endommagé les habitations. En 1712, le volcan est en activité fumerolienne permanente, avec des épisodes de grondements et de projections de gaz qui agitent périodiquement la population de Basse-Terre.`,
            },
        ],

        note_mj: `✅ La Soufrière, plus haut sommet de l'arc antillais (1 467 m), volcan actif : établi.
✅ Éruption de 1690 : établie dans les sources historiques guadeloupéennes.
✅ Activité fumerolienne permanente : établi.
🎲 Un navire qui approche de la Guadeloupe par le sud reconnaît d'abord le panache de la Soufrière avant de voir la côte — repère d'approche fiable par tous les temps.`,
    },

    // ── MORNE DIABLOTIN (DOMINIQUE) ─────────────────────────────────────────

    {
        id: 'morne-diablotin',
        nom: 'Morne Diablotin',
        type: 'site_geo',
        rang: '2',
        territoire: 'dominique',
        coords: [7295, 3169],

        contexte: [
            {
                de: 1712,
                texte: `Deuxième sommet des petites Antilles (1 447 mètres), juste après la Soufrière de Guadeloupe, dominant l'île de la Dominique depuis son extrémité nord. Le Morne Diablotin est visible depuis la mer à très grande distance — depuis la Guadeloupe au nord comme depuis la Martinique au sud, par temps dégagé. Pour les navigateurs des petites Antilles, c'est le principal amers de la chaîne insulaire entre Porto Rico et Sainte-Lucie : son profil caractéristique permet de situer la Dominique sans ambiguïté, et donc de corriger sa route dans l'arc antillais.
<br><br>
L'île de la Dominique est en 1712 sous contrôle nominal français mais en réalité habitée principalement par les Kalinagos (Carib) — la seule île des petites Antilles que les Européens n'ont pas réussi à coloniser durablement. Le traité de 1660 entre France, Angleterre et Carib a théoriquement réservé la Dominique et Saint-Vincent aux Kalinagos, mais des colons français s'y sont installés malgré tout sur les côtes.`,
            },
        ],

        note_mj: `✅ Morne Diablotin (1 447 m), derrière la Soufrière de Guadeloupe (1 467 m) : établi.
✅ Dominique comme île kalinago — traité de 1660 : établi.
✅ Rôle de repère de navigation dans l'arc antillais : établi par les sources de navigation de l'époque.`,
    },

    // ── BARBADE ─────────────────────────────────────────────

    {
        id: 'bridgetown',
        nom: 'Bridgetown',
        capitale: true,
        type: 'port',
        rade : [7539, 3551],
        territoire: 'barbade',
        coords: [7552, 3548],

        contexte: `Capitale et port principal de la Barbade — la plus ancienne et la plus prospère des colonies britanniques des Caraïbes. Bridgetown concentre les entrepôts des planteurs, les comptoirs des négociants de Londres et Bristol, les tavernes des équipages en escale. Le trafic négrier y est intense : la Barbade redistribue les esclaves africains vers les autres îles britanniques. Le sucre barbadien, produit par acre en quantité supérieure à toute autre île, part de ses quais vers l'Angleterre.
<br><br>
Le <strong>Fort Charles</strong> (position de Needham's Point) commande l'entrée de la baie depuis la pointe méridionale.`,

        population: `~10 000 habitants en ville (estimation) ; ~50 000 sur toute l'île, dont ~42 000 esclaves — la colonie la plus peuplée des Antilles britanniques`,

        garnison: `Fort Charles / Needham's Point : ~150 soldats d'infanterie régulière`,

        note_mj: `✅ Barbade comme île la plus productive et la plus peuplée des Antilles britanniques : Dunn, <em>Sugar and Slaves</em> (1972).<br>
✅ Gouverneur Lowther — double mandat, extorsion, rétention de navires de guerre : Wikipedia EN ; <em>History of Parliament Online</em>.<br>
⚠️ Garnison : estimation par analogie avec les garnisons britanniques aux Antilles pour une île de ce rang.`,
    },

    // ── LA SOUFRIÈRE (SAINT-VINCENT) ────────────────────────────────────────

    {
        id: 'soufriere-saint-vincent',
        nom: 'La Soufrière',
        type: 'site_geo',
        rang: '2',
        territoire: 'saint-vincent',
        coords: [7342, 3549],
        // ⚠️ À ne pas confondre avec la Soufrière de Guadeloupe
        // (id: 'soufriere-guadeloupe').

        contexte: [
            {
                de: 1712,
                texte: `Volcan actif dominant le nord de Saint-Vincent depuis 1 234 mètres. Fumerolles, grondements souterrains, sources chaudes : la montagne ne dort que d'un œil. Saint-Vincent est en 1712 une île à dominante kalinago (Carib), partiellement fréquentée par des colons français clandestins mais sans présence coloniale établie. La Soufrière domine une île sauvage et peu connue des Européens en dehors des boucaniers et des marins qui en longent les côtes.`,
            },
            {
                de: 1718,
                texte: `En 1718, une violente éruption bouleverse le nord de l'île.`,
            },
        ],

        note_mj: `✅ Éruption de la Soufrière de Saint-Vincent en 1718 : établi — dans la période de jeu.
✅ Saint-Vincent comme île kalinago en 1712, sans présence coloniale établie : établi.
⚠️ Activité précurseur avant 1718 : probable mais non documentée précisément.
À ne pas confondre avec la Soufrière de Guadeloupe.`,
    },

    // ── GRENADE ─────────────────────────────────────────────

    {
        id: 'saint-georges-grenade',
        nom: 'Fort-Royal de la Grenade (Saint George\'s)',
        capitale: true,
        type: 'port',
        rade : [7268, 3777],
        territoire: 'grenade',
        coords: [7275, 3779],

        contexte: [
            {
                de: 1712, texte: `Capitale et unique port notable de la Grenade française. Fort-Royal, future Saint George's, est bâtie autour d'une rade en fer à cheval, l'une des plus belles des Petites Antilles. La ville exporte sucre, cacao et indigo. Un fort de pierre tout neuf domine la rade.<br>
Point de passage entre les Antilles françaises du nord et Trinidad espagnole au sud, Fort-Royal est aussi une escale pour le commerce interlope avec le Venezuela. L'éloignement de Fort-Royal lui confère une autonomie de fait que les gouverneurs successifs gèrent avec pragmatisme.` },
        ],

        population: `~2 500 habitants`,

        note_mj: `⚠️ Rôle commercial — cacao, sucre : carte-data.js (grenade). La muscade n'arrive qu'au XIXe siècle (à sourcer).<br>
⚠️ Fort Royal, en pierre, bâti vers 1706-1710 (le futur Fort George) (à sourcer).
✅ Le nom de Saint George's vient des Anglais, après 1763.`,
    },

    // ── BERMUDES ─────────────────────────────────────────────

    {
        id: 'saint-georges-bermudes',
        nom: "Saint George's",
        capitale: true,
        type: 'port',
        rade : [6560, 424],
        territoire: 'bermudes',
        coords: [6568, 420],

        contexte: [
            { de: 1712, texte: `Capitale et unique ville notable des Bermudes. Saint George's s'organise autour de son port naturel — l'un des rares bons mouillages de l'archipel — et de ses chantiers navals. Le cèdre des Bermudes produit des coques légères et durables, réputées dans tout l'Atlantique. Les pilotes bermudiens, familiers des hauts-fonds de l'archipel, se retrouvent sur tous les navires qui naviguent entre les colonies. Certains d'entre eux figurent parmi les équipages pirates de Nassau — leur connaissance des passes est un atout irremplaçable.` },
        ],

        population: `~6 000 sur l'ensemble de l'archipel (dont ~2 000 esclaves) ; Saint George's regroupe l'essentiel de la population`,

        note_mj: `✅ Réputation des chantiers bermudiens et des pilotes : établi (sources maritimes générales).<br>
✅ Bermudiens parmi les pirates de Nassau : <em>Calendar of State Papers Colonial</em>.<br>
Plusieurs petits forts côtiers gardent les passes depuis les années 1610. ⚠️ Fort Hamilton, cité par l'ancienne fiche, est du XIXe siècle (à sourcer).`,
    },
];
