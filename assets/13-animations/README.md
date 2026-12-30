# Animations

Humanoid rigging and motion-capture-style animation clips (walk, run, jump, idle, combat, etc.).

> **Documentation only — no assets bundled.** Mixamo was **not reachable from the build environment** (only GitHub and
> PyPI were), and its assets are governed by Adobe's terms, so nothing is redistributed here. This folder is a
> catalogue + workflow guide.

## Recommended source

| Source | What you get | Format | License |
|--------|--------------|--------|---------|
| [Mixamo](https://www.mixamo.com/) | Auto-rigging for humanoid characters + a large animation library (walk/run/jump/combat/idle/…) | FBX (with skin) / DAE | Review Adobe's current Mixamo terms before use |

## Typical workflow with the bundled CC0 characters

1. Take a humanoid character (e.g. a KayKit CC0 character from [`../01-characters/`](../01-characters/), or your own).
2. Use Mixamo to auto-rig it and preview/apply animation clips.
3. Export as FBX (with skin) and import into your engine (Unreal/Unity/Godot).
4. Retarget the animations to your in-engine skeleton as needed.

## Alternative / complementary sources

- [Quaternius](https://quaternius.com/) — stylized character **animation packs** (CC0 / QAL per pack).
- [Fab](https://www.fab.com/) — paid and free animation packs (check each listing).
- [Sketchfab](https://sketchfab.com/) — downloadable rigged/animated models (per-model license).

> Note: KayKit's CC0 character packs (bundled in `01-characters`) are **static meshes**; add a skeleton + animations
> (e.g. via Mixamo) before using them for gameplay.
