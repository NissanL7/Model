#!/usr/bin/env python3
"""Generate per-category README.md, the root README.md and SOURCES.md
from tools/manifest.json."""
import os, json

REPO = "/home/user/Model"
OUT = os.path.join(REPO, "assets")

PACK_INFO = {
    "adventures": ("KayKit Character Pack: Adventurers", "KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0"),
    "skeletons":  ("KayKit Character Pack: Skeletons", "KayKit-Game-Assets/KayKit-Character-Pack-Skeletons-1.0"),
    "dungeon":    ("KayKit Dungeon Remastered", "KayKit-Game-Assets/KayKit-Dungeon-Remastered-1.0"),
    "city":       ("KayKit City Builder Bits", "KayKit-Game-Assets/KayKit-City-Builder-Bits-1.0"),
    "furniture":  ("KayKit Furniture Bits", "KayKit-Game-Assets/KayKit-Furniture-Bits-1.0"),
    "hexagon":    ("KayKit Medieval Hexagon Pack", "KayKit-Game-Assets/KayKit-Medieval-Hexagon-Pack-1.0"),
    "space":      ("KayKit Space Base Bits", "KayKit-Game-Assets/KayKit-Space-Base-Bits-1.0"),
    "prototype":  ("KayKit Prototype Bits", "KayKit-Game-Assets/KayKit-Prototype-Bits-1.0"),
    "original":   ("Original repository upload", "(source not recorded)"),
}

def packs_in(meta):
    seen = []
    for it in meta["items"]:
        if it["pack"] not in seen:
            seen.append(it["pack"])
    return seen

def cat_readme(cat, meta):
    lines = [f"# {meta['title']}", "", meta["blurb"], ""]
    cover = os.path.join(OUT, cat, "cover.png")
    if os.path.exists(cover):
        lines += [f"![{meta['title']} cover](cover.png)", ""]
    lines += ["## Source & license", ""]
    for pk in packs_in(meta):
        disp, repo = PACK_INFO.get(pk, (pk, pk))
        lic = os.path.join(OUT, cat, f"LICENSE-{pk}.txt")
        lic_link = f" — full text: [LICENSE-{pk}.txt](LICENSE-{pk}.txt)" if os.path.exists(lic) else ""
        if pk == "original":
            lines.append(f"- **{disp}**{lic_link}")
        else:
            lines.append(f"- **{disp}** by Kay Lousberg (KayKit) — *CC0 1.0 Universal* (free for personal, educational and commercial use, including redistribution). Source: `{repo}` on GitHub{lic_link}")
    lines += ["", "## Models", "",
              "| # | Model | Reference | Description |",
              "|---|-------|-----------|-------------|"]
    for i, it in enumerate(meta["items"], 1):
        ref = f"![{it['name']}]({it['ref']})"
        lines.append(f"| {i} | [`{it['name']}.glb`]({it['glb']}) | {ref} | {it['desc']} |")
    lines += ["", "---",
              "*Reference images are offline shaded renders generated directly from the bundled `.glb` files "
              "(see [`tools/render_glb.py`](../tools/render_glb.py)). Models are self-contained binary glTF (`.glb`).*",
              ""]
    return "\n".join(lines)

