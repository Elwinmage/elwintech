#!/usr/bin/env python3
"""Screenshot the real Lovelace cards, fed with demo data, for the site.

The cards are rendered outside Home Assistant: their bundle is loaded in a
blank page where stubs.js stands in for the few frontend elements they use
(ha-card, ha-icon...), and a mock-<card>.js file provides an invented `hass`
object. What comes out is the actual card, with nothing from a real house.

Usage, from the directory holding every checkout side by side::

    npm install --prefix elwintech/scripts/captures     # once: icon paths
    pip install playwright && playwright install chromium   # once
    python3 elwintech/scripts/captures/capture.py [--racine DIR] [name ...]

`--racine` is the directory holding the checkouts, when it is not the parent
of this repository.

The bundles must exist: ha-maintenance-hub commits its own; for ha-host-agent
and ha-vpn-monitor-component run `npm ci && npm run build` in their card/
folder first. A card whose bundle is missing is reported and skipped.

Set CHROME to the path of an installed Chrome/Chromium to use it instead of
the browser downloaded by Playwright.
"""

from __future__ import annotations

import functools
import http.server
import json
import os
import re
import shutil
import socketserver
import sys
import tempfile
import threading
from pathlib import Path

sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
SITE = HERE.parent.parent
OUT = SITE / "assets" / "images" / "captures"
WIDTH = 520

# name -> (repo, bundle path in the repo, custom element tag)
CARDS = {
    "maintenance-hub": (
        "ha-maintenance-hub",
        "custom_components/maintenance_hub/frontend/maintenance-hub-card.js",
        "maintenance-hub-card",
    ),
    "host-agent": (
        "ha-host-agent",
        "custom_components/host_agent/frontend/host-agent-card.js",
        "host-agent-card",
    ),
    "vpn-monitor": (
        "ha-vpn-monitor-component",
        "custom_components/vpn_monitor/frontend/vpn-monitor-card.js",
        "vpn-monitor-card",
    ),
}

# Default light theme of Home Assistant, as far as the cards read it.
THEME = """
--primary-text-color:#141414;--secondary-text-color:#5e5e5e;--disabled-text-color:#bdbdbd;
--primary-color:#03a9f4;--accent-color:#ff9800;--primary-background-color:#fafafa;
--secondary-background-color:#e5e5e5;--card-background-color:#ffffff;--divider-color:rgba(0,0,0,.12);
--error-color:#db4437;--warning-color:#ffa600;--success-color:#43a047;--info-color:#039be5;
--state-icon-color:#44739e;--red-color:#f44336;--orange-color:#ff9800;--green-color:#4caf50;
--blue-color:#2196f3;--amber-color:#ffc107;--grey-color:#9e9e9e;--ha-card-border-radius:12px;
--mdc-theme-primary:#03a9f4;--text-primary-color:#fff;--state-active-color:#ffc107;
"""

PAGE = """<!doctype html><html lang="fr"><head><meta charset="utf-8">
<style>:root{{{theme}}}
html,body{{margin:0;background:var(--primary-background-color);color:var(--primary-text-color);
font-family:Roboto,"Noto Sans",sans-serif;font-size:14px;-webkit-font-smoothing:antialiased}}
#stage{{width:{width}px;padding:14px}}</style>
<script src="mdi.js"></script><script src="stubs.js"></script><script src="mock.js"></script></head>
<body><div id="stage"></div>
<script type="module">
await import('./bundle.js');
await customElements.whenDefined('{tag}');
const card = document.createElement('{tag}');
card.setConfig(window.__config);
card.hass = window.__hass;
document.getElementById('stage').appendChild(card);
</script></body></html>"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Serves the work folder without logging every request."""

    def log_message(self, *args, **kwargs) -> None:
        pass


def mdi_script() -> str:
    """window.MDI = {"calendar-clock": "<svg path>", ...} from @mdi/js."""
    source = HERE / "node_modules" / "@mdi" / "js" / "mdi.js"
    if not source.is_file():
        sys.exit("@mdi/js introuvable : npm install --prefix elwintech/scripts/captures")
    icons = {}
    for name, path in re.findall(r'\bmdi([A-Za-z0-9]+)\s*=\s*"([^"]+)"', source.read_text(encoding="utf-8")):
        # mdiCalendarClock -> calendar-clock, mdiNumeric1Circle -> numeric-1-circle
        kebab = re.sub(r"([a-z])([0-9])", r"\1-\2", re.sub(r"([A-Z])", r"-\1", name)).lower().lstrip("-")
        icons[kebab] = path
    return "window.MDI=" + json.dumps(icons) + ";"


def main() -> int:
    from playwright.sync_api import sync_playwright

    args = sys.argv[1:]
    root = SITE.parent
    if args[:1] == ["--racine"]:
        root, args = Path(args[1]).resolve(), args[2:]
    unknown = [name for name in args if name not in CARDS]
    if unknown:
        sys.exit(f"carte inconnue : {', '.join(unknown)} (connues : {', '.join(CARDS)})")
    names = args or list(CARDS)
    OUT.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix="captures-"))
    (work / "mdi.js").write_text(mdi_script(), encoding="utf-8")
    shutil.copyfile(HERE / "stubs.js", work / "stubs.js")

    handler = functools.partial(QuietHandler, directory=str(work))
    socketserver.TCPServer.allow_reuse_address = True
    skipped = []
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd, sync_playwright() as pw:
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        chrome = os.environ.get("CHROME")
        browser = pw.chromium.launch(executable_path=chrome, args=["--no-sandbox"]) if chrome else pw.chromium.launch()
        # 2x: the pictures are shown at about half their width, sharp on dense screens.
        page = browser.new_page(viewport={"width": WIDTH + 28, "height": 900}, device_scale_factor=2)
        for name in names:
            repo, bundle, tag = CARDS[name]
            source = root / repo / bundle
            if not source.is_file():
                skipped.append(f"{name}: bundle absent ({repo}/{bundle})")
                continue
            shutil.copyfile(source, work / "bundle.js")
            shutil.copyfile(HERE / f"mock-{name}.js", work / "mock.js")
            (work / "index.html").write_text(PAGE.format(theme=THEME, width=WIDTH, tag=tag), encoding="utf-8")
            page.goto(f"http://127.0.0.1:{httpd.server_address[1]}/index.html", wait_until="networkidle")
            page.wait_for_timeout(800)
            target = OUT / f"{name}.png"
            page.locator("#stage").screenshot(path=str(target))
            print("updated", target.relative_to(SITE))
        browser.close()
        httpd.shutdown()
    shutil.rmtree(work, ignore_errors=True)
    for line in skipped:
        print("skipped", line, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
