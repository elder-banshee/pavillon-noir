"""Étape 2 de la génération du maillage : domaines polygonaux navigables.

Construit, à partir de sortie/sources.json, l'eau maritime (union du masque
ZONES_OCEAN_BOUNDS, contours interprétés selon la règle de parité du pilote) et
l'emprise praticable de chaque surface fluviale ou lac maritime (surface ∩ masque,
moins les îlots qu'elle contient). Écrit sortie/domaines.geojson.
Repris de Prompts/Pilote-Etape-0/inventorier.py (partie nécessaire à la génération ;
les audits de l'inventaire initial n'y sont pas repris).

    python -B tools/pilote-maillage/generation/domaines.py
"""

import json
from pathlib import Path

import shapely as sh
from shapely.geometry import LineString, MultiPolygon, Polygon, mapping
from shapely.ops import polygonize

ROOT = Path(__file__).resolve().parent
SORTIE = ROOT / "sortie"
EMPTY = MultiPolygon()


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, data):
    with path.open("w", encoding="utf-8", newline="\n") as out:
        json.dump(data, out, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
        out.write("\n")


def polygons(geom):
    if geom.is_empty:
        return []
    if geom.geom_type == "Polygon":
        return [geom]
    return [part for item in getattr(geom, "geoms", []) for part in polygons(item)]


def polygonal(geom):
    return sh.union_all(polygons(geom)) if not geom.is_empty else EMPTY


def ordered(geom):
    return sorted(polygons(geom), key=lambda p: (-p.area, p.bounds))


def info(geom):
    return {"aire_px2": round(geom.area, 6), "bbox": geom.bounds,
            "repere": list(geom.representative_point().coords[0])}


def feature(geom, **props):
    return {"type": "Feature", "geometry": mapping(geom), "properties": props}


def parity(x, y, rings):
    inside = False
    for ring in rings:
        for (ax, ay), (bx, by) in zip(ring, ring[1:] + ring[:1]):
            if (ay > y) != (by > y) and x < ax + (bx - ax) * (y - ay) / (by - ay):
                inside = not inside
    return inside


def faces(rings):
    """Interprète les contours selon la parité du pilote, y compris si invalides."""
    lines = [LineString(ring + ring[:1]) for ring in rings]
    result = []
    for face in polygonize(sh.union_all(lines)):
        p = face.representative_point()
        if parity(p.x, p.y, rings):
            result.append(face)
    return sh.union_all(result)


def read_polygon(rings, anomalies, name):
    source = Polygon(rings[0], rings[1:])
    if source.is_valid and not source.is_empty:
        return source
    anomalies.append(name)
    return faces(rings)


def main():
    d = load(SORTIE / "sources.json")
    anomalies = []
    masks = [read_polygon(m["rings"], anomalies, m["id"]) for m in d["masks"]]
    mask = sh.union_all(masks)
    land_items = [(x["id"], read_polygon([x["points"]], anomalies, x["id"])) for x in d["lands"]]
    marine = polygonal(mask)
    comps_marine = ordered(marine)
    layer = [feature(p, couche="mer", id=i, **info(p)) for i, p in enumerate(comps_marine, 1)]
    for s in d["rails"]["surfaces"]:
        source = read_polygon([s["points"]], anomalies, s["id"])
        # Le pilote sélectionne les îlots par boîte englobante, terre augmentée de 4 px.
        xmin, ymin, xmax, ymax = source.bounds
        islands = []
        for name, land in land_items:
            if land.is_empty:
                continue
            a, b, c, e = land.bounds
            if a - 4 >= xmin and b - 4 >= ymin and c + 4 <= xmax and e + 4 <= ymax:
                if land.intersection(source).area > 0:
                    islands.append((name, land))
        wet = polygonal(source.intersection(mask).difference(sh.union_all([p for _, p in islands])))
        # Lacs et surfaces sont des étiquettes intérieures au masque.
        runtime = polygonal(source.intersection(marine)) if s.get("maritime") else wet
        layer.append(feature(runtime, couche="lac-maritime-existant" if s.get("maritime") else "surface-fluviale",
                             id=s["id"], cours=s["courseId"]))
    write(SORTIE / "domaines.geojson", {"type": "FeatureCollection", "features": layer})
    print(json.dumps({"composantesMer": len(comps_marine), "surfaces": len(d["rails"]["surfaces"]),
                      "contoursInterpretesParParite": len(anomalies)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
