#!/usr/bin/env node
// Generateur des rails fluviaux du pilote automatique (REPRISE_88, section 8).
//
//   node tools/fluvial-rails/generer-rails.js [--sans-ecriture]
//
// Sources : SVG principal de reference fluviale (geometrie : axes, surfaces) et
// grille OCEAN (topologie : relations fork/junction, embouchures, politiques).
// Sortie : js/fleuves-rails.js (derive), rapport JSON et apercu SVG dans
// tools/fluvial-rails/rapport/. Le SVG et la grille ne sont jamais modifies.
//
// Regles appliquees (decisions du 19/12/2026) :
// - OCEAN fait foi pour les raccords ; le SVG donne le point exact de bascule.
// - Coupe logique : junction A->B, A s'arrete au point de rencontre ; fork A->B,
//   B commence au point de depart ; partie d'un axe interieure a une surface de son
//   cours ou d'un cours relie : ignoree (la surface prend le relais).
// - Aucune bascule sans relation OCEAN ; une relation sans contact est signalee.
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const G = require('./geometrie');
const CFG = require('./config');
// Les raccords mer des embouchures et portails (raccordsMer, guides des raccords du
// maillage) sont tracés avec les approches fines du pilote historique sur grille
// OCEAN, conservé en archive depuis la migration vers le moteur à maillage (20/12/2026).
const { creerPilote, globale } = require('../../Archives/pilote-grille-ocean-2026-12-20/tools/pilote-corpus/harness');

const ecrire = !process.argv.includes('--sans-ecriture');
const TOL_RACCORD_PX = 1.0; // tolerance locale maximale documentee (convention axe/surface)
const ECHELLE_ZONE = 1.15;  // marge autour des hexagones declares par la relation

// ── Chargement ───────────────────────────────────────────────────────────────
const svgTexte = fs.readFileSync(CFG.SVG_PRINCIPAL, 'utf8');
const svgSha = crypto.createHash('sha256').update(svgTexte).digest('hex');
creerPilote({ niveau: 5, internes: ['pointDansZoneNavigation', 'oceanCellKey', 'getGrille', 'routeLocaleFine', 'routeFineRegionale', 'coutSegmentApproche', 'cheminsDansSurface'] });
const NAV = globalThis.NavigationJaillotInternes;
const grille = globale('OCEAN_HEX_GRID');
const cours = grille.fluvialCourses;
const anomalies = [];
const informations = [];
const signaler = (type, detail) => anomalies.push({ type, ...detail });
const exclu = id => CFG.EXCLUSIONS.includes(id);

const axes = new Map();      // id -> { id, courseId, pts, s, L }
const surfaces = new Map();  // id -> { id, courseId, pts }
const parCours = new Map();  // courseId -> { axes: [], surfaces: [] }
const entree = id => { if (!parCours.has(id)) parCours.set(id, { axes: [], surfaces: [] }); return parCours.get(id); };

for (const { balise, attrs } of G.elementsFluviaux(svgTexte)) {
  const courseId = attrs['data-course-id'];
  const id = attrs.id;
  if (exclu(courseId)) continue;
  if (!cours[courseId]) signaler('objet-hors-registre', { objet: id, courseId });
  const surface = attrs['data-navigation-geometry'] === 'surface';
  let sc = balise === 'path' ? G.aplatirChemin(attrs.d, CFG.PAS_APLATISSEMENT_PX) : [G.pointsPolygone(attrs.points)];
  if (sc.length > 1) {
    const continus = sc.every((p, k) => k === 0 || Math.hypot(p[0][0] - sc[k - 1].at(-1)[0], p[0][1] - sc[k - 1].at(-1)[1]) < 0.01);
    if (continus) sc = [sc.flatMap((p, k) => (k === 0 ? p : p.slice(1)))];
    else signaler('sous-chemins-disjoints', { objet: id, nombre: sc.length });
  }
  if (surface) {
    const s = { id, courseId, pts: sc[0] };
    surfaces.set(id, s); entree(courseId).surfaces.push(s);
  } else {
    const pts = sc[0]; const s = G.abscisses(pts);
    const a = { id, courseId, pts, s, L: s.at(-1) };
    axes.set(id, a); entree(courseId).axes.push(a);
  }
}

// ── Zones de contact (hexagones declares par OCEAN) ─────────────────────────
function hexDeCellule(cle) {
  const c = grille.cells[cle];
  if (c) return G.hexagone(c.x, c.y, grille.radiusPx * ECHELLE_ZONE);
  const [r, q] = cle.split('_').map(Number); // cellule supprimee : centre recalcule (odd-r)
  const x = grille.widthPx * (q + 0.5 * (r & 1)) + grille.widthPx / 2;
  const y = grille.centerSpacingPx.y * r + grille.radiusPx;
  return G.hexagone(x, y, grille.radiusPx * ECHELLE_ZONE);
}
const dansZone = (p, zone) => zone.some(h => G.dansPolygone(p, h));

