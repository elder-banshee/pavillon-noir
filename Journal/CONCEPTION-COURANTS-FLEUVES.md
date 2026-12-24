# Conception : vitesses du courant des fleuves (22/12/2026)

État : validée par Ronan le 22/12/2026, réalisée le même jour (Dulce, San Juan et Chagres revus, § 9).

## 1. But

Remplacer les vitesses arbitraires (0,6 à 0,9 nœud partout) par des vitesses plausibles, pour que les fleuves pèsent sur les voyages : remonter coûte cher, descendre va vite, un grand fleuve ne coule pas comme une crique.

Hors sujet : vitesses propres des navires (sauf les navires fluviaux, revus au § 10), minimum de 0,5 nœud, accès par catégorie, directions des courants.

## 2. Approches étudiées

- **A. Par type de cours d'eau, avec profil d'amont en aval. Retenue par Ronan.** Couvre les 168 cours, se corrige dans une liste.
- B. Cours par cours, d'après des mesures. Plus fin, mais sans données pour la plupart des petits cours.
- C. Un facteur unique partout. Rapide, mais aucun écart entre un fleuve et une crique.

## 3. Règles

Vitesse moyenne de l'année au milieu du cours, puis effet de la saison (± 20 %) :

| Type | Basses eaux | Moyenne | Hautes eaux |
|---|---|---|---|
| Grand fleuve | 2,0 nd | 2,5 nd | 3,0 nd |
| Fleuve moyen | 1,5 nd | 1,85 nd | 2,2 nd |
| Rivière | 1,0 nd | 1,25 nd | 1,5 nd |
| Estuaire, bras de marée, lagune | 0 | 0 | 0 |
| Lac | 0 | 0 | 0 |

**Le long du cours**, de l'embouchure vers l'amont : × 0,6 à l'embouchure, montée progressive jusqu'à × 1 à 15 % du cours, × 1 jusqu'à 60 %, puis montée progressive jusqu'à × 1,3 tout en amont.
- Un affluent n'a pas de ralentissement à sa jonction.
- Un bras secondaire ne dépasse jamais × 1.
- Un cours de moins de 5 cellules garde × 1 partout, comme le Barania, dont la sortie n'est pas définie.

**Saisons**, selon le sélecteur Hiver (novembre-avril) / Été (mai-octobre) :

| Régime | Hiver | Été | Où |
|---|---|---|---|
| Crue d'été | × 0,8 | × 1,2 | cas général : Mexique, Orénoque, Guyanes, Panama |
| Crue d'hiver | × 1,2 | × 0,8 | nord de la Floride et ouest voisin, Ohio, Ouachita |
| Égal | × 1 | × 1 | crues à cheval sur les deux saisons ou pluies toute l'année : Mississippi, Madalena et affluents, San Juan, côte nord du Honduras, Darien |

## 4. Appuis et limites

| Source | Donnée | Dans le barème |
|---|---|---|
| USGS, rapport 83-679, Orénoque, août 1982 | vitesse moyenne par section de 1,08 à 1,95 m/s, soit 2,1 à 3,8 nd | 3,0 nd en crue |
| Gruenwald, Mississippi | 5 milles/h au printemps, 2 en été et début d'automne, soit 4,3 et 1,7 nd | 2,5 nd toute l'année |
| Humboldt, Madalena, avril 1801 | 1,8 m/s (3,5 nd), mais son propre chronométrage donne 0,7 à 0,8 m/s (environ 1,5 nd) | 2,5 nd |
| Humboldt, *champán*, Barranca Nueva (21/04) à Mompós (25/04) | environ 4 jours | pirogue : 4,7 j depuis Baranca de Malambo, en aval |
| Baily (1836-1838), San Juan | 1 à 1,5 mille/h hors rapides, soit 0,9 à 1,3 nd ; 90 milles de San Carlos à la mer | 1,25 nd |
| *Bongos* du San Juan (1820-1850) | Granada → mer : 8 jours ; retour : 10 jours. Froebel, 1850 : 12 jours à la montée | chaloupe : 5,5 à 6,2 j, puis 11,2 à 11,5 j |
| *Bongos* du Chagres (Castillero) | montée : 4,5 à 5 jours en moyenne, plus du double de la descente ; 1 jour à la descente en 1790 | chaloupe : 3,9 à 4,1 j, puis 0,9 à 1,0 j |
| *Chatas* du Chagres, début du XIXe | 10 à 12 jours à la montée en saison des pluies | cas de forte crue, non rendu (§ 10) |
| Illinois State Museum, convois du Mississippi | 2 à 3 semaines à la descente, 3 à 4 mois à la montée | rapport de 4 à 9 environ |

