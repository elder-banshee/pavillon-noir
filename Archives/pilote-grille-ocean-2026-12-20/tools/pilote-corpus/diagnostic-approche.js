// Diagnostic : pourquoi l'approche fine (grille 8 px) echoue autour d'un port.
// Rejoue les etapes de routeLocaleFine avec les fonctions internes du pilote.
'use strict';
const { creerPilote, globale } = require('./harness');
const nav = creerPilote({
  niveau: 5,
  internes: ['CONFIG', 'candidatsNoeudPassage', 'coutSegmentApproche', 'pointApprocheAcceptable',
    'segmentTerminalNavigable', 'pointNavigable', 'distance', 'getGrille'],
});
const I = globalThis.NavigationJaillotInternes;
const C = I.CONFIG;
const VILLES = globale('VILLES');
const ids = process.argv.slice(2);

for (const id of ids) {
  const v = VILLES.find(l => l.id === id);
  const c = v.rade || v.coords;
  const port = { x: c[0], y: c[1] };
  const lignes = [`${id} (${port.x},${port.y}) rade=${Boolean(v.rade)}`];
  lignes.push(`  port navigable marge0=${I.pointNavigable(port, { margePx: 0 })}`);
  // Noeuds fins navigables dans un rayon, comme routeLocaleFine (foyer = port).
  const step = C.grilleApprochePx;
  let nNav = 0; let pluProche = null; let dMin = Infinity; let accrochables = 0; let dAccroche = Infinity;
  for (let y = port.y - 260; y <= port.y + 260; y += step) {
    for (let x = port.x - 260; x <= port.x + 260; x += step) {
      const p = { x: Math.round(x / step) * step, y: Math.round(y / step) * step };
      if (!Number.isFinite(I.coutSegmentApproche(p, p, port))) continue;
      nNav++;
      const d = I.distance(port, p);
      if (d < dMin) { dMin = d; pluProche = p; }
      const ok = Number.isFinite(I.coutSegmentApproche(port, p, port)) || I.segmentTerminalNavigable(port, p);
      if (ok) { accrochables++; dAccroche = Math.min(dAccroche, d); }
    }
  }
  lignes.push(`  noeuds fins navigables (r 260px): ${nNav} ; plus proche a ${Math.round(dMin)}px ; accrochables depuis le port: ${accrochables}${accrochables ? ` (le plus proche a ${Math.round(dAccroche)}px)` : ''}`);
  // Noeuds OCEAN candidats et acceptabilite.
  const g = I.getGrille();
  let nOcean = 0; let nAccept = 0;
  g.nodes.forEach(n => {
    if (I.distance(port, n) > C.rayonApprochePx) return;
    nOcean++;
    if (I.pointApprocheAcceptable(n, port)) nAccept++;
  });
  lignes.push(`  noeuds OCEAN a moins de 260px: ${nOcean} ; acceptables pour l'approche: ${nAccept}`);
  console.log(lignes.join('\n'));
}