// ── Contacts des relations OCEAN ────────────────────────────────────────────
// Pour chaque axe : intervalles conserves, coupures (noeuds internes), extremites.
const etat = new Map();
for (const a of axes.values()) etat.set(a.id, { garder: [[0, a.L]], coupes: [], liees: new Set() });
const contacts = [];

function candidatsAxeAxe(a, b, zone, extremiteA, extremiteB) {
  const out = G.intersectionsPolylignes(a.pts, a.s, b.pts, b.s)
    .filter(x => dansZone(x.point, zone))
    .map(x => ({ ...x, ecart: 0, methode: 'intersection' }));
  // Contact sans croisement : extremite de l'axe qui se raccorde, projetee sur l'autre.
  const pa = extremiteA === 'fin' ? a.pts.at(-1) : extremiteA === 'debut' ? a.pts[0] : null;
  if (pa) {
    const pr = G.projeter(b.pts, b.s, pa);
    if (pr.distance <= TOL_RACCORD_PX && dansZone(pa, zone)) {
      out.push({ point: pr.point, absA: extremiteA === 'fin' ? a.L : 0, absB: pr.abs, ecart: pr.distance, methode: 'projection' });
    }
  }
  const pb = extremiteB === 'debut' ? b.pts[0] : null;
  if (pb) {
    const pr = G.projeter(a.pts, a.s, pb);
    if (pr.distance <= TOL_RACCORD_PX && dansZone(pb, zone)) {
      out.push({ point: pr.point, absA: pr.abs, absB: 0, ecart: pr.distance, methode: 'projection' });
    }
  }
  return out;
}

// Un axe touche-t-il une surface dans la zone de la relation (traversee, interieur ou bord) ?
function axeTouche(a, S, zone) {
  if (G.intervallesDans(a.pts, a.s, S.pts).some(([d0, d1]) => dansZone(G.pointA(a.pts, a.s, d0), zone)
    || dansZone(G.pointA(a.pts, a.s, d1), zone))) return true;
  return [a.pts[0], a.pts.at(-1)].some(p => G.distanceBord(p, S.pts) <= TOL_RACCORD_PX && dansZone(p, zone));
}

for (const rel of grille.fluvialConnections) {
  const { type, fromCourseId: A, toCourseId: B } = rel;
  if (exclu(A) || exclu(B)) { signaler('relation-exclue', { relation: rel }); continue; }
  const zone = [...new Set([rel.fromCellKey, rel.toCellKey])].map(hexDeCellule);
  const gA = parCours.get(A) || { axes: [], surfaces: [] };
  const gB = parCours.get(B) || { axes: [], surfaces: [] };
  const cands = [];
  if (type === 'junction') {
    // A se jette dans B : fin de A sur un axe de B, ou entree de A dans une surface de B.
    for (const a of gA.axes) {
      for (const b of gB.axes) {
        candidatsAxeAxe(a, b, zone, 'fin', null).forEach(c => cands.push({ ...c, axeA: a, axeB: b, distFin: a.L - c.absA }));
      }
      for (const S of gB.surfaces) {
        etat.get(a.id).liees.add(S.id);
        G.intervallesDans(a.pts, a.s, S.pts).forEach(([d0]) => {
          const p = G.pointA(a.pts, a.s, d0);
          if (d0 > 1e-6 && dansZone(p, zone)) cands.push({ point: p, absA: d0, surface: S, axeA: a, ecart: 0, methode: 'entree-surface', distFin: a.L - d0 });
        });
        // Affluent coupe exactement sur le bord de la surface receptrice (lots 46, 48, 49).
        const fin = a.pts.at(-1);
        const ecart = G.dansPolygone(fin, S.pts) ? 0 : G.distanceBord(fin, S.pts);
        if (ecart <= TOL_RACCORD_PX && dansZone(fin, zone)) {
          cands.push({ point: fin, absA: a.L, surface: S, axeA: a, ecart, methode: 'fin-sur-bord-surface', distFin: 0 });
        }
      }
    }
    // A sans axe (lac, baie) qui se deverse dans un axe de B : B part de la surface de A.
    if (!gA.axes.length) {
      for (const b of gB.axes) for (const S of gA.surfaces) {
        etat.get(b.id).liees.add(S.id);
        if (axeTouche(b, S, zone)) cands.push({ methode: 'surface-vers-axe' });
      }
    }
  } else if (type === 'fork') {
    // B se detache de A : debut de B sur un axe de A, ou sortie de B d'une surface de A.
    for (const b of gB.axes) {
      for (const a of gA.axes) {
        candidatsAxeAxe(b, a, zone, 'debut', null).forEach(c => cands.push({
          point: c.point, absA: c.absB, absB: c.absA, ecart: c.ecart, methode: c.methode, axeA: a, axeB: b, distDebut: c.absA,
        }));
      }
      for (const S of gA.surfaces) {
        etat.get(b.id).liees.add(S.id);
        if (axeTouche(b, S, zone)) cands.push({ methode: 'sortie-surface' });
      }
    }
    if (!gB.axes.length) {
      for (const a of gA.axes) for (const S of gB.surfaces) {
        etat.get(a.id).liees.add(S.id);
        if (axeTouche(a, S, zone)) cands.push({ methode: 'axe-vers-surface' });
      }
    }
  }
  // Interface purement surfacique (ex. Panuco B / Panuco) : franchissement libre, aucun noeud.
  if (!cands.some(c => c.point) && gA.surfaces.some(p => gB.surfaces.some(q => G.polygonesContigus(p.pts, q.pts, TOL_RACCORD_PX)))) {
    cands.push({ methode: 'interface-surfaces' });
  }
  // Choix : contact geometrique le plus proche de l'extremite qui se raccorde.
  const geom = cands.filter(c => c.point);
  let choisi = null;
  if (type === 'junction') choisi = geom.sort((x, y) => x.distFin - y.distFin)[0] || null;
  else choisi = geom.sort((x, y) => x.distDebut - y.distDebut)[0] || null;
  if (!choisi) {
    const surfacique = cands.find(c => !c.point);
    if (surfacique) { contacts.push({ relation: rel, methode: surfacique.methode }); continue; }
    signaler('relation-sans-contact', { relation: rel });
    continue;
  }
  contacts.push({ relation: rel, choisi });
}