def root_readme(man):
    total = sum(len(m["items"]) for m in man.values())
    lines = [
        "# Free 3D Game Asset Library (categorized)",
        "",
        "A categorized, ready-to-use collection of **free 3D game assets** (low-poly, game-ready `.glb` models) "
        "organized into folders by category. Each model ships with a short description and an offline reference render.",
        "",
        f"**{total} models across {len(man)} categories.** All bundled models are **CC0 1.0 Universal** — free for "
        "personal, educational and commercial use, including redistribution.",
        "",
        "> **How this was built.** The asset websites listed in the original request "
        "(Poly Haven, Kenney, Quaternius, ambientCG, Sketchfab, VRoid Hub, Mixamo, Fab, Poly Pizza) were **not reachable "
        "from the build environment** (only GitHub and PyPI were). The downloadable assets below were therefore sourced "
        "from the **official CC0 asset packs that KayKit (Kay Lousberg) publishes on GitHub** "
        "([`KayKit-Game-Assets`](https://github.com/KayKit-Game-Assets)), converted to self-contained `.glb`, and "
        "categorized. Every website from the request — including the ones that could not be downloaded from here — is "
        "documented with license and download guidance in [`SOURCES.md`](SOURCES.md).",
        "",
        "## Categories",
        "",
        "| Folder | Models | Content | Source pack(s) | License |",
        "|--------|-------:|---------|----------------|---------|",
    ]
    for cat, meta in man.items():
        pk = ", ".join(PACK_INFO.get(p,(p,p))[0] for p in packs_in(meta))
        lines.append(f"| [`{cat}/`](assets/{cat}/) | {len(meta['items'])} | {meta['title']} | {pk} | CC0 |")
    lines += [
        "| [`11-anime-characters/`](assets/11-anime-characters/) | 0 | Anime-style humanoid characters (VRoid Hub, Fab) — *documentation only* | — | see SOURCES |",
        "| [`12-materials-textures-hdris/`](assets/12-materials-textures-hdris/) | 0 | PBR materials, textures, HDRIs (Poly Haven, ambientCG) — *documentation only* | — | CC0 |",
        "| [`13-animations/`](assets/13-animations/) | 0 | Humanoid rigging & animation (Mixamo) — *documentation only* | — | see SOURCES |",
        "",
        "## Folder layout",
        "",
        "```",
        "assets/",
        "  01-characters … 10-prototype-greybox   bundled CC0 models",
        "  11-anime-characters … 13-animations    documentation-only (sites not reachable)",
        "    models/        self-contained .glb models",
        "    references/    offline .png render per model",
        "    cover.png      montage cover built from the model renders",
        "    LICENSE-*.txt  the CC0 license text of each source pack",
        "    README.md      per-model descriptions + reference images",
        "tools/             reproducible build scripts (download → convert → render → docs)",
        "SOURCES.md         every website from the request: description, license, download guidance",
        "```",
        "",
        "## License & attribution",
        "",
        "- All bundled models: **Creative Commons Zero v1.0 Universal (CC0)** — no attribution required, but crediting "
        "**Kay Lousberg / KayKit** ([kaylousberg.com](https://kaylousberg.com/), "
        "[github.com/KayKit-Game-Assets](https://github.com/KayKit-Game-Assets)) is appreciated. The original CC0 "
        "license text from each pack is included in every category folder.",
        "- `assets/01-characters/models/character-3d-asset.glb` was the file originally uploaded to this repository; "
        "its source/license was not recorded — verify before redistribution.",
        "",
        "## Rebuilding",
        "",
        "The library is reproducible. With Node + `gltf-pipeline` and Python (`trimesh matplotlib numpy Pillow`) installed:",
        "",
        "```bash",
        "# 1. download CC0 packs from GitHub (codeload)  ->  /tmp/packs",
        "# 2. python3 tools/build_assets.py   # convert glTF->GLB, render references, copy licenses",
        "# 3. python3 tools/make_covers.py    # build category covers",
        "# 4. python3 tools/generate_readmes.py",
        "```",
        "",
    ]
    return "\n".join(lines)

