#!/usr/bin/env python3
"""Check the site's data against the pages, the way the CI does.

Run from the repository root::

    python3 scripts/check_projets.py

What it refuses:
  * a project whose `pole` is not declared in _data/poles.yml
  * two projects sharing a slug
  * a missing or misspelt mandatory field
  * an unknown status
  * an internal `page` with no file carrying that permalink
  * a pôle declared in _data/poles.yml with no page of its own
  * a language key missing from a `resume` map
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
STATUSES = {"publie", "en-cours", "idee"}
REQUIRED = {"slug", "nom", "pole", "statut", "resume"}

errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def front_matter(path: Path) -> dict:
    """Read a markdown file's YAML front matter, {} when it has none."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    _, _, rest = text.partition("---\n")
    raw, _, _ = rest.partition("\n---")
    return yaml.safe_load(raw) or {}


def main() -> int:
    poles = yaml.safe_load((ROOT / "_data" / "poles.yml").read_text(encoding="utf-8"))
    projets = yaml.safe_load((ROOT / "_data" / "projets.yml").read_text(encoding="utf-8"))
    langues = yaml.safe_load((ROOT / "_data" / "langues.yml").read_text(encoding="utf-8"))

    codes = [lang["code"] for lang in langues]
    pole_ids = {pole["id"] for pole in poles}

    # Every permalink the site actually serves, so a `page` reference can be
    # checked without building the site.
    permalinks = {
        fm["permalink"]
        for path in ROOT.glob("**/*.md")
        if "_site" not in path.parts
        for fm in [front_matter(path)]
        if fm.get("permalink")
    }

    for pole in poles:
        if pole["page"] not in permalinks:
            fail(f"pôle {pole['id']}: aucune page ne porte le permalink {pole['page']}")
        for code in codes:
            if code not in (pole.get("resume") or {}):
                fail(f"pôle {pole['id']}: resume.{code} manquant")

    seen: set[str] = set()
    for projet in projets:
        missing = REQUIRED - projet.keys()
        if missing:
            fail(f"projet {projet.get('slug', '?')}: champs manquants {sorted(missing)}")
            continue

        slug = projet["slug"]
        if slug in seen:
            fail(f"projet {slug}: slug en double")
        seen.add(slug)

        if projet["pole"] not in pole_ids:
            fail(f"projet {slug}: pôle inconnu {projet['pole']!r}")
        if projet["statut"] not in STATUSES:
            fail(f"projet {slug}: statut inconnu {projet['statut']!r}")
        for code in codes:
            if not (projet["resume"] or {}).get(code):
                fail(f"projet {slug}: resume.{code} manquant")
        if projet.get("page") and projet["page"] not in permalinks:
            fail(f"projet {slug}: aucune page ne porte le permalink {projet['page']}")

    # A pôle with no project renders an empty table: worth saying, not fatal.
    for pole in poles:
        if not any(p["pole"] == pole["id"] for p in projets):
            print(f"note: le pôle {pole['id']} n'a aucun projet", file=sys.stderr)

    if errors:
        print(f"{len(errors)} problème(s) :", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"OK : {len(projets)} projets, {len(poles)} pôles, {len(codes)} langue(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
