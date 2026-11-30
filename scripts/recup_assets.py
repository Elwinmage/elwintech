#!/usr/bin/env python3
"""Copy into the site the icons and images that live in the project repos.

Usage, from the directory holding every checkout side by side (the same
convention as the reeftank scripts)::

    python3 elwintech/scripts/recup_assets.py

or, with the checkouts somewhere else::

    python3 elwintech/scripts/recup_assets.py /path/to/checkouts

What it writes:
  * assets/icones/<slug>.webp   one round thumbnail per project of
                                _data/projets.yml that declares an `icone`,
                                from <depot>/icon.png or the integration's
                                brand/icon.png
  * assets/images/...           the pictures listed in IMAGES below, resized
                                when they are wider than their `max_width`

The site keeps its own copies on purpose: a renamed or deleted picture in a
project repo must not break a page here. Run this again to refresh them.
A missing checkout or source file is reported and skipped, never fatal, so the
script can be run with only some of the repositories at hand.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

import yaml
from PIL import Image, ImageDraw

sys.dont_write_bytecode = True

SITE = Path(__file__).resolve().parent.parent
ICON_SIZE = 192

# (repo, source path in the repo, destination under assets/images/, max width)
# A max width of 0 copies the file untouched: animations must not be re-encoded.
IMAGES: list[tuple[str, str, str, int]] = [
    # --- Aquarium ----------------------------------------------------------
    ("ha-reeftank-component", "doc/img/preview.webp", "aquarium/vue-aquarium.webp", 0),
    ("ha-reef-card", "doc/img/maintenance/overview.png", "aquarium/entretien.png", 720),
    ("ha-reef-card", "doc/img/vsonfeeder/overview.png", "aquarium/distributeur.png", 720),
    ("ha-reef-card", "doc/img/energybackup/overview.png", "aquarium/energy-backup.png", 720),
    # --- House View --------------------------------------------------------
    ("ha-house-view-component", "doc/images/vitrine.jpg", "house-view/vitrine.jpg", 0),
    ("ha-house-view-component", "doc/images/06-vue-generale.jpg", "house-view/vue-generale.jpg", 0),
    ("ha-house-view-component", "doc/images/07-coupe-rez-de-chaussee.jpg", "house-view/coupe.jpg", 0),
    ("ha-house-view-component", "doc/images/11-apercu-hiver-neige.jpg", "house-view/hiver.jpg", 0),
    ("ha-house-view-component", "doc/images/13-alarmes.jpg", "house-view/alarmes.jpg", 0),
    ("ha-house-view-component", "doc/images/14-soiree-volets-lumieres.jpg", "house-view/soiree.jpg", 0),
    ("ha-house-view-component", "doc/images/15-aspirateur.jpg", "house-view/aspirateur.jpg", 0),
    ("ha-house-view-component", "doc/images/16-arrosage.jpg", "house-view/arrosage.jpg", 0),
    ("ha-house-view-component", "doc/images/35-plan-simple.jpg", "house-view/plan-simple.jpg", 0),
    ("ha-house-view-component", "doc/images/36-etang-ile-carpes.jpg", "house-view/etang.jpg", 0),
    ("ha-house-view-component", "doc/images/anim-saisons.webp", "house-view/anim-saisons.webp", 0),
    ("ha-house-view-component", "doc/images/anim-fenetres.webp", "house-view/anim-fenetres.webp", 0),
    ("ha-house-view-component", "doc/images/anim-volets.webp", "house-view/anim-volets.webp", 0),
    ("ha-house-view-component", "doc/images/anim-aeration.webp", "house-view/anim-aeration.webp", 0),
    ("ha-house-view-component", "doc/images/anim-arrosage.webp", "house-view/anim-arrosage.webp", 0),
    # --- Infrastructure ----------------------------------------------------
    ("ha-git-repo-monitor", "doc/img/card_fr.png", "git-repo-monitor/carte.png", 760),
    # --- Catalogues: the editor --------------------------------------------
    ("catalog-editor", "docs/guide/img/fr/02-home.png", "catalogues/editeur-accueil.png", 0),
    ("catalog-editor", "docs/guide/img/fr/08-photo-generated.png", "catalogues/editeur-photo.png", 0),
    ("catalog-editor", "docs/guide/img/fr/09-preview-backgrounds.png", "catalogues/editeur-apercus.png", 0),
    ("catalog-editor", "docs/guide/img/fr/12-pull-requests.png", "catalogues/editeur-pr.png", 0),
    # --- Catalogues: a few items of each -----------------------------------
    ("reeftech-catalog", "equipment/categories/circulation_pump/thumb.webp", "catalogues/reeftech/pompe-de-brassage.webp", 0),
    ("reeftech-catalog", "equipment/categories/light/thumb.webp", "catalogues/reeftech/eclairage.webp", 0),
    ("reeftech-catalog", "equipment/categories/skimmer/thumb.webp", "catalogues/reeftech/ecumeur.webp", 0),
    ("reeftech-catalog", "equipment/categories/uv_sterilizer/thumb.webp", "catalogues/reeftech/sterilisateur-uv.webp", 0),
    ("reeftech-catalog", "equipment/items/eheim-thermocontrol-200/thumb.webp", "catalogues/reeftech/chauffage.webp", 0),
    ("reeftech-catalog", "supplements/items/aqua-forest-ca-plus/thumb.webp", "catalogues/reeftech/supplement-ca.webp", 0),
    ("reeftech-catalog", "supplements/items/ati-essential-pro-1/thumb.webp", "catalogues/reeftech/supplement-essential.webp", 0),
    ("reeftech-catalog", "supplements/items/quantum-aragonite-a/thumb.webp", "catalogues/reeftech/supplement-aragonite.webp", 0),
    ("reeftank-catalog", "docs/thumbs/fish/acanthurus_leucosternon.webp", "catalogues/reeftank/chirurgien-poudre-bleu.webp", 0),
    ("reeftank-catalog", "docs/thumbs/fish/amphiprion.webp", "catalogues/reeftank/poisson-clown.webp", 0),
    ("reeftank-catalog", "docs/thumbs/fish/betta_splendens.webp", "catalogues/reeftank/combattant.webp", 0),
    ("reeftank-catalog", "docs/thumbs/fish/apistogramma_cacatuoides.webp", "catalogues/reeftank/apistogramma.webp", 0),
    ("reeftank-catalog", "docs/thumbs/invertebrates/archaster_typicus.webp", "catalogues/reeftank/etoile-de-sable.webp", 0),
    ("reeftank-catalog", "docs/thumbs/invertebrates/caridina_cantonensis.webp", "catalogues/reeftank/crevette.webp", 0),
    ("reeftank-catalog", "docs/thumbs/plants/anubias_barteri.webp", "catalogues/reeftank/anubias.webp", 0),
    ("reeftank-catalog", "docs/thumbs/plants/bucephalandra.webp", "catalogues/reeftank/bucephalandra.webp", 0),
    ("reeftank-catalog", "docs/img/demo-clownfish.webp", "catalogues/reeftank/anim-poisson-clown.webp", 0),
    ("house-catalog", "trees/items/apple-tree/image.webp", "catalogues/house/pommier.webp", 0),
    ("house-catalog", "trees/items/japanese-cherry/image.webp", "catalogues/house/cerisier-du-japon.webp", 0),
    ("house-catalog", "trees/items/oak/image.webp", "catalogues/house/chene.webp", 0),
    ("house-catalog", "pond_fish/items/koi/image.webp", "catalogues/house/koi.webp", 0),
    ("house-catalog", "objects/items/chair/thumb.webp", "catalogues/house/chaise.webp", 0),
    # --- Matériel ----------------------------------------------------------
    ("ha-usr-r16-component", "doc/img/card.png", "materiel/usr-r16.png", 0),
    ("ha-usr-modbus-bridge", "doc/img/card.png", "materiel/pont-modbus.png", 0),
]


def rounded_icon(path: Path, size: int) -> Image.Image:
    """Load an icon cropped to its circle.

    Some icons are transparent outside the circle, others are opaque: the
    mask gives them all the same outline. Same recipe as gen_flower.py of the
    reeftank site, so the icons look identical on both sites.
    """
    icon = Image.open(path).convert("RGBA")
    scale = 4
    mask = Image.new("L", (size * scale, size * scale), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size * scale - 1, size * scale - 1), fill=255)
    mask = mask.resize((size, size), Image.LANCZOS)
    icon = icon.resize((size, size), Image.LANCZOS)
    alpha = Image.composite(icon.getchannel("A"), Image.new("L", icon.size, 0), mask)
    icon.putalpha(alpha)
    return icon


def find_icon(repo: Path) -> Path | None:
    """The repo's icon: icon.png at the root, else the integration's brand icon."""
    root_icon = repo / "icon.png"
    if root_icon.is_file():
        return root_icon
    brand = sorted(repo.glob("custom_components/*/brand/icon.png"))
    return brand[0] if brand else None


def icons(root: Path) -> list[str]:
    missing = []
    out = SITE / "assets" / "icones"
    out.mkdir(parents=True, exist_ok=True)
    projets = yaml.safe_load((SITE / "_data" / "projets.yml").read_text(encoding="utf-8"))
    for projet in projets:
        if not projet.get("icone"):
            continue
        source = find_icon(root / projet["depot"]) if projet.get("depot") else None
        if source is None:
            missing.append(f"icône de {projet['slug']} (dépôt {projet.get('depot')})")
            continue
        target = out / projet["icone"]
        rounded_icon(source, ICON_SIZE).save(target, "WEBP", quality=82, method=6)
        print("updated", target.relative_to(SITE))
    return missing


def images(root: Path) -> list[str]:
    missing = []
    for repo, src, dest, max_width in IMAGES:
        source = root / repo / src
        if not source.is_file():
            missing.append(f"{repo}/{src}")
            continue
        target = SITE / "assets" / "images" / dest
        target.parent.mkdir(parents=True, exist_ok=True)
        if max_width:
            image = Image.open(source)
            if image.width > max_width:
                height = round(image.height * max_width / image.width)
                image = image.resize((max_width, height), Image.LANCZOS)
            image.save(target, optimize=True)
        else:
            shutil.copyfile(source, target)
        print("updated", target.relative_to(SITE))
    return missing


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else SITE.parent
    missing = icons(root) + images(root)
    if missing:
        print(f"\n{len(missing)} source(s) introuvable(s) sous {root} :", file=sys.stderr)
        for item in missing:
            print(f"  - {item}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
