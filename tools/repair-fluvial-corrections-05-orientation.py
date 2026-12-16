"""Répare l'orientation de deux courbes du lot corrections-05 déjà fusionné."""
from pathlib import Path
import hashlib
import json
import re
import xml.etree.ElementTree as ET

from svgpathtools import parse_path

REPO = Path(__file__).resolve().parents[1]
BASE = REPO.parent / "Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14"
FILE = BASE / "pavillon-noir-reference-fluviale.svg"
USER = BASE / "pavillon-noir-reference-fluviale-corrections.svg"
REPORT = BASE / "corrections-05-suivi.json"
text = FILE.read_text(encoding="utf-8")
before = text
user_bytes = USER.read_bytes()
root = ET.fromstring(text)
user_root = ET.fromstring(user_bytes)
paths = lambda tree: {element.get("id"): element for element in tree.iter() if element.tag.endswith("path")}
main_paths, user_paths = paths(root), paths(user_root)
sources = {"cheapo-r-b": "cheapo-r-b_1_", "f-98-73-b-main": "f-98-73-b-main"}
confirmed_positions = {"s-maria-river-main": "embouchure", "tuquesa-main": "confluence"}


def escape(value):
    return str(value).replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


for identifier, source in sources.items():
    attributes = {
        key.replace("{http://www.inkscape.org/namespaces/inkscape}", "inkscape:"): value
        for key, value in main_paths[identifier].attrib.items()
    }
    attributes["d"] = parse_path(user_paths[source].get("d")).reversed().d()
    replacement = "<path " + " ".join(f'{key}="{escape(value)}"' for key, value in attributes.items()) + "/>"
    pattern = r'<path\b(?=[^>]*\sid="' + re.escape(identifier) + r'")[^>]*/>'
    text, count = re.subn(pattern, lambda _: replacement, text)
    if count != 1:
        raise ValueError((identifier, count))

for identifier, position_type in confirmed_positions.items():
    attributes = {
        key.replace("{http://www.inkscape.org/namespaces/inkscape}", "inkscape:"): value
        for key, value in main_paths[identifier].attrib.items()
    }
    attributes.pop("data-review-required", None)
    attributes["stroke"] = "#168046"
    attributes["data-position-confirmed-by-user"] = "2026-12-14"
    attributes["data-position-confirmation-type"] = position_type
    alignment_key = "data-mouth-cell-alignment" if position_type == "embouchure" else "data-connection-cell-alignment"
    attributes[alignment_key] = "position-confirmee-utilisateur"
    replacement = "<path " + " ".join(f'{key}="{escape(value)}"' for key, value in attributes.items()) + "/>"
    pattern = r'<path\b(?=[^>]*\sid="' + re.escape(identifier) + r'")[^>]*/>'
    text, count = re.subn(pattern, lambda _: replacement, text)
    if count != 1:
        raise ValueError((identifier, count))

after = ET.fromstring(text)
after_paths = paths(after)
for identifier, source in sources.items():
    if parse_path(after_paths[identifier].get("d")).d() != parse_path(user_paths[source].get("d")).reversed().d():
        raise ValueError(identifier)
if USER.read_bytes() != user_bytes:
    raise ValueError("Le fichier utilisateur a été modifié")
FILE.write_text(text, encoding="utf-8", newline="\n")
report = json.loads(REPORT.read_text(encoding="utf-8"))
report["beforeOrientationRepairSha256"] = hashlib.sha256(before.encode()).hexdigest()
report["afterSha256"] = hashlib.sha256(text.encode()).hexdigest()
report["confirmedUnchanged"] = []
report["confirmedPositions"] = confirmed_positions
for change in report["changes"]:
    if change["svgId"] in sources:
        change.pop("geometryCopiedExactly", None)
        change["geometryPreserved"] = True
        change["directionReversedToUpstreamDownstream"] = True
REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"reoriented": list(sources), "confirmedPositions": confirmed_positions, "afterSha256": report["afterSha256"]}, ensure_ascii=False))
