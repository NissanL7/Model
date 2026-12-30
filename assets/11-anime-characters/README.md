# Anime Characters

Anime-style humanoid 3D characters (often VRM/glTF) for anime-inspired RPGs.

> **Documentation only — no assets bundled.** The sources below (VRoid Hub, Fab) were **not reachable from the build
> environment** (only GitHub and PyPI were), and their per-model download/licensing terms vary, so nothing is
> redistributed here. This folder catalogues the recommended sources and how to obtain and license them.

## Recommended sources

| Source | What you get | Format | License |
|--------|--------------|--------|---------|
| [VRoid Hub](https://hub.vroid.com/) | Anime-style humanoid characters made in VRoid Studio | VRM (importable to glTF/FBX via converters) | Per-creator — check each model's terms; download availability and usage permissions vary |
| [Fab](https://www.fab.com/) | Stylized / anime characters, rigs, animations | FBX / glTF / Unreal | Check each asset listing |
| [Sketchfab](https://sketchfab.com/) | Community anime/game characters | glTF / FBX / OBJ | Per-model — check the download license and creator requirements |

## How to add models here

1. Download a character from one of the sources above (respect its license and attribution requirements).
2. Convert to a self-contained `.glb` if needed (e.g. `gltf-pipeline -i model.gltf -o model.glb`, or Blender's glTF exporter).
3. Place it in `assets/08-anime-characters/models/` and add a reference render + description to this README,
   following the pattern in [`../01-characters/README.md`](../01-characters/README.md).

## Bundled alternative (CC0)

For a free, redistributable stylized humanoid to prototype with right now, see
[`../01-characters/`](../01-characters/) (KayKit CC0 characters). They are low-poly stylized, not high-fidelity anime,
but are fully licensed for commercial use.

> **Quality note:** premium anime action-RPG characters need proper topology, facial geometry, hair cards, materials,
> shaders, skeletons and animation — free low-poly packs are prototyping-grade, not a substitute for that.