// ── Application des coupes ───────────────────────────────────────────────────
const noeuds = new Map();
let compteurNoeud = 0;
function noeud(point, type, extra = {}) {
  const cle = `${point[0].toFixed(3)},${point[1].toFixed(3)}`;
  if (!noeuds.has(cle)) noeuds.set(cle, { id: `n${++compteurNoeud}`, type, x: +point[0].toFixed(2), y: +point[1].toFixed(2), courseIds: new Set(), ...extra });
  const n = noeuds.get(cle);
  if (n.type !== type && type === 'bascule') n.type = 'bascule';
  return n;
}
// Noeud d'interface rail/surface ; un meme point peut border plusieurs surfaces contigues.
function noeudSurface(point, surfaceId) {
  const n = noeud(point, 'entree-surface');
  if (!n.surfaceIds) n.surfaceIds = new Set();
  n.surfaceIds.add(surfaceId);
  return n;
}

for (const c of contacts) {
  const ch = c.choisi;
  if (!ch) continue;
  const { type, fromCourseId: A, toCourseId: B } = c.relation;
  if (ch.surface) {
    // junction A -> surface de B : A s'arrete a l'entree dans la surface.
    const e = etat.get(ch.axeA.id);
    e.garder = G.soustraire(e.garder, [[ch.absA + 1e-9, Infinity]]);
    const n = noeudSurface(ch.point, ch.surface.id);
    n.courseIds.add(A); n.courseIds.add(B);
    e.finVers = { abs: ch.absA, noeud: n };
    continue;
  }
  const n = noeud(ch.point, 'bascule', { relations: [] });
  n.courseIds.add(A); n.courseIds.add(B);
  n.relations.push(`${type}:${A}->${B}`);
  if (type === 'junction') {
    const ea = etat.get(ch.axeA.id);
    ea.garder = G.soustraire(ea.garder, [[ch.absA, Infinity]]);
    ea.finVers = { abs: ch.absA, noeud: n };
    etat.get(ch.axeB.id).coupes.push({ abs: ch.absB, noeud: n });
  } else {
    const eb = etat.get(ch.axeB.id);
    eb.garder = G.soustraire(eb.garder, [[-Infinity, ch.absB]]);
    eb.debutDe = { abs: ch.absB, noeud: n };
    etat.get(ch.axeA.id).coupes.push({ abs: ch.absA, noeud: n });
  }
}

