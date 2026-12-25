// masque-navigable.js — Image du masque navigable, dessinée depuis ses contours.
// Utilisé par la carte (overlay Hauts-fonds), Zone Editor (OCÉANOGRAPHIE, ANÉMOLOGIE,
// SÉMAPHORE) et tools/svg-reference/actualiser.js (image de l'Atelier). Aucune copie du masque
// à tenir à jour : chacun fournit les contours qu'il a en mémoire.
//   entites : { identifiant: [contour extérieur, ...trous] }, contours en pixels de la carte.
'use strict';

function svgMasqueNavigable(entites, largeur, hauteur) {
  const chemins = Object.entries(entites).map(([id, contours]) => {
    const d = contours.map(c => `M${c.map(([x, y]) => `${x},${y}`).join(' ')}Z`).join('');
    return `<path id="${id}" fill="#55c3ec" fill-rule="evenodd" d="${d}"/>`;
  });
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${largeur}" height="${hauteur}" viewBox="0 0 ${largeur} ${hauteur}">\n${chemins.join('\n')}\n</svg>\n`;
}

function urlMasqueNavigable(entites, largeur, hauteur) {
  return `data:image/svg+xml,${encodeURIComponent(svgMasqueNavigable(entites, largeur, hauteur))}`;
}

if (typeof module !== 'undefined' && module.exports) module.exports = { svgMasqueNavigable };
