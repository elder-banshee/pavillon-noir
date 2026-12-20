# REPRISE 90 — Synthèse de la session des 19 et 20/12/2026 (pilote automatique)

Ce document s'adresse à la prochaine instance de travail. Il résume la session qui va de REPRISE_88 (réseau fluvial terminé) jusqu'au calibrage du vent, en cours. Pour le détail :
- **REPRISE_88** : rails fluviaux, surfaces, repères, garde-fou des bassins (journal tenu au fil de la session).
- **REPRISE_89** : migration vers le moteur à maillage ; fichiers, commandes, contrôles.
- **`Prompts/REPRISE-CHANTIER-PILOTE.md`** et **`Prompts/Pilote-Etape-0` à `4`** : chantier du maillage mené par l'instance parallèle (rapports et prototype, désormais archivés).

Branche `dev`, dernier commit `129a4ca`. L'arbre de travail est propre. Le 20/12 au soir, `dev` avait 7 commits d'avance sur `origin/dev` ; c'est Ronan qui pousse, avec GitHub Desktop. **`dev` n'est pas prêt pour `main`**, puisque le calibrage est en cours.

---

## 1. Ce qui a été fait

### 19/12 : le pilote sur grille OCEAN, puis les fleuves

- **OCEAN devient le seul moteur.** La grille carrée et le comparateur sont retirés. Ajout de l'API `mesurerRoute` / `mesurerRouteEntrePorts`.
- **Corpus de 32 routes témoins** rejouable sous Node (`tools/pilote-corpus/` : `harness.js`, `corpus.json`, `run-corpus.js`). Les hauts-fonds ne sont plus comptés comme des terres. Plus aucun raccordement de port ne traverse la terre. 8 rades ont été recalées.
- **Rails fluviaux** : `tools/fluvial-rails/generer-rails.js` produit `js/fleuves-rails.js` à partir du SVG de référence (hors dépôt) et de la topologie OCEAN.
  - Coupe logique des axes à l'import.
  - Surfaces navigables comme des zones ordinaires.
  - Portails mer et raccords mer précalculés.
- **Intégration au pilote**, avec les décisions de Ronan :
  - sur les rails et dans les surfaces, le vent est ignoré : vitesse moyenne ± courant du cours (lu dans les cellules OCEAN), avec un plancher de 1 nœud ;
  - les lacs de Nicaragua et de Maracaibo sont navigués comme la mer ;
  - la règle automatique de rattachement à un rail s'applique (aucune question posée au joueur ni au MJ).
- **Repères fluviaux validés** (`rade`) : lac Izabal, Santo Tomé de Guayana, Kyk-Over-Al, Fort San Lorenzo, Venta de Cruces, Puebla. FL-10 part désormais d'Acapulco, car le Rio de los Yopes se jette dans le Pacifique.

### 20/12 : bassins, puis moteur à maillage

- **Cellule OCEAN `101_68`** ajoutée (Chiriqui amont). Son courant est **provisoire** : 0,8 nœud vers 40°, à vérifier par Ronan.
- **Garde-fou des bassins.** Un départ et une arrivée dans des eaux qui ne communiquent pas sont refusés immédiatement. Pour un itinéraire à étapes, tous les points doivent partager un bassin commun. L'audit a révélé 15 poches isolées : ce n'étaient pas des fermetures réelles de l'eau, mais des ruptures du graphe par centres d'hexagones.
- **Décision de Ronan : changer de moteur plutôt que de rapiécer.** L'instance parallèle a mené les étapes 0 à 4 (inventaire, corpus, maillage triangulaire contraint, routeur, intégration fluviale). Dans cette session :
  - portage dans le site (`5ec3ff1`) ;
  - calcul dans un Web Worker (`359959f`) ;
  - chaîne de génération rapatriée dans le dépôt, avec une reproduction identique (`751652f`) ;
  - migration définitive et archivage de l'ancien pilote (`6e71997`).
- **Calibrage, en cours.** Ronan a trouvé le vent trop pesant : en Deux-ponts trois-mâts carré et en Nav 4, Nassau → Portobelo prend 6,4 j, mais le retour 25 j. Diagnostic posé avec `tools/pilote-maillage/analyser-route.js` :
  - **cause principale** : un vent unique de NNE à 15 nœuds sur toute la carte (`CARTE_VENT_DOMINANT`) ; Portobelo → Nassau fait cap presque au lit du vent ;
  - le moteur lit la vitesse « au près » comme une allure de 45 à 90° du vent, avec louvoyage. **C'est la lecture des règles retenue** (texte du chapitre « le vent et la mer », transmis par Ronan) ;
  - les courants ne sont pas négligeables : ils font gagner 129 h sur le retour ;
  - **polaire** : Ronan garde pour l'instant la polaire en paliers telle que les règles la décrivent, sans interpolation.
