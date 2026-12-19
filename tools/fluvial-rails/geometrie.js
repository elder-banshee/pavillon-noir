// Geometrie plane pour le generateur de rails : lecture SVG, aplatissement des
// courbes, intersections, appartenance a un polygone, abscisse curviligne.
'use strict';

const NOMBRE = /[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?/y;

// Lecture des attributs d'une balise ouvrante.
function attributs(balise) {
  const out = {};
  const re = /([\w:-]+)\s*=\s*"([^"]*)"/g;
  let m;
  while ((m = re.exec(balise))) out[m[1]] = m[2];
  return out;
}

// Elements geometriques portant un data-course-id (path ou polygon).
function elementsFluviaux(svg) {
  const out = [];
  const re = /<(path|polygon|polyline)\s[^>]*?data-course-id="[^"]*"[^>]*?\/?>/g;
  let m;
  while ((m = re.exec(svg))) out.push({ balise: m[1], attrs: attributs(m[0]) });
  return out;
}

function decouperChemin(d) {
  const jetons = [];
  let i = 0;
  while (i < d.length) {
    const c = d[i];
    if (/[A-Za-z]/.test(c)) { jetons.push(c); i++; continue; }
    if (/[\s,]/.test(c)) { i++; continue; }
    NOMBRE.lastIndex = i;
    const m = NOMBRE.exec(d);
    if (!m) throw new Error(`Chemin SVG illisible a la position ${i} : ${d.slice(i, i + 20)}`);
    jetons.push(Number(m[0]));
    i = NOMBRE.lastIndex;
  }
  return jetons;
}

function echantillonnerCubique(p0, p1, p2, p3, pasPx, sortie) {
  const longueur = Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) + Math.hypot(p2[0] - p1[0], p2[1] - p1[1])
    + Math.hypot(p3[0] - p2[0], p3[1] - p2[1]);
  const n = Math.max(2, Math.ceil(longueur / pasPx));
  for (let k = 1; k <= n; k++) {
    const t = k / n; const u = 1 - t;
    sortie.push([
      u * u * u * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t * t * t * p3[0],
      u * u * u * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t * t * t * p3[1],
    ]);
  }
}

// Aplatit un attribut d en sous-chemins (listes de points [x, y]).
function aplatirChemin(d, pasPx = 2) {
  const j = decouperChemin(d);
  const sousChemins = [];
  let courant = null; let pos = [0, 0]; let debut = [0, 0]; let dernierCtrl = null; let cmd = null; let i = 0;
  const lire = () => {
    if (typeof j[i] !== 'number') throw new Error(`Parametre manquant apres la commande ${cmd}.`);
    return j[i++];
  };
  while (i < j.length) {
    if (typeof j[i] === 'string') cmd = j[i++];
    else if (cmd === null) throw new Error('Chemin SVG sans commande initiale.');
    const rel = cmd === cmd.toLowerCase();
    const C = cmd.toUpperCase();
    const ox = rel ? pos[0] : 0; const oy = rel ? pos[1] : 0;
    if (C === 'M') {
      pos = [ox + lire(), oy + lire()]; debut = pos.slice();
      courant = [pos.slice()]; sousChemins.push(courant);
      cmd = rel ? 'l' : 'L'; dernierCtrl = null;
    } else if (C === 'L') {
      pos = [ox + lire(), oy + lire()]; courant.push(pos.slice()); dernierCtrl = null;
    } else if (C === 'H') {
      pos = [(rel ? pos[0] : 0) + lire(), pos[1]]; courant.push(pos.slice()); dernierCtrl = null;
    } else if (C === 'V') {
      pos = [pos[0], (rel ? pos[1] : 0) + lire()]; courant.push(pos.slice()); dernierCtrl = null;
    } else if (C === 'C' || C === 'S') {
      let c1;
      if (C === 'C') c1 = [ox + lire(), oy + lire()];
      else c1 = dernierCtrl ? [2 * pos[0] - dernierCtrl[0], 2 * pos[1] - dernierCtrl[1]] : pos.slice();
      const c2 = [ox + lire(), oy + lire()];
      const p = [ox + lire(), oy + lire()];
      echantillonnerCubique(pos, c1, c2, p, pasPx, courant);
      dernierCtrl = c2; pos = p;
    } else if (C === 'Z') {
      courant.push(debut.slice()); pos = debut.slice(); dernierCtrl = null;
    } else {
      throw new Error(`Commande SVG non prise en charge : ${cmd}`);
    }
  }
  return sousChemins.map(dedoublonner);
}

