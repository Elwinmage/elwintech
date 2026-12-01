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
  * a language key missing from a `resume` map, or from the `noms` of a pôle
  * a language of _data/langues.yml whose `drapeau` is not a file of
    assets/drapeaux/
  * a language of _data/langues.yml without its _langues/<code>.yml, its block
    in _data/interface.yml, its `exclude` entries or its place in the workflow
  * a translated page that disagrees with its French original (`lang`,
    permalink, menu position, pôle) or whose `parent` is not the title of its
    pôle in that language: it would drop out of the menu
  * a translated page with no French original

A page that exists in French only is not an error: visitors of the other
languages are sent to the French one. It is listed as a note.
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
# Pages of one language, relative to its folder (the root for the default
# language, <code>/ for the others). README.md and the like are not published.
PAGE_GLOBS = ("index.md", "poles/*.md", "projets/*.md")
# Front matter a translation must share with its French original.
SAME_KEYS = ("layout", "nav_order", "permalink", "has_children", "pole")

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


def pages(folder: Path = ROOT) -> list[Path]:
    """Pages of the language living in `folder`."""
    found: list[Path] = []
    for pattern in PAGE_GLOBS:
        found += sorted(folder.glob(pattern))
    return found


def check_pages(folder: Path = ROOT) -> dict[str, dict]:
    """Layout and images of the pages of one language.

    Returns their front matter, by permalink.
    """
    served: dict[str, dict] = {}
    for path in pages(folder):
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
            served[fm["permalink"]] = {**fm, "_path": str(rel)}

        text = path.read_text(encoding="utf-8")
        # Direct references: {{ site.racine }}/assets/... (shared by every language)
        for target in re.findall(r"\{\{\s*site\.racine\s*\}\}(/assets/[^\s\"')]+)", text):
            if not (ROOT / target.lstrip("/")).is_file():
                fail(f"{rel}: image introuvable {target}")
        if re.search(r"'/assets/[^']+'\s*\|\s*relative_url", text):
            fail(f"{rel}: image en `relative_url` : écrire {{{{ site.racine }}}}/assets/… (les images sont à la racine du site, pas dans le dossier de la langue)")
        # Galleries: dossier="x" images="a.png|caption;b.png|caption"
        for call in re.findall(r"\{%-?\s*include\s+galerie\.html\s+(.*?)-?%\}", text, flags=re.S):
            params = dict(re.findall(r'(\w+)="([^"]*)"', call))
            folder = Path("assets") / "images" / params.get("dossier", "")
            for entry in params.get("images", "").split(";"):
                name = entry.split("|")[0].strip()
                if name and not (ROOT / folder / name).is_file():
                    fail(f"{rel}: image de galerie introuvable {folder / name}")
    return served