// Surfaces des cours relies : la partie d'axe interieure est retiree (la surface du
// cours recepteur prend le relais). Surfaces du propre cours : l'axe RESTE un rail
// (double representation axe + surface de largeur, ex. Mississippi, Orenoque,
// Madalena) ; ses passages de bord deviennent des noeuds d'interface rail/surface.
for (const a of axes.values()) {
  const e = etat.get(a.id);
  const propres = entree(a.courseId).surfaces;
  for (const S of propres) e.liees.delete(S.id);
  e.retraitsSurface = [];
  for (const sid of e.liees) {
    const S = surfaces.get(sid);
    for (const iv of G.intervallesDans(a.pts, a.s, S.pts)) e.retraitsSurface.push({ iv, surface: S });
  }
  e.garder = G.soustraire(e.garder, e.retraitsSurface.map(r => r.iv));
  e.propres = propres;
  for (const S of propres) {
    for (const [d0, d1] of G.intervallesDans(a.pts, a.s, S.pts)) {
      for (const abs of [d0, d1]) {
        if (abs < 1e-6 || abs > a.L - 1e-6) continue; // extremite : traitee par typeExtremite
        const n = noeudSurface(G.pointA(a.pts, a.s, abs), S.id);
        e.coupes.push({ abs, noeud: n });
      }
    }
  }
}

// ── Construction des aretes ──────────────────────────────────────────────────
const aretes = [];
const embouchuresParCours = new Map();
for (const m of grille.fluvialMouths) {
  if (!embouchuresParCours.has(m.courseId)) embouchuresParCours.set(m.courseId, []);
  embouchuresParCours.get(m.courseId).push(m.cellKey);
}

function typeExtremite(a, e, abs, cote) {
  const p = G.pointA(a.pts, a.s, abs);
  if (cote === 'fin' && e.finVers && Math.abs(e.finVers.abs - abs) < 1e-6) return e.finVers.noeud;
  if (cote === 'debut' && e.debutDe && Math.abs(e.debutDe.abs - abs) < 1e-6) return e.debutDe.noeud;
  // Bord d'une surface retiree, ou extremite posee sur le bord d'une surface liee.
  const r = e.retraitsSurface.find(x => Math.abs((cote === 'fin' ? x.iv[0] : x.iv[1]) - abs) < 1e-6);
  const bord = r ? r.surface : [...e.liees].map(id => surfaces.get(id))
    .find(S => G.distanceBord(p, S.pts) <= TOL_RACCORD_PX);
  if (bord) {
    const n = noeudSurface(p, bord.id);
    // Le meme point peut aussi border une surface du propre cours (surfaces contigues).
    e.propres.filter(S => G.distanceBord(p, S.pts) <= TOL_RACCORD_PX).forEach(S => n.surfaceIds.add(S.id));
    return n;
  }
  // Extremite d'un axe dans (ou sur le bord de) une surface de son propre cours :
  // noeud d'interface, sauf embouchure en mer traitee plus bas.
  const propre = e.propres.find(S => G.dansPolygone(p, S.pts) || G.distanceBord(p, S.pts) <= TOL_RACCORD_PX);
  const politiqueMer = cours[a.courseId]?.terminalPolicy?.type === 'sea';
  if (propre && !(cote === 'fin' && abs >= a.L - 1e-6 && politiqueMer
    && (embouchuresParCours.get(a.courseId) || []).some(cle => dansZone(p, [hexDeCellule(cle)])))) {
    return noeudSurface(p, propre.id);
  }
  if (cote === 'debut') return noeud(p, abs < 1e-6 ? 'source' : 'coupure');
  // Fin d'axe libre : embouchure si le cours debouche en mer dans cette cellule.
  const politique = cours[a.courseId]?.terminalPolicy?.type;
  const bouches = embouchuresParCours.get(a.courseId) || [];
  if (abs >= a.L - 1e-6 && politique === 'sea') {
    if (bouches.some(cle => dansZone(p, [hexDeCellule(cle)]))) return noeud(p, 'embouchure', { cellKeys: bouches });
    signaler('embouchure-hors-cellule', { axe: a.id, point: p.map(v => +v.toFixed(1)), cellules: bouches });
    return noeud(p, 'embouchure', { cellKeys: bouches, horsCellule: true });
  }
  if (abs >= a.L - 1e-6 && politique === 'junction') signaler('fin-junction-sans-contact', { axe: a.id, point: p.map(v => +v.toFixed(1)) });
  return noeud(p, abs >= a.L - 1e-6 ? 'fin-libre' : 'coupure');
}

