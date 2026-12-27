// pilote-worker.js - Calcul des routes du pilote automatique hors du fil principal.
// Le worker charge les mêmes scripts que la carte (données, moteur à maillage et
// navigation-jaillot.js, avec un document minimal) : la recherche s'exécute avec
// exactement le code du site, sans bloquer l'interface. Les conditions de calcul
// (mode MJ, niveau Nav, tirant d'eau de test, navire et son état) sont transmises à chaque demande.
// Messages reçus  : { id, type: 'route', depart, arrivee, conditions }
//                   { id, type: 'bassins', points, conditions }
//                   { id, type: 'prechauffer', conditions }
// Messages émis   : { id, ok: true, resultat } ou { id, ok: false, message }
'use strict';

self.window = self;
self.document = {
  addEventListener() {}, getElementById() { return null; }, querySelector() { return null; },
  querySelectorAll() { return []; },
  createElement() { return { style: {}, classList: { add() {}, remove() {} }, getContext() { return null; } }; },
};

importScripts(
  'zones-data.js', 'carte-data.js', 'villes-data.js', 'ships-data.js', 'recherche-commune.js',
  'ocean-hex-grid.js', 'fleuves-acces.js', 'fleuves-rails.js', 'pilote-maillage-data.js', 'pilote-maillage.js',
  'passes-data.js', 'navigation-jaillot.js'
);

const NAV = self.NavigationJaillot;
let conditionsCourantes = null;

// Variables lues par navigation-jaillot.js (définies par carte.js sur la page).
function appliquerConditions(c = {}) {
  const cle = JSON.stringify(c);
  if (cle === conditionsCourantes) return;
  self.modeMJ = !!c.modeMJ;
  self.niveauNavigation = Number(c.niveauNavigation) || 0;
  self.testNiveauNavActif = !!c.testNiveauNavActif;
  self.tirantEauTest = Number(c.tirantEauTest) || 0;
  self.saisonVents = c.saisonVents || null;
  self.routeCotiere = !!c.routeCotiere;
  if (c.navireId && typeof CARTE_NAVIRE !== 'undefined') CARTE_NAVIRE.navireId = c.navireId;
  if (c.etatNavire) NAV.setEtatNavire(c.etatNavire);
  if (typeof self.invaliderCacheHautsFonds === 'function') self.invaliderCacheHautsFonds();
  conditionsCourantes = cle;
}

self.addEventListener('message', (evenement) => {
  const { id, type, conditions } = evenement.data || {};
  try {
    appliquerConditions(conditions);
    let resultat = null;
    if (type === 'route') {
      const route = NAV.calculerRoute(evenement.data.depart, evenement.data.arrivee);
      resultat = {
        points: route.map(p => ({ ...p })),
        distanceNm: NAV.distanceRouteNm(route),
        heures: route.dureeHeuresMoteur, // sans le bonus de niveau 5, appliqué à l'affichage
        detail: route.detailMoteur || null,
      };
    } else if (type === 'bassins') {
      resultat = NAV.premierPointHorsBassin(evenement.data.points);
    } else if (type === 'prechauffer') {
      NAV.bassinsDuPoint({ x: 4600, y: 1800 }); // construit l'index du maillage
      resultat = true;
    } else {
      throw new Error(`Demande inconnue : ${type}`);
    }
    self.postMessage({ id, ok: true, resultat });
  } catch (err) {
    self.postMessage({ id, ok: false, message: err?.message || String(err) });
  }
});