SOURCES = """# Sources — every website from the request

This file documents **each website** listed in the original `free_3d_game_asset_websites.txt`, with what it offers,
its license model, and whether assets from it are bundled in this repository.

Legend: **Bundled** = downloadable CC0 assets from this source are included under `assets/`. **Documented only** =
the site could not be reached from the build environment, so it is catalogued here with download guidance.

## General 3D game asset libraries

| # | Website | Offers | License | In this repo |
|---|---------|--------|---------|--------------|
| 1 | [Fab](https://www.fab.com/) | Unreal marketplace: characters, environments, props, materials, animations | Check each listing | Documented only |
| 2 | [Quaternius](https://quaternius.com/) | Stylized characters, creatures, fantasy environments, buildings, animals, animation packs | CC0 / Quaternius Asset License (QAL) per pack | Documented only |
| 3 | [KayKit — Kay Lousberg](https://kaylousberg.com/) | Stylized RPG/fantasy/dungeon/forest/character & modular environment packs | Many free packs are **CC0** | **Bundled** (categories 01–10) |
| 4 | [Poly Haven](https://polyhaven.com/) | 3D models, scanned objects, PBR textures, HDRIs | **CC0** | Documented only (see 09) |
| 5 | [Sketchfab](https://sketchfab.com/) | Downloadable characters, creatures, vehicles, props, environments | Per-model (check each) | Documented only |
| 6 | [Kenney Assets](https://kenney.nl/assets) | 3D models, environments, characters, UI, audio | Generally **CC0** | Documented only |
| 7 | [Poly Pizza](https://poly.pizza/) | Low-poly characters, buildings, trees, environments | Per-model | Documented only |
| 8 | [ambientCG](https://ambientcg.com/) | PBR materials, surface textures, HDRIs, some 3D assets | **CC0** | Documented only (see 09) |

## Anime characters and animations

| # | Website | Offers | License | In this repo |
|---|---------|--------|---------|--------------|
| 9 | [VRoid Hub](https://hub.vroid.com/) | Anime-style humanoid 3D characters (often VRM) | Varies by creator | Documented only (see 08) |
| 10 | [Mixamo](https://www.mixamo.com/) | Humanoid auto-rigging & animation (walk/run/jump/…) | Review Adobe Mixamo terms | Documented only (see 10) |

## Where the bundled assets came from

The bundled models were taken from the **official CC0 packs** that KayKit publishes on GitHub
([github.com/KayKit-Game-Assets](https://github.com/KayKit-Game-Assets)), which mirror the free packs offered on
[kaylousberg.com](https://kaylousberg.com/):

- Character Pack: Adventurers → `01-characters` (characters), `09-weapons-and-items` (weapons/items)
- Character Pack: Skeletons → `01-characters` (characters), `09-weapons-and-items` (weapons)
- Dungeon Remastered → `02-environments-dungeon`
- City Builder Bits → `03-buildings-city`, `04-vehicles`
- Furniture Bits → `05-props-furniture`
- Medieval Hexagon Pack → `06-terrain-vegetation`, `08-buildings-medieval`
- Space Base Bits → `07-scifi-space`
- Prototype Bits → `10-prototype-greybox`

Each pack's original CC0 license text is stored in the corresponding category folder (`LICENSE-*.txt`).

## Recommended starting points (from the request)

- Characters & stylized models: Fab, Quaternius, VRoid Hub — *bundled CC0 alternatives in `01-characters`.*
- Humanoid rigging & animations: Mixamo.
- Fantasy environments: Fab, KayKit — *bundled in `02-environments-dungeon`.*
- Forests & vegetation: Fab, Quaternius, Poly Haven — *bundled in `06-terrain-vegetation`.*
- Buildings & city assets: Fab, Sketchfab — *bundled in `03-buildings-city`, `04-vehicles`.*
- PBR materials & HDRIs: Poly Haven, ambientCG (see `09-materials-textures-hdris`).
- General-purpose free game assets: Kenney, Poly Pizza.

## License notes (from the request)

- **CC0** — generally permits reuse, modification and commercial use without attribution.
- **CC BY** — attribution required.
- **CC BY-NC** — non-commercial use only.
- **QAL (Quaternius Asset License)** — read the license; includes restrictions such as not reselling assets as standalone files.
- A website being free to browse does **not** mean every model is free to download or use commercially.
- Keep a record of the asset page, creator, license and any required attribution for every asset you use.

> **Quality note (from the request):** free low-poly assets are great for prototypes and background environments, but do
> not automatically provide the character quality of a premium anime action RPG. High-quality anime characters require
> appropriate topology, facial geometry, hair, materials, shaders, skeletons and animation.
"""

def main():
    man = json.load(open(os.path.join(REPO, "tools", "manifest.json")))
    for cat, meta in man.items():
        p = os.path.join(OUT, cat, "README.md")
        open(p, "w").write(cat_readme(cat, meta))
        print("wrote", p)
    open(os.path.join(REPO, "README.md"), "w").write(root_readme(man))
    print("wrote README.md")
    open(os.path.join(REPO, "SOURCES.md"), "w").write(SOURCES)
    print("wrote SOURCES.md")

if __name__ == "__main__":
    main()
