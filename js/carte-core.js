// ═══════════════════════════════════════════════════════════
// CARTE-CORE — Socle commun desktop / mobile
// Fonctions indépendantes du support : génération d'icônes SVG,
// couleurs d'overlay, normalisation de zones, labels/z-index.
// Chargé avant carte.js et carte-mobile.js (aucun des deux ne
// redéfinit ces fonctions). Ne contient aucune logique
// d'interaction UI (panneaux, sheets, gestes tactiles) : cette
// couche reste spécifique à chaque fichier plateforme.
//
// Fusionné en session 73, à partir de l'analyse Cowork
// (audit-pavillon-noir-09-07-2026.md, Tâche F) : 18 fonctions
// identiques + 6 quasi-identiques (divergences cosmétiques
// vérifiées une à une avant fusion). Les fonctions qui
// divergent réellement (initCarte, renderZones, renderVilles,
// majTailleIconesVilles, fermerPopup, normaliser) restent dans
// carte.js / carte-mobile.js : elles portent la vraie
// différence d'UX desktop/mobile, pas une duplication
// accidentelle.
// ═══════════════════════════════════════════════════════════

// ─── Fonctions identiques (fusion directe, aucune divergence) ──

function normaliserContourZone(contour) {
  if (Array.isArray(contour)) return { points: contour, fit: true };
  if (contour && Array.isArray(contour.points)) {
    return { points: contour.points, fit: contour.fit !== false };
  }
  return null;
}

function contoursZonePour(juridiction) {
  const source = ZONES_DATA[juridiction.id];
  return source
    ? source.map(normaliserContourZone).filter(c => c && c.points.length >= 3)
    : null;
}

function contoursPourFit(contours) {
  const fit = contours.filter(c => c.fit !== false);
  return fit.length ? fit : contours;
}

function pixelToLatLng(x, y) {
  return L.latLng(CARTE_IMAGE.height - y, x);
}

function weightPourZoom(weightBase, zoom) {
  const zoomMin = carte.getMinZoom();
  return Math.max(0.2, weightBase * Math.pow(ZOOM_FACTEUR, zoom - zoomMin));
}

function rendreChamp(valeur, annee) {
  if (!valeur) return '';
  if (typeof valeur === 'string') return valeur;
  if (Array.isArray(valeur)) {
    const bloc = valeur
      .filter(b => annee >= (b.de ?? 0) && (b.a == null || annee < b.a))
      .sort((a, b) => (b.de ?? 0) - (a.de ?? 0))[0];
    return bloc ? bloc.texte : '';
  }
  return '';
}

function rendreContexte(contexte, annee) {
  if (!contexte) return '';
  if (typeof contexte === 'string') return contexte;
  return contexte
    .filter(b => annee >= (b.de ?? 0) && (b.a == null || annee < b.a))
    .map(b => b.texte)
    .filter(Boolean)
    .join('<br><br>');
}

function resoudreStatutAutochtone(demo, annee) {
  if (!demo || demo.statut_autochtone === null) return null;
  const s = demo.statut_autochtone;
  if (typeof s === 'object') return annee >= 1718 ? s.depuis1718 : s.avant1718;
  return s;
}

function couleurAutochtone(zoneId, annee) {
  const demo = (typeof ZONES_DEMO !== 'undefined') ? ZONES_DEMO[zoneId] : null;
  const statut = resoudreStatutAutochtone(demo, annee);
  if (!statut) return null;
  return AUTOCHTONES_COULEURS[statut] || null;
}