function pointsPolygone(attr) {
  const n = (attr.match(new RegExp(NOMBRE.source, 'g')) || []).map(Number);
  const pts = [];
  for (let k = 0; k + 1 < n.length; k += 2) pts.push([n[k], n[k + 1]]);
  return dedoublonner(pts);
}

function dedoublonner(pts) {
  return pts.filter((p, k) => k === 0 || Math.hypot(p[0] - pts[k - 1][0], p[1] - pts[k - 1][1]) > 1e-9);
}

// Abscisses curvilignes cumulees.
function abscisses(pts) {
  const s = [0];
  for (let k = 1; k < pts.length; k++) s.push(s[k - 1] + Math.hypot(pts[k][0] - pts[k - 1][0], pts[k][1] - pts[k - 1][1]));
  return s;
}

function pointA(pts, s, abs) {
  if (abs <= 0) return pts[0].slice();
  if (abs >= s[s.length - 1]) return pts[pts.length - 1].slice();
  let k = 1;
  while (s[k] < abs) k++;
  const t = (abs - s[k - 1]) / (s[k] - s[k - 1] || 1);
  return [pts[k - 1][0] + (pts[k][0] - pts[k - 1][0]) * t, pts[k - 1][1] + (pts[k][1] - pts[k - 1][1]) * t];
}

// Sous-polyligne entre deux abscisses (bornes incluses).
function extraire(pts, s, a, b) {
  const out = [pointA(pts, s, a)];
  for (let k = 0; k < pts.length; k++) if (s[k] > a && s[k] < b) out.push(pts[k].slice());
  out.push(pointA(pts, s, b));
  return dedoublonner(out);
}

// Intersection de segments [p,q] et [r,t] : renvoie {u, v} parametres ou null.
function intersectionSegments(p, q, r, t) {
  const d = (q[0] - p[0]) * (t[1] - r[1]) - (q[1] - p[1]) * (t[0] - r[0]);
  if (Math.abs(d) < 1e-12) return null;
  const u = ((r[0] - p[0]) * (t[1] - r[1]) - (r[1] - p[1]) * (t[0] - r[0])) / d;
  const v = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d;
  if (u < 0 || u > 1 || v < 0 || v > 1) return null;
  return { u, v };
}

// Toutes les intersections entre deux polylignes, avec abscisses sur chacune.
function intersectionsPolylignes(a, sa, b, sb) {
  const out = [];
  for (let i = 1; i < a.length; i++) {
    const bx0 = Math.min(a[i - 1][0], a[i][0]); const bx1 = Math.max(a[i - 1][0], a[i][0]);
    const by0 = Math.min(a[i - 1][1], a[i][1]); const by1 = Math.max(a[i - 1][1], a[i][1]);
    for (let k = 1; k < b.length; k++) {
      if (Math.max(b[k - 1][0], b[k][0]) < bx0 || Math.min(b[k - 1][0], b[k][0]) > bx1
        || Math.max(b[k - 1][1], b[k][1]) < by0 || Math.min(b[k - 1][1], b[k][1]) > by1) continue;
      const x = intersectionSegments(a[i - 1], a[i], b[k - 1], b[k]);
      if (!x) continue;
      out.push({
        point: [a[i - 1][0] + (a[i][0] - a[i - 1][0]) * x.u, a[i - 1][1] + (a[i][1] - a[i - 1][1]) * x.u],
        absA: sa[i - 1] + (sa[i] - sa[i - 1]) * x.u,
        absB: sb[k - 1] + (sb[k] - sb[k - 1]) * x.v,
      });
    }
  }
  return out;
}

