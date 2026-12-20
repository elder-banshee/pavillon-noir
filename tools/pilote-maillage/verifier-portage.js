// Vérifie le portage du moteur à maillage dans le site : rejoue le corpus de l'étape 4
// (135 cas, recherche rapide) avec le code du dépôt et compare aux résultats figés
// (Prompts/Pilote-Etape-4/comparaison.json).
// Deux chemins :
//  - moteur direct (PiloteMaillage.routeIntegree / route) : tous les types sauf les
//    marges (maillages de test 1/2/4 px, non embarqués dans le site) ;
//  - pilote du site (NavigationJaillot.calculerRoute, moteur 'maillage') : les routes
//    historiques, pour contrôler le branchement (durée, distance, erreurs).
//   node tools/pilote-maillage/verifier-portage.js [dossierPrompts]
'use strict';
const fs = require('fs');
const path = require('path');
const { creerPilote, definirConditions, globale, RACINE } = require('../pilote-corpus/harness');

const PROMPTS = path.resolve(process.argv[2] || path.join(RACINE, '..', 'Prompts'));
const reference = JSON.parse(fs.readFileSync(path.join(PROMPTS, 'Pilote-Etape-4', 'comparaison.json'), 'utf8'));
const nav = creerPilote({ niveau: 5, internes: ['modificateurActif', 'vitesseNavireMoyenneNoeuds',
  'vitesseNavireAllureNoeuds', 'allureDepuisAngleVent', 'segmentTraverseHautFond', 'segmentRestrictionInterdite',
  'pointDansHautFond', 'viderCachesMesure', 'getReseauMaillage', 'physiqueMaillage'] });
const I = globalThis.window.NavigationJaillotInternes;
const P = globalThis.window.PiloteMaillage;
const TOL_H = 1e-6, TOL_NM = 1e-6;

function conditions(profil) {
  definirConditions({ niveau: profil === 'complet' ? 5 : 0 });
  I.viderCachesMesure(false);
}
function direct(cas) {
  const reseau = I.getReseauMaillage(); const phys = I.physiqueMaillage();
  const [a, b] = cas.points;
  // Poches : recherche intégrée sans traitement de port (comme le banc de l'étape 4).
  if (cas.type === 'poche') return P.routeIntegree(reseau, phys, a, b, false, 1.65);
  if (cas.type === 'etapes') {
    let commun = null;
    for (let i = 0; i < cas.points.length; i++) {
      const ici = P.bassinsDuPoint(reseau, cas.points[i]);
      if (!ici.size) return { statut: 'ancrage_hors_reseau' };
      commun = commun === null ? ici : new Set([...commun].filter(g => ici.has(g)));
      if (!commun.size) return { statut: 'bassins_distincts' };
    }
    let heures = 0, distanceNm = 0;
    for (let i = 1; i < cas.points.length; i++) {
      const r = P.routeIntegree(reseau, phys, cas.points[i - 1], cas.points[i], true, 1.65);
      if (r.statut !== 'route') return { statut: r.statut };
      heures += r.heures; distanceNm += r.distanceNm;
    }
    return { statut: 'route', heures, distanceNm };
  }
  return P.routeIntegree(reseau, phys, a, b, true, 1.65);
}
function identique(r, e) {
  if (r.statut !== e.statut) return false;
  if (r.statut !== 'route') return true;
  return Math.abs(r.heures - e.heures) <= TOL_H && Math.abs(r.distanceNm - e.distanceNm) <= TOL_NM;
}

const bilan = { direct: { ok: 0, ecarts: [] }, site: { ok: 0, ecarts: [] }, ignores: 0 };
let chrono = 0, n = 0;
for (const cas of reference.resultats) {
  if (cas.type === 'marge') { bilan.ignores++; continue; }
  conditions(cas.profil);
  const t = performance.now();
  const r = direct(cas);
  chrono += performance.now() - t; n++;
  const e = cas.experimental;
  if (identique(r, e)) bilan.direct.ok++;
  else bilan.direct.ecarts.push(`${cas.type} ${cas.id} ${cas.profil} : ${r.statut} ${r.heures} / attendu ${e.statut} ${e.heures}`);
}
nav.setMoteurPilote('maillage');
for (const cas of reference.resultats.filter(c => c.type === 'historique')) {
  conditions(cas.profil);
  const [a, b] = cas.points;
  const e = cas.experimental;
  let r;
  try {
    const route = nav.calculerRoute(a, b);
    r = { statut: 'route', heures: nav.dureeRouteHeures(route), distanceNm: nav.distanceRouteNm(route), points: route };
  } catch (err) { r = { statut: 'echec', message: err.message }; }
  const attendu = e.statut === 'route' ? 'route' : 'echec';
  const ok = r.statut === attendu && (attendu !== 'route'
    || (Math.abs(r.heures - e.heures) <= TOL_H && Math.abs(r.distanceNm - e.distanceNm) <= TOL_NM
      && r.points[0].x === a.x && r.points[0].y === a.y));
  if (ok) bilan.site.ok++;
  else bilan.site.ecarts.push(`${cas.id} ${cas.profil} : ${r.statut} ${r.heures ?? r.message} / attendu ${e.statut} ${e.heures}`);
}
console.log(`Moteur direct : ${bilan.direct.ok} / ${bilan.direct.ok + bilan.direct.ecarts.length} identiques (marges ignorees : ${bilan.ignores}), ${(chrono / n).toFixed(0)} ms en moyenne`);
bilan.direct.ecarts.forEach(e => console.log('  ECART', e));
console.log(`Pilote du site (moteur maillage) : ${bilan.site.ok} / ${bilan.site.ok + bilan.site.ecarts.length} routes historiques identiques`);
bilan.site.ecarts.forEach(e => console.log('  ECART', e));
process.exit(bilan.direct.ecarts.length || bilan.site.ecarts.length ? 1 : 0);