function pinSVG() {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32">
    <path d="M16 2C10.477 2 6 6.477 6 12c0 7 10 18 10 18S26 19 26 12c0-5.523-4.477-10-10-10z"
      fill="#c8973a" stroke="#0e0c09" stroke-width="1.5"/>
    <circle cx="16" cy="12" r="4" fill="#0e0c09"/>
  </svg>`;
}

// Navire des PJ : un pavillon noir à tête de mort, le même dessin à toutes les tailles. Le pied
// de la hampe marque la position du navire.
function navireSVG(taille) {
  const drapeau = 'M8.5 4.2C13 1.6 17 2.4 21 4.4S29 6.6 33.5 4.2V20.2C29 22.6 25 22.2 21 20.2S13 17.6 8.5 20.2Z';
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 36 36" width="${taille}" height="${taille}">
    <g stroke-linecap="round" stroke-linejoin="round">
      <path d="${drapeau}M7.5 33.5V3" fill="none" stroke="#f2e8d5" stroke-width="4.4"/>
      <path d="M7.5 33.5V3" stroke="#5a3a1c" stroke-width="2.4"/>
      <path d="${drapeau}" fill="#0e0c09" stroke="#0e0c09"/>
    </g>
    <g transform="translate(21 12.3) scale(.56) translate(-18 -17)">
      <path fill="#f2e8d5" d="M18 6.2C11.6 6.2 7.6 10.4 7.6 15.9c0 3.1 1.2 5.3 3.2 6.8.6.5.9 1 .9 1.8v1.6c0 1 .7 1.7 1.7 1.7h9.2c1 0 1.7-.7 1.7-1.7v-1.6c0-.8.3-1.3.9-1.8 2-1.5 3.2-3.7 3.2-6.8 0-5.5-4-9.7-10.4-9.7z"/>
      <g fill="#0e0c09">
        <ellipse cx="13.4" cy="16.6" rx="3.1" ry="3.3"/>
        <ellipse cx="22.6" cy="16.6" rx="3.1" ry="3.3"/>
        <path d="M18 19.4l1.9 3.6h-3.8z"/>
      </g>
    </g>
  </svg>`;
}

// Pied de la hampe, dans le dessin de 36 × 36.
function ancrageNavire(taille) {
  return [taille * 7.5 / 36, taille * 33.5 / 36];
}

// Bulle au-dessus du milieu du drapeau, comptée depuis le pied de la hampe.
function decalageBulleNavire(taille) {
  return [taille * 13.5 / 36, -taille * 31 / 36];
}

// Le navire des PJ reste affiché quand les scénarios sont masqués : c'est la position du groupe
// et le départ proposé par le Pilote.
function pinsAffiches(scenariosVisibles) {
  return CARTE_PINS.filter(pin => scenariosVisibles || pin.type === 'navire');
}

function pinCarteSVG(pin) {
  return pin?.type === 'navire' ? navireSVG(tailleIconeNavire()) : pinSVG();
}

function tailleIconeVille() {
  const zoom = carte.getZoom();
  if (zoom >= 1) return 60;
  if (zoom >= -1) return 36;
  return 24;
}

function tailleIconeNavire() {
  const zoom = carte.getZoom();
  if (zoom >= 1) return 60;
  if (zoom >= -1) return 46;
  return 36;
}

function zIndexMarqueurVille(ville) {
  const type = ville.type || 'ville';
  const rang = ville.rang ?? '1';
  if (rang === '3') return 100;
  if (type === 'site_geo' || type === 'site_hist') return 200;
  if (rang === '2') return 300;
  return 400;
}

function zIndexMarqueurPin(pin) {
  return pin?.type === 'navire' ? 600 : 500;
}

function _infoMarqueurVille(villeId) {
  const marker = markersVilles[villeId];
  const ville = VILLES.find(v => v.id === villeId);
  if (!marker || !ville) return null;
  const estPirate = (Array.isArray(ville.capitale)
    ? rendreChamp(ville.capitale, anneeActive)
    : ville.capitale) === 'pirate';
  return { marker, ville, estPirate, taille: tailleIconeVille() };
}

function setIconeVilleActive(villeId, actif) {
  const info = _infoMarqueurVille(villeId);
  if (!info) return;
  const { marker, ville, estPirate, taille } = info;
  const estRang3 = (ville.rang ?? '1') === '3';
  marker.setIcon(L.divIcon({
    html: villeSVG(ville.type || 'ville', taille, estPirate, false, actif, estRang3),
    className: 'carte-ville',
    iconSize: [taille, taille],
    iconAnchor: [taille / 2, taille / 2],
  }));
}