function projeter(pts, s, p) {
  let best = { distance: Infinity, abs: 0, point: pts[0] };
  for (let k = 1; k < pts.length; k++) {
    const a = pts[k - 1]; const b = pts[k];
    const dx = b[0] - a[0]; const dy = b[1] - a[1];
    const l2 = dx * dx + dy * dy || 1;
    const t = Math.max(0, Math.min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / l2));
    const q = [a[0] + dx * t, a[1] + dy * t];
    const d = Math.hypot(p[0] - q[0], p[1] - q[1]);
    if (d < best.distance) best = { distance: d, abs: s[k - 1] + (s[k] - s[k - 1]) * t, point: q };
  }
  return best;
}

function dansPolygone(p, poly) {
  let c = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [xi, yi] = poly[i]; const [xj, yj] = poly[j];
    if (((yi > p[1]) !== (yj > p[1])) && (p[0] < (xj - xi) * (p[1] - yi) / (yj - yi) + xi)) c = !c;
  }
  return c;
}

// Intervalles d'abscisse d'une polyligne situes a l'interieur d'un polygone.
function intervallesDans(pts, s, poly) {
  const ferme = poly[0][0] === poly[poly.length - 1][0] && poly[0][1] === poly[poly.length - 1][1] ? poly : poly.concat([poly[0]]);
  const coupes = intersectionsPolylignes(pts, s, ferme, abscisses(ferme)).map(x => x.absA);
  const bornes = [0, ...coupes, s[s.length - 1]].sort((x, y) => x - y);
  const out = [];
  for (let k = 1; k < bornes.length; k++) {
    if (bornes[k] - bornes[k - 1] < 1e-9) continue;
    const milieu = pointA(pts, s, (bornes[k] + bornes[k - 1]) / 2);
    if (dansPolygone(milieu, poly)) out.push([bornes[k - 1], bornes[k]]);
  }
  return out;
}

// Soustrait des intervalles a une liste d'intervalles conserves.
function soustraire(garder, retirer) {
  let res = garder.map(x => x.slice());
  for (const [r0, r1] of retirer) {
    const suivant = [];
    for (const [g0, g1] of res) {
      if (r1 <= g0 || r0 >= g1) { suivant.push([g0, g1]); continue; }
      if (r0 > g0) suivant.push([g0, r0]);
      if (r1 < g1) suivant.push([r1, g1]);
    }
    res = suivant;
  }
  return res.filter(([a, b]) => b - a > 1e-6);
}

// Distance d'un point au contour d'un polygone (0 si sur le bord).
function distanceBord(p, poly) {
  let d = Infinity;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const a = poly[j]; const b = poly[i];
    const dx = b[0] - a[0]; const dy = b[1] - a[1];
    const l2 = dx * dx + dy * dy || 1;
    const t = Math.max(0, Math.min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / l2));
    d = Math.min(d, Math.hypot(p[0] - (a[0] + dx * t), p[1] - (a[1] + dy * t)));
  }
  return d;
}

// Deux polygones se touchent-ils (recouvrement ou frontiere a moins de tol px) ?
function polygonesContigus(p, q, tol) {
  if (p.some(v => dansPolygone(v, q)) || q.some(v => dansPolygone(v, p))) return true;
  return p.some(v => distanceBord(v, q) <= tol) || q.some(v => distanceBord(v, p) <= tol);
}

function hexagone(cx, cy, rayon) {
  const pts = [];
  for (let k = 0; k < 6; k++) {
    const a = (Math.PI / 180) * (60 * k - 30); // pointy-top
    pts.push([cx + rayon * Math.cos(a), cy + rayon * Math.sin(a)]);
  }
  return pts;
}

module.exports = {
  attributs, elementsFluviaux, aplatirChemin, pointsPolygone, abscisses, pointA, extraire,
  intersectionsPolylignes, projeter, dansPolygone, intervallesDans, soustraire, hexagone,
  distanceBord, polygonesContigus,
};
