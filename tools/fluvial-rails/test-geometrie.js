// Controle du module geometrie sur le SVG principal reel.
'use strict';
const fs = require('fs');
const G = require('./geometrie');
const { creerPilote, globale } = require('../pilote-corpus/harness');
const { SVG_PRINCIPAL } = require('./config');

const svg = fs.readFileSync(SVG_PRINCIPAL, 'utf8');
const els = G.elementsFluviaux(svg);
let axes = 0; let surfaces = 0; let multi = 0; let ecartMax = 0; let declares = 0;
const anomalies = [];
for (const { balise, attrs } of els) {
  const surface = attrs['data-navigation-geometry'] === 'surface';
  const sc = balise === 'path' ? G.aplatirChemin(attrs.d) : [G.pointsPolygone(attrs.points)];
  if (sc.length > 1) { multi++; anomalies.push(`${attrs.id} : ${sc.length} sous-chemins`); }
  surface ? surfaces++ : axes++;
  if (surface) continue;
  const pts = sc[0]; const s = G.abscisses(pts);
  for (const ext of ['start', 'end']) {
    const p = attrs[`data-${ext}-connection-point`];
    if (!p) continue;
    declares++;
    const [x, y] = p.split(',').map(Number);
    const proj = G.projeter(pts, s, [x, y]);
    ecartMax = Math.max(ecartMax, proj.distance);
    if (proj.distance > 0.5) anomalies.push(`${attrs.id} ${ext} : point declare a ${proj.distance.toFixed(3)} px de la polyligne`);
  }
}
console.log(`${els.length} objets : ${axes} axes, ${surfaces} surfaces ; ${multi} a plusieurs sous-chemins`);
console.log(`${declares} points de raccord declares ; ecart maximal a la polyligne aplatie : ${ecartMax.toFixed(4)} px`);

// Orientation des hexagones : le centre et un point interieur doivent tomber dans la bonne cellule.
creerPilote({ niveau: 5 });
const g = globale('OCEAN_HEX_GRID');
let ko = 0; let n = 0;
for (const [, c] of Object.entries(g.cells).slice(0, 4000)) {
  const hex = G.hexagone(c.x, c.y, g.radiusPx);
  n++;
  if (!G.dansPolygone([c.x + g.widthPx * 0.45, c.y], hex) || G.dansPolygone([c.x + g.widthPx * 0.55, c.y], hex)) ko++;
}
console.log(`hexagones pointy-top : ${n - ko}/${n} conformes (bord est a widthPx/2)`);
anomalies.slice(0, 20).forEach(a => console.log('  ' + a));
