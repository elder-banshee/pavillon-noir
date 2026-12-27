// Écrit dans la grille OCEAN les courants marins calculés par tools/courants/courants-copernicus.py.
// Remplace le courant principal des cellules de courants-copernicus.json, sans rien changer
// d'autre : contre-courants côtiers, courants fluviaux, marées, vents et natures sont gardés.
// Usage : node tools/courants/appliquer-courants.js            (aperçu, rien n'est écrit)
//         node tools/courants/appliquer-courants.js --ecrire   (réécrit js/ocean-hex-grid.js)
'use strict';
const fs = require('fs');
const path = require('path');

const FICHIER = path.resolve(__dirname, '..', '..', 'js', 'ocean-hex-grid.js');
const courants = JSON.parse(fs.readFileSync(path.join(__dirname, 'courants-copernicus.json'), 'utf8'));
const texte = fs.readFileSync(FICHIER, 'utf8');
const marque = 'const OCEAN_HEX_GRID = ';
const debut = texte.indexOf(marque) + marque.length;
const fin = texte.indexOf(";\nif (typeof window !== 'undefined')", debut);
if (debut < marque.length || fin < 0) throw new Error('Format de js/ocean-hex-grid.js inattendu.');
const grille = JSON.parse(texte.slice(debut, fin));
const arrondi = v => Math.round(v * 1000) / 1000;

let changees = 0, calmes = 0;
for (const [cle, [x, y]] of Object.entries(courants)) {
  const c = grille.cells[cle];
  if (!c) throw new Error(`Cellule ${cle} absente de la grille : relancer courants-copernicus.py.`);
  if (c.xKnot !== x || c.yKnot !== y) changees++;
  const vitesse = arrondi(Math.hypot(x, y));
  Object.assign(c, { xKnot: x, yKnot: y, speedKnot: vitesse,
    dirToDeg: Math.round(((Math.atan2(y, x) * 180 / Math.PI + 360) % 360) * 10) / 10, source: 'copernicus' });
  // Champs de l'ancienne génération, sans objet désormais.
  for (const champ of ['maxSpeedKnot', 'sources', 'sourceCells', 'calme', 'calmeRenseigne']) delete c[champ];
  if (!vitesse) { c.calme = true; c.calmeRenseigne = true; calmes++; }
}
delete grille.speedCorrection; // l'accentuation du contraste ne s'applique plus
grille.currentField = { source: 'Copernicus GLORYS12, climatologie 1/12 de degré, moyenne des 12 mois',
  tool: 'tools/courants/courants-copernicus.py', cells: Object.keys(courants).length };
console.log(`${Object.keys(courants).length} cellules, dont ${changees} modifiées et ${calmes} sans courant.`);
if (process.argv.includes('--ecrire')) {
  fs.writeFileSync(FICHIER, texte.slice(0, debut) + JSON.stringify(grille) + texte.slice(fin));
  console.log('Écrit :', path.relative(process.cwd(), FICHIER));
}
