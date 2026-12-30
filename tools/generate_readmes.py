#!/usr/bin/env python3
"""Generate per-category README.md, the root README.md and SOURCES.md
from tools/manifest.json. Supports per-pack licenses (CC0 / MIT)."""
import os, json

REPO = "/home/user/Model"
OUT = os.path.join(REPO, "assets")

PACK_INFO = {
    "adventures":  ("KayKit Character Pack: Adventurers", "Kay Lousberg (KayKit)", "KayKit-Game-Assets/KayKit-Character-Pack-Adventures-1.0", "CC0 1.0", "LICENSE-adventures.txt"),
    "skeletons":   ("KayKit Character Pack: Skeletons", "Kay Lousberg (KayKit)", "KayKit-Game-Assets/KayKit-Character-Pack-Skeletons-1.0", "CC0 1.0", "LICENSE-skeletons.txt"),
    "dungeon":     ("KayKit Dungeon Remastered", "Kay Lousberg (KayKit)", "KayKit-Game-Assets/KayKit-Dungeon-Remastered-1.0", "CC0 1.0", "LICENSE-dungeon.txt"),
    "city":        ("KayKit City Builder Bits", "Kay Lousberg (KayKit)", "KayKit-Game-Assets/KayKit-City-Builder-Bits-1.0", "CC0 1.0", "LICENSE-city.txt"),
    "furniture":   ("KayKit Furniture Bits", "Kay Lousberg (KayKit)", "KayKit-Game-Assets/KayKit-Furniture-Bits-1.0", "CC0 1.0", "LICENSE-furniture.txt"),
    "hexagon":     ("KayKit Medieval Hexagon Pack", "Kay Lousberg (KayKit)", "KayKit-Game-Assets/KayKit-Medieval-Hexagon-Pack-1.0", "CC0 1.0", "LICENSE-hexagon.txt"),
    "space":       ("KayKit Space Base Bits", "Kay Lousberg (KayKit)", "KayKit-Game-Assets/KayKit-Space-Base-Bits-1.0", "CC0 1.0", "LICENSE-space.txt"),
    "prototype":   ("KayKit Prototype Bits", "Kay Lousberg (KayKit)", "KayKit-Game-Assets/KayKit-Prototype-Bits-1.0", "CC0 1.0", "LICENSE-prototype.txt"),
    "kenney-platformer": ("Kenney Starter Kit: 3D Platformer", "Kenney", "KenneyNL/Starter-Kit-3D-Platformer", "MIT (© Kenney)", "LICENSE-kenney-platformer.md"),
    "kenney-city":  ("Kenney Starter Kit: City Builder", "Kenney", "KenneyNL/Starter-Kit-City-Builder", "MIT (© Kenney)", "LICENSE-kenney-city.md"),
    "kenney-racing":("Kenney Starter Kit: Racing", "Kenney", "KenneyNL/Starter-Kit-Racing", "MIT (© Kenney)", "LICENSE-kenney-racing.md"),
    "kenney-fps":   ("Kenney Starter Kit: FPS", "Kenney", "KenneyNL/Starter-Kit-FPS", "MIT (© Kenney)", "LICENSE-kenney-fps.md"),
    "kit-cidade":   ("kit-cidade-lowpoly", "kayquer", "kayquer/kit-cidade-lowpoly", "CC0 1.0", "LICENSE-kit-cidade.txt"),
    "gltf-samples": ("glTF Sample Assets (Khronos)", "various authors", "KhronosGroup/glTF-Sample-Assets", "CC0 / CC-BY 4.0 (per model)", "ATTRIBUTION.md"),
    "original":     ("Original repository upload", "", "(source not recorded)", "unknown — verify before redistribution", None),
}
LIC_DESC = {
    "CC0 1.0": "free for personal, educational and commercial use, including redistribution; no attribution required",
    "MIT (© Kenney)": "permissive; free to use/redistribute with the copyright notice retained",
    "CC0 / CC-BY 4.0 (per model)": "CC0 models need no attribution; CC-BY 4.0 models require the per-model attribution listed in ATTRIBUTION.md",
}

def packs_in(meta):
    seen = []
    for it in meta["items"]:
        if it["pack"] not in seen:
            seen.append(it["pack"])
    return seen

def lic_short(pack):
    lic = PACK_INFO.get(pack, ("","","","?",None))[3]
    if "MIT" in lic: return "MIT"
    if "CC0" in lic and "CC-BY" in lic: return "CC0/CC-BY"
    if "CC0" in lic: return "CC0"
    return "mixed"

