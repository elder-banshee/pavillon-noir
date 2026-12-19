// Inventaire des ports du calculateur et du milieu OCEAN de leur point de route.
'use strict';
const { creerPilote, globale } = require('./harness');
creerPilote({ niveau: 5 });
const g = globale('OCEAN_HEX_GRID');

function cellulePour(x, y) {
  let best = null; let bd = Infinity;
  for (const [k, c] of Object.entries(g.cells)) {
    const d = Math.hypot(c.x - x, c.y - y);
    if (d < bd) { bd = d; best = [k, c]; }
  }
  return bd <= g.radiusPx ? best : null;
}

const ports = globale('VILLES').filter(v => Array.isArray(v.coords));
const lignes = ports.map(v => {
  const p = Array.isArray(v.rade) && v.rade.length >= 2 ? v.rade : v.coords;
  const cell = cellulePour(p[0], p[1]);
  const c = cell ? cell[1] : null;
  const natures = c ? [c.natureNav, ...(c.naturesNav || [])].filter(Boolean).join('+') : '-';
  const cours = c && Array.isArray(c.fluvialCurrents) ? c.fluvialCurrents.map(f => f.courseId).join(',') : '';
  return [v.id, v.nom, Math.round(p[0]), Math.round(p[1]), cell ? cell[0] : '-', natures, c?.domain || '', cours].join('\t');
});
console.log(['id', 'nom', 'x', 'y', 'cellule', 'natures', 'domaine', 'cours'].join('\t'));
console.log(lignes.join('\n'));
console.error(`${ports.length} lieux avec coordonnees`);