- **Ajouts du 20/12 au soir** (`129a4ca`) :
  - **plancher de secours de 1 nœud** : si le vent ou le courant ferment tout passage, une seconde recherche autorise ces segments à 1 nœud (touage, remorquage, attente du vent). Le résultat porte `detailMoteur.plancherUtilise` et `distancePlancherNm` ;
  - **option à l'essai « près = louvoyage inclus »** : la vitesse au près vaut alors une progression vers une destination au vent, et le cône bout au vent n'est plus interdit. Elle s'active par une case du panneau Test MJ, par `?pres=louvoyage` dans l'adresse ou par `NavigationJaillot.setOptionsPilote({ presLouvoyageInclus: true })`. Le choix est mémorisé dans `localStorage` (`pn-options-pilote`) et transmis au worker. **Par défaut, l'option est désactivée** (lecture des règles).

---

## 2. Architecture actuelle (résumé ; détail dans REPRISE_89)

- `js/pilote-maillage.js` : le moteur, c'est-à-dire la physique (classe `Physique`, avec les options `presLouvoyageInclus` et `plancherNoeuds`), `Reseau`, `Regimes` et `routeIntegree`. **C'est la source de référence** : ne plus lancer `tools/pilote-maillage/assembler-module.js`.
- `js/pilote-maillage-data.js` : données dérivées, environ 1,9 Mo. Elles se régénèrent avec `node tools/pilote-maillage/generer-tout.js` après toute modification du masque ou des rails. `exporter-donnees.js --verifier` signale un maillage périmé.
- `js/pilote-worker.js` : le calcul hors du fil principal. Il reçoit les conditions et les options à chaque demande.
- `js/navigation-jaillot.js` : conditions (navire, Nav, vent, courants, hauts-fonds, restrictions), interface, calculateur, `inspecterPointNavigation` pour Zone Editor.
  - Fonctions synchrones : `calculerRoute`, `mesurerRoute`. Fonctions asynchrones de l'interface : `calculerRouteAsync`, `premierPointHorsBassinAsync`.
  - **Vent** : `ventEnPoint()` = vent dominant × déventement près des côtes. `Physique` ne lit aujourd'hui **qu'un seul vecteur**, `ventEnPoint({ x: 4600, y: 1800 })`, ce qui fixe un vent uniforme.
- Ancien pilote : `Archives/pilote-grille-ocean-2026-12-20/` (voir `LISEZMOI.md`). Le générateur de rails l'utilise encore pour tracer les raccords mer.

### Outils et contrôles

| Commande | Rôle |
|---|---|
| `node tools/pilote-maillage/verifier-routes.js` | 32 routes témoins (Nav 5 et Nav 0) et témoin FL-03, comparés à `reference-routes.json`. L'option `--referencer` enregistre une nouvelle référence. **Après le changement des vents, la référence devra être réenregistrée.** |
| `node tools/pilote-maillage/tester-worker.js` | Le worker comparé au calcul direct. |
| `node tools/pilote-maillage/audit-lieux.js [--tous]` | Lieux sans ancrage dans le maillage (0 sur 79 au 20/12). |
| `node tools/pilote-maillage/analyser-route.js A B --nav 4 --navire id` | Décomposition d'une route : allures, vitesses, effet du courant. |
| `node tools/audit-text-integrity.js`, `node --check`, `git diff --check` | Contrôles avant commit (UTF-8 sans BOM, fins de ligne LF). |

---

## 3. En cours : vents régionaux

