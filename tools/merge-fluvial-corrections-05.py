"""Intègre les corrections graphiques Panama–Darién sans altérer la source utilisateur."""
from pathlib import Path
import hashlib
import json
import math
import re
import xml.etree.ElementTree as ET

from shapely import make_valid
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
from svgpathtools import parse_path

REPO = Path(__file__).resolve().parents[1]
BASE = REPO.parent / "Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14"
USER = BASE / "pavillon-noir-reference-fluviale-corrections.svg"
FILE = BASE / "pavillon-noir-reference-fluviale.svg"
REPORT = BASE / "corrections-05-suivi.json"

before = FILE.read_text(encoding="utf-8")
user_before = USER.read_bytes()
text = before
main_root = ET.fromstring(before)
user_root = ET.fromstring(user_before)


def paths(root):
    return {element.get("id"): element for element in root.iter() if element.tag.endswith("path")}


main_paths = paths(main_root)
user_paths = paths(user_root)
if user_root.get("viewBox") != "0 0 8500 5320" or any(element.get("transform") for element in user_root.iter()):
    raise ValueError("Le repère ou les transformations de l'export utilisateur doivent être contrôlés")

geometry_sources = {
    "tucuti-main": "tucuti-main_2_",
    "tuira-main": "tuira-main_1_",
    "cheapo-r-b": "cheapo-r-b_1_",
    "f-98-73-b-main": "f-98-73-b-main",
    "congo-r-main": "congo-r-main_2_",
}
reverse_to_upstream_downstream = {"cheapo-r-b", "f-98-73-b-main"}
required_main = set(geometry_sources) | {
    "repere-cotier-053-lot09",
    "repere-cotier-050-lot09",
    "repere-cotier-051-lot09",
    "repere-cotier-054-lot09",
    "repere-cotier-060-lot09",
    "axe-a-identifier-057",
    "axe-a-identifier-058",
    "axe-a-identifier-059",
    "axe-a-identifier-062",
    "axe-a-identifier-063",
    "axe-a-identifier-064",
    "axe-a-identifier-065",
    "axe-a-identifier-066",
    "axe-a-identifier-067",
    "axe-a-identifier-068",
}
missing = sorted(required_main - main_paths.keys())
if missing:
    raise ValueError(f"Correction déjà appliquée ou éléments principaux absents : {missing}")
missing = sorted((set(geometry_sources.values()) | {"sholes-main"}) - user_paths.keys())
if missing:
    raise ValueError(f"Géométries absentes de l'export utilisateur : {missing}")

data = json.loads((BASE / "diagnostic-reseau.json").read_text(encoding="utf-8"))
water = unary_union(
    [make_valid(Polygon(entry["zone"]["exterior"], entry["zone"].get("holes", []))) for entry in data["bounds"].values()]
)


def attrs(element):
    return {
        key.replace("{http://www.inkscape.org/namespaces/inkscape}", "inkscape:"): value
        for key, value in element.attrib.items()
    }


def escape(value):
    return str(value).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def tag(attributes):
    return "<path " + " ".join(f'{key}="{escape(value)}"' for key, value in attributes.items()) + "/>"


def substitute(identifier, replacement):
    global text
    pattern = r'<path\b(?=[^>]*\sid="' + re.escape(identifier) + r'")[^>]*/>'
    text, count = re.subn(pattern, lambda _: replacement, text)
    if count != 1:
        raise ValueError((identifier, count))


def containing_cells(point):
    result = []
    radius = data["radius"]
    for key, cell in data["cells"].items():
        dx, dy = abs(point.real - cell["x"]), abs(point.imag - cell["y"])
        if dx <= math.sqrt(3) * radius / 2 + 1e-8 and dy <= radius - dx / math.sqrt(3) + 1e-8:
            result.append(key)
    return result


changes = []
for identifier, source in geometry_sources.items():
    updated = attrs(main_paths[identifier])
    source_curve = parse_path(user_paths[source].get("d"))
    updated["d"] = source_curve.reversed().d() if identifier in reverse_to_upstream_downstream else source_curve.d()
    updated["data-user-revision-source"] = source
    if identifier == "cheapo-r-b":
        updated["data-source-id"] = "axe-a-identifier-055 axe-a-identifier-066"
        updated["data-user-revision"] = "fusion-066"
    elif identifier == "congo-r-main":
        updated["data-source-id"] = "axe-a-identifier-051 axe-a-identifier-062"
        updated["data-user-revision"] = "complement-062"
    elif identifier == "f-98-73-b-main":
        updated["data-user-revision"] = "remplacement-par-repere-cotier-053-lot09"
    elif identifier == "tucuti-main":
        updated["data-user-revision"] = "redessin"
    elif identifier == "tuira-main":
        updated["data-user-revision"] = "terminal-redessine"
    substitute(identifier, tag(updated))
    changes.append({
        "svgId": identifier,
        "sourceId": source,
        "geometryPreserved": True,
        "directionReversedToUpstreamDownstream": identifier in reverse_to_upstream_downstream,
    })