def cat_readme(cat, meta):
    lines = [f"# {meta['title']}", "", meta["blurb"], ""]
    if os.path.exists(os.path.join(OUT, cat, "cover.png")):
        lines += [f"![{meta['title']} cover](cover.png)", ""]
    lines += ["## Source & license", ""]
    for pk in packs_in(meta):
        disp, author, repo, lic, licfile = PACK_INFO.get(pk, (pk, "", pk, "?", None))
        if pk == "original":
            lines.append(f"- **{disp}** — {lic}.")
            continue
        desc = LIC_DESC.get(lic, "")
        liclink = f" — full text: [{licfile}]({licfile})" if licfile and os.path.exists(os.path.join(OUT, cat, licfile)) else ""
        auth = f" by {author}" if author else ""
        lines.append(f"- **{disp}**{auth} — *{lic}* ({desc}). Source: `{repo}` on GitHub{liclink}")
    lines += ["", "## Models", "",
              "| # | Model | Reference | Description |",
              "|---|-------|-----------|-------------|"]
    for i, it in enumerate(meta["items"], 1):
        lines.append(f"| {i} | [`{it['name']}.glb`]({it['glb']}) | ![{it['name']}]({it['ref']}) | {it['desc']} |")
    lines += ["", "---",
              "*Reference images are offline shaded renders generated directly from the bundled `.glb` files "
              "(see [`tools/render_glb.py`](../tools/render_glb.py)). Models are self-contained binary glTF (`.glb`).*",
              ""]
    return "\n".join(lines)

DOC_ONLY = [
    ("11-anime-characters", "Anime-style humanoid characters (VRoid Hub, Fab)", "see SOURCES"),
    ("12-materials-textures-hdris", "PBR materials, textures, HDRIs (Poly Haven, ambientCG)", "CC0"),
    ("13-animations", "Humanoid rigging & animation (Mixamo)", "see SOURCES"),
]

def root_readme(man):
    total = sum(len(m["items"]) for m in man.values())
    # build combined sorted rows
    rows = []
    for cat, meta in man.items():
        pks = packs_in(meta)
        src = ", ".join(PACK_INFO.get(p, (p,))[0] for p in pks)
        lics = []
        for p in pks:
            s = lic_short(p)
            if s not in lics: lics.append(s)
        rows.append((cat, len(meta["items"]), meta["title"], src, "/".join(lics)))
    for cat, title, lic in DOC_ONLY:
        rows.append((cat, 0, title + " — *documentation only*", "—", lic))
    rows.sort(key=lambda r: r[0])
    lines = [
        "# Free 3D Game Asset Library (categorized)",
        "",
        "A categorized, ready-to-use collection of **free 3D game assets** (low-poly, game-ready `.glb` models) "
        "organized into folders by category. Each model ships with a short description and an offline reference render.",
        "",
        f"**{total} models across {len(man)} asset categories** (+3 documentation-only folders). Bundled models are "
        "**CC0 1.0** (KayKit, kit-cidade, glTF-Sample-Assets), **CC-BY 4.0** (glTF-Sample-Assets, attribution required) "
        "or **MIT** (Kenney starter kits, © Kenney) — free for personal, educational and commercial use, including "
        "redistribution. The `19-pbr-showcase` category is a **high-quality PBR tier** (full-resolution textures, not "
        "low-poly).",
        "",
        "> **How this was built.** The asset websites in the original request (Poly Haven, Kenney, Quaternius, "
        "ambientCG, Sketchfab, VRoid Hub, Mixamo, Fab, Poly Pizza) were **not reachable from the build environment** "
        "(only GitHub and PyPI were). The bundled assets were therefore sourced from **official free/CC0/MIT asset "
        "packs published on GitHub** — [KayKit](https://github.com/KayKit-Game-Assets) (Kay Lousberg), "
        "[Kenney](https://github.com/KenneyNL) starter kits, and "
        "[kit-cidade-lowpoly](https://github.com/kayquer/kit-cidade-lowpoly) — converted to self-contained `.glb`, "
        "rendered, and categorized. Every website from the request is documented with license and download guidance "
        "in [`SOURCES.md`](SOURCES.md).",
        "",
        "## Categories",
        "",
        "| Folder | Models | Content | Source pack(s) | License |",
        "|--------|-------:|---------|----------------|---------|",
    ]
    for cat, n, title, src, lic in rows:
        lines.append(f"| [`{cat}/`](assets/{cat}/) | {n} | {title} | {src} | {lic} |")
    lines += [
        "",
        "## Folder layout",
        "",
        "```",
        "assets/",
        "  01-characters … 10-prototype-greybox   KayKit CC0 models",
        "  11-anime-characters … 13-animations    documentation-only (sites not reachable)",
        "  14-kenney-platformer … 17-kenney-fps   Kenney starter kits (MIT)",
        "  18-lowpoly-city-kit                    kit-cidade (CC0)",
        "  19-pbr-showcase                        high-quality PBR (CC0/CC-BY)",
        "    models/        self-contained .glb models",
        "    references/    offline .png render per model",
        "    cover.png      montage cover built from the model renders",
        "    LICENSE-*      the license text of each source pack",
        "    README.md      per-model descriptions + reference images",
        "tools/             reproducible build scripts (download → convert → render → docs)",
        "SOURCES.md         every website from the request + extra sources: description, license, guidance",
        "```",
        "",
        "## License & attribution",
        "",
        "- **KayKit** models — **CC0 1.0** (no attribution required; crediting "
        "[Kay Lousberg / KayKit](https://kaylousberg.com/) is appreciated).",
        "- **kit-cidade-lowpoly** — **CC0 1.0** ([github.com/kayquer/kit-cidade-lowpoly](https://github.com/kayquer/kit-cidade-lowpoly)).",
        "- **Kenney** starter-kit models — **MIT** (Copyright © Kenney). The MIT license text is included in each "
        "Kenney category folder; retain the copyright notice when redistributing.",
        "- **glTF-Sample-Assets** (Khronos) — **CC0 1.0** or **CC-BY 4.0** per model. These are high-quality PBR "
        "benchmark models kept at full resolution. CC-BY 4.0 models require attribution — see "
        "[`assets/19-pbr-showcase/ATTRIBUTION.md`](assets/19-pbr-showcase/ATTRIBUTION.md).",
        "- `assets/01-characters/models/character-3d-asset.glb` was the file originally uploaded to this repository; "
        "its source/license was not recorded — verify before redistribution.",
        "",
        "## Rebuilding",
        "",
        "The library is reproducible. With Node + `gltf-pipeline` and Python (`trimesh matplotlib numpy Pillow`) installed:",
        "",
        "```bash",
        "# 1. download CC0/MIT packs from GitHub (codeload)  ->  /tmp/packs, /tmp/newp",
        "# 2. python3 tools/build_assets_full.py   # KayKit packs: convert glTF->GLB, render, licenses",
        "# 3. python3 tools/build_assets_more.py    # Kenney + kit-cidade additions",
        "# 4. python3 tools/make_covers.py          # category covers",
        "# 5. python3 tools/generate_readmes.py",
        "```",
        "",
    ]
    return "\n".join(lines)