def check_languages(langues: list[dict], poles: list[dict], french: dict[str, dict]) -> int:
    """Settings and pages of every translated language; returns the page count."""
    default = next(lang["code"] for lang in langues if lang.get("defaut"))
    others = [lang for lang in langues if not lang.get("defaut")]
    interface = yaml.safe_load((ROOT / "_data" / "interface.yml").read_text(encoding="utf-8"))
    config = yaml.safe_load((ROOT / "_config.yml").read_text(encoding="utf-8"))
    workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
    loop = re.search(r"for code in ([a-z ]+); do", workflow)
    built = loop.group(1).split() if loop else []

    def keys(node: object, prefix: str = "") -> set[str]:
        if not isinstance(node, dict):
            return {prefix}
        # `peu` is optional: only some languages have a form for 2 to 4.
        return {k for name, value in node.items() if name != "peu" for k in keys(value, f"{prefix}.{name}")}

    reference = keys(interface.get(default) or {})
    count = 0
    for lang in langues:
        code = lang["code"]
        if code not in interface:
            fail(f"langue {code}: bloc manquant dans _data/interface.yml")
        elif keys(interface[code]) != reference:
            diff = sorted(reference ^ keys(interface[code]))
            fail(f"langue {code}: _data/interface.yml n'a pas les mêmes clés que {default} : {diff}")
        # A picture, not an emoji: Windows shows flag emoji as two letters.
        flag = str(lang.get("drapeau") or "")
        if not re.fullmatch(r"[a-z]{2}", flag):
            fail(f"langue {code}: `drapeau` doit être le nom d'un fichier de assets/drapeaux/ (fr, gb…), pas un émoji")
        elif not (ROOT / "assets" / "drapeaux" / f"{flag}.svg").is_file():
            fail(f"langue {code}: drapeau introuvable assets/drapeaux/{flag}.svg")

    for lang in others:
        code = lang["code"]
        folder = ROOT / code
        settings_path = ROOT / "_langues" / f"{code}.yml"
        if not settings_path.is_file():
            fail(f"langue {code}: _langues/{code}.yml manquant")
        else:
            settings = yaml.safe_load(settings_path.read_text(encoding="utf-8"))
            if settings.get("lang") != code:
                fail(f"_langues/{code}.yml: `lang` doit valoir {code}")
            if settings.get("baseurl") != f"{config['baseurl']}{lang['prefixe']}":
                fail(f"_langues/{code}.yml: `baseurl` doit valoir {config['baseurl']}{lang['prefixe']}")
            # Every other language, and the French pages, must stay out of this build.
            wanted = {f"{o['code']}/" for o in others if o is not lang} | {"index.md", "poles/", "projets/"}
            missing = sorted(wanted - set(settings.get("exclude") or []))
            if missing:
                fail(f"_langues/{code}.yml: `exclude` doit contenir {missing}")
        # With the slash: Jekyll excludes by prefix, `de` alone would drop the `default` layout.
        if f"{code}/" not in (config.get("exclude") or []):
            fail(f"_config.yml: `exclude` doit contenir {code}/ (avec la barre finale)")
        if code not in built:
            fail(f".github/workflows/pages.yml: {code} manque dans la boucle de construction")
        for pole in poles:
            if not (pole.get("noms") or {}).get(code):
                fail(f"pôle {pole['id']}: noms.{code} manquant")

        titles = {pole["id"]: pole["noms"].get(code) for pole in poles if pole.get("noms")}
        translated = check_pages(folder)
        count += len(translated)
        for permalink, fm in translated.items():
            rel = fm["_path"]
            original = french.get(permalink)
            if original is None:
                fail(f"{rel}: aucune page française ne porte le permalink {permalink}")
                continue
            if fm.get("lang") != code:
                fail(f"{rel}: `lang` doit valoir {code}")
            for key in SAME_KEYS:
                if fm.get(key) != original.get(key):
                    fail(f"{rel}: `{key}` vaut {fm.get(key)!r}, {original.get(key)!r} dans {original['_path']}")
            if fm.get("pole") and fm.get("parent") != titles.get(fm["pole"]):
                fail(f"{rel}: `parent` doit être {titles.get(fm['pole'])!r}, le nom du pôle en {code}")
            pole_page = next((pole for pole in poles if pole["page"] == permalink), None)
            if pole_page and fm.get("title") != titles.get(pole_page["id"]):
                fail(f"{rel}: `title` doit être {titles.get(pole_page['id'])!r} (noms.{code} du pôle)")
        untranslated = sorted(set(french) - set(translated))
        if untranslated:
            print(f"note: {code}: pages non traduites, servies en français : {' '.join(untranslated)}", file=sys.stderr)
    return count


def main() -> int:
    poles = yaml.safe_load((ROOT / "_data" / "poles.yml").read_text(encoding="utf-8"))
    projets = yaml.safe_load((ROOT / "_data" / "projets.yml").read_text(encoding="utf-8"))
    langues = yaml.safe_load((ROOT / "_data" / "langues.yml").read_text(encoding="utf-8"))

    codes = [lang["code"] for lang in langues]
    pole_ids = {pole["id"] for pole in poles}
    french = check_pages()
    permalinks = set(french)
    translated = check_languages(langues, poles, french)

    # The French project pages name their pôle too: the back link reads it.
    titles = {pole["id"]: pole["nom"] for pole in poles}
    for fm in french.values():
        if fm.get("parent") and fm.get("parent") != titles.get(fm.get("pole")):
            fail(f"{fm['_path']}: `pole` doit être l'identifiant du pôle dont `parent` est le nom")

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
    folders = [ROOT] + [ROOT / lang["code"] for lang in langues if not lang.get("defaut")]
    for folder in folders:
        for path in sorted((folder / "projets").glob("*.md")):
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

    published = len(french)
    print(
        f"OK : {len(projets)} projets, {len(poles)} pôles, {len(codes)} langue(s), "
        f"{published} pages en français, {translated} pages traduites"
    )
    if leftovers:
        print(f"note: pages dépubliées à supprimer : git rm {' '.join(leftovers)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
