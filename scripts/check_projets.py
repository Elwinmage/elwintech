#!/usr/bin/env python3
"""Check the site's data against the pages, the way the CI does.

Run from the repository root::

    python3 scripts/check_projets.py

What it refuses:
  * a page without `layout`: Jekyll would publish it bare, with no menu, no
    style and no way back (it has no implicit default layout)
  * a project whose `poles` is empty or names a pôle missing from _data/poles.yml
  * two projects sharing a slug
  * a missing mandatory field, an unknown status or petal family
  * an `icone` or a page image that is not in assets/
  * a `liens` entry that is not the slug of another project
  * an internal `page` with no file carrying that permalink
  * a page of projets/ that no project points at: it would stay in the menu
    after its project was removed from _data/projets.yml
  * a pôle declared in _data/poles.yml with no page of its own
  * a language key missing from a `resume` map
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent.parent
STATUSES = {"publie", "en-cours", "idee"}
FAMILIES = {"affichage", "integration", "infrastructure", "contenu", "materiel"}
REQUIRED = {"slug", "nom", "poles", "statut", "resume"}
# Folders holding pages; README.md and the like are not published.
PAGE_GLOBS = ("index.md", "poles/*.md", "projets/*.md", "??/**/*.md")

errors: list[str] = []
leftovers: list[str] = []  # unpublished pages waiting for a `git rm`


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


def pages() -> list[Path]:
    found: list[Path] = []
    for pattern in PAGE_GLOBS:
        found += sorted(ROOT.glob(pattern))
    return found


def check_pages() -> set[str]:
    """Layout and images of every page; returns the permalinks served."""
    permalinks: set[str] = set()
    for path in pages():
        rel = path.relative_to(ROOT)
        fm = front_matter(path)
        if fm.get("published") is False:
            # Left behind on purpose: an archive cannot delete a file, so a
            # removed page is unpublished until it is deleted for good.
            leftovers.append(str(rel))
            continue
        if not fm.get("layout"):
            fail(f"{rel}: pas de `layout` dans l'en-tête (la page sortirait nue)")
        if fm.get("permalink"):
            permalinks.add(fm["permalink"])

        text = path.read_text(encoding="utf-8")
        # Direct references: {{ '/assets/...' | relative_url }}
        for target in re.findall(r"'(/assets/[^']+)'\s*\|\s*relative_url", text):
            if not (ROOT / target.lstrip("/")).is_file():
                fail(f"{rel}: image introuvable {target}")
        # Galleries: dossier="x" images="a.png|caption;b.png|caption"
        for call in re.findall(r"\{%-?\s*include\s+galerie\.html\s+(.*?)-?%\}", text, flags=re.S):
            params = dict(re.findall(r'(\w+)="([^"]*)"', call))
            folder = Path("assets") / "images" / params.get("dossier", "")
            for entry in params.get("images", "").split(";"):
                name = entry.split("|")[0].strip()
                if name and not (ROOT / folder / name).is_file():
                    fail(f"{rel}: image de galerie introuvable {folder / name}")
    return permalinks


def main() -> int:
    poles = yaml.safe_load((ROOT / "_data" / "poles.yml").read_text(encoding="utf-8"))
    projets = yaml.safe_load((ROOT / "_data" / "projets.yml").read_text(encoding="utf-8"))
    langues = yaml.safe_load((ROOT / "_data" / "langues.yml").read_text(encoding="utf-8"))

    codes = [lang["code"] for lang in langues]
    pole_ids = {pole["id"] for pole in poles}
    permalinks = check_pages()

    for pole in poles:
        if pole["page"] not in permalinks:
            fail(f"pôle {pole['id']}: aucune page ne porte le permalink {pole['page']}")
        for code in codes:
            if code not in (pole.get("resume") or {}):
                fail(f"pôle {pole['id']}: resume.{code} manquant")

    slugs = [projet.get("slug") for projet in projets]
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

        if not isinstance(projet["poles"], list) or not projet["poles"]:
            fail(f"projet {slug}: `poles` doit être une liste non vide")
        else:
            for pole in projet["poles"]:
                if pole not in pole_ids:
                    fail(f"projet {slug}: pôle inconnu {pole!r}")
        if projet["statut"] not in STATUSES:
            fail(f"projet {slug}: statut inconnu {projet['statut']!r}")
        if projet.get("famille") and projet["famille"] not in FAMILIES:
            fail(f"projet {slug}: famille inconnue {projet['famille']!r}")
        for code in codes:
            if not (projet["resume"] or {}).get(code):
                fail(f"projet {slug}: resume.{code} manquant")
        if projet.get("page") and projet["page"] not in permalinks:
            fail(f"projet {slug}: aucune page ne porte le permalink {projet['page']}")
        if projet.get("icone"):
            if not (ROOT / "assets" / "icones" / projet["icone"]).is_file():
                fail(f"projet {slug}: icône introuvable assets/icones/{projet['icone']}")
            if not projet.get("depot") and not projet.get("page"):
                fail(f"projet {slug}: une icône sans dépôt ni page donne un pétale sans lien")
        for lien in projet.get("liens") or []:
            if lien not in slugs:
                fail(f"projet {slug}: lien vers un projet inconnu {lien!r}")

    # A page nobody points at any more: its project left the data, the page did not.
    referenced = {projet.get("page") for projet in projets}
    for path in sorted((ROOT / "projets").glob("*.md")):
        fm = front_matter(path)
        if fm.get("published") is False:
            continue
        if fm.get("permalink") not in referenced:
            rel = path.relative_to(ROOT)
            fail(f"{rel}: aucun projet ne pointe vers cette page (à supprimer : git rm {rel})")

    # A pôle with no project renders an empty table: worth saying, not fatal.
    for pole in poles:
        if not any(pole["id"] in (p.get("poles") or []) for p in projets):
            print(f"note: le pôle {pole['id']} n'a aucun projet", file=sys.stderr)

    if errors:
        print(f"{len(errors)} problème(s) :", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    published = len(pages()) - len(leftovers)
    print(f"OK : {len(projets)} projets, {len(poles)} pôles, {len(codes)} langue(s), {published} pages")
    if leftovers:
        print(f"note: pages dépubliées à supprimer : git rm {' '.join(leftovers)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
