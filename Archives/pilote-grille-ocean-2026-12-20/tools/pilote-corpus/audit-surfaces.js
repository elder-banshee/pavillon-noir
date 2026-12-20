// Audit : pour chaque surface fluviale, part des points (pas de 4 px) du polygone que
// chaque critère de segmentNavigable() refuse (masque, hauts-fonds, restrictions, terres).
'use strict';
const { creerPilote } = require('./harness');
creerPilote({ niveau: 5, internes: ['getReseauFluvial', 'grilleSurface', 'pointDansPolygone', 'segmentDansZonesNavigation', 'segmentTraverseHautFond', 'segmentRestrictionInterdite', 'getTerresSegment'] });
const I = globalThis.window.NavigationJaillotInternes;
const r = I.getReseauFluvial();
for (const S of r.surfaces.values()) {
  const c = { poly: 0, masque: 0, hautFond: 0, restriction: 0, terre: 0 };
  for (let y = Math.ceil(S.bbox.minY / 4) * 4; y <= S.bbox.maxY; y += 4) {
    for (let x = Math.ceil(S.bbox.minX / 4) * 4; x <= S.bbox.maxX; x += 4) {
      const p = { x, y };
      if (!I.pointDansPolygone(p, S.poly)) continue;
      c.poly++;
      if (!I.segmentDansZonesNavigation(p, p, {})) c.masque++;
      if (I.segmentTraverseHautFond(p, p)) c.hautFond++;
      if (I.segmentRestrictionInterdite(p, p)) c.restriction++;
      if (I.getTerresSegment(p, p, 0).some(t => I.pointDansPolygone(p, t))) c.terre++;
    }
  }
  const g = I.grilleSurface(S).noeuds.size;
  const pc = k => `${k}=${c.poly ? Math.round(100 * c[k] / c.poly) : 0}%`;
  console.log(`${S.id.padEnd(42)} pts=${String(c.poly).padStart(5)} grille=${String(g).padStart(5)} refus: ${pc('masque')} ${pc('hautFond')} ${pc('restriction')} ${pc('terre')}`);
}
