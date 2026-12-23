// Raccords mer : amorces de trajet entre une ouverture (embouchure, portail) et l'eau
// libre, pour la generation du maillage (tools/pilote-maillage/generation/reseau.py).
//
// reseau.py ne lit que les 96 premiers pixels de chaque raccord : le trace est donc
// local. Une fenetre autour de l'ouverture est tramee au pixel (masque
// ZONES_OCEAN_BOUNDS, surfaces), les plus courts chemins y sont calcules depuis
// l'ouverture, puis tendus en ligne droite avec un controle exact des bords.
// Aucune dependance envers le pilote : seules comptent les geometries.
'use strict';
const G = require('./geometrie');

const PORTEE_PX = 110;        // longueur visee d'une amorce (96 px lus par reseau.py)
const DEMI_FENETRE = 124;     // la trame depasse la portee
const DIRECTIONS_MAX = 8;     // amorces par ouverture (et par lac maritime)
const ECART_MIN = Math.PI / 10; // entre deux amorces
const PROLONGEMENT_MAX_PX = 40; // une embouchure dessinee sur le trait de cote peut etre a terre
const PENALITE_SURFACE = 8;   // quitter au plus vite sa propre surface pour la mer
const EPS_DEPART = 0.05;      // une ouverture posee sur un bord ne coupe pas ce bord

const VOISINS = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]];

function aretesDe(anneaux) {
  return anneaux.flatMap(r => r.map((p, i) => { const q = r[(i + 1) % r.length]; return [p[0], p[1], q[0], q[1]]; }));
}
const dansBoite = ([ax, ay, bx, by], b) => Math.max(ax, bx) >= b[0] && Math.min(ax, bx) <= b[2]
  && Math.max(ay, by) >= b[1] && Math.min(ay, by) <= b[3];

// Trame d'un jeu d'aretes (regle de parite) : 1 si le centre du pixel est dedans.
function tramer(aretes, x0, y0, n) {
  const t = new Uint8Array(n * n);
  for (let j = 0; j < n; j++) {
    const y = y0 + j; const xs = [];
    for (const [ax, ay, bx, by] of aretes) if ((ay > y) !== (by > y)) xs.push(ax + (bx - ax) * (y - ay) / (by - ay));
    xs.sort((a, b) => a - b);
    for (let k = 0; k + 1 < xs.length; k += 2) {
      for (let i = Math.max(0, Math.ceil(xs[k] - x0)); i < n && x0 + i < xs[k + 1]; i++) t[j * n + i] = 1;
    }
  }
  return t;
}

// Le segment coupe-t-il une arete, ailleurs qu'a son point de depart exempte ?
function coupe(a, b, aretes, depart) {
  const boite = [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[0], b[0]), Math.max(a[1], b[1])];
  const dx = b[0] - a[0]; const dy = b[1] - a[1];
  for (const e of aretes) {
    if (!dansBoite(e, boite)) continue;
    const ex = e[2] - e[0]; const ey = e[3] - e[1];
    const det = dx * ey - dy * ex;
    if (Math.abs(det) < 1e-12) continue;
    const t = ((e[0] - a[0]) * ey - (e[1] - a[1]) * ex) / det;
    const u = ((e[0] - a[0]) * dy - (e[1] - a[1]) * dx) / det;
    if (t < 0 || t > 1 || u < 0 || u > 1) continue;
    if (depart && Math.hypot(a[0] + t * dx - depart[0], a[1] + t * dy - depart[1]) <= EPS_DEPART) continue;
    return true;
  }
  return false;
}

class Tas {
  constructor() { this.t = []; }
  ajouter(c, v) { const t = this.t; let i = t.push([c, v]) - 1; while (i) { const p = (i - 1) >> 1; if (t[p][0] <= t[i][0]) break; [t[p], t[i]] = [t[i], t[p]]; i = p; } }
  retirer() {
    const t = this.t; const r = t[0]; const f = t.pop();
    if (t.length) { t[0] = f; let i = 0; for (;;) { let m = 2 * i + 1; if (m >= t.length) break; if (m + 1 < t.length && t[m + 1][0] < t[m][0]) m++; if (t[i][0] <= t[m][0]) break; [t[m], t[i]] = [t[i], t[m]]; i = m; } }
    return r;
  }
}