Sans source directe, donc estimés par Claude : les vitesses des fleuves moyens et des rivières, les basses eaux hors Mississippi, le profil d'amont en aval, le classement et le régime de chaque cours. Les courants de marée ne sont pas modélisés : ils s'annulent sur plusieurs jours.

Liens : pubs.usgs.gov/of/1983/0679/report.pdf ; penn.manifoldapp.org (Gruenwald, chapitre 2) ; banrepcultural.org/humboldt/mompox1.htm ; edition-humboldt.de (chronologie) ; dgan.go.cr (Baily) ; revistas.utn.ac.cr (bongos) ; enriquebolanos.org (Froebel) ; pdfcoffee.com, « Portobelo y el San Lorenzo del Chagres » (extraits seulement) ; exhibits.museum.state.il.us (Royal Convoy).

## 5. Durées obtenues à l'essai (jours, Nav 5)

**La colonne Barge est dépassée** : voir le § 10.

Calculées par le moteur réel, avec les nouvelles vitesses posées en mémoire. Colonnes : actuel / hiver / été.

| Trajet | Cúchulainn | Pirogue | Barge |
|---|---|---|---|
| Baranca de Malambo → Mopox | 10,8 / 10,8 / 10,8 | 2,1 / 4,7 / 4,7 | 2,3 / 5,7 / 5,7 |
| Mopox → Baranca de Malambo | 4,1 / 2,1 / 2,1 | 1,3 / 1,0 / 1,0 | 1,4 / 1,0 / 1,0 |
| Puerto España → Santo Tomé | 25,0 / 25,0 / 25,0 | 9,4 / 11,5 / 16,9 | 9,5 / 12,1 / 18,6 |
| Santo Tomé → Puerto España | 10,7 / 8,5 / 7,8 | 4,3 / 4,0 / 3,7 | 5,2 / 4,8 / 4,5 |
| Portobelo → Granada | 14,5 / 14,5 / 14,2 | 12,8 / 13,2 / 13,2 | 10,1 / 10,5 / 10,5 |
| Granada → Portobelo | 10,1 / 9,3 / 9,1 | 6,7 / 6,6 / 6,6 | 7,9 / 7,8 / 7,5 |
| Fort San Lorenzo → Venta de Cruzes | 4,4 / 4,4 / 4,4 | 0,8 / 0,9 / 1,1 | 0,9 / 1,0 / 1,2 |
| Venta de Cruzes → Fort San Lorenzo | 1,9 / 1,8 / 1,4 | 0,5 / 0,5 / 0,5 | 0,6 / 0,6 / 0,5 |
| Nieuw Middelburg → Fort Kyk-over-al | 3,5 / 3,5 / 3,5 | 1,4 / 1,6 / 2,4 | 1,3 / 1,6 / 2,5 |
| Fort Kyk-over-al → Nieuw Middelburg | 2,1 / 1,7 / 1,5 | 1,1 / 1,1 / 1,0 | 1,2 / 1,1 / 1,0 |

Le Cúchulainn n'a pas d'avirons : il remonte déjà au minimum de 0,5 nœud. Le courant ne change donc que sa descente.

## 6. Réalisation

