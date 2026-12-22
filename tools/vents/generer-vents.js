// Vents dominants « normaux » de la grille OCEAN (cell.vent), hors saison particulière.
// Chaque cellule navigable par vent (toute cellule qui n'est pas seulement fluviale) reçoit
// la direction interpolée entre des points de repère : moyenne des vecteurs unitaires,
// pondérée par l'inverse du carré de la distance. Seule la direction compte pour le pilote ;
// la force est fixée à 15 nœuds.
// Repères : régimes dominants de l'année (alizés, brises de Floride et du golfe, régime de sud
// des Carolines, nordets du sud-ouest caraïbe, nord du golfe de Panama, nord-ouest du Pacifique
// mexicain), d'après la climatologie générale, sans valeur saisonnière. À ajuster par Ronan
// dans Zone Editor (mode Anémologie) ou ici, puis relancer.
// Usage : node tools/vents/generer-vents.js            (aperçu, rien n'est écrit)
//         node tools/vents/generer-vents.js --ecrire   (réécrit js/ocean-hex-grid.js)
//         node tools/vents/generer-vents.js --depuis tools/vents/vents-ncep-hiver.json --champ ventHiver --ecrire
'use strict';
const fs = require('fs');
const path = require('path');

const FICHIER = path.resolve(__dirname, '..', '..', 'js', 'ocean-hex-grid.js');
const FORCE = 15;

// [x, y (pixels de la carte), provenance au compas en degrés, repère]
const REPERES = [
  // Atlantique nord-ouest et côtes des Carolines, de la Floride
  [6560, 424, 230, 'Bermudes : sud-ouest'],
  [4600, 520, 125, 'large de Charles Town : sud-est (sud-ouest l\'été, nord-est l\'hiver : direction moyenne)'],
  [4150, 1080, 110, 'large de San Agustín : est-sud-est'],
  [5300, 900, 210, 'Atlantique au nord des Bahamas : sud-sud-ouest'],
  [7800, 900, 60, 'Atlantique nord-est : alizé de nord-est'],
  // Bahamas, Floride, Cuba
  [4700, 1500, 100, 'nord des Bahamas : est-sud-est'],
  [3600, 1650, 95, 'détroit de Floride : est'],
  [3716, 2059, 80, 'La Havane : est-nord-est'],
  [5400, 2100, 80, 'sud des Bahamas, îles Turques : est'],
  [6200, 1700, 75, 'Atlantique à l\'est des Bahamas : est-nord-est'],
  [7000, 2200, 70, 'Atlantique au nord des Antilles : est-nord-est'],
  // Golfe du Mexique
  [1600, 1050, 150, 'large de Pensacola et Mobile : sud-sud-est'],
  [1300, 1420, 140, 'large de La Nouvelle-Orléans : sud-est'],
  [1175, 2044, 105, 'Tampico : est-sud-est'],
  [1195, 2631, 80, 'Veracruz : est-nord-est'],
  [2283, 2616, 70, 'Campeche : est-nord-est'],
  [2200, 1700, 100, 'centre du golfe : est'],
  [2900, 2300, 100, 'canal du Yucatán : est'],
  // Caraïbes
  [2450, 3050, 90, 'golfe du Honduras : est'],
  [3400, 3600, 80, 'large du Nicaragua : est-nord-est'],
  [2850, 3950, 70, 'lac de Nicaragua : est-nord-est'],
  [3978, 4150, 30, 'Portobelo : nord-nord-est'],
  [4799, 4000, 40, 'Carthagène : nord-est'],
  [5000, 3400, 75, 'centre des Caraïbes : est-nord-est'],
  [4819, 2891, 85, 'Jamaïque : est'],
  [5150, 2600, 75, 'passage du Vent : est-nord-est'],
  [5600, 3050, 85, 'sud d\'Hispaniola : est'],
  [6400, 2950, 85, 'sud de Porto Rico : est'],
  [5950, 4300, 45, 'lac de Maracaibo : nord-est'],
  [6200, 3700, 75, 'côte du Venezuela : est-nord-est'],
  [7384, 4001, 75, 'Trinidad : est-nord-est'],
  [7300, 2950, 70, 'Petites Antilles du nord : est-nord-est'],
  [7450, 3550, 75, 'Petites Antilles du sud : est-nord-est'],
  [8200, 3300, 70, 'Atlantique à l\'est de la Barbade : est-nord-est'],
  [8000, 4500, 70, 'Guyanes : est-nord-est'],
  // Pacifique
  [4100, 4700, 0, 'golfe de Panama : nord'],
  [2500, 4100, 50, 'côte pacifique de l\'Amérique centrale : nord-est (Papagayo)'],
  [948, 3045, 300, 'Acapulco : ouest-nord-ouest'],
  [400, 2400, 315, 'Pacifique mexicain : nord-ouest'],
  [1700, 4600, 60, 'Pacifique au large : nord-est'],
];

