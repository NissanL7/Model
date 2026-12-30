# Free 3D Game Asset Library (categorized)

A categorized, ready-to-use collection of **free 3D game assets** (low-poly, game-ready `.glb` models) organized into folders by category. Each model ships with a short description and an offline reference render.

**697 models across 10 categories.** All bundled models are **CC0 1.0 Universal** — free for personal, educational and commercial use, including redistribution.

> **How this was built.** The asset websites listed in the original request (Poly Haven, Kenney, Quaternius, ambientCG, Sketchfab, VRoid Hub, Mixamo, Fab, Poly Pizza) were **not reachable from the build environment** (only GitHub and PyPI were). The downloadable assets below were therefore sourced from the **official CC0 asset packs that KayKit (Kay Lousberg) publishes on GitHub** ([`KayKit-Game-Assets`](https://github.com/KayKit-Game-Assets)), converted to self-contained `.glb`, and categorized. Every website from the request — including the ones that could not be downloaded from here — is documented with license and download guidance in [`SOURCES.md`](SOURCES.md).

## Categories

| Folder | Models | Content | Source pack(s) | License |
|--------|-------:|---------|----------------|---------|
| [`01-characters/`](assets/01-characters/) | 10 | Characters | KayKit Character Pack: Adventurers, KayKit Character Pack: Skeletons, Original repository upload | CC0 |
| [`02-environments-dungeon/`](assets/02-environments-dungeon/) | 203 | Environments — Dungeon | KayKit Dungeon Remastered | CC0 |
| [`03-buildings-city/`](assets/03-buildings-city/) | 36 | Buildings & City | KayKit City Builder Bits | CC0 |
| [`04-vehicles/`](assets/04-vehicles/) | 5 | Vehicles | KayKit City Builder Bits | CC0 |
| [`05-props-furniture/`](assets/05-props-furniture/) | 53 | Props & Furniture | KayKit Furniture Bits | CC0 |
| [`06-terrain-vegetation/`](assets/06-terrain-vegetation/) | 102 | Terrain & Vegetation | KayKit Medieval Hexagon Pack | CC0 |
| [`07-scifi-space/`](assets/07-scifi-space/) | 57 | Sci-Fi & Space | KayKit Space Base Bits | CC0 |
| [`08-buildings-medieval/`](assets/08-buildings-medieval/) | 119 | Buildings — Medieval | KayKit Medieval Hexagon Pack | CC0 |
| [`09-weapons-and-items/`](assets/09-weapons-and-items/) | 40 | Weapons & Items | KayKit Character Pack: Skeletons, KayKit Character Pack: Adventurers | CC0 |
| [`10-prototype-greybox/`](assets/10-prototype-greybox/) | 72 | Prototype / Greybox | KayKit Prototype Bits | CC0 |
| [`11-anime-characters/`](assets/11-anime-characters/) | 0 | Anime-style humanoid characters (VRoid Hub, Fab) — *documentation only* | — | see SOURCES |
| [`12-materials-textures-hdris/`](assets/12-materials-textures-hdris/) | 0 | PBR materials, textures, HDRIs (Poly Haven, ambientCG) — *documentation only* | — | CC0 |
| [`13-animations/`](assets/13-animations/) | 0 | Humanoid rigging & animation (Mixamo) — *documentation only* | — | see SOURCES |

## Folder layout

```
assets/
  01-characters … 10-prototype-greybox   bundled CC0 models
  11-anime-characters … 13-animations    documentation-only (sites not reachable)
    models/        self-contained .glb models
    references/    offline .png render per model
    cover.png      montage cover built from the model renders
    LICENSE-*.txt  the CC0 license text of each source pack
    README.md      per-model descriptions + reference images
tools/             reproducible build scripts (download → convert → render → docs)
SOURCES.md         every website from the request: description, license, download guidance
```

## License & attribution

- All bundled models: **Creative Commons Zero v1.0 Universal (CC0)** — no attribution required, but crediting **Kay Lousberg / KayKit** ([kaylousberg.com](https://kaylousberg.com/), [github.com/KayKit-Game-Assets](https://github.com/KayKit-Game-Assets)) is appreciated. The original CC0 license text from each pack is included in every category folder.
- `assets/01-characters/models/character-3d-asset.glb` was the file originally uploaded to this repository; its source/license was not recorded — verify before redistribution.

## Rebuilding

The library is reproducible. With Node + `gltf-pipeline` and Python (`trimesh matplotlib numpy Pillow`) installed:

```bash
# 1. download CC0 packs from GitHub (codeload)  ->  /tmp/packs
# 2. python3 tools/build_assets.py   # convert glTF->GLB, render references, copy licenses
# 3. python3 tools/make_covers.py    # build category covers
# 4. python3 tools/generate_readmes.py
```