for (const a of axes.values()) {
  const e = etat.get(a.id);
  for (const [g0, g1] of e.garder) {
    const n0 = typeExtremite(a, e, g0, 'debut');
    const n1 = typeExtremite(a, e, g1, 'fin');
    const internes = e.coupes.filter(c => c.abs > g0 + 1e-6 && c.abs < g1 - 1e-6).sort((x, y) => x.abs - y.abs);
    const bornes = [{ abs: g0, noeud: n0 }, ...internes, { abs: g1, noeud: n1 }];
    for (let k = 1; k < bornes.length; k++) {
      const pts = G.extraire(a.pts, a.s, bornes[k - 1].abs, bornes[k].abs);
      const nd = bornes[k - 1].noeud; const nf = bornes[k].noeud;
      pts[0] = [nd.x, nd.y]; pts[pts.length - 1] = [nf.x, nf.y];
      [nd, nf].forEach(n => n.courseIds.add(a.courseId));
      aretes.push({
        id: `${a.id}#${aretes.length}`, courseId: a.courseId, axeId: a.id, de: nd.id, a: nf.id,
        longueurPx: +(bornes[k].abs - bornes[k - 1].abs).toFixed(2),
        points: pts.map(p => [+p[0].toFixed(1), +p[1].toFixed(1)]),
      });
    }
  }
  if (!e.garder.length) informations.push({ type: 'axe-entierement-dans-une-surface', axe: a.id });
}

// ── Portails mer des surfaces ────────────────────────────────────────────────
// Portions du bord d'une surface qui donnent sur de l'eau navigable cotiere ou
// hauturiere (masque, cellule OCEAN non exclusivement fluviale), hors de toute autre
// surface. Un portail par portion continue, place au milieu, 1 px a l'interieur.
const PAS_BORD_PX = 2; const SONDE_PX = 3;
function eauMaritime(p) {
  if (!NAV.pointDansZoneNavigation({ x: p[0], y: p[1] })) return false;
  if ([...surfaces.values()].some(S => G.dansPolygone(p, S.pts))) return false;
  const cle = NAV.oceanCellKey({ x: p[0], y: p[1] });
  const c = cle ? grille.cells[cle] : null;
  if (!c) return false;
  const natures = new Set([c.natureNav, ...(c.naturesNav || [])].filter(Boolean));
  return natures.size === 0 || natures.has('hauturiere') || natures.has('cotiere');
}
let compteurPortails = 0;
for (const S of surfaces.values()) {
  const poly = S.pts[0][0] === S.pts.at(-1)[0] && S.pts[0][1] === S.pts.at(-1)[1] ? S.pts : S.pts.concat([S.pts[0]]);
  const s = G.abscisses(poly);
  const echantillons = [];
  for (let abs = 0; abs < s.at(-1); abs += PAS_BORD_PX) {
    const p = G.pointA(poly, s, abs);
    const q = G.pointA(poly, s, Math.min(s.at(-1), abs + 0.5));
    const t = [q[0] - p[0], q[1] - p[1]]; const l = Math.hypot(t[0], t[1]) || 1;
    const nrm = [-t[1] / l, t[0] / l];
    let dehors = [p[0] + nrm[0] * SONDE_PX, p[1] + nrm[1] * SONDE_PX];
    let dedans = [p[0] - nrm[0], p[1] - nrm[1]];
    if (G.dansPolygone(dehors, S.pts)) { dehors = [p[0] - nrm[0] * SONDE_PX, p[1] - nrm[1] * SONDE_PX]; dedans = [p[0] + nrm[0], p[1] + nrm[1]]; }
    echantillons.push({ abs, dedans, ouvert: eauMaritime(dehors) });
  }
  // Portions continues (le bord est cyclique).
  const n = echantillons.length;
  const debutRun = echantillons.findIndex((e, k) => e.ouvert && !echantillons[(k - 1 + n) % n].ouvert);
  if (debutRun < 0) {
    if (echantillons.length && echantillons.every(e => e.ouvert)) signaler('surface-entierement-ouverte', { surface: S.id });
    continue;
  }
  for (let k = 0, i = debutRun; k < n; k++, i = (i + 1) % n) {
    if (!echantillons[i].ouvert || echantillons[(i - 1 + n) % n].ouvert) continue;
    const run = [];
    for (let j = i; echantillons[j % n].ouvert && run.length < n; j++) run.push(echantillons[j % n]);
    const largeur = run.length * PAS_BORD_PX;
    if (largeur < 4) continue; // contact ponctuel : pas de passage de largeur utile
    // Ouverture large (delta) : un ancrage tous les 60 px au plus, centres sur la portion.
    const nbAncrages = Math.max(1, Math.ceil(largeur / 60));
    for (let a = 0; a < nbAncrages; a++) {
      const point = run[Math.min(run.length - 1, Math.floor((a + 0.5) * run.length / nbAncrages))].dedans;
      const nd = noeud(point, 'portail-mer', { largeurPx: largeur });
      nd.surfaceIds = new Set([S.id]); nd.courseIds.add(S.courseId);
      compteurPortails++;
    }
  }
}
console.log(`${compteurPortails} portails mer detectes`);