// masques : liste d'anneaux par masque ; surfaces : [{ id, pts }] ; lacs : ids maritimes.
function creerTraceur({ masques, surfaces, lacs }) {
  const masquesAretes = masques.map(aretesDe);
  const surfs = surfaces.map(s => ({ id: s.id, pts: s.pts, aretes: aretesDe([s.pts]) }));

  // Amorces depuis `depart` dans la trame `libre`, vers les cellules de `cible`.
  function amorces(depart, x0, y0, n, libre, cible, cout, bords) {
    const N = n * n; const D = new Float64Array(N).fill(Infinity); const L = new Float64Array(N); const pere = new Int32Array(N).fill(-1);
    const xy = k => [x0 + k % n, y0 + ((k / n) | 0)];
    const tas = new Tas();
    // Entree dans la trame : cellules libres visibles autour du depart.
    const ci = Math.round(depart[0] - x0); const cj = Math.round(depart[1] - y0);
    for (let j = cj - 3; j <= cj + 3; j++) for (let i = ci - 3; i <= ci + 3; i++) {
      const k = j * n + i;
      if (!libre[k] || coupe(depart, xy(k), bords, depart)) continue;
      const d = Math.hypot(xy(k)[0] - depart[0], xy(k)[1] - depart[1]);
      D[k] = d; L[k] = d; tas.ajouter(d, k);
    }
    // Une cellule entouree d'eau libre ne peut pas toucher un bord : pas de controle exact.
    const pres = k => VOISINS.some(([a, b]) => !libre[k + b * n + a]);
    const atteintes = [];
    while (tas.t.length) {
      const [d, k] = tas.retirer();
      if (d > D[k]) continue;
      if (cible[k]) atteintes.push(k);
      if (L[k] >= PORTEE_PX) continue;
      const i = k % n; const j = (k / n) | 0;
      if (i < 1 || j < 1 || i >= n - 1 || j >= n - 1) continue;
      const bord = pres(k);
      for (const [a, b] of VOISINS) {
        const v = k + b * n + a; const pas = a && b ? Math.SQRT2 : 1;
        const nd = d + pas * cout[v];
        if (!libre[v] || nd >= D[v]) continue;
        if (bord && coupe(xy(k), xy(v), bords, null)) continue;
        D[v] = nd; L[v] = L[k] + pas; pere[v] = k; tas.ajouter(nd, v);
      }
    }
    if (!atteintes.length) return [];
    const eloignement = k => { const p = xy(k); return Math.hypot(p[0] - depart[0], p[1] - depart[1]); };
    const cap = k => { const p = xy(k); return Math.atan2(p[1] - depart[1], p[0] - depart[0]); };
    const loin = Math.max(...atteintes.map(k => L[k]));
    const candidats = atteintes.filter(k => L[k] >= loin - 4).sort((a, b) => eloignement(b) - eloignement(a) || a - b);
    const ecart = (a, b) => Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b)));
    const choisis = [candidats[0]];
    while (choisis.length < DIRECTIONS_MAX) {
      let mieux = null; let score = ECART_MIN;
      for (const k of candidats) { const s = Math.min(...choisis.map(c => ecart(cap(c), cap(k)))); if (s > score + 1e-9) { score = s; mieux = k; } }
      if (mieux === null) break;
      choisis.push(mieux);
    }
    return choisis.map(k => {
      const pts = []; for (let c = k; c >= 0; c = pere[c]) pts.push(xy(c));
      pts.push(depart); pts.reverse();
      // Trace tendu : plus longue visee directe, sans couper de bord. La mer et la
      // surface de depart restent parcourues dans l'ordre du plus court chemin.
      const chemin = [pts[0]]; let i = 0;
      while (i < pts.length - 1) {
        let j = pts.length - 1;
        while (j > i + 1 && coupe(pts[i], pts[j], bords, i === 0 ? depart : null)) j--;
        chemin.push(pts[j]); i = j;
      }
      return chemin;
    });
  }

  // Amorces d'une ouverture : { prolongementPx, chemins }, ou null sans eau a portee.
  return function raccorder(point, surfaceIds) {
    const o = point; const n = 2 * DEMI_FENETRE + 1;
    const x0 = Math.round(o[0]) - DEMI_FENETRE; const y0 = Math.round(o[1]) - DEMI_FENETRE;
    const boite = [x0 - 1, y0 - 1, x0 + n, y0 + n];
    const eau = new Uint8Array(n * n);
    for (const a of masquesAretes) { const t = tramer(a, x0, y0, n); for (let k = 0; k < t.length; k++) eau[k] |= t[k]; }
    const bordsMasque = masquesAretes.flatMap(a => a.filter(e => dansBoite(e, boite)));
    const propres = surfs.filter(s => surfaceIds.includes(s.id));
    const autres = surfs.filter(s => !surfaceIds.includes(s.id) && s.aretes.some(e => dansBoite(e, boite)));
    const dansEau = p => masquesAretes.some(a => { let d = false; for (const [ax, ay, bx, by] of a) if ((ay > p[1]) !== (by > p[1]) && p[0] < ax + (bx - ax) * (p[1] - ay) / (by - ay)) d = !d; return d; });

    const libre = Uint8Array.from(eau); const cible = Uint8Array.from(eau); const cout = new Float64Array(n * n).fill(1);
    for (const s of autres) { const t = tramer(s.aretes, x0, y0, n); for (let k = 0; k < t.length; k++) if (t[k]) { libre[k] = 0; cible[k] = 0; } }
    for (const s of propres) { const t = tramer(s.aretes, x0, y0, n); for (let k = 0; k < t.length; k++) if (t[k]) { cible[k] = 0; cout[k] = PENALITE_SURFACE; } }

    let depart = o; let prolongementPx = 0;
    if (!dansEau(o)) {
      let mieux = Infinity; depart = null;
      for (let k = 0; k < libre.length; k++) {
        if (!libre[k]) continue;
        const p = [x0 + k % n, y0 + ((k / n) | 0)]; const d = Math.hypot(p[0] - o[0], p[1] - o[1]);
        if (d < mieux && d <= PROLONGEMENT_MAX_PX) { mieux = d; depart = p; }
      }
      if (!depart) return null;
      prolongementPx = mieux;
    }
    const chemins = amorces(depart, x0, y0, n, libre, cible, cout, [...bordsMasque, ...autres.flatMap(s => s.aretes.filter(e => dansBoite(e, boite)))]);
    // Bord d'un lac maritime : amorces dans le lac lui-meme.
    for (const s of propres.filter(p => lacs.includes(p.id))) {
      const t = tramer(s.aretes, x0, y0, n);
      for (let k = 0; k < t.length; k++) t[k] &= eau[k];
      chemins.push(...amorces(depart, x0, y0, n, t, t, new Float64Array(n * n).fill(1), [...bordsMasque, ...s.aretes.filter(e => dansBoite(e, boite))]));
    }
    return { prolongementPx, chemins: chemins.map(c => (prolongementPx > 0 ? [o, ...c] : c)) };
  };
}

module.exports = { creerTraceur };