// ─── Fonctions harmonisées (divergences mineures résolues) ─────

function lireTranslate3d(el) {
  // Extrait le translate3d Leaflet de style.transform
  if (!el) return 'translate3d(0px,0px,0px)';
  const m = el.style.transform.match(/translate3d\([^)]+\)/);
  return m ? m[0] : 'translate3d(0px,0px,0px)';
}

function couleurDensite(zoneId) {
  const demo = (typeof ZONES_DEMO !== 'undefined') ? ZONES_DEMO[zoneId] : null;
  if (!demo || demo.superficie === 0 || demo.population === 0) return null;
  const score = demo.population / demo.superficie;
  for (let i = 0; i < DENSITE_PALIERS.length; i++) {
    if (score <= DENSITE_PALIERS[i].max) {
      return paliersMasquesDensite.has(i) ? null : DENSITE_PALIERS[i].couleur;
    }
  }
  const last = DENSITE_PALIERS.length - 1;
  return paliersMasquesDensite.has(last) ? null : DENSITE_PALIERS[last].couleur;
}

function couleurEsclavage(zoneId) {
  const demo = (typeof ZONES_DEMO !== 'undefined') ? ZONES_DEMO[zoneId] : null;
  if (!demo || demo.population === 0) return null;
  const totalAsservis = demo.esclaves + demo.indiens_asservis;
  if (totalAsservis === 0) return null;
  const ratio = totalAsservis / demo.population;
  const useRa = demo.esclaves >= demo.indiens_asservis;
  for (let i = 0; i < ESCLAVAGE_PALIERS.length; i++) {
    if (ratio <= ESCLAVAGE_PALIERS[i].max) {
      return paliersMasquesEsclavage.has(i) ? null : (useRa ? ESCLAVAGE_PALIERS[i].ra : ESCLAVAGE_PALIERS[i].fm);
    }
  }
  const last = ESCLAVAGE_PALIERS.length - 1;
  return paliersMasquesEsclavage.has(last) ? null : (useRa ? ESCLAVAGE_PALIERS[last].ra : ESCLAVAGE_PALIERS[last].fm);
}

function calculerAnneeMax() {
  let max = CARTE_ANNEE_REFERENCE;
  function scanBlocs(val) {
    if (!val || typeof val !== 'object') return;
    if (Array.isArray(val)) {
      val.forEach(b => {
        if (b.a && b.a > max) max = b.a;
      });
    }
  }
  JURIDICTIONS.forEach(j => {
    scanBlocs(j.contexte);
    scanBlocs(j.capitale);
    scanBlocs(j.population_approx);
    scanBlocs(j.economie);
  });
  return max;
}

function labelVille(ville) {
  if (ville.label) return ville.label;
  const SEUIL_PETIT_TERRITOIRE = 25000;
  const demo = (typeof ZONES_DEMO !== 'undefined') ? ZONES_DEMO[ville.territoire] : null;
  if (demo && demo.superficie < SEUIL_PETIT_TERRITOIRE) {
    const j = JURIDICTIONS.find(j => j.id === ville.territoire);
    const nomTerritoire = j ? (j.label || j.nom) : null;
    if (nomTerritoire) return `${ville.nom} (${nomTerritoire})`;
  }
  return ville.nom;
}

