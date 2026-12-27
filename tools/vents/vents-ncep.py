"""Vents moyens annuels de la réanalyse NCEP/NCAR (NOAA PSL, moyennes mensuelles 1991-2020 du
vent à 10 m, uwnd.10m.mon.ltm.1991-2020.nc et vwnd.10m.mon.ltm.1991-2020.nc), projetés sur la
grille OCEAN de la carte Jaillot.

Projection : la carte n'a pas de coordonnées géographiques. Une transformation lisse
(spline de plaque mince) est ajustée sur des ports dont on connaît la latitude et la
longitude. Le vent de chaque point NCEP est tourné selon l'orientation locale de la carte
(nord et est de la carte au point considéré), puis chaque cellule reçoit la moyenne
gaussienne des vecteurs voisins. Seule la direction est retenue.

Écrit tools/vents/vents-ncep.json (année), vents-ncep-hiver.json (novembre à avril) et
vents-ncep-ete.json (mai à octobre), au format { cellule: provenance au compas }, à appliquer avec
    node tools/vents/generer-vents.js --depuis tools/vents/vents-ncep.json --ecrire
    node tools/vents/generer-vents.js --depuis tools/vents/vents-ncep-hiver.json --champ ventHiver --ecrire
    node tools/vents/generer-vents.js --depuis tools/vents/vents-ncep-ete.json --champ ventEte --ecrire
Usage : python tools/vents/vents-ncep.py [dossier des fichiers .nc]
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
import xarray as xr
from scipy.interpolate import RBFInterpolator

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / 'tools' / 'calage'))
from calage_jaillot import PORTS, lire_js  # noqa: E402

NC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    r'C:\AI\Site Pavillon Noir\Accessoires site pavillon noir\Outils generation\Sources\Vents-NCEP')
SIGMA_PX = 180.0  # portée de la moyenne gaussienne sur la carte

villes = lire_js('villes-data.js', "Object.fromEntries(VILLES.map(v=>[v.id,v.coords]))")
cellules = lire_js('ocean-hex-grid.js', "Object.fromEntries(Object.entries(OCEAN_HEX_GRID.cells)"
                   ".map(([k,c])=>[k,[c.x,c.y,(c.naturesNav||[c.natureNav]).join('+'),c.vent?c.vent.dirFromDeg:null,c.domain||'']]))")

# Transformation (longitude, latitude) -> pixels de la carte.
geo = np.array([[lon, lat] for pid, (lat, lon) in PORTS.items()])
px = np.array([villes[pid] for pid in PORTS], dtype=float)
carte = RBFInterpolator(geo, px, kernel='thin_plate_spline', smoothing=1.0)
residus = np.hypot(*(carte(geo) - px).T)
print(f'Projection : {len(PORTS)} ports, écart moyen {residus.mean():.1f} px, max {residus.max():.1f} px')

# Périodes : année entière ; hiver = saison sèche, novembre à avril (alizés plus forts et
# plus au nord-est, nortes du golfe) ; été = saison des pluies et des ouragans, mai à octobre.
# Mois : indices 0 (janvier) à 11 (décembre).
PERIODES = {
    'vent': ('vents-ncep.json', list(range(12))),
    'ventHiver': ('vents-ncep-hiver.json', [10, 11, 0, 1, 2, 3]),
    'ventEte': ('vents-ncep-ete.json', [4, 5, 6, 7, 8, 9]),
}
U = xr.open_dataset(NC / 'uwnd.10m.mon.ltm.1991-2020.nc', decode_times=False)['uwnd']
V = xr.open_dataset(NC / 'vwnd.10m.mon.ltm.1991-2020.nc', decode_times=False)['vwnd']
lons, lats = U['lon'].values, U['lat'].values

# Position et orientation locale de la carte pour chaque point NCEP de la fenêtre.
geometrie = []
for j, lat in enumerate(lats):
    if not (0 <= lat <= 38):
        continue
    for i, lon in enumerate(lons):
        lo = lon - 360
        if not (-108 <= lo <= -50):
            continue
        p0 = carte([[lo, lat]])[0]
        est = (carte([[lo + 0.1, lat]])[0] - p0) / math.cos(math.radians(lat))  # 0,1° vers l'est, en distance
        nord = carte([[lo, lat + 0.1]])[0] - p0                                  # 0,1° vers le nord
        geometrie.append((j, i, p0, est, nord))
points = np.array([g[2] for g in geometrie])
print(f'{len(points)} points NCEP dans la fenêtre')


def directions(mois):
    u, v = U.isel(time=mois).mean('time').values, V.isel(time=mois).mean('time').values
    vecteurs = []
    for j, i, _, est, nord in geometrie:
        w = est * float(u[j, i]) + nord * float(v[j, i])
        vecteurs.append(w / (np.hypot(*w) or 1))
    vecteurs = np.array(vecteurs)
    sortie = {}
    for cle, (x, y, natures, _, _) in cellules.items():
        if natures == 'fluviale':
            continue
        poids = np.exp(-((points[:, 0] - x) ** 2 + (points[:, 1] - y) ** 2) / (2 * SIGMA_PX ** 2))
        vx, vy = (vecteurs * poids[:, None]).sum(axis=0)
        vers = math.degrees(math.atan2(vx, -vy))          # cap vers lequel souffle le vent (0 = haut de la carte)
        sortie[cle] = round((vers + 180) % 360, 1)
    return sortie


def ecart(a, b):
    return abs((a - b + 180) % 360 - 180)


resultats = {}
for champ, (fichier, mois) in PERIODES.items():
    resultats[champ] = directions(mois)
    (RACINE / 'tools' / 'vents' / fichier).write_text(json.dumps(resultats[champ], separators=(',', ':')), encoding='utf-8')
    print(f'{champ:10} {len(resultats[champ])} cellules -> tools/vents/{fichier}')

# Écart entre hiver et été, par domaine.
par_domaine = {}
for cle, (_, _, natures, _, domaine) in cellules.items():
    if natures != 'fluviale':
        par_domaine.setdefault(domaine, []).append(ecart(resultats['ventHiver'][cle], resultats['ventEte'][cle]))
print('Écart hiver / été :')
for dom, es in sorted(par_domaine.items()):
    print(f'  {dom or "-":12} {len(es):5} cellules, médiane {np.median(es):.0f}°, plus de 45° : {sum(e > 45 for e in es)}')
