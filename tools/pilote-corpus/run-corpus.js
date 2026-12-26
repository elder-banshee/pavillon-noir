#!/usr/bin/env node
// Rejoue le corpus de routes temoins du pilote automatique hors navigateur.
//
//   node tools/pilote-corpus/run-corpus.js [--label nom] [--profil complet|geometrie]
//        [--route HM-01,FL-03] [--compare resultats/fichier.json]
//
// Chaque route est mesuree deux fois : a froid (caches et grille reconstruits)
// puis a chaud (caches conserves). Les resultats de routage doivent etre identiques ;
// seuls les temps de calcul different. Ecrit resultats/<date>-<label>.json.
'use strict';
const fs = require('fs');
const path = require('path');
const { creerPilote, definirConditions, globale } = require('./harness');

const args = process.argv.slice(2);
const opt = (nom, defaut) => {
  const i = args.indexOf(`--${nom}`);
  return i >= 0 && args[i + 1] ? args[i + 1] : defaut;
};
const label = opt('label', 'mesure');
const profilsDemandes = opt('profil', 'complet,geometrie').split(',');
const filtreRoutes = opt('route', null)?.split(',') || null;
const fichierComparaison = opt('compare', null);

const corpus = JSON.parse(fs.readFileSync(path.join(__dirname, 'corpus.json'), 'utf8'));
const nav = creerPilote({ niveau: 5 });

function controleSegments(route) {
  // Segments que le controle de navigabilite standard refuse (indicateur, pas un verdict).
  // Les segments fluviaux (rail ou surface, point d'arrivee portant coursFluvial) sont
  // exclus : le rail prime sur le masque par decision du 19/12/2026.
  let refuses = 0;
  for (let i = 0; i < route.length - 1; i++) {
    if (route[i + 1].coursFluvial) continue;
    if (!nav.segmentNavigable(route[i], route[i + 1], { margePx: 0, ignorerDepartDansTerre: i === 0 })) refuses++;
  }
  return refuses;
}

// Point de route d'un lieu, meme s'il n'est pas propose comme port dans le calculateur
// (meme regle que pointRoutePort : la rade si elle existe, sinon les coordonnees).
const VILLES = globale('VILLES');
// Lieu de VILLES, ou point [x, y] de la carte.
function pointLieu(id) {
  if (Array.isArray(id)) return { x: id[0], y: id[1] };
  const v = VILLES.find(l => l.id === id);
  if (!v) throw new Error(`Lieu inconnu dans VILLES : ${id}`);
  const c = Array.isArray(v.rade) && v.rade.length >= 2 ? v.rade : v.coords;
  return { x: c[0], y: c[1] };
}

function arrondi(v, n = 2) {
  return Number.isFinite(v) ? Math.round(v * 10 ** n) / 10 ** n : v;
}

const resultats = [];
for (const nomProfil of profilsDemandes) {
  const profil = corpus.profils[nomProfil];
  if (!profil) throw new Error(`Profil inconnu : ${nomProfil}`);
  definirConditions({ niveau: profil.niveau });
  for (const r of corpus.routes) {
    if (filtreRoutes && !filtreRoutes.includes(r.id)) continue;
    const a = pointLieu(r.depart);
    const b = pointLieu(r.arrivee);
    const froid = nav.mesurerRoute(a, b, { viderCaches: true, reconstruireGrille: true });
    const chaud = nav.mesurerRoute(a, b, { viderCaches: false });
    const route = froid.route || [];
    const ligne = {
      id: r.id, profil: nomProfil, categorie: r.categorie, attendu: r.attendu,
      depart: r.depart, arrivee: r.arrivee,
      succes: froid.succes, erreur: froid.erreur,
      distanceNm: arrondi(froid.distanceNm), dureeHeures: arrondi(froid.dureeNavigationHeures),
      pointsRoute: froid.pointsRoute, iterations: froid.iterationsMacro, moteur: froid.moteur,
      froidMs: Math.round(froid.dureeTotaleMs),
      chaudMs: Math.round(chaud.dureeTotaleMs),
      deterministe: froid.succes === chaud.succes && arrondi(froid.distanceNm, 4) === arrondi(chaud.distanceNm, 4),
      segmentsRefuses: froid.succes ? controleSegments(route) : null,
      longueurFluvialeNm: arrondi(route.reduce((t, p, k) => (k && p.coursFluvial ? t + nav.distanceNm(route[k - 1], p) : t), 0)),
      route: route.map(p => (p.coursFluvial ? [arrondi(p.x, 1), arrondi(p.y, 1), p.coursFluvial] : [arrondi(p.x, 1), arrondi(p.y, 1)])),
    };
    ligne.conforme = r.attendu === 'a-confirmer' ? null : (r.attendu === 'possible') === ligne.succes;
    resultats.push(ligne);
    const statut = ligne.succes ? `${ligne.distanceNm} nm  ${ligne.dureeHeures} h` : `ECHEC ${ligne.erreur}`;
    const marque = ligne.conforme === false ? '  <<< NON CONFORME' : '';
    console.log(`${nomProfil.padEnd(9)} ${r.id}  ${statut}  [${ligne.froidMs}/${ligne.chaudMs} ms]${ligne.segmentsRefuses ? `  segments refuses: ${ligne.segmentsRefuses}` : ''}${marque}`);
  }
}

const navire = globale('CARTE_NAVIRE');
const sortie = {
  label,
  date: new Date().toISOString(),
  conditions: {
    profils: Object.fromEntries(profilsDemandes.map(p => [p, corpus.profils[p]])),
    navire: { id: navire?.navireId, nom: navire?.nom, navigation: navire?.navigation },
    saison: globale('CARTE_SAISON'),
    node: process.version,
  },
  resultats,
};
const dossier = path.join(__dirname, 'resultats');
fs.mkdirSync(dossier, { recursive: true });
const fichier = path.join(dossier, `${sortie.date.slice(0, 10)}-${label}.json`);
fs.writeFileSync(fichier, JSON.stringify(sortie, null, 1) + '\n');
console.log(`\nResultats : ${path.relative(process.cwd(), fichier)}`);

if (fichierComparaison) {
  const ref = JSON.parse(fs.readFileSync(path.resolve(fichierComparaison), 'utf8'));
  const index = new Map(ref.resultats.map(l => [`${l.profil}/${l.id}`, l]));
  let ecarts = 0;
  for (const l of resultats) {
    const a = index.get(`${l.profil}/${l.id}`);
    if (!a) continue;
    const diff = [];
    if (a.succes !== l.succes) diff.push(`succes ${a.succes}->${l.succes}`);
    if (a.distanceNm !== l.distanceNm) diff.push(`distance ${a.distanceNm}->${l.distanceNm}`);
    if (a.dureeHeures !== l.dureeHeures) diff.push(`duree ${a.dureeHeures}->${l.dureeHeures}`);
    if (diff.length) { ecarts++; console.log(`ECART ${l.profil}/${l.id} : ${diff.join(', ')}`); }
  }
  console.log(`Comparaison avec ${ref.label} : ${ecarts} route(s) differente(s).`);
}
