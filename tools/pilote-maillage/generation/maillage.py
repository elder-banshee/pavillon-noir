"""Triangulation contrainte et raffinement d'un domaine polygonal (module).

Fonctions reprises à l'identique de Prompts/Pilote-Etape-2/generer.py : triangulation
de Delaunay contrainte (Shapely/GEOS), raffinement par subdivision des côtés longs
(au large) et près des côtes, graphe d'adjacence et composantes connexes.
"""

import gzip
import json
import math
from collections import defaultdict, deque

import numpy as np
import shapely as sh

LARGE_PX = 320.0
COTE_PX = 128.0
RAYON_COTE_PX = 72.0
PASSES_MAX = 10


def json_bytes(data):
    return (json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode()


def ecrire(path, data):
    contenu = json_bytes(data)
    if path.suffix == ".gz":
        contenu = gzip.compress(contenu, compresslevel=6, mtime=0)
    path.write_bytes(contenu)
    return len(contenu)


def lire(path):
    contenu = path.read_bytes()
    return json.loads(gzip.decompress(contenu) if path.suffix == ".gz" else contenu)


def contours(domaine):
    parts = sorted(sh.get_parts(domaine), key=lambda p: (-p.area, p.bounds))
    if not parts or any(p.geom_type != "Polygon" or not p.is_valid for p in parts):
        raise ValueError("Le domaine doit être une collection de polygones valides.")
    return parts


def cote(a, b):
    return (a, b) if a < b else (b, a)


def cotes(triangle):
    a, b, c = triangle
    return cote(a, b), cote(b, c), cote(c, a)


def trianguler(domaine):
    sommets = []
    ids = {}

    def id_point(xy):
        if xy not in ids:
            ids[xy] = len(sommets)
            sommets.append(xy)
        return ids[xy]

    cellules = []
    for p in contours(domaine):
        for t in sh.get_parts(sh.constrained_delaunay_triangles(p)):
            coords = list(sh.orient_polygons(t).exterior.coords)[:-1]
            if len(coords) != 3 or t.area <= 0:
                raise ValueError("La triangulation doit produire des triangles d’aire positive.")
            cellules.append(tuple(id_point(xy) for xy in coords))
    return sommets, cellules, id_point


def couper_triangle(t, milieux, sommets):
    ar = cotes(t)
    trouve = [i for i, e in enumerate(ar) if e in milieux]
    if not trouve:
        return [t]
    if len(trouve) == 3:
        a, b, c = t
        x, y, z = [milieux[e] for e in ar]
        return [(a, x, z), (x, b, y), (z, y, c), (x, y, z)]
    if len(trouve) == 1:
        i = trouve[0]
        a, b, c = t[i:] + t[:i]
        x = milieux[cote(a, b)]
        return [(a, x, c), (x, b, c)]
    i = (next(i for i, e in enumerate(ar) if e not in milieux) + 1) % 3
    a, b, c = t[i:] + t[:i]
    x, y = milieux[cote(a, b)], milieux[cote(b, c)]
    if math.dist(sommets[a], sommets[y]) <= math.dist(sommets[x], sommets[c]):
        return [(x, b, y), (a, x, y), (a, y, c)]
    return [(x, b, y), (a, x, c), (x, y, c)]


def raffiner(domaine, sommets, triangles, id_point):
    frontiere = domaine.boundary
    gardees = set()
    # La cible de taille se mesure au milieu de l’arête. Une subdivision peut
    # déplacer ce milieu de part et d’autre de la bande côtière à la passe suivante.
    # Une limite de passes fixe le coût du générateur et laisse les critères
    # de couverture et d’adjacence décider de la validité du résultat.
    for _ in range(PASSES_MAX):
        a_examiner = sorted({e for t in triangles for e in cotes(t)} - gardees)
        if not a_examiner:
            return triangles
        xy = np.asarray(sommets)
        i, j = np.asarray(a_examiner).T
        longueurs = np.linalg.norm(xy[i] - xy[j], axis=1)
        milieux_xy = (xy[i] + xy[j]) / 2
        a_couper = longueurs > LARGE_PX
        candidates = np.flatnonzero((longueurs > COTE_PX) & ~a_couper)
        if candidates.size:
            distances = sh.distance(sh.points(milieux_xy[candidates]), frontiere)
            a_couper[candidates] = distances <= RAYON_COTE_PX
        milieux = {}
        for edge, couper, milieu in zip(a_examiner, a_couper, milieux_xy):
            if couper:
                milieux[edge] = id_point(tuple(float(x) for x in milieu))
            else:
                gardees.add(edge)
        if not milieux:
            return triangles
        triangles = [enfant for t in triangles for enfant in couper_triangle(t, milieux, sommets)]
    return triangles


def construire_graphe(triangles):
    voisins = [[-1, -1, -1] for _ in triangles]
    ar = defaultdict(list)
    for i, triangle in enumerate(triangles):
        for j, edge in enumerate(cotes(triangle)):
            ar[edge].append((i, j))
    for owners in ar.values():
        if len(owners) == 2:
            (a, s), (b, t) = owners
            voisins[a][s], voisins[b][t] = b, a
        elif len(owners) != 1:
            raise ValueError("Une arête est incidente à plus de deux triangles.")
    groupes = [-1] * len(triangles)
    sizes = []
    for depart, group_id in enumerate(groupes):
        if group_id >= 0:
            continue
        group_id = len(sizes)
        groupes[depart] = group_id
        a_visiter = deque([depart])
        taille = 0
        while a_visiter:
            a = a_visiter.popleft()
            taille += 1
            for b in voisins[a]:
                if b >= 0 and groupes[b] < 0:
                    groupes[b] = group_id
                    a_visiter.append(b)
        sizes.append(taille)
    return voisins, groupes, sizes
