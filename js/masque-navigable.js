// masque-navigable.js — Image du masque navigable, dessinée depuis ses contours.
// Utilisé par la carte (overlay Hauts-fonds), Zone Editor (OCÉANOGRAPHIE, ANÉMOLOGIE,
// SÉMAPHORE) et tools/svg-reference/actualiser.js (image de l'Atelier). Aucune copie du masque
// à tenir à jour : chacun fournit les contours qu'il a en mémoire.
//   entites : { identifiant: [contour extérieur, ...trous] }, contours en pixels de la carte.
'use strict';

// Aspect du masque. Opacité par défaut : la carte et la carte de travail (SVG de référence).
function styleMasqueNavigable(opacite = 0.16) {
  return `fill:#148ac7;fill-opacity:${opacite};fill-rule:evenodd;stroke:#0878b3;stroke-width:1`;
}

function svgMasqueNavigable(entites, largeur, hauteur, style = styleMasqueNavigable()) {
  const chemins = Object.entries(entites).map(([id, contours]) => {
    const d = contours.map(c => `M${c.map(([x, y]) => `${x},${y}`).join(' ')}Z`).join('');
    return `<path id="${id}" style="${style}" d="${d}"/>`;
  });
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${largeur}" height="${hauteur}" viewBox="0 0 ${largeur} ${hauteur}">\n${chemins.join('\n')}\n</svg>\n`;
}

function urlMasqueNavigable(entites, largeur, hauteur, style) {
  return `data:image/svg+xml,${encodeURIComponent(svgMasqueNavigable(entites, largeur, hauteur, style))}`;
}

if (typeof module !== 'undefined' && module.exports) module.exports = { styleMasqueNavigable, svgMasqueNavigable };