function ventEn(x, y) {
  let sx = 0, sy = 0;
  for (const [rx, ry, dir] of REPERES) {
    const w = 1 / Math.max((x - rx) ** 2 + (y - ry) ** 2, 1);
    sx += w * Math.sin(dir * Math.PI / 180);
    sy += w * Math.cos(dir * Math.PI / 180);
  }
  return ((Math.atan2(sx, sy) * 180 / Math.PI) + 360) % 360;
}

function seulementFluviale(cell) {
  const types = Array.isArray(cell.naturesNav) ? cell.naturesNav : (cell.natureNav ? [cell.natureNav] : []);
  return types.length === 1 && types[0] === 'fluviale';
}

const texte = fs.readFileSync(FICHIER, 'utf8');
const marque = 'const OCEAN_HEX_GRID = ';
const debut = texte.indexOf(marque) + marque.length;
const fin = texte.indexOf(";\nif (typeof window !== 'undefined')", debut);
if (debut < marque.length || fin < 0) throw new Error('Format de js/ocean-hex-grid.js inattendu.');
const grille = JSON.parse(texte.slice(debut, fin));

// --depuis fichier.json : directions déjà calculées ({ cellule: provenance }), par exemple
// par tools/vents/vents-ncep.py, au lieu des repères.
const iDepuis = process.argv.indexOf('--depuis');
const depuis = iDepuis > 0 ? JSON.parse(fs.readFileSync(process.argv[iDepuis + 1], 'utf8')) : null;
if (depuis) console.log(`Directions lues dans ${process.argv[iDepuis + 1]}.`);
// --champ : vent (moyenne annuelle, par défaut), ventHiver (novembre-avril) ou ventEte (mai-octobre).
const iChamp = process.argv.indexOf('--champ');
const champ = iChamp > 0 ? process.argv[iChamp + 1] : 'vent';
if (!['vent', 'ventHiver', 'ventEte'].includes(champ)) throw new Error(`Champ inconnu : ${champ}`);
console.log(`Champ écrit : ${champ}.`);

let ecrites = 0, laissees = 0;
const ROSE = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE', 'S', 'SSO', 'SO', 'OSO', 'O', 'ONO', 'NO', 'NNO'];
const rose = {};
for (const cell of Object.values(grille.cells)) {
  if (seulementFluviale(cell)) { delete cell[champ]; laissees++; continue; } // les rails ignorent le vent
  const cle = `${cell.r}_${cell.q}`;
  if (depuis && !(cle in depuis)) throw new Error(`Cellule ${cle} absente de --depuis.`);
  const dir = depuis ? Number(depuis[cle]) : Math.round(ventEn(cell.x, cell.y) * 10) / 10;
  const vers = (dir + 180) * Math.PI / 180;
  cell[champ] = {
    dirFromDeg: dir, speedKnot: FORCE,
    xKnot: Math.round(Math.sin(vers) * FORCE * 1000) / 1000,
    yKnot: Math.round(-Math.cos(vers) * FORCE * 1000) / 1000,
  };
  const r = ROSE[Math.round(dir / 22.5) % 16];
  rose[r] = (rose[r] || 0) + 1;
  ecrites++;
}
console.log(`${ecrites} cellules avec vent, ${laissees} cellules seulement fluviales laissées sans vent.`);
console.log('Répartition :', Object.entries(rose).sort((a, b) => b[1] - a[1]).map(([r, n]) => `${r} ${n}`).join(', '));
if (process.argv.includes('--ecrire')) {
  fs.writeFileSync(FICHIER, texte.slice(0, debut) + JSON.stringify(grille) + texte.slice(fin));
  console.log('Écrit :', path.relative(process.cwd(), FICHIER));
}