- **`tools/fleuves/types-cours.json`** (nouveau) : type et régime de chaque cours. C'est la liste à corriger.
- **`tools/fleuves/generer-courants.js`** (nouveau), sur le modèle de `tools/vents/generer-vents.js` : aperçu par défaut, `--ecrire` pour écrire. Il pose dans `js/ocean-hex-grid.js` la vitesse annuelle de chaque courant fluvial et le `regime` de chaque cours. Directions, accès et sorties restent intacts. Il s'arrête si un cours manque à la liste ou y est inconnu.
- **`js/navigation-jaillot.js` et `js/pilote-maillage.js`** : le facteur de saison s'applique dans `tempsCourantFluvial` et dans `majorantsVitesse`, par la même fonction, pour que la recherche reste exacte. Le worker reçoit déjà la saison.
- **Zone Editor** : aucun changement. Il affiche la vitesse annuelle. Une vitesse retouchée à la main y est possible, mais une nouvelle exécution du script l'écrase : la correction durable se fait dans la liste.
- **Guide utilisateur**, § 1.5 : types, saisons et nouvel exemple de la Madalena, dans les deux copies.

## 7. Contrôles prévus

- Accès fluvial identique avant et après (déjà vérifié à l'essai, vitesses nulles comprises).
- Directions, `catMax` et sorties inchangés ; seuls vitesses et régimes diffèrent.
- `verifier-routes.js` : seules les routes empruntant un fleuve à partir de Nav 1 peuvent changer ; routes Nav 0 identiques ; puis référence réenregistrée.
- `tester-worker.js` : 0 écart, en hiver et en été.
- `node --check` et `audit-text-integrity.js --strict-eol`.
- Test de Ronan dans le navigateur, en Hiver et en Été.

## 8. Classement proposé

Liste relue le 22/12. **La source est désormais `tools/fleuves/types-cours.json`** : corriger là, puis relancer `node tools/fleuves/generer-courants.js --ecrire`. Entre parenthèses : l'identifiant du cours.

| Type | Régime | Cours |
|---|---|---|
| Grand fleuve | crue d'été | Rio Bariquicometo (bariquicometo), Essequibo (essequebe), Orénoque (orenoque), Rio Tabasco (tabasco), Rio Usumacinta (usumacinta), Rio Varacoyari (varacoyari) |
| Grand fleuve | crue d'hiver | Ochio River (ochio) |
| Grand fleuve | égal | Rio Grande de la Madalena (grande-de-la-madalena), Rio Grande de Santa Martha (grande-de-santa-martha), Rio Grande del Darien (grande-del-darien), Mississippi (mississippi) |
| Fleuve moyen | crue d'été | Rio Amachara (amachara), Rio Atoyac (atoyac), Berbice (berbice), Brave (North) River (brave-north), Rio Capuri (capuri), Rio Cenu (cenu), Rio Chepo (chepo), Copanama (copanama), Corentyne (corretine), Rio de Aluerado (de-aluerado), Rio de los Yopes (de-los-yopes), Rio Cupatitzio (cupatitzio), Rio Europa (europa), Rio Guazacoalco (guazacoalco-ou-guashigwalp), Rio Lempa (lempa), Rio Maritere (maritere), Marrawini (marrawini), N. Segovia River (n-segovia), Rio Pánuco (panuco), Rio Pato (pato), Rio San Pedro (san-pedro), San Pedro y San Pablo River (san-pedro-y-san-pablo), S. Maria River (santa-maria), Rio Sebarrima (sebarrima), Suriname (suriname), Rio Tamesí (tamesi), Rio Tepalcatepec (tepalcatepec), Rio Yare (yare), Rio Zacatula (zacatula) |
| Fleuve moyen | crue d'hiver | Rio del Canaveral (del-canaveral), Rio Nieves (nieves), Rivière Ouachita (ouachita) |
| Fleuve moyen | égal | Rio Cesar Pompatao (cesar-pompatao), Rio de Carare (de-carare), Rio Granda (granda), Rio Pech (pech), Rivière Sablomuere (sablomuere), Rio San Jorge (san-jorge), Rio Xagua (xagua) |
| Rivière | crue d'été | Almaria (almaria), Rio Amacuro (amacuro), Rio Barania (barania), Rio Belem (belem), Rio Buchia (buchia), Buria o de San Pedro (buria-o-de-san-pedro), Rio Caimito (caimito), Rio Candelaria (candelaria), Rio Caranaco (caranaco), Rio Carrizal (carrizal), Rio Caturi Voari (caturi-voari), Rio Cempel (cempel), Rio Chagre (chagre), Chequapeque (chequapeque), Rio Chico (chico), Rio Chiriquí (chiriqui), Rio Chiriquí Viejo (chiriqui-viejo), Rio Cihuatlán (cihuatlan), Commewijne (commewijne), Rio Congo (congo), Rio Coqueto (coqueto), Rio Corobana (corobana), Rio Coyrama (coyrama), Rio Coyuquilla (coyuquilla), Rio David (david), Rio de Medelin (de-medelin), Rio de Vera Cruz (de-vera-cruz), Rio del Spirito Sancto (del-spirito-sancto), Rio Dulce (dulce), Rio Sauce (sauce), Rio Cahabón (cahabon), Rio Boca Nueva (boca-nueva), Rio Tinajas (tinajas), Rio San Juan Vicente (san-juan-vicente), Rio Galer (galer), Rio Grande de Coclé (grande-de-cocle), Rio Indio (indio), Rio Jiboa (jiboa), Affluent du lac Nicaragua (lac-nicaragua-bras-1), Affluent du lac Nicaragua (lac-nicaragua-bras-2), Affluent du lac Nicaragua (lac-nicaragua-bras-3), Affluent du lac Nicaragua (lac-nicaragua-bras-4), Affluent du lac Nicaragua (lac-nicaragua-bras-5), Marateka (marateka), Maryowapaneko (maryowapaneko), Rio Matapec (matapec), Rio Michataya (michataya), Rio Palmas dos Bogas (palmas-dos-bogas), Pomeroon (poumaron), Rio Quemades (quemades), Rio de la Sabana (sabana), Rio Sampoval (sampoval), Rio San Juan (Monagas) (san-juan-monagas), Rio Saramacca (saramacca), Rio Sarstún (sarstun), Sholes (sholes), Spruyt (spruyt), St Anns (st-anns), Subutla (subutla), Rio Talamanca (talamanca), Rio Testa (testa), Rio Tispe (tispe), Tondelo (tondelo), Río Tucutí (tucuti), Rio Tuira (tuira), Rio Tuquesa (tuquesa), Rio Uracoa (uracoa), Rio Veragua (veragua), R. Waymy (waymy), Rio Zuata (zuata) |
| Rivière | crue d'hiver | Rio Escambia (escambia), Rio Flores (flores), Marpequeue (marpequeue), Ochlockonee River (ochlockonee), Ostras (ostras), Perdido (perdido), Rio Snelo (snelo), St Marks River (st-marks), Yellow River (yellow) |
| Rivière | égal | San Juan / Colorado (colorado), Rio Boccades (boccades), Rio Trigu (trigu), Rio Yayrepo (yayrepo), Rio Auyamas (auyamas), Rio Auzuelos (auzuelos), Rio Chama (chama), Rio de Costaricha (de-costaricha), Rio de los Redes (de-los-redes), Rio Guaiapo (guaiapo), Meracaybo River (meracaybo), Rio Negro (negro), Rivière aux Vaches (riviere-aux-vaches), Rio Sal (sal), Rio Serapique (serapique), Suere (suere-ou-blewfield), Rio Turbo (turbo), Rio Vergues (vergues) |
| Estuaire, bras de marée, lagune | sans effet | Arba de Canaveral (arba-de-canaveral), Ashley River (ashley), Caño Bariquen (cano-bariquen), Baie de Charleston (charleston-harbor), Cooper River (cooper), Rio de Cuyutlán (cuyutlan), Five Fathom Creek (five-fathom-creek), Folly River (folly), Green Creek (green-creek), Laguna Termina (laguna-termina), Rivière de May (may), Rio Ovarabiche (ovarabiche), Rat Island Creek (rat-island-creek), Salinas (salinas), Stono River (stono), Rio Valladolid (valladolid), Wando River (wando), Baie de Zacatula (zacatula-harbor) |
| Lac | sans effet | Lac de Caslipa (lac-de-caslipa), Lac de Mexico (lac-de-mexico), Lac Maracaibo (lac-maracaibo), Lac Nicaragua (lac-nicaragua) |

## 9. Révisions du 22/12 (demandes de Ronan)

- **Dulce** : rivière, crue d'été, au lieu d'estuaire. Le courant y est continu, Izabal et Golfete compris : dans une surface, le moteur lit déjà le courant des cellules OCEAN. Les deux rails ajoutés par Ronan dans `pavillon-noir-reference-fluviale-corrections.svg` ne sont donc pas nécessaires, et `generer-rails.js` ignorerait la partie d'un axe intérieure à une surface du même cours. Non intégrés. Leurs noms sont inversés : `dulce--axe-el-golfete` traverse Izabal, `dulce--axe-izabal` traverse le Golfete.
- **San Juan** (`colorado`) et ses bras Yayrepo, Boccades et Trigu : rivière. Le courant mesuré par Baily correspond ; en fleuve moyen, il serait trop fort. Les rapides ne sont pas modélisés.
- **Chagres** : rivière. En fleuve moyen, la descente deviendrait encore plus rapide (0,7 à 0,9 j en chaloupe) que les sources.

## 10. Navires fluviaux à la moitié de leur vitesse moyenne (22/12, validé par Ronan)

Sur les fleuves, à partir de Nav 2, un navire fluvial avance à la **moitié de sa vitesse moyenne** (`CONFIG.piloteFluvialFleuve`), au lieu de sa vitesse moyenne entière. Remplace la décision du 21/12. Raison : la barge remontait le Chagres en 1 jour.

| Barge (jours, hiver / été) | Avant | Après | Sources |
|---|---|---|---|
| Chagres, montée | 1,0 / 1,2 | 3,1 / 4,0 | 4 j (Ulloa, 23-27/12/1735) |
| Chagres, descente | 0,6 / 0,5 | 0,9 / 0,8 | 1 j (1790) ; 4 j pour Morgan, fouille comprise |
| San Juan, mer → Granada | 4,1 / 4,3 | 10,7 / 10,9 | 10 j (*bongos*) |
| San Juan, Granada → mer | 4,3 / 3,9 | 5,0 / 4,5 | 8 j (*bongos*) |
| Malambo → Mopox | 5,7 | 10,8 | 4 j en *champán* à 10 rameurs, trajet plus court |
| Mopox → Malambo | 1,0 | 1,5 | |

**Sources sur le Chagres**
- Juan et Ulloa, *A Voyage to South America*, livre III, ch. I (darwin-online.org.uk, A556.1) : départ de la bouche le 23/12/1735, Cruces le 27 à 11 h. *Chatas* de 600 à 700 quintaux, *bongos* de 400 à 500, 18 à 20 hommes au moins. Courant mesuré sur 10 toises, converti : 0,95 nd le 24, 1,4 le 25, 2,6 le 26, 2,4 à Cruces. Le barème est donc un peu faible dans le haut du fleuve.
- Morgan, 1671, saison sèche (Exquemelin, czbrats.com) : 18 janvier → Cruces le 24, mais bateaux laissés dès le deuxième soir faute d'eau : inutilisable pour le calibrage. Retour du 5 au 9 mars.
- 10 à 12 jours en *chata* (Castillero), jusqu'à 15 : temps des pluies et crue, pas la durée normale. Aucune source trouvée sur une surcharge.
