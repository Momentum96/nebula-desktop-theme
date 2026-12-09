"""Build the nebula Herdr layouts from the `main` layout Herdr ships.

    python3 scripts/build_herdr_layouts.py            # write herdr/layouts/*.json
    python3 scripts/build_herdr_layouts.py --check    # exit 1 if they are out of date

The layouts keep main's structure, mods and Look options. Only the look changes:
`chrome` (the sidebar, Files and Changes) is a translucent navy, and `background`
(tab bar, active tab, pane headers, panes) is see-through, so the shipped mods
that paint those tokens follow the nebula image or the desktop.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Iterator

Json = dict[str, Any]

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "herdr" / "layouts"

VARIANTS = {
    "main-nebula": {
        "background": {"image": "backgrounds/nebula-1536x1024-glass.png", "fit": "cover"},
        # Dracula's background and canvas hues at zero alpha: the veil keeps the theme's tint.
        "colors": {"background": "#282a3600", "canvas": "#24263100", "chrome": "#16172bb3"},
    },
    "main-nebula-glass": {
        "background": "#0b1024c0",
        "colors": {"background": "#0b102400", "canvas": "#0b102400", "chrome": "#16172b22"},
    },
}


def herdr_home() -> Path:
    env = os.environ.get("HERDR_APP_HOME")
    return Path(env).expanduser() if env else Path.home() / ".config" / "herdr-app"


def herdr_version() -> str:
    if not shutil.which("herdr-app"):
        raise SystemExit("herdr-app is not on PATH; pass --version")
    out = subprocess.run(["herdr-app", "--version"], capture_output=True, text=True, check=True).stdout
    match = re.search(r"\d+\.\d+\.\d+", out)
    if not match:
        raise SystemExit(f"cannot read the Herdr version from: {out.strip()}")
    return match.group(0)


def nodes(tree: Json) -> Iterator[Json]:
    yield tree
    for child in tree.get("children", []):
        yield from nodes(child)


def find(tree: Json, node_id: str) -> Json:
    found = [n for n in nodes(tree) if n.get("id") == node_id]
    if len(found) != 1:
        raise SystemExit(f"main layout changed: expected one node '{node_id}', found {len(found)}")
    return found[0]


def take(mapping: Json, key: str, expected: Any) -> Any:
    if mapping.get(key) != expected:
        raise SystemExit(f"main layout changed: '{key}' is {mapping.get(key)!r}, expected {expected!r}")
    return mapping.pop(key)


def build(main: Json, name: str, version: str) -> Json:
    look = VARIANTS[name]
    tree = copy.deepcopy(main)

    # Blur turns rounded corners off, and their opaque "outside" color would show
    # as square patches on a see-through window, so drop every declaration.
    sheet = find(tree, "sheet")
    take(sheet, "corners", {"radii": [11, 11, 11, 11], "outside": "chrome"})

    # The active tab paints `background` to join the sheet. A see-through tab can't
    # cut through a tinted bar, so only the sidebar carries the frame tint.
    for node_id in ("sidebar", "panel"):
        node = find(tree, node_id)
        if "background" in node:
            raise SystemExit(f"main layout changed: '{node_id}' already has a background")
        node["background"] = "chrome"

    # In main, a 1 px gap showing the block's `border` background separates split panes.
    # Behind see-through panes that would tint the whole sheet, so the panes draw the
    # line themselves, touching, so their two borders read as one line.
    main_block = find(tree, "main")
    take(main_block, "background", "border")
    main_block["background"] = "background"
    pane = main_block["content"]["pane"]
    if pane["border"] != {"width": 1, "color": "background"}:
        raise SystemExit(f"main layout changed: pane border is {pane['border']!r}")
    pane["border"] = {"width": 1, "color": "border"}
    take(pane, "gap", 1)
    pane["gap"] = 0

    gaps = tree["options"]["pane_gaps"]["set"]
    for value, patch in gaps.items():
        # main shows opaque cards on a chrome desk. See-through cards can't cut through
        # a tinted desk, so the desk stays see-through and the pane borders draw the cards.
        for node_id in ("sheet", "main"):
            take(patch[node_id], "background", "chrome")
            patch[node_id]["background"] = "background"
        take(patch["main"]["content"]["pane"], "corners", {"radii": [11, 11, 11, 11], "outside": "chrome"})
        take(patch["panel"], "corners", {"radii": [11, 11, 11, 11], "outside": "chrome"})
        take(patch["panel"], "background", "background")
        patch["panel"]["background"] = "chrome"
        if set(patch) != {"sheet", "main", "panel"}:
            raise SystemExit(f"main layout changed: pane_gaps '{value}' patches {sorted(patch)}")

    take(tree, "background", "chrome")
    take(tree, "preview", "mods/sheet-tabs/preview.svg")
    head = {
        "id": tree.pop("id"),
        "cloned_from": {"name": "main", "version": version},
        "title": name,
        "preview": f"layouts/{name}.svg",
        "window_blur": True,
    }
    if any(key in tree for key in ("window_blur", "terminal_opacity", "colors", "title", "cloned_from")):
        raise SystemExit("main layout changed: it now sets a look field this build owns")
    return {
        **head,
        **tree,
        "background": look["background"],
        "terminal_opacity": 0,
        "colors": look["colors"],
    }


def render(layout: Json) -> str:
    return json.dumps(layout, indent=2, ensure_ascii=False) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the nebula Herdr layouts from Herdr's main layout.")
    parser.add_argument("--main", type=Path, help="main.json to start from (default: the Herdr home's)")
    parser.add_argument("--version", help="Herdr version main.json came from (default: herdr-app --version)")
    parser.add_argument("--check", action="store_true", help="only compare; exit 1 if a layout is out of date")
    args = parser.parse_args()
    if args.main and not args.version:
        parser.error("--main needs --version")
    source = args.main or herdr_home() / "layouts" / "main.json"
    version = args.version or herdr_version()
    main_layout = json.loads(source.read_text(encoding="utf-8"))

    stale = []
    for name in VARIANTS:
        path = OUT / f"{name}.json"
        text = render(build(main_layout, name, version))
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == text:
            print(f"same   {path.relative_to(ROOT)}")
        elif args.check:
            stale.append(name)
            print(f"stale  {path.relative_to(ROOT)} (Herdr {version} main differs)")
        else:
            path.write_text(text, encoding="utf-8")
            print(f"wrote  {path.relative_to(ROOT)}")
    if stale:
        sys.exit(1)


if __name__ == "__main__":
    main()
