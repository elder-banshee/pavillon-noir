"""Vents moyens annuels de la réanalyse NCEP/NCAR (NOAA PSL, moyennes mensuelles 1991-2020 du
vent à 10 m, uwnd.10m.mon.ltm.1991-2020.nc et vwnd.10m.mon.ltm.1991-2020.nc), projetés sur la
grille OCEAN de la carte Jaillot.

Projection : la carte n'a pas de coordonnées géographiques. Une transformation lisse
(spline de plaque mince) est ajustée sur des ports dont on connaît la latitude et la
longitude. Le vent de chaque point NCEP est tourné selon l'orientation locale de la carte
(nord et est de la carte au point considéré), puis chaque cellule reçoit la moyenne
gaussienne des vecteurs voisins. Seule la direction est retenue.

Écrit tools/vents/vents-ncep.json ({ cellule: provenance au compas }), à appliquer avec
    node tools/vents/generer-vents.js --depuis tools/vents/vents-ncep.json --ecrire
Usage : python tools/vents/vents-ncep.py [dossier des fichiers .nc]
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import xarray as xr
from scipy.interpolate import RBFInterpolator

RACINE = Path(__file__).resolve().parents[2]
NC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    r'C:\AI\Site Pavillon Noir\Accessoires site pavillon noir\Outils generation\Sources\Vents-NCEP')
SIGMA_PX = 180.0  # portée de la moyenne gaussienne sur la carte

# Ports de repère : latitude, longitude réelles (ville).
PORTS = {
    'la-havane': (23.14, -82.36), 'nassau': (25.06, -77.35), 'harbour-island': (25.50, -76.64),
    'kingston': (17.97, -76.79), 'santiago-de-cuba': (20.02, -75.83), 'cap-francais': (19.76, -72.20),
    'port-de-paix': (19.94, -72.83), 'leogane': (18.51, -72.63), 'santo-domingo': (18.47, -69.89),
    'monte-cristi': (19.85, -71.65), 'san-juan': (18.47, -66.11), 'charlotte-amalie': (18.34, -64.93),
    'basseterre': (17.30, -62.72), 'saint-johns-antigua': (17.12, -61.85),
    'basse-terre-guadeloupe': (16.00, -61.73), 'saint-pierre': (14.74, -61.18),
    'fort-royal-martinique': (14.60, -61.07), 'bridgetown': (13.10, -59.62),
    'saint-georges-grenade': (12.05, -61.75), 'puerto-espana': (10.65, -61.51), 'cumana': (10.46, -64.17),
    'pampatar': (11.00, -63.80), 'la-guaira': (10.60, -66.93), 'willemstad': (12.11, -68.93),
    'maracaibo': (10.65, -71.64), 'riohacha': (11.54, -72.91), 'santa-marthe': (11.24, -74.20),
    'cartagena': (10.39, -75.51), 'portobelo': (9.55, -79.65), 'panama-city': (9.00, -79.49),
    'trujillo': (15.92, -85.95), 'cap-gracias-a-dios': (15.00, -83.17), 'granada-nicaragua': (11.93, -85.96),
    'campeche': (19.85, -90.53), 'veracruz': (19.17, -96.13), 'tampico': (22.25, -97.86),
    'la-nouvelle-orleans': (29.95, -90.07), 'mobile': (30.69, -88.04), 'pensacola': (30.42, -87.22),
    'san-agustin': (29.90, -81.31), 'charles-town': (32.78, -79.93), 'saint-georges-bermudes': (32.38, -64.68),
    'acapulco': (16.85, -99.89), 'puerto-escondido': (15.86, -97.07), 'villahermosa': (17.99, -92.93),
    'paramaribo': (5.85, -55.20),
}


def lire_js(nom, expression):
    code = (f"const fs=require('fs');const vm=require('vm');"
            f"vm.runInThisContext(fs.readFileSync('js/{nom}','utf8'));"
            f"process.stdout.write(JSON.stringify({expression}));")
    return json.loads(subprocess.run(['node', '-e', code], cwd=RACINE, capture_output=True,
                                     text=True, encoding='utf-8', check=True).stdout)


villes = lire_js('villes-data.js', "Object.fromEntries(VILLES.map(v=>[v.id,v.coords]))")
cellules = lire_js('ocean-hex-grid.js', "Object.fromEntries(Object.entries(OCEAN_HEX_GRID.cells)"
                   ".map(([k,c])=>[k,[c.x,c.y,(c.naturesNav||[c.natureNav]).join('+'),c.vent?c.vent.dirFromDeg:null,c.domain||'']]))")

# Transformation (longitude, latitude) -> pixels de la carte.
geo = np.array([[lon, lat] for pid, (lat, lon) in PORTS.items()])
px = np.array([villes[pid] for pid in PORTS], dtype=float)
carte = RBFInterpolator(geo, px, kernel='thin_plate_spline', smoothing=1.0)
residus = np.hypot(*(carte(geo) - px).T)
print(f'Projection : {len(PORTS)} ports, écart moyen {residus.mean():.1f} px, max {residus.max():.1f} px')

# Vent moyen annuel NCEP dans la fenêtre de la carte.
u = xr.open_dataset(NC / 'uwnd.10m.mon.ltm.1991-2020.nc', decode_times=False)['uwnd'].mean('time')
v = xr.open_dataset(NC / 'vwnd.10m.mon.ltm.1991-2020.nc', decode_times=False)['vwnd'].mean('time')
lons, lats = u['lon'].values, u['lat'].values
points, vecteurs = [], []
for j, lat in enumerate(lats):
    if not (0 <= lat <= 38):
        continue
    for i, lon in enumerate(lons):
        lo = lon - 360
        if not (-108 <= lo <= -50):
            continue
        p0 = carte([[lo, lat]])[0]
        est = carte([[lo + 0.1, lat]])[0] - p0    # déplacement sur la carte pour 0,1° vers l'est
        nord = carte([[lo, lat + 0.1]])[0] - p0   # ... et pour 0,1° vers le nord
        w = est * float(u.values[j, i]) / math.cos(math.radians(lat)) + nord * float(v.values[j, i])
        points.append(p0)
        vecteurs.append(w / (np.hypot(*w) or 1))
points, vecteurs = np.array(points), np.array(vecteurs)
print(f'{len(points)} points NCEP dans la fenêtre')

sortie, ecarts, par_domaine = {}, [], {}
for cle, (x, y, natures, ancien, domaine) in cellules.items():
    if natures == 'fluviale':
        continue
    d2 = (points[:, 0] - x) ** 2 + (points[:, 1] - y) ** 2
    poids = np.exp(-d2 / (2 * SIGMA_PX ** 2))
    vx, vy = (vecteurs * poids[:, None]).sum(axis=0)
    vers = math.degrees(math.atan2(vx, -vy))          # cap vers lequel souffle le vent (0 = haut de la carte)
    provenance = round((vers + 180) % 360, 1)
    sortie[cle] = provenance
    if ancien is not None:
        e = abs((provenance - ancien + 180) % 360 - 180)
        ecarts.append(e)
        par_domaine.setdefault(domaine, []).append(e)

(RACINE / 'tools' / 'vents' / 'vents-ncep.json').write_text(json.dumps(sortie, separators=(',', ':')), encoding='utf-8')
print(f'{len(sortie)} cellules écrites dans tools/vents/vents-ncep.json')
if ecarts:
    print(f'Écart avec la grille actuelle : médiane {np.median(ecarts):.0f}°, moyenne {np.mean(ecarts):.0f}°, '
          f'plus de 45° sur {sum(e > 45 for e in ecarts)} cellules')
    for dom, es in sorted(par_domaine.items()):
        print(f'  {dom or "-":12} {len(es):5} cellules, médiane {np.median(es):.0f}°, plus de 45° : {sum(e > 45 for e in es)}')
