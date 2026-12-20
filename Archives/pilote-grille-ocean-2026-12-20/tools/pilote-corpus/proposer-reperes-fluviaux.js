// Étape 3d : propose un point de rade pour les lieux fluviaux ou intérieurs.
// Pour chaque lieu : point de rail le plus proche (cours), point navigable le plus
// proche dans une surface, et la façon dont le pilote rattache aujourd'hui le lieu.
//   node tools/pilote-corpus/proposer-reperes-fluviaux.js id1,id2,...
'use strict';
const { creerPilote, globale } = require('./harness');
creerPilote({ niveau: 5, internes: ['getReseauFluvial', 'grilleSurface', 'noeudFluvialTemporaire', 'projeterPolyligne'] });
const I = globalThis.window.NavigationJaillotInternes;
const liste = globale('VILLES');
const r = I.getReseauFluvial();
const ids = (process.argv[2] || '').split(',').filter(Boolean);

function plusProcheRail(p) {
  let best = null;
  for (const ar of r.aretes.values()) {
    for (let i = 1; i < ar.pts.length; i++) {
      const a = ar.pts[i - 1], b = ar.pts[i];
      const dx = b.x - a.x, dy = b.y - a.y; const L2 = dx * dx + dy * dy || 1;
      const t = Math.max(0, Math.min(1, ((p.x - a.x) * dx + (p.y - a.y) * dy) / L2));
      const q = { x: a.x + dx * t, y: a.y + dy * t };
      const d = Math.hypot(q.x - p.x, q.y - p.y);
      if (!best || d < best.d) best = { d, x: Math.round(q.x), y: Math.round(q.y), cours: ar.courseId };
    }
  }
  return best;
}
function plusProcheSurface(p) {
  let best = null;
  for (const S of r.surfaces.values ? r.surfaces.values() : r.surfaces) {
    if (Math.hypot(Math.max(S.bbox.minX - p.x, 0, p.x - S.bbox.maxX), Math.max(S.bbox.minY - p.y, 0, p.y - S.bbox.maxY)) > 150) continue;
    const g = I.grilleSurface(S);
    const pts = g ? [...g.noeuds.values()] : [];
    for (const q of pts) {
      const d = Math.hypot(q.x - p.x, q.y - p.y);
      if (!best || d < best.d) best = { d, x: Math.round(q.x), y: Math.round(q.y), surface: S.id, cours: S.courseId };
    }
  }
  return best;
}
for (const id of ids) {
  const v = liste.find(x => x.id === id);
  if (!v) { console.log(`${id}\tINTROUVABLE`); continue; }
  const src = v.rade || v.coords; const p = { x: src[0], y: src[1] };
  const t = I.noeudFluvialTemporaire(p, 'test');
  const rail = plusProcheRail(p); const surf = plusProcheSurface(p);
  console.log(`${id} (${v.type}) coords=${v.coords} rade=${v.rade || '-'}`);
  console.log(`  rattachement actuel : ${t ? `rail=${t.rail?.courseId || t.arete?.courseId || (t.rail ? 'oui' : '-')} surfaces=${t.surfaceIds.join('|') || '-'}` : 'aucun'}`);
  if (rail) console.log(`  rail le plus proche : [${rail.x}, ${rail.y}] ${rail.cours} à ${rail.d.toFixed(1)} px`);
  if (surf) console.log(`  surface la plus proche : [${surf.x}, ${surf.y}] ${surf.surface} (${surf.cours}) à ${surf.d.toFixed(1)} px`);
}
