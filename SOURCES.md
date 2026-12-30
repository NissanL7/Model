# Sources — every website from the request + extra finds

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