SOURCES = """# Sources — every website from the request + extra finds

This file documents **each website** listed in the original `free_3d_game_asset_websites.txt`, with what it offers,
its license model, and whether assets from it are bundled in this repository — plus additional free sources found
on GitHub.

Legend: **Bundled** = downloadable free/CC0/MIT assets from this source are included under `assets/`.
**Documented only** = the site could not be reached from the build environment, so it is catalogued here.

## General 3D game asset libraries

| # | Website | Offers | License | In this repo |
|---|---------|--------|---------|--------------|
| 1 | [Fab](https://www.fab.com/) | Unreal marketplace: characters, environments, props, materials, animations | Check each listing | Documented only |
| 2 | [Quaternius](https://quaternius.com/) | Stylized characters, creatures, fantasy environments, buildings, animals, animation packs | CC0 / Quaternius Asset License (QAL) per pack | Documented only |
| 3 | [KayKit — Kay Lousberg](https://kaylousberg.com/) | Stylized RPG/fantasy/dungeon/forest/character & modular environment packs | Many free packs are **CC0** | **Bundled** (categories 01–10) |
| 4 | [Poly Haven](https://polyhaven.com/) | 3D models, scanned objects, PBR textures, HDRIs | **CC0** | Documented only (see 12) |
| 5 | [Sketchfab](https://sketchfab.com/) | Downloadable characters, creatures, vehicles, props, environments | Per-model (check each) | Documented only |
| 6 | [Kenney Assets](https://kenney.nl/assets) | 3D models, environments, characters, UI, audio | Generally **CC0** (starter-kit repos on GitHub are MIT) | **Bundled** (categories 14–17) |
| 7 | [Poly Pizza](https://poly.pizza/) | Low-poly characters, buildings, trees, environments | Per-model | Documented only |
| 8 | [ambientCG](https://ambientcg.com/) | PBR materials, surface textures, HDRIs, some 3D assets | **CC0** | Documented only (see 12) |

## Anime characters and animations

| # | Website | Offers | License | In this repo |
|---|---------|--------|---------|--------------|
| 9 | [VRoid Hub](https://hub.vroid.com/) | Anime-style humanoid 3D characters (often VRM) | Varies by creator | Documented only (see 11) |
| 10 | [Mixamo](https://www.mixamo.com/) | Humanoid auto-rigging & animation (walk/run/jump/…) | Review Adobe Mixamo terms | Documented only (see 13) |

## Additional free sources found on GitHub (beyond the original list)

| Source | Offers | License | In this repo |
|--------|--------|---------|--------------|
| [kit-cidade-lowpoly](https://github.com/kayquer/kit-cidade-lowpoly) | Brazilian low-poly city kit: streets, buildings, vehicles, vegetation, furniture, energy, industry… | **CC0 1.0** | **Bundled** (category 18) |
| [Kenney starter kits](https://github.com/KenneyNL) (3D Platformer / City Builder / Racing / FPS) | Low-poly game kits | **MIT** (© Kenney) | **Bundled** (categories 14–17) |
| [glTF-Sample-Assets](https://github.com/KhronosGroup/glTF-Sample-Assets) | High-quality **PBR** benchmark models (full metal/rough, 2K–4K textures) — a higher-fidelity tier | CC0 / CC-BY 4.0 (per model) | **Bundled** (category 19) |
| [world-kit](https://github.com/iamnbutler/world-kit) | 1900+ modular world-building GLBs | MIT | *Not bundled* — 1900+ models would bloat the repo; consider selectively |
| [ToxSam/open-source-3D-assets](https://github.com/ToxSam/open-source-3D-assets) | CC0 GLB registry (991+) | CC0 (per description) | *Not bundled* — repo is only a JSON index; the actual GLBs are on external (unreachable) storage |

## Where the bundled assets came from

- **KayKit** (CC0), [github.com/KayKit-Game-Assets](https://github.com/KayKit-Game-Assets):
  Character Packs (Adventurers, Skeletons) → `01-characters`, `09-weapons-and-items`;
  Dungeon Remastered → `02-environments-dungeon`; City Builder Bits → `03-buildings-city`, `04-vehicles`;
  Furniture Bits → `05-props-furniture`; Medieval Hexagon Pack → `06-terrain-vegetation`, `08-buildings-medieval`;
  Space Base Bits → `07-scifi-space`; Prototype Bits → `10-prototype-greybox`.
- **Kenney** starter kits (MIT), [github.com/KenneyNL](https://github.com/KenneyNL):
  3D Platformer → `14`, City Builder → `15`, Racing → `16`, FPS → `17`.
- **kit-cidade-lowpoly** (CC0), [github.com/kayquer/kit-cidade-lowpoly](https://github.com/kayquer/kit-cidade-lowpoly)
  (base models only; the 587 colour *variants* were skipped to keep the repo lean) → `18-lowpoly-city-kit`.
- **glTF-Sample-Assets** (CC0 / CC-BY 4.0 per model), [github.com/KhronosGroup/glTF-Sample-Assets](https://github.com/KhronosGroup/glTF-Sample-Assets)
  (curated high-quality PBR flagship models, full-resolution originals) → `19-pbr-showcase`.

Each pack's original license text is stored in the corresponding category folder (`LICENSE-*`).

## Recommended starting points (from the request)

- Characters & stylized models: Fab, Quaternius, VRoid Hub — *bundled CC0 alternatives in `01-characters`.*
- Humanoid rigging & animations: Mixamo.
- Fantasy environments: Fab, KayKit — *bundled in `02-environments-dungeon`, `08-buildings-medieval`.*
- Forests & vegetation: Fab, Quaternius, Poly Haven — *bundled in `06-terrain-vegetation`.*
- Buildings & city assets: Fab, Sketchfab — *bundled in `03-buildings-city`, `04-vehicles`, `15`, `18`.*
- PBR materials & HDRIs: Poly Haven, ambientCG (see `12-materials-textures-hdris`).
- General-purpose free game assets: Kenney, Poly Pizza — *Kenney bundled in `14`–`17`.*

## License notes (from the request)

- **CC0** — generally permits reuse, modification and commercial use without attribution.
- **CC BY** — attribution required.
- **CC BY-NC** — non-commercial use only.
- **MIT** — permissive; retain the copyright notice and license text when redistributing.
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
        open(os.path.join(OUT, cat, "README.md"), "w").write(cat_readme(cat, meta))
        print("wrote", cat)
    open(os.path.join(REPO, "README.md"), "w").write(root_readme(man))
    print("wrote README.md")
    open(os.path.join(REPO, "SOURCES.md"), "w").write(SOURCES)
    print("wrote SOURCES.md")

if __name__ == "__main__":
    main()