// ── Interfaces surface–surface ───────────────────────────────────────────────
// Deux surfaces contigues d'un meme cours, ou de cours lies par une relation OCEAN
// (ex. lac Nicaragua / Colorado), communiquent par leur frontiere commune : ancrages
// tous les 60 px sur la portion partagee, a l'interieur des deux surfaces.
const coursLies = new Set();
for (const rel of grille.fluvialConnections) coursLies.add(`${rel.fromCourseId}|${rel.toCourseId}`).add(`${rel.toCourseId}|${rel.fromCourseId}`);
let compteurInterfaces = 0;
const listeSurfaces = [...surfaces.values()];
for (let i = 0; i < listeSurfaces.length; i++) {
  for (let j = i + 1; j < listeSurfaces.length; j++) {
    const A = listeSurfaces[i]; const B = listeSurfaces[j];
    if (A.courseId !== B.courseId && !coursLies.has(`${A.courseId}|${B.courseId}`)) continue;
    if (!G.polygonesContigus(A.pts, B.pts, TOL_RACCORD_PX)) continue;
    const poly = A.pts.concat([A.pts[0]]);
    const s = G.abscisses(poly);
    const run = [];
    const runs = [];
    for (let abs = 0; abs < s.at(-1); abs += PAS_BORD_PX) {
      const p = G.pointA(poly, s, abs);
      const partage = G.dansPolygone(p, B.pts) || G.distanceBord(p, B.pts) <= TOL_RACCORD_PX;
      if (partage) run.push(p); else if (run.length) { runs.push(run.splice(0)); }
    }
    if (run.length) runs.push(run.splice(0));
    for (const r of runs) {
      const largeur = r.length * PAS_BORD_PX;
      if (largeur < 4) continue;
      const nb = Math.max(1, Math.ceil(largeur / 60));
      for (let a = 0; a < nb; a++) {
        const p = r[Math.min(r.length - 1, Math.floor((a + 0.5) * r.length / nb))];
        const nd = noeud(p, 'interface-surfaces');
        nd.surfaceIds = new Set([A.id, B.id]);
        nd.courseIds.add(A.courseId); nd.courseIds.add(B.courseId);
        compteurInterfaces++;
      }
    }
  }
}
console.log(`${compteurInterfaces} ancrages d'interface surface-surface`);

// Noeuds sans arete : contact calcule sur une portion d'axe ensuite absorbee par une
// surface (la surface assure alors le raccord). Retires de la sortie.
const utilises = new Set(aretes.flatMap(a => [a.de, a.a]));
for (const [cle, n] of noeuds) {
  if (n.type === 'portail-mer' || n.type === 'interface-surfaces') continue;
  if (!utilises.has(n.id)) { informations.push({ type: 'noeud-absorbe-par-surface', noeud: n.id, cours: [...n.courseIds] }); noeuds.delete(cle); }
}

// ── Raccords mer : approches navigables precalculees ────────────────────────
// Pour chaque embouchure et portail mer, trajet navigable vers les noeuds macro OCEAN
// les plus proches, calcule avec le code du pilote (segment direct, sinon approche
// fine). Geometrie seule : le temps de parcours est calcule a l'execution.
const RACCORDS_PAR_OUVERTURE = 4;
const PROLONGEMENT_MAX_PX = 40; // une embouchure dessinee sur le trait de cote peut etre a terre
const grilleMacro = NAV.getGrille();
// Point d'eau ou demarrer une approche : dans le masque et hors terre avec la marge d'approche.
const eauNavigable = p => NAV.pointDansZoneNavigation(p) && Number.isFinite(NAV.coutSegmentApproche(p, p, { x: p.x + 1e6, y: p.y }));
// Point d'eau navigable le plus proche (pas de 2 px) : prolongement du rail jusqu'a la mer.
function eauLaPlusProche(o) {
  let best = null; let bd = Infinity;
  for (let dy = -PROLONGEMENT_MAX_PX; dy <= PROLONGEMENT_MAX_PX; dy += 2) {
    for (let dx = -PROLONGEMENT_MAX_PX; dx <= PROLONGEMENT_MAX_PX; dx += 2) {
      const d = Math.hypot(dx, dy);
      if (d >= bd || d > PROLONGEMENT_MAX_PX) continue;
      const p = { x: o.x + dx, y: o.y + dy };
      if (eauNavigable(p)) { bd = d; best = p; }
    }
  }
  return best;
}
// Surface au format du pilote (pour sa grille fine et sa recherche de chemin).
const surfacePilote = S => {
  const points = S.pts.map(([x, y]) => ({ x, y }));
  const xs = points.map(p => p.x); const ys = points.map(p => p.y);
  return { id: `gen:${S.id}`, courseId: S.courseId, poly: { points },
    bbox: { minX: Math.min(...xs), maxX: Math.max(...xs), minY: Math.min(...ys), maxY: Math.max(...ys) } };
};
// Lacs maritimes : tout noeud de leur bord est une ouverture vers la grille OCEAN du lac.
const surfaceMaritime = sid => CFG.LACS_MARITIMES.includes(surfaces.get(sid)?.courseId);
const ouvertureMer = n => n.type === 'embouchure' || n.type === 'portail-mer'
  || [...(n.surfaceIds || [])].some(surfaceMaritime);
