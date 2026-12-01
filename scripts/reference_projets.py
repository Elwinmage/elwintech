#!/usr/bin/env python3
"""Write, under the title of every project README, the line that ties it to ElwinTech.

The checkouts are expected side by side, like reeftank/scripts/gen_ecosystem.py
expects them; this one finds them next to its own repository::

    python3 elwintech/scripts/reference_projets.py           # write the READMEs
    python3 elwintech/scripts/reference_projets.py --check   # exit 1 when one is out of date

The projects are those of _data/projets.yml that have a repository; a checkout
that is not there is skipped, and named. Every README of a project gets the
line in its own language, with the House View logo and a link to the site in
that language:

  * a project outside ReefTech: "Part of ElwinTech — the whole house in Home
    Assistant…", right under its title
  * a ReefTech project: a second line under its "Part of the ReefTech Project
    Ecosystem" one

A line already there is replaced, so a change of wording here is one run away
from every README.

Four ReefTech repositories write their READMEs with a generator of their own
(scripts/gen_readme.py in ha-reeftank-component, ha-reef-maintenance-component
and ha-reef-blueprints, scripts/make_readme.py in reeftank-catalog). Each one
carries a copy of REEFTECH below: change them together, then --check here says
whether they still agree.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent.parent

SITE = "https://elwinmage.github.io/elwintech"
REEFTANK = "elwinmage.github.io/reeftank"
LOGO = "https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp"

# Repositories of _data/projets.yml that get no line: the site of ReefTech (its
# README only points at the site) and the simulator (a developer tool, with a
# README of another shape).
WITHOUT = {"reeftank", "reefbeat-devices-simulator"}

# Where a repository keeps the README of a language, the first one found wins.
TRANSLATIONS = (
    "doc/{lang}/README.{lang}.md",
    "doc/{lang}/README.md",
    "docs/readme/README.{lang}.md",
    "README.{lang}.md",
)

# How far down the title is looked for, then how far under it the line (or the
# ReefTech one) is.
TOP = 40
HEAD = 12

# Under the title of a project outside ReefTech.
PROJECT = {
    "en": "Part of [**ElwinTech**]({url}) — the whole house in Home Assistant, with its animated 3D view: building, water, aquarium, maintenance and infrastructure.",
    "fr": "Fait partie d'[**ElwinTech**]({url}) — toute la maison dans Home Assistant, avec sa vue 3D animée : bâtiment, eau, aquarium, entretien et infrastructure.",
    "es": "Forma parte de [**ElwinTech**]({url}) — toda la casa en Home Assistant, con su vista 3D animada: edificio, agua, acuario, mantenimiento e infraestructura.",
    "de": "Teil von [**ElwinTech**]({url}) — das ganze Haus in Home Assistant, mit seiner animierten 3D-Ansicht: Gebäude, Wasser, Aquarium, Wartung und Infrastruktur.",
    "pl": "Część [**ElwinTech**]({url}) — cały dom w Home Assistant, z animowanym widokiem 3D: budynek, woda, akwarium, konserwacja i infrastruktura.",
    "pt": "Faz parte do [**ElwinTech**]({url}) — toda a casa no Home Assistant, com a sua vista 3D animada: edifício, água, aquário, manutenção e infraestrutura.",
    "it": "Fa parte di [**ElwinTech**]({url}) — tutta la casa in Home Assistant, con la sua vista 3D animata: edificio, acqua, acquario, manutenzione e infrastruttura.",
    "nl": "Onderdeel van [**ElwinTech**]({url}) — het hele huis in Home Assistant, met zijn geanimeerde 3D-weergave: gebouw, water, aquarium, onderhoud en infrastructuur.",
}

# Under the "Part of the ReefTech Project Ecosystem" line of a ReefTech project.
REEFTECH = {
    "en": "ReefTech is the aquarium side of [**ElwinTech**]({url}) — the whole house in Home Assistant, with its animated 3D view.",
    "fr": "ReefTech est le pôle aquarium d'[**ElwinTech**]({url}) — toute la maison dans Home Assistant, avec sa vue 3D animée.",
    "es": "ReefTech es la parte de acuario de [**ElwinTech**]({url}) — toda la casa en Home Assistant, con su vista 3D animada.",
    "de": "ReefTech ist der Aquarium-Bereich von [**ElwinTech**]({url}) — das ganze Haus in Home Assistant, mit seiner animierten 3D-Ansicht.",
    "pl": "ReefTech to akwarystyczna część [**ElwinTech**]({url}) — cały dom w Home Assistant, z animowanym widokiem 3D.",
    "pt": "O ReefTech é o polo de aquário do [**ElwinTech**]({url}) — toda a casa no Home Assistant, com a sua vista 3D animada.",
    "it": "ReefTech è il polo acquario di [**ElwinTech**]({url}) — tutta la casa in Home Assistant, con la sua vista 3D animata.",
    "nl": "ReefTech is het aquariumdeel van [**ElwinTech**]({url}) — het hele huis in Home Assistant, met zijn geanimeerde 3D-weergave.",
}


def languages() -> dict[str, str]:
    """Every language of the site, with its prefix in the address ("" for French)."""
    data = yaml.safe_load((HERE / "_data/langues.yml").read_text(encoding="utf-8"))
    return {entry["code"]: entry["prefixe"] for entry in data}


def repositories() -> list[str]:
    """The repositories of the projects of the site, in the order of _data/projets.yml."""
    data = yaml.safe_load((HERE / "_data/projets.yml").read_text(encoding="utf-8"))
    names = [entry["depot"] for entry in data if entry.get("depot")]
    return [name for name in dict.fromkeys(names) if name not in WITHOUT]


def line(texts: dict[str, str], lang: str, prefix: str) -> str:
    """The quoted line of a README: the logo, then the sentence, both linked to the site."""
    url = f"{SITE}{prefix}/"
    logo = f'<a href="{url}"><img src="{LOGO}" height="24" align="absmiddle" alt="ElwinTech" /></a>'
    return f"> {logo} {texts[lang].format(url=url)}"


def readmes(repo: Path, langs: dict[str, str]) -> list[tuple[Path, str]]:
    """The READMEs of a checkout, each with its language: README.md is the English one."""
    found = [(repo / "README.md", "en")]
    for lang in langs:
        if lang == "en":
            continue
        for pattern in TRANSLATIONS:
            path = repo / pattern.format(lang=lang)
            if path.is_file():
                found.append((path, lang))
                break
    return [(path, lang) for path, lang in found if path.is_file()]


def with_line(text: str, lang: str, prefix: str) -> str | None:
    """A README with its ElwinTech line, None when it has no title to put it under."""
    lines = text.split("\n")
    # the title is at the top: further down, a line starting with "# " is a comment in a code block
    title = next((i for i, row in enumerate(lines[:TOP]) if row.startswith("# ")), None)
    if title is None:
        return None
    head = range(title + 1, min(len(lines), title + 1 + HEAD))
    quoted = [i for i in head if lines[i].startswith(">")]
    old = next((i for i in quoted if SITE.split("//")[1] in lines[i]), None)
    reef = next((i for i in quoted if REEFTANK in lines[i]), None)
    new = line(PROJECT if reef is None else REEFTECH, lang, prefix)
    if old is not None:
        lines[old] = new
    elif reef is not None:
        lines[reef + 1 : reef + 1] = [">", new]
    else:
        # right under the title, and a blank line before what follows
        blank = title + 1 < len(lines) and not lines[title + 1].strip()
        lines[title + 1 : title + 1] = [new] if blank else [new, ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument(
        "--root",
        type=Path,
        default=HERE.parent,
        help="folder holding the checkouts (default: the one holding this repository)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="write nothing, fail if a README is out of date",
    )
    args = parser.parse_args(argv)

    langs = languages()
    missing = [lang for lang in langs if lang not in PROJECT or lang not in REEFTECH]
    if missing:
        print(f"no sentence for: {', '.join(missing)}", file=sys.stderr)
        return 1

    stale = 0
    for name in repositories():
        repo = args.root / name
        files = readmes(repo, langs)
        if not files:
            print(f"{name}: no checkout in {args.root}, skipped")
            continue
        changed = []
        for path, lang in files:
            text = path.read_text(encoding="utf-8")
            new = with_line(text, lang, langs[lang])
            if new is None:
                print(
                    f"{path.relative_to(args.root)}: no title, left as it is",
                    file=sys.stderr,
                )
                continue
            if new != text:
                changed.append(path)
                if not args.check:
                    path.write_text(new, encoding="utf-8")
        state = (
            "up to date"
            if not changed
            else ("out of date" if args.check else "updated")
        )
        print(f"{name}: {len(files)} README, {len(changed) or 'all'} {state}")
        stale += len(changed)
    return 1 if args.check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
