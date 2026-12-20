# Archive : pilote automatique sur grille OCEAN (jusqu'au 20/12/2026)

Le 20/12/2026, le pilote automatique a basculé sur le moteur à maillage (`js/pilote-maillage.js`). Ce dossier conserve le pilote précédent, pour référence et comme solution de secours.

## Contenu

- `js/navigation-jaillot.js` : le dernier état du fichier qui contenait les deux moteurs (commit `751652f`). Pour l'ancien pilote, on y trouve :
  - la recherche A* sur les centres des cellules OCEAN ;
  - les approches fines (8 et 12 px) ;
  - le réseau fluvial à rails et surfaces (grille de 4 px) ;
  - les bassins calculés sur la grille.

  On y trouve aussi le moteur à maillage et son sélecteur (`?pilote=grille` dans l'URL ou `setMoteurPilote('grille')`).
- `tools/pilote-corpus/harness.js` : harnais Node. Il charge les données du dépôt (`js/`) et le moteur de cette archive.
- Les outils de diagnostic de l'ancien moteur, qui lisent ses fonctions internes :
  - `audit-bassins.js`
  - `audit-courants-rails.js`
  - `audit-surfaces.js`
  - `audit-rades.js`
  - `diagnostic-approche.js`
  - `diagnostic-arete.js`
  - `diagnostic-fluvial.js`
  - `proposer-reperes-fluviaux.js`
  - `profiler-route.js`
- `tools/pilote-maillage/verifier-portage.js` : la comparaison du portage avec les résultats du prototype (`Prompts/Pilote-Etape-4`).

## Usage encore actif

`tools/fluvial-rails/generer-rails.js` trace les raccords mer des embouchures et des portails (`raccordsMer` de `js/fleuves-rails.js`) avec les approches fines de ce moteur, via le harnais de l'archive. Ces raccords servent ensuite de guides à la génération du maillage (`tools/pilote-maillage/generation/reseau.py`).

## Remettre l'ancien pilote en service (secours)

1. Copier `js/navigation-jaillot.js` de l'archive à la place de celui du site.
2. Choisir la grille dans le panneau Test MJ, ou ouvrir `carte.html?pilote=grille`.

Le moteur à maillage reste disponible dans ce fichier.
