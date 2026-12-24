// Inventaire des surfaces : axes du meme cours a l'interieur, longueur couverte.
'use strict';
const fs = require('fs');
const G = require('./geometrie');
const CFG = require('./config');

const els = G.elementsFluviaux(fs.readFileSync(CFG.SVG_PRINCIPAL, 'utf8'));
const axes = []; const surfaces = [];
for (const { balise, attrs } of els) {
  if ([...CFG.EXCLUSIONS, ...CFG.GOLFES_MARITIMES].includes(attrs['data-course-id'])) continue;
  const sc = balise === 'path' ? G.aplatirChemin(attrs.d) : [G.pointsPolygone(attrs.points)];
  const pts = sc.flat().length && sc.length > 1 ? sc.flatMap((p, k) => (k ? p.slice(1) : p)) : sc[0];
  const o = { id: attrs.id, courseId: attrs['data-course-id'], pts };
  (attrs['data-navigation-geometry'] === 'surface' ? surfaces : axes).push(o);
}
const aire = pts => Math.abs(pts.reduce((s, p, i) => { const q = pts[(i + 1) % pts.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0) / 2);
for (const S of surfaces) {
  const propres = axes.filter(a => a.courseId === S.courseId);
  const lignes = propres.map(a => {
    const s = G.abscisses(a.pts);
    const dedans = G.intervallesDans(a.pts, s, S.pts).reduce((t, [x, y]) => t + y - x, 0);
    return dedans > 0.5 ? `${a.id} ${dedans.toFixed(0)}/${s.at(-1).toFixed(0)} px` : null;
  }).filter(Boolean);
  const autres = axes.filter(a => a.courseId !== S.courseId).map(a => {
    const s = G.abscisses(a.pts);
    const dedans = G.intervallesDans(a.pts, s, S.pts).reduce((t, [x, y]) => t + y - x, 0);
    return dedans > 0.5 ? `${a.id} ${dedans.toFixed(0)} px` : null;
  }).filter(Boolean);
  console.log(`${S.id.padEnd(40)} aire ${aire(S.pts).toFixed(0).padStart(7)} px2 | axe propre dedans : ${lignes.join(' ; ') || 'AUCUN'}${autres.length ? ` | autres axes dedans : ${autres.join(' ; ')}` : ''}`);
}
