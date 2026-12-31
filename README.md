# Free 3D Game Asset Library (categorized)

A categorized, ready-to-use collection of **free 3D game assets** (low-poly, game-ready `.glb` models) organized into folders by category. Each model ships with a short description and an offline reference render.

**1009 models across 17 asset categories** (+3 documentation-only folders). Bundled models are **CC0 1.0** (KayKit, kit-cidade, glTF-Sample-Assets), **CC-BY 4.0** (glTF-Sample-Assets, attribution required) or **MIT** (Kenney starter kits, © Kenney) — free for personal, educational and commercial use, including redistribution. Two higher-quality tiers: `19-pbr-showcase` (**high-quality PBR**, full-resolution textures, not low-poly) and `20-vrm-anime-characters` (**anime-style VRoid avatars** in `.vrm`, previewed in-browser with three-vrm).

## Live demo

Browse and preview every model (interactive 3D viewer, search, per-model download) at **https://model-3d-assets.vercel.app**.
The static site lives in [`web/`](web/) and is served from the `assets/` folders via jsDelivr CDN.

> **How this was built.** The asset websites in the original request (Poly Haven, Kenney, Quaternius, ambientCG, Sketchfab, VRoid Hub, Mixamo, Fab, Poly Pizza) were **not reachable from the build environment** (only GitHub and PyPI were). The bundled assets were therefore sourced from **official free/CC0/MIT asset packs published on GitHub** — [KayKit](https://github.com/KayKit-Game-Assets) (Kay Lousberg), [Kenney](https://github.com/KenneyNL) starter kits, and [kit-cidade-lowpoly](https://github.com/kayquer/kit-cidade-lowpoly) — converted to self-contained `.glb`, rendered, and categorized. Every website from the request is documented with license and download guidance in [`SOURCES.md`](SOURCES.md).

## Categories

| Folder | Models | Content | Source pack(s) | License |
|--------|-------:|---------|----------------|---------|
| [`01-characters/`](assets/01-characters/) | 10 | Characters | KayKit Character Pack: Adventurers, KayKit Character Pack: Skeletons, Original repository upload | CC0/mixed |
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
| [`14-kenney-platformer/`](assets/14-kenney-platformer/) | 15 | Kenney — 3D Platformer Kit | Kenney Starter Kit: 3D Platformer | MIT |
| [`15-kenney-city-builder/`](assets/15-kenney-city-builder/) | 15 | Kenney — City Builder Kit | Kenney Starter Kit: City Builder | MIT |
| [`16-kenney-racing/`](assets/16-kenney-racing/) | 13 | Kenney — Racing Kit | Kenney Starter Kit: Racing | MIT |
| [`17-kenney-fps/`](assets/17-kenney-fps/) | 10 | Kenney — FPS Kit | Kenney Starter Kit: FPS | MIT |
| [`18-lowpoly-city-kit/`](assets/18-lowpoly-city-kit/) | 207 | Low-Poly City Kit (kit-cidade) | kit-cidade-lowpoly | CC0 |
| [`19-pbr-showcase/`](assets/19-pbr-showcase/) | 11 | High-Quality PBR Showcase | glTF Sample Assets (Khronos) | CC0/CC-BY |
| [`20-vrm-anime-characters/`](assets/20-vrm-anime-characters/) | 41 | VRM Anime Characters (`.vrm`, three-vrm preview) | VRoid avatars (per-creator) | per-creator |

## Folder layout

```
assets/
  01-characters … 10-prototype-greybox   KayKit CC0 models
  11-anime-characters … 13-animations    documentation-only (sites not reachable)
  14-kenney-platformer … 17-kenney-fps   Kenney starter kits (MIT)
  18-lowpoly-city-kit                    kit-cidade (CC0)
  19-pbr-showcase                        high-quality PBR (CC0/CC-BY)
  20-vrm-anime-characters                anime-style VRoid avatars (.vrm, per-creator)
    models/        self-contained .glb models (or .vrm for category 20)
    references/    offline .png render per model (GLB categories only)
    cover.png      montage cover built from the model renders
    LICENSE-*      the license text of each source pack
    README.md      per-model descriptions + reference images
tools/             reproducible build scripts (download → convert → render → docs)
SOURCES.md         every website from the request + extra sources: description, license, guidance
```

## License & attribution

- **KayKit** models — **CC0 1.0** (no attribution required; crediting [Kay Lousberg / KayKit](https://kaylousberg.com/) is appreciated).
- **kit-cidade-lowpoly** — **CC0 1.0** ([github.com/kayquer/kit-cidade-lowpoly](https://github.com/kayquer/kit-cidade-lowpoly)).
- **Kenney** starter-kit models — **MIT** (Copyright © Kenney). The MIT license text is included in each Kenney category folder; retain the copyright notice when redistributing.
- **glTF-Sample-Assets** (Khronos) — **CC0 1.0** or **CC-BY 4.0** per model. These are high-quality PBR benchmark models kept at full resolution. CC-BY 4.0 models require attribution — see [`assets/19-pbr-showcase/ATTRIBUTION.md`](assets/19-pbr-showcase/ATTRIBUTION.md).
- `assets/01-characters/models/character-3d-asset.glb` was the file originally uploaded to this repository; its source/license was not recorded — verify before redistribution.

## Rebuilding

The library is reproducible. With Node + `gltf-pipeline` and Python (`trimesh matplotlib numpy Pillow`) installed:

```bash
# 1. download CC0/MIT packs from GitHub (codeload)  ->  /tmp/packs, /tmp/newp
# 2. python3 tools/build_assets_full.py   # KayKit packs: convert glTF->GLB, render, licenses
# 3. python3 tools/build_assets_more.py    # Kenney + kit-cidade additions
# 4. python3 tools/make_covers.py          # category covers
# 5. python3 tools/generate_readmes.py
```
