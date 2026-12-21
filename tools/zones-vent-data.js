// Découpage indicatif inspiré de la capture Earth Nullschool transmise par Ronan.
// Les axes décrivent l'orientation des filaments, sans présumer leur sens.
// Coordonnées de l’image Jaillot ; les sommets communs sont partagés.
const ZONES_VENT_PROPOSITION = {
  version: 2,
  points: {
    A:[0,0], B:[2500,0], C:[4000,0], D:[8500,0], E:[8500,1450], F:[4800,1450], G:[3850,1450], I:[0,1450],
    J:[0,2600], K:[2900,2600], L:[3400,2250], M:[5000,2450], N:[6400,2400], O:[8500,2300],
    P:[0,3500], Q:[3000,3500], S:[4500,3100], U:[7550,3000], V:[8500,3000],
    W:[0,5320], X:[3400,5320], Y:[3700,4450], Z:[4400,4150], AA:[4850,4050], AB:[6900,3650], AC:[7350,3750], AD:[8500,3750], AE:[8500,5320],
    AG:[3150,1900], AH:[4100,1900], AK:[7300,2850], AL:[6900,3400], AM:[4800,3650], AN:[4200,3800], AO:[3700,4000]
  },
  zones: [
    {id:1,nom:'Atlantique tropical et Petites Antilles',axe:'Filaments courbes : axe variable',direction:null,noeuds:null,couleur:'#52a4d8',contour:['O','V','AD','AE','AC','U','AK','N']},
    {id:2,nom:'Caraïbes centrales et orientales',axe:'Axe dominant approximatif est–ouest',direction:null,noeuds:null,couleur:'#2b9c9b',contour:['M','N','AK','U','AC','AB','AL','AM','AN','S']},
    {id:3,nom:'Bordure sud des Caraïbes',axe:'Filaments courbes le long des côtes',direction:null,noeuds:null,couleur:'#dc774f',contour:['AN','AM','AL','AB','AC','AE','X','Y','Z','AA']},
    {id:4,nom:'Caraïbes occidentales et sud de Cuba',axe:'Axe approximatif nord-est–sud-ouest',direction:null,noeuds:null,couleur:'#c0a542',contour:['L','M','S','AN','AA','Z','Y','AO','Q','K']},
    {id:5,nom:'Bahamas et nord des Grandes Antilles',axe:'Filaments courbes : axe variable',direction:null,noeuds:null,couleur:'#a17ac1',contour:['G','F','E','O','N','M','L','AG','AH']},
    {id:6,nom:'Golfe du Mexique',axe:'Circulation incurvée dans le golfe',direction:null,noeuds:null,couleur:'#d88baf',contour:['A','B','C','G','AH','AG','L','K','Q','P','J','I']},
    {id:7,nom:'Atlantique nord',axe:'Filaments courbes : axe variable',direction:null,noeuds:null,couleur:'#718ac8',contour:['C','D','E','F','G']},
    {id:8,nom:'Pacifique',axe:'Filaments courbes : axe variable',direction:null,noeuds:null,couleur:'#80b476',contour:['P','Q','AO','Y','X','W']}
  ]
};
