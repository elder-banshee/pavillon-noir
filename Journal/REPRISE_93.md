# REPRISE 93 — Courant des fleuves (session du 22/12/2026 au soir)

Ce document s'adresse à la prochaine instance de travail. Il fait suite à REPRISE_92, dont il clôt le § 9. Il existe aussi dans les documents du projet, sous `claude/REPRISE_93.md`. Tout ce que REPRISE_92 dit du reste (moteur, vents, accès, passes, point libre) reste valable, sauf les deux points ci-dessous.

**Ce qui change par rapport à REPRISE_92 :**
- Les vitesses du courant des fleuves ne sont plus arbitraires : elles dépendent du type de cours d'eau, de la position le long du cours et de la saison.
- Les **navires fluviaux** avancent sur les fleuves à la **moitié** de leur vitesse moyenne (à partir de Nav 2), et non plus à leur vitesse moyenne entière. Cela remplace la ligne « Fleuves : vitesse » du § 1 de REPRISE_92.

Testé par Ronan dans le navigateur le 22/12 au soir : concluant.

## 1. Décisions de Ronan

| Sujet | Règle retenue |
|---|---|
| Méthode | Vitesse par type de cours d'eau, avec profil d'amont en aval (approche A). |
| Montée | Le minimum de 0,5 nœud est conservé. Un navire sans avirons ni coque fluviale y est déjà : le courant ne change que sa descente. |
| Dulce | Rivière, avec courant continu, Izabal et Golfete compris. |
| San Juan, Chagres | Rivières, d'après les sources d'époque. |
| Navires fluviaux | Moitié de la vitesse moyenne sur les fleuves. |
| Rails ajoutés au Dulce | Inutiles, à ne pas conserver. |

## 2. Commits (branche `dev`)

| Commit | Contenu |
|---|---|
| `d101d67` | Fiche de conception. |
| `63d4649` | Courant par type, profil, crues saisonnières ; référence des routes réenregistrée ; guide. |
| `d383c06` | Navires fluviaux à la moitié de leur vitesse moyenne ; guide et fiche. |

## 3. Fonctionnement

**Conception, sources et limites : `Journal/CONCEPTION-COURANTS-FLEUVES.md`.** Le § 5 y donne les premiers essais ; les § 9 et 10 font foi pour le Dulce, le San Juan, le Chagres et la barge. Le classement du § 8 est un instantané : la source est `types-cours.json`.

- **`tools/fleuves/types-cours.json`** : type et régime de crue des 168 cours d'eau. C'est la liste à corriger.
- **`tools/fleuves/generer-courants.js`** : aperçu par défaut, `--detail` (un cours par ligne), `--ecrire`. Écrit dans `js/ocean-hex-grid.js` la vitesse annuelle de chaque courant fluvial et `fluvialCourses[...].regime`. S'arrête si la liste et le registre ne correspondent pas. Une vitesse retouchée dans Zone Editor est écrasée à la prochaine écriture.
- **Vitesses annuelles** : grand fleuve 2,5 nd, fleuve moyen 1,85, rivière 1,25, estuaire et lac 0. Le long du cours : × 0,6 à la mer, × 1 de 15 à 60 %, × 1,3 tout en amont.
- **Saisons** : `facteurCrueCours` (`js/navigation-jaillot.js`), lu par `Physique.crueCours` (`js/pilote-maillage.js`), dans `tempsCourantFluvial` et `majorantsVitesse`. Régimes `ete` et `hiver` : ± 20 % ; `egal` : aucun effet. Un cours sans régime garde sa vitesse annuelle.
- **Navires fluviaux** : `CONFIG.piloteFluvialFleuve` (1/2).

## 4. Repères de durée (jours, Nav 5, mode MJ, hiver / été)

| Trajet | Cúchulainn | Pirogue | Barge |
|---|---|---|---|
| Baranca de Malambo → Mopox | 10,8 | 4,7 | 10,8 |
| Mopox → Baranca de Malambo | 2,1 | 1,0 | 1,5 |
| Puerto España → Santo Tomé | 25,0 / 25,0 | 11,5 / 16,9 | 23,1 / 23,6 |
| Santo Tomé → Puerto España | 8,5 / 7,8 | 4,0 / 3,7 | 6,1 / 5,2 |
| Fort San Lorenzo → Venta de Cruzes | 4,4 / 4,4 | 0,9 / 1,1 | 3,1 / 4,0 |
| Venta de Cruzes → Fort San Lorenzo | 1,8 / 1,4 | 0,5 / 0,5 | 0,9 / 0,8 |
| Santo Tomás → lac Izabal | 6,2 / 6,2 | 1,6 / 1,9 | non recalculé |
| Lac Izabal → Santo Tomás | 2,6 / 2,1 | 1,1 / 1,1 | non recalculé |

## 5. Contrôles

- Grille : seuls les vitesses et les régimes changent. Accès par catégorie identiques, vitesses nulles comprises.
- `verifier-routes.js` : 8 routes changées par le courant, toutes fluviales et en Nav 5 ; aucune en Nav 0. Référence réenregistrée. Aucun écart après la règle des navires fluviaux.
- `tester-worker.js` : 12 identiques, 0 écart. Essayé aussi en été avant la règle des navires fluviaux.
- `audit-text-integrity.js --strict-eol` : 4 erreurs, toutes antérieures (saut de ligne final manquant dans `_master_table.txt` et les trois `vents-ncep*.json`).

## 6. Limites connues

- Vitesses des fleuves moyens et des rivières, classement et régimes : estimations de Claude, appuyées par des sources seulement pour l'Orénoque, le Mississippi, la Madalena, le San Juan et le Chagres.
- Haut Chagres : Ulloa y mesure environ 2,5 nd en décembre, le barème donne moins.
- Rapides du San Juan, fortes crues et basses eaux infranchissables : non modélisés.
- La barge remonte la Madalena au minimum de 0,5 nœud, comme le Cúchulainn.

## 7. Points ouverts

- **SVG de Ronan** : `pavillon-noir-reference-fluviale-corrections.svg` contient encore les deux rails du Dulce (`dulce--axe-el-golfete`, `dulce--axe-izabal`), et `dulce--axe-izabal-golfete` y a pris le suffixe `_1_`. Le SVG principal n'a pas été touché. À nettoyer par Ronan.
- Tous les points du § 7 de REPRISE_92, sauf ce qui touche au courant : audit des points d'accès des ports, catégories d'accès à confirmer, raccords mer manquants, trait de la passe de Charlotte Amalie, loi de force du vent, broutilles à recueillir auprès de Ronan, et avant publication `FORCER_MODE_MJ = false` et régénération de `fleuves-data.js`.

Aucun chantier n'est fixé pour la prochaine session : demander à Ronan.
