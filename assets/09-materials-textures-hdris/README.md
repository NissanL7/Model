# Materials, Textures & HDRIs

PBR materials, surface textures and HDRIs (image-based lighting) for environments and props.

> **Documentation only — no assets bundled.** Poly Haven and ambientCG were **not reachable from the build
> environment** (only GitHub and PyPI were), so no textures/HDRIs are redistributed here. Both sources are **CC0**, so
> you can freely download and use their assets — this folder is a catalogue + download guide.

## Recommended sources (both CC0)

| Source | What you get | Format | License |
|--------|--------------|--------|---------|
| [Poly Haven](https://polyhaven.com/) | PBR materials, scanned 3D objects, HDRIs, textures | EXR / PNG / glTF | **CC0** — no attribution required |
| [ambientCG](https://ambientcg.com/) | PBR materials, surface textures, HDRIs, some 3D assets (incl. Substances) | PNG / EXR / SBSAR | **CC0** — no attribution required |

## How to use

1. Download a material (base color, normal, roughness, metalness, AO maps) or an HDRI from Poly Haven / ambientCG.
2. Apply the material maps to any bundled model (e.g. the CC0 KayKit props in
   [`../05-props-furniture/`](../05-props-furniture/) or buildings in [`../03-buildings-city/`](../03-buildings-city/)).
3. Use HDRIs for image-based lighting / skyboxes in your engine.

> Tip: Poly Haven and ambientCG both offer free command-line / API access and Blender/Unreal/Unity importers, which is
> the easiest way to pull large batches once you have network access to those sites.
