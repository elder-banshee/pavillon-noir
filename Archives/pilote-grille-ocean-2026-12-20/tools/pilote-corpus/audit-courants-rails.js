// Audit : pour chaque arête de rail, part de la longueur située dans des cellules OCEAN
// qui portent un courant fluvial pour le cours du rail (sinon repli sur le courant général).
'use strict';
const { creerPilote, globale } = require('./harness');
creerPilote({ niveau: 5, internes: ['oceanCellKey', 'getReseauFluvial'] });
const I = globalThis.window.NavigationJaillotInternes;
const grille = globale('OCEAN_HEX_GRID');
const r = I.getReseauFluvial();
let total = 0, couvert = 0, voisin = 0; const parCours = new Map();
for (const ar of r.aretes.values()) {
  const pts = ar.pts;
  for (let i = 1; i < pts.length; i++) {
    const a = pts[i - 1], b = pts[i];
    const L = Math.hypot(b.x - a.x, b.y - a.y);
    const c = grille.cells[I.oceanCellKey({ x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 })];
    const fc = c?.fluvialCurrents || [];
    const ok = fc.some(f => f.courseId === ar.courseId);
    total += L; if (ok) couvert += L; else if (fc.length) voisin += L;
    const e = parCours.get(ar.courseId) || { t: 0, c: 0 }; e.t += L; if (ok) e.c += L; parCours.set(ar.courseId, e);
  }
}
console.log(`couverture globale : ${(100 * couvert / total).toFixed(1)} % de ${Math.round(total)} px`);
console.log(`hors couverture mais cellule portant un AUTRE cours : ${(100 * voisin / total).toFixed(1)} %`);
const faibles = [...parCours].filter(([, e]) => e.c / e.t < 0.8).sort((x, y) => (x[1].c / x[1].t) - (y[1].c / y[1].t));
console.log(`cours sous 80 % : ${faibles.length} / ${parCours.size}`);
faibles.slice(0, 25).forEach(([id, e]) => console.log(`${id}\t${(100 * e.c / e.t).toFixed(0)} %\t${Math.round(e.t)} px`));
