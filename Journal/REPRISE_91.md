# REPRISE 91 — Zones de vent à examiner

Suite à REPRISE_90, première proposition des neuf zones annuelles dans `tools/zones-vent-data.js`, en coordonnées Jaillot. L’outil `tools/zones-vent.html`, accessible depuis l’Atelier, affiche les contours et permet de déplacer leurs sommets communs, de sauvegarder localement et d’importer/exporter un JSON. Le tracé couvre l’image entière, terres comprises ; les frontières sont indicatives et restent à valider par Ronan. Aucun branchement au pilote ni lissage du vent n’a été réalisé. Les modifications faites dans le navigateur doivent être exportées en JSON pour être transmises ou intégrées au dépôt.

Contrôles : partition vérifiée par échantillonnage sur l’image, `node --check` sur les scripts, audit texte et `git diff --check`. La crédibilité géographique et l’ajustement des limites restent à examiner sur le fond Jaillot.

## Révision après la capture Earth Nullschool

Ronan conteste les neuf zones et leurs directions. Une nouvelle proposition visuelle à huit zones regroupe notamment le golfe du Mexique et décrit les axes visibles plutôt que des vents chiffrés. Elle réutilise largement les contours précédents : les limites et la pertinence du modèle restent à discuter. La capture ne donne qu’une mesure ponctuelle (55°, 23 km/h à 20,07° N, 79,95° O) et ne suffit pas à déduire le sens des filaments ni des dominantes annuelles. Les directions et vitesses sont donc non renseignées. La sauvegarde locale utilise une nouvelle clé ; les anciennes données du navigateur restent intactes et les anciens exports restent importables. Aucun branchement au pilote.