let raccordsTrouves = 0; let ouverturesSansRaccord = 0; let prolongementMax = 0;
for (const n of noeuds.values()) {
  if (!ouvertureMer(n)) continue;
  const o = { x: n.x, y: n.y };
  const depart = eauNavigable(o) ? o : eauLaPlusProche(o);
  n.raccordsMer = [];
  if (depart) {
    const prolongement = Math.hypot(depart.x - o.x, depart.y - o.y);
    const proches = [];
    // Un grand lac peut n'avoir que quelques noeuds macro, loin de certains bords.
    const rayon = n.type === 'embouchure' || n.type === 'portail-mer' ? 260 : 500;
    grilleMacro.nodes.forEach(m => { const d = Math.hypot(m.x - depart.x, m.y - depart.y); if (d <= rayon) proches.push([d, m]); });
    proches.sort((a, b) => a[0] - b[0]);
    // Bord d'un lac maritime : relier aussi les noeuds macro du lac lui-meme, pour qu'un
    // goulet (entree du lac de Maracaibo) raccorde la mer exterieure a la grille du lac.
    const lacs = [...(n.surfaceIds || [])].filter(surfaceMaritime).map(sid => surfaces.get(sid));
    const choisis = proches.slice(0, RACCORDS_PAR_OUVERTURE);
    if (lacs.length) {
      proches.filter(([, m]) => lacs.some(S => G.dansPolygone([m.x, m.y], S.pts)))
        .slice(0, RACCORDS_PAR_OUVERTURE).forEach(c => { if (!choisis.includes(c)) choisis.push(c); });
    }
    for (const [, m] of choisis) {
      let approche = Number.isFinite(NAV.coutSegmentApproche(depart, m, depart)) ? [depart, m]
        : (NAV.routeLocaleFine(depart, m, depart) || NAV.routeFineRegionale(depart, m));
      // Goulet d'un lac maritime trop etroit pour l'approche maritime : trace dans le
      // polygone du lac (l'eau dessinee par Ronan), comme une surface ordinaire.
      if (!approche) {
        for (const L of lacs.filter(S => G.dansPolygone([m.x, m.y], S.pts))) {
          const v = NAV.cheminsDansSurface(surfacePilote(L), { ...depart, key: '__gen' }, [m]).get(m.key);
          if (v) { approche = v.chemin.map(p => ({ x: p.x, y: p.y })); break; }
        }
      }
      if (!approche) continue;
      const chemin = prolongement > 0 ? [o, ...approche] : approche;
      n.raccordsMer.push({ cellule: m.key, prolongementPx: +prolongement.toFixed(1), chemin: chemin.map(p => [+p.x.toFixed(1), +p.y.toFixed(1)]) });
      prolongementMax = Math.max(prolongementMax, prolongement);
    }
  }
  if (n.raccordsMer.length) raccordsTrouves += n.raccordsMer.length;
  else { ouverturesSansRaccord++; signaler('ouverture-sans-raccord-mer', { noeud: n.id, nature: n.type, point: [n.x, n.y], cours: [...n.courseIds] }); }
}
console.log(`${raccordsTrouves} raccords mer precalcules, ${ouverturesSansRaccord} ouvertures sans raccord, prolongement max ${prolongementMax.toFixed(1)} px`);

