"""Calage géographique de la carte de Jaillot : (longitude, latitude) -> pixels de la carte.

La carte n'a pas de coordonnées : une transformation lisse (spline de plaque mince) est ajustée
sur des ports (positions lues dans VILLES) et sur des caps, îles et embouchures relevés sur la
carte. Utilisé par tools/courants/courants-copernicus.py ; PORTS sert aussi à tools/vents/vents-ncep.py.
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy.interpolate import RBFInterpolator

RACINE = Path(__file__).resolve().parents[2]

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

# Caps, îles et embouchures : pixels relevés sur Jaillot, puis latitude et longitude réelles.
REPERES = {
    'maisi': ((5115, 2535), (20.25, -74.13)), 'cabo_cruz': ((4375, 2595), (19.85, -77.72)),
    'hicacos': ((4030, 2055), (23.20, -81.15)), 'cay_sal': ((4160, 2005), (23.7, -80.4)),
    'anguilla_cays': ((4340, 2130), (23.5, -79.5)),
    'bimini': ((4235, 1695), (25.73, -79.3)), 'grand_bahama_o': ((4200, 1365), (26.7, -79.0)),
    'grand_bahama_e': ((4350, 1540), (26.6, -77.9)), 'abaco_s': ((4560, 1590), (25.85, -77.18)),
    'abaco_e': ((4560, 1450), (26.5, -76.97)),
    'andros_n': ((4390, 1720), (25.2, -78.0)), 'andros_s': ((4520, 1970), (23.75, -77.6)),
    'eleuthera_s': ((4790, 1765), (24.65, -76.15)), 'cat_s': ((4880, 1860), (24.13, -75.4)),
    'cat_n': ((4860, 1770), (24.65, -75.7)), 'watling': ((4985, 1850), (24.05, -74.5)),
    'long_n': ((4920, 1945), (23.65, -75.3)), 'long_s': ((4970, 2080), (22.87, -74.87)),
    'crooked_n': ((5080, 2050), (22.8, -74.2)), 'acklins_s': ((5060, 2190), (22.15, -74.3)),
    'mira_por_vos': ((4950, 2215), (22.1, -74.53)), 'mayaguana': ((5375, 2090), (22.38, -72.95)),
    'inagua': ((5295, 2310), (21.05, -73.35)), 'caicos_o': ((5590, 2260), (21.65, -72.45)),
    'caicos_e': ((5790, 2230), (21.7, -71.5)), 'turks': ((5810, 2310), (21.45, -71.13)),
    'exuma': ((4820, 2000), (23.5, -75.8)), 'ragged': ((4730, 2250), (22.2, -75.75)),
    'berry': ((4405, 1650), (25.6, -77.85)),
    'san_antonio': ((3345, 2257), (21.87, -84.95)), 'corrientes': ((3513, 2286), (21.76, -84.5)),
    'pinos': ((3669, 2309), (21.7, -82.85)), 'tortugas': ((3691, 1773), (24.63, -82.9)),
    'cape_sable': ((3904, 1733), (25.15, -81.0)), 'floride_se': ((3977, 1706), (25.35, -80.3)),
    'sainte_lucie': ((3993, 1360), (27.2, -80.17)), 'canaveral': ((3988, 1230), (28.45, -80.53)),
    'tampa': ((3551, 1181), (27.6, -82.72)), 'charlotte': ((3640, 1440), (26.6, -82.15)),
    'romano': ((3790, 1590), (25.85, -81.7)), 'cedar': ((3457, 969), (29.1, -83.1)),
    'st_marks': ((3319, 758), (30.05, -84.2)),
    'san_blas_fl': ((2749, 868), (29.67, -85.36)), 'destin': ((2526, 758), (30.38, -86.5)),
    'delta_mississippi': ((1358, 1438), (29.0, -89.2)), 'matagorda': ((1238, 1530), (28.45, -96.35)),
    'rio_bravo': ((1190, 1661), (25.95, -97.15)), 'alacranes': ((2720, 2153), (22.4, -89.7)),
    'condusedo': ((2329, 2398), (21.0, -90.35)), 'catoche': ((2887, 2342), (21.6, -87.08)),
    'arenas': ((2233, 2298), (22.12, -91.4)), 'cozumel': ((2955, 2610), (20.45, -86.9)),
    'st_johns': ((4087, 887), (30.4, -81.4)),
    'tuxpan': ((1164, 2174), (20.97, -97.31)), 'alvarado': ((1387, 2731), (18.77, -95.75)),
    'coatzacoalcos': ((1675, 2840), (18.15, -94.41)), 'grijalva': ((1957, 2860), (18.6, -92.7)),
    'terminos': ((2075, 2882), (18.65, -91.83)),
    'cap_honduras': ((2951, 3134), (16.02, -86.02)), 'camaron': ((3160, 3143), (16.0, -85.03)),
    'caratasca': ((3337, 3433), (15.4, -83.8)), 'corn': ((3492, 3940), (12.17, -83.04)),
    'san_juan_norte': ((3443, 3975), (10.93, -83.68)), 'utila': ((2655, 3155), (16.1, -86.93)),
    'roatan': ((2786, 3143), (16.35, -86.45)), 'guanaja': ((2951, 3056), (16.47, -85.88)),
    'swan': ((3463, 3008), (17.4, -83.93)), 'serranilla': ((4062, 3095), (15.85, -79.85)),
    'serrana': ((4178, 3443), (14.3, -80.3)), 'providencia': ((3888, 3733), (13.35, -81.37)),
    'san_andres': ((3850, 3874), (12.55, -81.7)), 'roncador': ((4124, 3752), (13.57, -80.08)),
    'quita_sueno': ((4035, 3600), (14.3, -81.15)), 'dulce': ((2254, 3203), (15.83, -88.75)),
    'bocas': ((3647, 4187), (9.35, -82.2)), 'chagres': ((3889, 4266), (9.32, -80.0)),
    'san_blas_pa': ((4207, 4203), (9.57, -78.97)), 'pinos_pa': ((4275, 4284), (9.0, -77.75)),
    'tiburon_pa': ((4410, 4385), (8.67, -77.35)), 'caribana': ((4488, 4381), (8.62, -76.9)),
    'uraba': ((4480, 4640), (8.0, -76.85)),
    'san_bernardo': ((4662, 4158), (9.75, -75.85)), 'tolu': ((4645, 4273), (9.53, -75.58)),
    'magdalena': ((4978, 3975), (11.1, -74.85)),
    'cabo_blanco': ((2825, 4284), (9.55, -85.12)), 'burica': ((3280, 4470), (8.03, -82.88)),
    'realejo': ((2377, 3881), (12.45, -87.17)), 'velas': ((2690, 4200), (10.35, -85.87)),
    'coiba': ((3550, 4609), (7.45, -81.75)), 'mala': ((3898, 4680), (7.47, -80.0)),
    'mariato': ((3763, 4671), (7.2, -80.88)),
    'perlas': ((4111, 4555), (8.4, -79.0)), 'garachine': ((4207, 4729), (8.07, -78.42)),
    'pinas': ((4217, 4777), (7.55, -78.2)), 'san_miguel': ((4186, 4662), (8.25, -78.3)),
    'acajutla': ((1938, 3640), (13.58, -89.83)), 'fonseca': ((2191, 3773), (13.3, -87.7)),
    'vela': ((5542, 3798), (12.2, -72.17)), 'gallinas': ((5750, 3729), (12.46, -71.67)),
    'espada': ((5806, 3758), (12.08, -71.12)), 'monjes': ((5846, 3750), (12.4, -70.9)),
    'aruba': ((5958, 3726), (12.5, -69.97)), 'san_roman': ((5945, 3814), (12.2, -70.0)),
    'adicora': ((6006, 3894), (11.95, -69.8)),
    'golfe_coro': ((5982, 3974), (11.4, -69.9)), 'barre_maracaibo': ((5942, 3974), (11.0, -71.6)),
    'castilletes': ((5769, 3854), (11.85, -71.33)), 'coro': ((6037, 3979), (11.46, -69.57)),
    'bonaire': ((6297, 3745), (12.2, -68.27)), 'aves_sotavento': ((6414, 3758), (12.0, -67.5)),
    'roques': ((6526, 3825), (11.85, -66.7)), 'orchila': ((6614, 3811), (11.8, -66.15)),
    'blanquilla': ((6862, 3806), (11.85, -64.6)), 'tortuga': ((6758, 3913), (10.93, -65.3)),
    'testigos': ((7123, 3891), (11.38, -63.1)), 'frailes': ((7030, 3870), (11.2, -63.75)),
    'araya': ((6854, 4043), (10.6, -64.3)),
    'tres_puntas': ((7102, 4006), (10.75, -62.7)), 'paria': ((7294, 4006), (10.72, -61.85)),
    'galera': ((7502, 3958), (10.83, -60.9)), 'galeota': ((7494, 4086), (10.14, -61.0)),
    'icacos': ((7310, 4126), (10.05, -61.93)), 'tobago': ((7542, 3886), (11.25, -60.7)),
    'codera': ((6598, 4038), (10.58, -66.07)),
    'manamo': ((7306, 4233), (9.9, -62.25)), 'boca_grande': ((7580, 4330), (8.65, -60.6)),
    'waini': ((7777, 4361), (8.4, -59.8)), 'pomeroon': ((7827, 4447), (7.6, -58.75)),
    'essequibo': ((7876, 4533), (6.95, -58.4)), 'berbice': ((7975, 4619), (6.35, -57.5)),
    'corantijn': ((8025, 4619), (5.98, -57.1)),
    'suriname': ((8248, 4576), (5.95, -55.2)), 'marowijne': ((8396, 4576), (5.75, -53.97)),
    'anguilla': ((6945, 2706), (18.2, -63.05)), 'barbuda': ((7254, 2790), (17.62, -61.8)),
    'sainte_lucie_ant': ((7344, 3435), (13.9, -61.0)), 'dominique': ((7293, 3174), (15.42, -61.35)),
    'saint_vincent': ((7326, 3564), (13.25, -61.2)), 'sainte_croix': ((6810, 2835), (17.73, -64.75)),
    'aves': ((6891, 3210), (15.67, -63.62)),
    'porto_rico_o': ((6324, 2715), (18.36, -67.27)), 'porto_rico_e': ((6675, 2736), (18.27, -65.62)),
    'engano': ((6165, 2760), (18.61, -68.32)), 'saona': ((6135, 2820), (18.1, -68.6)),
    'frances_viejo': ((5960, 2540), (19.67, -69.93)), 'tiburon': ((5094, 2790), (18.36, -74.46)),
    'beata': ((5574, 2916), (17.6, -71.42)), 'saint_nicolas': ((5245, 2570), (19.83, -73.42)),
    'navassa': ((5025, 2844), (18.4, -75.02)), 'grand_cayman': ((3900, 2514), (19.3, -81.25)),
    'petit_cayman': ((4060, 2527), (19.7, -80.05)), 'negril': ((4455, 2844), (18.27, -78.37)),
    'morant': ((4890, 2856), (17.92, -76.19)),
}


def lire_js(nom, expression):
    code = (f"const fs=require('fs');const vm=require('vm');"
            f"vm.runInThisContext(fs.readFileSync('js/{nom}','utf8'));"
            f"process.stdout.write(JSON.stringify({expression}));")
    return json.loads(subprocess.run(['node', '-e', code], cwd=RACINE, capture_output=True,
                                     text=True, encoding='utf-8', check=True).stdout)


def points_de_calage():
    """Noms, (longitude, latitude) et pixels de tous les repères."""
    villes = lire_js('villes-data.js', "Object.fromEntries(VILLES.map(v=>[v.id,v.rade||v.coords]))")
    noms = list(PORTS) + list(REPERES)
    geo = [[lon, lat] for lat, lon in PORTS.values()] + [[lon, lat] for _, (lat, lon) in REPERES.values()]
    px = [villes[p] for p in PORTS] + [list(p) for p, _ in REPERES.values()]
    return noms, np.array(geo, float), np.array(px, float)


def ajuster(geo, px, lissage=3.0):
    return RBFInterpolator(geo, px, kernel='thin_plate_spline', smoothing=lissage)
