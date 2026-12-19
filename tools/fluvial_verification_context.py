"""Contexte des sources utilisateur courantes ; archives historiques inchangées."""
import json

def protected_user_hashes(base, fallback):
    latest = base/'Audit-OCEAN/Integration-Orenoque-46/integration-46.json'
    if latest.exists():
        return json.loads(latest.read_text(encoding='utf-8'))['sourcesSVGProtegees']
    latest = base/'Audit-OCEAN/Revision-Orenoque-43/revision-43.json'
    if latest.exists():
        return json.loads(latest.read_text(encoding='utf-8'))['sourcesSVGProtegees']
    return fallback