// ── Connexite : chaque composante doit rejoindre la mer ─────────────────────
// Union des noeuds par aretes, par surface commune et par interfaces surfaciques.
const parent = new Map();
const racine = x => { while (parent.get(x) !== x) { parent.set(x, parent.get(parent.get(x))); x = parent.get(x); } return x; };
const unir = (x, y) => { [x, y].forEach(k => { if (!parent.has(k)) parent.set(k, k); }); parent.set(racine(x), racine(y)); };
for (const n of noeuds.values()) unir(n.id, n.id);
for (const a of aretes) unir(a.de, a.a);
for (const n of noeuds.values()) for (const sid of n.surfaceIds || []) unir(n.id, `S:${sid}`);
for (const c of contacts) {
  if (c.methode !== 'interface-surfaces') continue;
  const sA = (parCours.get(c.relation.fromCourseId)?.surfaces || []); const sB = (parCours.get(c.relation.toCourseId)?.surfaces || []);
  sA.forEach(p => sB.forEach(q => { if (G.polygonesContigus(p.pts, q.pts, TOL_RACCORD_PX)) unir(`S:${p.id}`, `S:${q.id}`); }));
}
// Surfaces d'un meme cours : contigues ou non, elles appartiennent au meme cours (relie par ses axes).
const composantes = new Map();
for (const k of parent.keys()) {
  const r = racine(k);
  if (!composantes.has(r)) composantes.set(r, { noeuds: [], surfaces: [] });
  if (k.startsWith('S:')) composantes.get(r).surfaces.push(k.slice(2));
  else composantes.get(r).noeuds.push(k);
}
const parId = new Map([...noeuds.values()].map(n => [n.id, n]));
const coursMer = id => cours[id]?.terminalPolicy?.type === 'sea';
let composantesIsolees = 0;
for (const c of composantes.values()) {
  const mer = c.noeuds.some(id => ouvertureMer(parId.get(id)));
  if (!mer && c.surfaces.some(sid => coursMer(surfaces.get(sid).courseId))) {
    signaler('surface-maritime-sans-portail', { surfaces: c.surfaces });
  }
  if (!mer) {
    composantesIsolees++;
    const coursConcernes = [...new Set(c.noeuds.flatMap(id => [...parId.get(id).courseIds]))];
    signaler('composante-sans-acces-mer', { cours: coursConcernes, noeuds: c.noeuds.length, surfaces: c.surfaces });
  }
}
console.log(`${composantes.size} composantes connexes, ${composantesIsolees} sans acces a la mer`);

// ── Sorties ──────────────────────────────────────────────────────────────────
const listeNoeuds = [...noeuds.values()].map(n => ({
  ...n, courseIds: [...n.courseIds], ...(n.surfaceIds ? { surfaceIds: [...n.surfaceIds] } : {}),
}));
const parType = listeNoeuds.reduce((m, n) => ((m[n.type] = (m[n.type] || 0) + 1), m), {});
const anomaliesParType = anomalies.reduce((m, a) => ((m[a.type] = (m[a.type] || 0) + 1), m), {});
const donnees = {
  version: 1,
  genereLe: new Date().toISOString(),
  sources: { svgSha256: svgSha, svg: path.basename(CFG.SVG_PRINCIPAL), schemaFluvialOcean: grille.fluvialSchemaVersion },
  exclusions: CFG.EXCLUSIONS,
  noeuds: listeNoeuds,
  aretes,
  surfaces: [...surfaces.values()].map(S => ({ id: S.id, courseId: S.courseId, ...(surfaceMaritime(S.id) ? { maritime: true } : {}), points: S.pts.map(p => [+p[0].toFixed(1), +p[1].toFixed(1)]) })),
};
console.log(`${axes.size} axes, ${surfaces.size} surfaces -> ${aretes.length} aretes, ${listeNoeuds.length} noeuds ${JSON.stringify(parType)}`);
console.log(`${contacts.length} relations traitees ; anomalies : ${JSON.stringify(anomaliesParType)}`);
fs.mkdirSync(CFG.DOSSIER_RAPPORT, { recursive: true });
fs.writeFileSync(path.join(CFG.DOSSIER_RAPPORT, 'rapport-rails.json'), JSON.stringify({
  genereLe: donnees.genereLe, sources: donnees.sources, noeudsParType: parType, anomaliesParType, anomalies, informations,
  contacts: contacts.map(c => ({ relation: c.relation, methode: c.choisi?.methode || c.methode, ecartPx: c.choisi ? +c.choisi.ecart.toFixed(4) : null, point: c.choisi?.point?.map(v => +v.toFixed(2)) })),
}, null, 1) + '\n');
if (ecrire) {
  const entete = '// fleuves-rails.js - DERIVE, ne pas editer a la main.\n'
    + '// Genere par tools/fluvial-rails/generer-rails.js depuis le SVG de reference fluviale\n'
    + '// (geometrie) et OCEAN_HEX_GRID (topologie). Rails de guidage du pilote automatique.\n';
  fs.writeFileSync(CFG.SORTIE_JS, `${entete}const FLEUVES_RAILS = ${JSON.stringify(donnees)};\n`);
  console.log(`Ecrit : ${path.relative(CFG.RACINE, CFG.SORTIE_JS)} (${(fs.statSync(CFG.SORTIE_JS).size / 1024).toFixed(0)} Ko)`);
}
module.exports = { donnees, anomalies };
