# REPRISE 89 — Le pilote automatique passe au moteur à maillage (20/12/2026)

Cette reprise fait suite à REPRISE_88, qui couvre le réseau fluvial, les rails, les repères et le garde-fou des bassins. Le détail du chantier, des étapes 0 à 5, est dans `Prompts/REPRISE-CHANTIER-PILOTE.md`, avec les rapports `Prompts/Pilote-Etape-*`.

## État

- **Un seul moteur.** Le pilote calcule ses routes sur un maillage triangulaire du domaine navigable : mer, lacs maritimes et surfaces fluviales, plus les rails fluviaux. La grille OCEAN ne sert plus qu'à fournir les conditions physiques (courants). Elle n'impose plus de passage par le centre de ses cellules.
- **Ancien pilote archivé.** Le pilote sur grille OCEAN est dans `Archives/pilote-grille-ocean-2026-12-20/` (voir `LISEZMOI.md`, procédure de secours comprise). Son code a été retiré de `js/navigation-jaillot.js`, qui passe d'environ 5 200 à environ 3 900 lignes.
- **`dev` n'est pas prêt pour `main`.** Il reste à régler les paramètres et leurs poids (vent, courant, etc.) et à terminer certaines fonctions.

## Fichiers du site

| Fichier | Rôle |
|---|---|
| `js/pilote-maillage.js` | Moteur. Physique orientée (vent, allures, courant OCEAN intégré cellule par cellule, physique fluviale sans vent avec un plancher de 1 nœud), recherche sur les portails des triangles, intégration des rails et des surfaces. |
| `js/pilote-maillage-data.js` | Données dérivées : 33 maillages, 1 122 raccords, 41 interfaces d'approche. Environ 1,9 Mo, environ 600 Ko compressé. Le fichier ne s'édite jamais à la main. |
| `js/pilote-worker.js` | Calcule les routes hors du fil principal. Il reçoit les conditions à chaque demande. Une nouvelle demande annule la précédente. Le worker est préchauffé au chargement de la page. |
| `js/navigation-jaillot.js` | Conditions (navire, niveau Nav, vent, courants, hauts-fonds, restrictions), interface, calculateur, et `inspecterPointNavigation` pour Zone Editor. `calculerRoute` reste synchrone (console et harnais). L'interface utilise `calculerRouteAsync` (worker). |

Une route est un tableau de points. Chaque point porte son régime (`regime`) et, pour les points fluviaux, son cours (`coursFluvial`). Le tableau porte aussi `distanceNmMoteur` et `dureeHeuresMoteur`, que `distanceRouteNm` et `dureeRouteHeures` reprennent telles quelles.

## Régénérer le maillage

À faire après toute modification de `js/zones-data.js` (masque) ou de `js/fleuves-rails.js` (rails) :

```
node tools/pilote-maillage/generer-tout.js
```

Il faut Node 20, Python 3.10+, shapely 2.1 (GEOS 3.13) et numpy. La commande prend environ 15 s. Elle enchaîne les étapes de `tools/pilote-maillage/generation/` (sorties intermédiaires dans `sortie/`, ignorées par Git) :
1. `exporter-sources.js` ;
2. `domaines.py` ;
3. `reseau.py` ;
4. `approches.py` ;
5. l'export vers `js/pilote-maillage-data.js` ;
6. `verifier-routes.js`.

La chaîne reproduit à l'identique les maillages, raccords et interfaces du prototype.

- Contrôle seul : `node tools/pilote-maillage/exporter-donnees.js --verifier` signale un maillage périmé (masque ou rails modifiés depuis la génération).
- Les rails (`tools/fluvial-rails/generer-rails.js`) tracent leurs raccords mer avec l'ancien moteur, via le harnais de l'archive.

## Contrôles

- `node tools/pilote-maillage/verifier-routes.js` : les 32 routes témoins, en Nav 5 et en Nav 0, et le témoin Portobelo–Granada (≤ 110,0757 h ; actuellement 109,386 h). La comparaison se fait avec `reference-routes.json` ; `--referencer` enregistre une nouvelle référence.
- `node tools/pilote-maillage/tester-worker.js` : le worker sous Node, comparé au calcul direct.
- `node tools/pilote-maillage/audit-lieux.js [--tous]` : lieux sans ancrage dans le maillage. Au 20/12 : 79 lieux, 0 hors réseau.

## Suite

1. Politiques encore ouvertes :
   - marges de sécurité selon le navire et les approches ;
   - traitement des eaux sans cellule OCEAN ;
   - manœuvres assistées ;
   - coefficient fluvial par navire.
2. Réglage des poids (vent, courant, louvoyage) sur les routes témoins.
3. Filtre des destinations du calculateur par bassin (`NavigationJaillot.bassinsDuPoint`).
4. Ouvertures sans raccord : Meracaybo n316, deux portails à Charleston, St Anns.
5. Avant publication : `FORCER_MODE_MJ = false` dans `carte.js` ; régénérer `fleuves-data.js` (périmé).