**Ronan a validé le tableau suivant**, en version annuelle (pas de saisons pour l'instant). **Il dessine lui-même les zones.** Il reste à voir avec lui où et comment il les enregistre : Zone Editor, ou un format à convenir.

| Zone | Limites approximatives | Vent |
|---|---|---|
| 1. Atlantique et Antilles au vent | à l'est des Petites Antilles, au sud du 25e parallèle | ENE, 15 nœuds |
| 2. Caraïbes orientales et centrales | des Petites Antilles à la Jamaïque | E, 16 nœuds |
| 3. Côte de Terre Ferme (Venezuela, Colombie) | bande côtière de Trinidad au golfe de Darién | ENE, 18 nœuds |
| 4. Caraïbes occidentales | Honduras, Mosquitia, Nicaragua, Panama | E, 13 nœuds |
| 5. Grandes Antilles nord, Bahamas, détroit de Floride | nord de Cuba et d'Hispaniola jusqu'aux Bahamas | E, 12 nœuds |
| 6. Golfe du Mexique sud | Yucatán, Campeche, Veracruz | ESE, 12 nœuds |
| 7. Golfe du Mexique nord | Floride ouest, Louisiane, Texas | SE, 10 nœuds |
| 8. Atlantique nord | Carolines, Bermudes, au-delà du 28e parallèle | SO, 12 nœuds |
| 9. Pacifique | côtes de Nouvelle-Espagne et d'Amérique centrale | NO, 10 nœuds |

Sources du tableau (synthèse climatologique moderne, transposée au début du XVIIIe siècle) :
- COMET/MetEd, *Gulf of Mexico & Caribbean — Climatology* : sud-est sur le golfe, est sur les Caraïbes, côte caraïbe d'Amérique centrale sous les vents d'est toute l'année ;
- travaux sur le jet de basse couche caraïbe (Muñoz & Busalacchi ; Garzón-Casas & Ruiz-Murcia 2026) : maximum le long de 15° N, entre 70° et 80° O ;
- NOAA/NESDIS : alizés au sud du golfe, « northers » au nord ;
- Scielo (Yucatán) : nord-est en hiver, est à sud-est en été.

### Mise en œuvre prévue (une fois les zones dessinées)

1. **Données** : les zones de vent, avec leur direction et leur force, au format que Ronan aura retenu. En dériver un vent par cellule OCEAN (centre de la cellule dans la zone), avec un **lissage aux frontières** pour éviter les sauts d'allure.
2. **Moteur** : dans `Physique.cout`, l'allure dépend aujourd'hui du seul `this.amont`. Il faudra lire le vent **intervalle par intervalle**, comme le courant dans `intervalles(a, b)`. Le vecteur amont devient donc local, et l'allure ainsi que la vitesse se calculent par intervalle.
   - `tireBord` (manœuvre de louvoyage) utilise aussi `physique.amont` : à adapter, avec le vent au point de départ du bord.
   - `vitesseMax` reste un majorant, à vérifier.
   - Le déventement (`facteurDeventementPoint`) doit rester appliqué.
3. **Interface** : `ventEnPoint` doit renvoyer le vent régional, pour `inspecterPointNavigation` et pour l'affichage.
4. **Contrôles** : rejouer `analyser-route.js` sur Nassau ↔ Portobelo, Cartagena ↔ La Havane, Puerto España ↔ Nassau et Portobelo ↔ Nassau. Ce dernier, avec un vent d'ENE, utilisait 154 milles au plancher, ce qui laisse soupçonner un goulet : à examiner. Réenregistrer ensuite la référence de `verifier-routes.js`.
5. Comparer les deux lectures du près (règles / louvoyage inclus) avec les nouveaux vents. **Ronan tranchera.**

---

## 4. Points ouverts (hors vents)

- **Politiques du moteur** : marges de sécurité selon le navire et les approches ; eaux sans cellule OCEAN (aujourd'hui : pas de courant, distance signalée) ; manœuvres assistées des approches (raccords à vitesse moyenne) ; coefficient fluvial par navire (idée retenue, pas implémentée).
- **Interface** : filtrer les destinations du calculateur par bassin (`NavigationJaillot.bassinsDuPoint`).
- **Réseau** : trois ouvertures sans raccord mer, Meracaybo `n316`, deux portails à Charleston (`n464`, `n465`) et St Anns (`n492`). Ronan s'en occupe.
- **Rails** : le SVG fluvial de référence a perdu un anneau Pacifique. L'empreinte des rails correspond encore à leur génération d'origine ; une régénération des rails changerait `js/fleuves-rails.js` et imposerait de régénérer le maillage.
- **Étiquette `domain` des cellules OCEAN** : obsolète pour le pilote (seul Zone Editor s'en sert). On a évoqué de la remplacer par un bassin calculé. 53 cellules du bord ouest (côté Pacifique) sont étiquetées `atlantic`. **Sujet reporté par Ronan.**
- **Avant publication** : `FORCER_MODE_MJ = false` dans `carte.js` ; régénérer `fleuves-data.js` (périmé).

## 5. Méthode de travail (rappel)

- Desktop Commander est utilisé sur `C:\AI\Site Pavillon Noir\pavillon-noir`.
- Ronan autorise Claude à implémenter et à committer sur `dev`. Il pousse lui-même.
- Les décisions de jeu ou de modélisation (règles, vents, repères, seuils) se valident avec lui. Les détails techniques, Claude les tranche seul.
- Solutions universelles plutôt que des correctifs empilés : principe affirmé par Ronan pendant cette session.