sholes_meta = data["courses"]["sholes-main"]
sholes_curve = parse_path(user_paths["sholes-main"].get("d")).reversed()
sholes_end = sholes_curve.end
sholes_cells = containing_cells(sholes_end)
sholes_mouth = next(entry["cellKey"] for entry in data["mouths"] if entry["courseId"] == "sholes-main")
if sholes_mouth not in sholes_cells or not water.covers(Point(sholes_end.real, sholes_end.imag)):
    raise ValueError(("sholes-main", sholes_end, sholes_mouth, sholes_cells))
sholes_attrs = {
    "id": "sholes-main",
    "inkscape:label": sholes_meta["riverId"],
    "data-course-id": "sholes-main",
    "data-watercourse-id": sholes_meta["watercourseId"],
    "data-river-name": sholes_meta["riverId"],
    "data-branch": sholes_meta["branch"],
    "data-source-id": "axe-a-identifier-050",
    "data-status": "identifie",
    "data-direction": "amont-aval",
    "data-batch": "09-correction-05",
    "data-user-revision-source": "sholes-main",
    "data-user-revision": "decoupe-et-renommage-repere-cotier-050-lot09",
    "d": sholes_curve.d(),
    "fill": "none",
    "stroke": "#168046",
    "stroke-width": "2.5",
    "data-mouth-cell": sholes_mouth,
    "data-geometric-mouth-cells": " ".join(sholes_cells),
    "data-mouth-cell-alignment": "conforme",
    "data-mouth-mask-check": "dans-masque-sans-prolongement",
    "data-mouth-extension-policy": "ne-pas-prolonger-vers-le-large",
}
substitute("repere-cotier-050-lot09", tag(sholes_attrs))
changes.append({
    "svgId": "sholes-main",
    "sourceId": "sholes-main",
    "replaces": "repere-cotier-050-lot09",
    "mouthCell": sholes_mouth,
    "geometricMouthCells": sholes_cells,
    "endpoint": [sholes_end.real, sholes_end.imag],
    "insideMask": True,
    "geometryPreserved": True,
    "directionReversedToUpstreamDownstream": True,
})

removed = [
    "repere-cotier-053-lot09",
    "repere-cotier-051-lot09",
    "repere-cotier-054-lot09",
    "repere-cotier-060-lot09",
    "axe-a-identifier-057",
    "axe-a-identifier-058",
    "axe-a-identifier-059",
    "axe-a-identifier-062",
    "axe-a-identifier-063",
    "axe-a-identifier-064",
    "axe-a-identifier-065",
    "axe-a-identifier-066",
    "axe-a-identifier-067",
    "axe-a-identifier-068",
]
for identifier in removed:
    substitute(identifier, "")

after_root = ET.fromstring(text)
after_paths = paths(after_root)
all_ids = [element.get("id") for element in after_root.iter() if element.get("id")]
if len(all_ids) != len(set(all_ids)):
    raise ValueError("IDs dupliqués après fusion")

allowed = set(geometry_sources) | set(removed) | {"repere-cotier-050-lot09", "repere-cotier-053-lot09", "sholes-main"}
for identifier, element in main_paths.items():
    if identifier not in allowed and element.attrib != after_paths[identifier].attrib:
        raise ValueError(f"Élément hors périmètre modifié : {identifier}")
for identifier, source in geometry_sources.items():
    source_curve = parse_path(user_paths[source].get("d"))
    expected = source_curve.reversed().d() if identifier in reverse_to_upstream_downstream else source_curve.d()
    if parse_path(after_paths[identifier].get("d")).d() != expected:
        raise ValueError(f"Géométrie orientée non conservée : {identifier}")
if parse_path(after_paths["sholes-main"].get("d")).d() != sholes_curve.d():
    raise ValueError("Géométrie orientée non conservée : sholes-main")
if any(identifier in after_paths for identifier in set(removed)):
    raise ValueError("Un élément supprimé subsiste")
if USER.read_bytes() != user_before:
    raise ValueError("Le fichier utilisateur a été modifié")
for element_type in ("image", "circle"):
    before_elements = [element.attrib for element in main_root.iter() if element.tag.endswith("}" + element_type)]
    after_elements = [element.attrib for element in after_root.iter() if element.tag.endswith("}" + element_type)]
    if before_elements != after_elements:
        raise ValueError(f"Éléments {element_type} modifiés")

report = {
    "date": "2026-12-14",
    "source": str(USER),
    "userSha256": hashlib.sha256(user_before).hexdigest(),
    "sourceCorrectionsUntouched": True,
    "beforeSha256": hashlib.sha256(before.encode()).hexdigest(),
    "afterSha256": hashlib.sha256(text.encode()).hexdigest(),
    "changes": changes,
    "removed": removed,
    "confirmedUnchanged": ["s-maria-river-main", "tuquesa-main"],
    "siteDataUnchanged": True,
}
FILE.write_text(text, encoding="utf-8", newline="\n")
REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps(report, ensure_ascii=False, indent=2))
