# Sources — every website from the request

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
