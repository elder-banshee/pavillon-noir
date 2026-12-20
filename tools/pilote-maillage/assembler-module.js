// Assemble js/pilote-maillage.js à partir des modules validés du prototype
// (Prompts/Pilote-Etape-3/physique.cjs, routeur.cjs, Pilote-Etape-4/routeur-integre.cjs).
// Usage unique lors du portage du 20/12/2026 : le fichier produit devient ensuite la
// source de référence du moteur dans le dépôt. NE PLUS EXÉCUTER : js/pilote-maillage.js
// a évolué depuis (options près louvoyage inclus et plancher de secours) et serait écrasé. Le code est repris à l'identique,
// chaque module dans sa propre portée, pour conserver les résultats du corpus.
//   node tools/pilote-maillage/assembler-module.js [dossierPrompts]
'use strict';
const fs = require('fs');
const path = require('path');
const RACINE = path.resolve(__dirname, '..', '..');
const PROMPTS = path.resolve(process.argv[2] || path.join(RACINE, '..', 'Prompts'));
const lire = rel => fs.readFileSync(path.join(PROMPTS, rel), 'utf8').replace(/\r\n/g, '\n');

function corps(source, retire) {
  let code = source.replace(/^'use strict';\n/m, '');
  for (const motif of retire) {
    if (!motif.test(code)) throw new Error('Motif introuvable : ' + motif);
    code = code.replace(motif, '');
  }
  return code.trim().split('\n').map(l => (l ? '    ' + l : l)).join('\n');
}

const physique = corps(lire('Pilote-Etape-3/physique.cjs'), [/^module\.exports = \{ Physique \};$/m]);
const routeur = corps(lire('Pilote-Etape-3/routeur.cjs'), [/^module\.exports = \{ Reseau, route, Tas, tireBord \};$/m]);
const integre = corps(lire('Pilote-Etape-4/routeur-integre.cjs'), [
  /^const \{ Reseau, Tas, route, tireBord \} = require\('\.\.\/Pilote-Etape-3\/routeur\.cjs'\);$/m,
  /^module\.exports=\{ Regimes, routeIntegree, routeGraphe \};$/m,
]);

const sortie = `// pilote-maillage.js - Moteur du pilote automatique sur maillage triangulaire.
// Porté le 20/12/2026 depuis le prototype validé (Prompts/Pilote-Etape-3 et 4 :
// physique.cjs, routeur.cjs, routeur-integre.cjs), code repris à l'identique.
// - Physique : coûts orientés (vent, allures, courant OCEAN intégré cellule par
//   cellule, physique fluviale sans vent avec plancher de 1 noeud).
// - Reseau : maillage d'un régime (mer, lac maritime, surface fluviale), portails
//   sur les côtés communs des triangles, contrôle exact des bords.
// - Regimes / routeIntegree : recherche commune mer, lacs, surfaces et rails.
// Données : PILOTE_MAILLAGE (js/pilote-maillage-data.js) et FLEUVES_RAILS.
// Fonctionne dans le navigateur (window.PiloteMaillage) et sous Node (module.exports).
(function (racine) {
  'use strict';

  const modulePhysique = (function () {
${physique}
    return { Physique };
  })();

  const moduleRouteur = (function () {
${routeur}
    return { Reseau, route, Tas, tireBord };
  })();

  const moduleIntegre = (function () {
    const { Reseau, Tas, route, tireBord } = moduleRouteur;
${integre}
    return { Regimes, routeIntegree, routeGraphe };
  })();

  // Bassins auxquels un point peut se rattacher (mêmes ancrages que la recherche).
  function bassinsDuPoint(reseau, point) {
    const a = reseau.ancrages(point, 'sonde');
    const g = new Set(a.points.flatMap(n => n.faces.map(f => reseau.racine(n.region.id + ':' + n.region.r.groupes[f]))));
    if (a.trajetRail) {
      for (const n of [a.trajetRail.ar.de, a.trajetRail.ar.a]) g.add(reseau.racine(n));
    }
    return g;
  }

  const api = {
    Physique: modulePhysique.Physique,
    Reseau: moduleRouteur.Reseau,
    route: moduleRouteur.route,
    Regimes: moduleIntegre.Regimes,
    routeIntegree: moduleIntegre.routeIntegree,
    routeGraphe: moduleIntegre.routeGraphe,
    bassinsDuPoint,
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  racine.PiloteMaillage = api;
})(typeof window !== 'undefined' ? window : globalThis);
`;
fs.writeFileSync(path.join(RACINE, 'js', 'pilote-maillage.js'), sortie);
console.log('Ecrit js/pilote-maillage.js', sortie.split('\n').length, 'lignes');