function villeSVG(type, taille = 24, estPirate = false, estIsole = false, estActive = false, estRang3 = false) {
  const estSite = (type === 'site_geo' || type === 'site_hist');
  const fond = estIsole ? 'rgba(0,0,0,0)'
    : estActive ? (estPirate ? '#3a3a3a' : (estSite ? '#c7edfd' : (estRang3 ? '#c45a5a' : '#9aae9a')))
      : estPirate ? '#0e0c09'
        : estSite ? '#a8d4e8'
          : estRang3 ? '#a03a3a'
            : '#7a8c7a';

  const couleurTrait = estIsole ? '#c8973a'
    : estPirate ? '#f2e8d5'
      : '#0e0c09';

  let symbole = '';

  if (type === 'port') {
    symbole = `
      <circle cx="16" cy="9" r="2" fill="none" stroke="${couleurTrait}" stroke-width="1.5"/>
      <line x1="16" y1="11" x2="16" y2="23" stroke="${couleurTrait}" stroke-width="1.5" stroke-linecap="round"/>
      <line x1="13" y1="14" x2="19" y2="14" stroke="${couleurTrait}" stroke-width="1.5" stroke-linecap="round"/>
      <path d="M10 19 C10 23 13 23 16 23" fill="none" stroke="${couleurTrait}" stroke-width="1.5" stroke-linecap="round"/>
      <path d="M22 19 C22 23 19 23 16 23" fill="none" stroke="${couleurTrait}" stroke-width="1.5" stroke-linecap="round"/>`;
  } else if (type === 'fort') {
    const couleurCroix = estIsole ? '#c8973a' : '#e8ede8';
    symbole = `
      <rect x="9" y="9" width="14" height="14" rx="1"
        fill="${estIsole ? 'none' : '#0e0c09'}" stroke="${estIsole ? '#c8973a' : couleurTrait}" stroke-width="1.2"/>
      <line x1="12" y1="12" x2="20" y2="20" stroke="${couleurCroix}" stroke-width="3" stroke-linecap="round"/>
      <line x1="20" y1="12" x2="12" y2="20" stroke="${couleurCroix}" stroke-width="3" stroke-linecap="round"/>`;
  } else if (type === 'site_geo') {
    const couleurNeige = estIsole ? '#c8973a' : '#ffffff';
    symbole = `
      <g transform="translate(4.85,9.12) scale(0.18)">
        <path d="M87.22,20.9l-11,16.52L51.87,.9.93,77.3H124.82Z" fill="${estIsole ? 'none' : couleurTrait}" stroke="${couleurTrait}" stroke-width="${estIsole ? '8' : '1.2'}"/>
      </g>
      <g transform="translate(4.85,9.12) scale(0.18)">
        <polygon points="38.44 20.9 65.14 20.9 51.74 0.9 38.44 20.9" fill="${estIsole ? couleurTrait : couleurNeige}" stroke="${couleurTrait}" stroke-width="${estIsole ? '0' : '1.2'}"/>
      </g>`;
  } else if (type === 'site_hist') {
    symbole = `
      <g transform="translate(4.85,8.54) scale(0.19)">
        <path d="M115.12,69.85a1,1,0,0,0-1-.75H72.45l1.15,9.43h43.8Z" fill="${couleurTrait}"/>
        <path d="M2.27,69.85,0,78.53H43.8L45,69.1H3.25A1,1,0,0,0,2.27,69.85Z" fill="${couleurTrait}"/>
        <path d="M107.48,65.57,105.2,56.9a1,1,0,0,0-1-.75H70.87L72,65.58h35.46Z" fill="${couleurTrait}"/>
        <path d="M12.2,56.9,9.93,65.58H45.5l1.24-9.43H13.17A1,1,0,0,0,12.2,56.9Z" fill="${couleurTrait}"/>
        <path d="M97.55,52.62,95.27,44a1,1,0,0,0-1-.75h-25l1.14,9.43H97.55Z" fill="${couleurTrait}"/>
        <path d="M23.1,43.2a1,1,0,0,0-1,.75l-2.28,8.68H47.2l1.24-9.43Z" fill="${couleurTrait}"/>
        <path d="M68.87,39.68H87.62L85.35,31a1,1,0,0,0-1-.74H67.72Z" fill="${couleurTrait}"/>
        <path d="M50.14,30.25H33a1,1,0,0,0-1,.75l-2.27,8.68H48.9Z" fill="${couleurTrait}"/>
        <path d="M67.29,26.72H77.7L75.42,18a1,1,0,0,0-1-.75H66.14Z" fill="${couleurTrait}"/>
        <path d="M51.84,17.29H43A1,1,0,0,0,42,18L39.7,26.72H50.6Z" fill="${couleurTrait}"/>
        <polygon points="55.87,17.3 47.84,78.53 69.57,78.53 62.11,17.3 55.87,17.3" fill="${couleurTrait}"/>
        <path d="M44.7,4h2V14.24a1,1,0,0,0,1,1h7a0,0,0,0,0,0,0V10.3a4.14,4.14,0,0,1,3.65-4.19,4,4,0,0,1,4.35,4v5.1a0,0,0,0,0,0,0h7a1,1,0,0,0,1-1V4h2a1,1,0,0,0,1-1V1a1,1,0,0,0-1-1h-28a1,1,0,0,0-1,1V3A1,1,0,0,0,44.7,4Z" fill="${couleurTrait}"/>
      </g>`;
  } else {
    symbole = `
      <path d="M10 16 L16 10 L22 16" fill="none" stroke="${couleurTrait}" stroke-width="1.5" stroke-linejoin="round"/>
      <rect x="12" y="16" width="8" height="7" rx="0.5" fill="none" stroke="${couleurTrait}" stroke-width="1.5"/>
      <rect x="15" y="19" width="2.5" height="4" rx="0.3" fill="${couleurTrait}"/>`;
  }

  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="${taille}" height="${taille}">
    <rect x="3" y="3" width="26" height="26" rx="5"
      fill="${fond}" stroke="${couleurTrait}" stroke-width="1.5"/>
    ${symbole}
  </svg>`;
}

// ═══════════════════════════════════════════════════════════
// NIVEAU DE NAVIGATION — commun desktop / mobile
// ═══════════════════════════════════════════════════════════
// 0 = aucune compétence ; 1–5 = niveaux progressifs du livre de règles.
// Le mot de passe d'un joueur fixe son niveau, mémorisé sur l'appareil. Le mode MJ ne
// touche pas au niveau mémorisé.
let niveauNavigation = 0;
let testNiveauNavActif = false; // true quand le MJ simule un niveau Nav réduit
let tirantEauTest = 0;          // 0 = non actif ; sinon tirant d'eau (m) simulé en mode test MJ
window.niveauNavigation = niveauNavigation;
window.testNiveauNavActif = testNiveauNavActif;
window.tirantEauTest = tirantEauTest;
const CLE_NIVEAU_NAVIGATION = 'pn-niveau-navigation';
const MOTS_DE_PASSE_NAVIGATION = {
  nav0: 0, // efface le niveau mémorisé
  bssl: 1,
  sblr: 2,
  sxtt: 3,
  cmps: 4,
  prtl: 5,
};

function setNiveauNavigation(niveau) {
  niveauNavigation = Math.max(0, Math.min(5, niveau));
  window.niveauNavigation = niveauNavigation;
  testNiveauNavActif = modeMJ && (niveauNavigation < 5 || tirantEauTest > 0);
  window.testNiveauNavActif = testNiveauNavActif;
  if (typeof window.invaliderCacheHautsFonds === 'function') window.invaliderCacheHautsFonds();
  majBoutonHautsFonds();
  if (overlayMode === 'maritime') { majLegende(); renderMaritime(); }
  if (layersMaritimes[maritimeActive]) ouvrirPanneauMaritime(maritimeActive); // sa limite dépend du niveau
  window.dispatchEvent(new CustomEvent('navigation-level-change', { detail: { niveauNavigation } }));
}

function setTirantEauTest(tirant) {
  tirantEauTest = Math.max(0, Number(tirant) || 0);
  window.tirantEauTest = tirantEauTest;
  testNiveauNavActif = modeMJ && (niveauNavigation < 5 || tirantEauTest > 0);
  window.testNiveauNavActif = testNiveauNavActif;
  if (typeof window.invaliderCacheHautsFonds === 'function') window.invaliderCacheHautsFonds();
}

function appliquerMotDePasseNavigation(q) {
  const niveau = MOTS_DE_PASSE_NAVIGATION[String(q || '').trim().toLowerCase()];
  if (niveau === undefined) return false;
  setNiveauNavigation(niveau);
  try { localStorage.setItem(CLE_NIVEAU_NAVIGATION, String(niveau)); } catch { /* stockage indisponible */ }
  return true;
}

function restaurerNiveauNavigation() {
  let niveau = 0;
  try { niveau = Number(localStorage.getItem(CLE_NIVEAU_NAVIGATION)); } catch { /* stockage indisponible */ }
  if (Number.isInteger(niveau) && niveau >= 1 && niveau <= 5) setNiveauNavigation(niveau);
}

// ═══════════════════════════════════════════════════════════
// HAUTS-FONDS — calque commun desktop / mobile
// ═══════════════════════════════════════════════════════════
// Le calque s'ouvre au niveau de Navigation 1 : chacun y voit les bancs qu'il connaît.
// ouvrirPanneauMaritime() et fermerPanneauMaritime() sont propres à chaque plateforme.
let maritimeActive = null;
let layersMaritimes = {};
let masqueNavigableLayer = null;

function hautsFondsOuverts() {
  return modeMJ || niveauNavigation >= 1;
}

function majBoutonHautsFonds() {
  document.querySelectorAll('[data-hauts-fonds]').forEach(el => {
    el.style.display = hautsFondsOuverts() ? '' : 'none';
  });
}

function sourceMaritimeHautsFonds() {
  if (typeof ZONES_DATA === 'undefined' || typeof ZONES_SHOAL === 'undefined') return [];
  const all = Object.entries(ZONES_SHOAL).map(([id, meta]) => ({
    id,
    ...meta,
    zone: ZONES_DATA[id] || [],
  }));
  if (modeMJ && !testNiveauNavActif) return all;
  return all.filter(s => (s.visibiliteNav ?? 2) <= niveauNavigation);
}

// Tirant d'eau admis sur un haut-fond pour le niveau de Navigation actif, affiché dans sa fiche.
// Même règle que navireInterditHautFond (navigation-jaillot.js).
function donneesHautFond(feature) {
  const limite = feature.tirantMaxNav && niveauNavigation >= (feature.passageNav ?? 99)
    ? feature.tirantMaxNav : feature.tirantMax;
  return limite
    ? [{ label: 'Passage libre', value: `jusqu’à ${String(limite).replace('.', ',')} m de tirant d’eau` }]
    : [];
}

function styleMaritime(active = false) {
  return {
    color: active ? '#f2e8d5' : '#1f1a6b',
    weight: weightPourZoom(active ? 1.8 : 0.9, carte.getZoom()),
    opacity: 0.95,
    fillColor: '#3f37c9',
    fillOpacity: active ? 0.75 : 0.5,
    fillRule: 'evenodd',
    className: 'carte-zone carte-zone--maritime carte-zone--shoal' + (active ? ' carte-zone--active' : ''),
    renderer: rendererZones,
  };
}

function majMaritime(id) {
  layersMaritimes[id]?.eachLayer(poly => poly.setStyle(styleMaritime(maritimeActive === id)));
}

function desactiverHautFond() {
  if (!maritimeActive) return;
  const precedent = maritimeActive;
  maritimeActive = null;
  majMaritime(precedent);
}

function nettoyerCouchesMaritimes() {
  Object.values(layersMaritimes).forEach(g => {
    g.eachLayer(poly => carte.removeLayer(poly));
    carte.removeLayer(g);
  });
  layersMaritimes = {};
}

// Eaux navigables, sous les hauts-fonds : même condition d'affichage qu'eux.
function renderMasqueNavigable() {
  const visible = overlayMode === 'maritime' && hautsFondsOuverts();
  if (!visible && masqueNavigableLayer) {
    carte.removeLayer(masqueNavigableLayer);
    masqueNavigableLayer = null;
  }
  if (!visible || masqueNavigableLayer) return;
  const { width, height } = CARTE_IMAGE;
  const contours = Object.fromEntries(Object.entries(ZONES_OCEAN_BOUNDS)
    .map(([id, { zone }]) => [id, [zone.exterior, ...(zone.holes || [])]]));
  masqueNavigableLayer = L.imageOverlay(urlMasqueNavigable(contours, width, height), [[0, 0], [height, width]], {
    interactive: false,
  }).addTo(carte);
}

// Îles entièrement comprises dans un contour de haut-fond, d'après le masque navigable : elles
// y sont découpées à l'affichage. Rien à saisir dans ZONES_DATA, où un haut-fond reste une
// simple liste de contours.
let ilesDuMasque = null;
function ilesDansContour(contour) {
  ilesDuMasque ??= Object.values(ZONES_OCEAN_BOUNDS).flatMap(({ zone }) => zone.holes || []);
  const dedans = ([x, y]) => {
    let c = false;
    for (let i = 0, j = contour.length - 1; i < contour.length; j = i++) {
      const [xi, yi] = contour[i];
      const [xj, yj] = contour[j];
      if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) c = !c;
    }
    return c;
  };
  return ilesDuMasque.filter(ile => ile.every(dedans));
}

function renderMaritime() {
  nettoyerCouchesMaritimes();
  if (overlayMode !== 'maritime' || !hautsFondsOuverts()) return;

  sourceMaritimeHautsFonds().forEach(hautFond => {
    const { id } = hautFond;
    const polygones = hautFond.zone
      .filter(contour => contour.length >= 3)
      .map(contour => L.polygon(
        [contour, ...ilesDansContour(contour)].map(anneau => anneau.map(([x, y]) => pixelToLatLng(x, y))),
        styleMaritime(maritimeActive === id)));

    if (!polygones.length) return;

    polygones.forEach(poly => {
      poly.on('click', (e) => {
        L.DomEvent.stopPropagation(e);
        if (maritimeActive === id) {
          fermerPanneauMaritime();
        } else {
          ouvrirPanneauMaritime(id);
        }
      });
      poly.on('mouseover', () => {
        fermerTooltipsOrphelins();
        if (maritimeActive !== id) poly.setStyle(styleMaritime(true));
      });
      poly.on('mouseout', () => {
        if (maritimeActive !== id) poly.setStyle(styleMaritime(false));
      });
      poly.bindTooltip(hautFond.label || id, {
        permanent: false, direction: 'top', className: 'carte-tooltip', opacity: 1,
      });
    });

    const groupe = L.layerGroup(polygones);
    groupe.addTo(carte);
    layersMaritimes[id] = groupe;
  });
}

// ═══════════════════════════════════════════════════════════
// PILOTE — accès depuis la fiche d'un lieu
// ═══════════════════════════════════════════════════════════

function coordsRadeVille(ville) {
  if (!Array.isArray(ville?.rade) || ville.rade.length < 2) return null;
  const [x, y] = ville.rade;
  return Number.isFinite(x) && Number.isFinite(y) ? [x, y] : null;
}

// Sur le calque des hauts-fonds, un lieu se place à sa rade ; sans rade ni port, il disparaît.
function coordsMarqueurVille(ville) {
  if (overlayMode !== 'maritime') return ville?.coords || null;

  const rade = coordsRadeVille(ville);
  if (ville?.type === 'port') return rade || ville.coords || null;
  return rade;
}

// Un navire peut-il atteindre ce lieu ? (port, ou rade explicite)
function estLieuNavigable(ville) {
  return ville.type === 'port' || coordsRadeVille(ville) !== null;
}

// Bouton « Tracer route » : le compas à pointes sèches du pilote.
const SVG_COMPAS_POINTES = `<svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
    <g style="fill:none" stroke="currentColor">
      <circle cx="12" cy="4" r="2.2" stroke-width="1.8"/>
      <path stroke-width="1.5" d="M8 13.8Q12 16.2 16 13.8"/>
    </g>
    <path fill="currentColor" d="M9.9 5.9L12.2 6.8L4.4 23.2ZM14.1 5.9L11.8 6.8L19.6 23.2Z"/>
</svg>`;
