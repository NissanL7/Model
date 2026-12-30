#!/usr/bin/env python3
"""Rebuild tools/manifest.json by scanning the generated assets/ folders.
Used when the heavy render step completed but the manifest write was interrupted."""
import os, json, glob
from build_assets_full import humanize, CATS
try:
    from build_assets import CURATED  # keep nicer hand-written descriptions for the hero models
    NICE = {(cat, name): desc for cat, m in CURATED.items() for (_p, name, desc) in m["items"]}
except Exception:
    NICE = {}

REPO = "/home/user/Model"
OUT = os.path.join(REPO, "assets")

CAT_PACK = {"02":"dungeon","03":"city","04":"city","05":"furniture","06":"hexagon",
            "07":"space","08":"hexagon","10":"prototype"}

def infer_pack(cat, name):
    if cat == "01-characters":
        if name == "character-3d-asset": return "original"
        return "skeletons" if name.startswith("Skeleton_") else "adventures"
    if cat == "09-weapons-and-items":
        return "skeletons" if name.startswith("Skeleton_") else "adventures"
    return CAT_PACK.get(cat[:2], "unknown")

def main():
    manifest = {}
    for cat, (title, blurb) in CATS.items():
        mdir = os.path.join(OUT, cat, "models")
        if not os.path.isdir(mdir):
            continue
        entries = []
        for g in sorted(glob.glob(os.path.join(mdir, "*.glb"))):
            name = os.path.splitext(os.path.basename(g))[0]
            entries.append({"name": name, "desc": NICE.get((cat, name), humanize(name)),
                            "pack": infer_pack(cat, name),
                            "glb": f"models/{name}.glb",
                            "ref": f"references/{name}.png"})
        manifest[cat] = {"title": title, "blurb": blurb, "items": entries}
    json.dump(manifest, open(os.path.join(REPO, "tools", "manifest.json"), "w"), indent=2)
    total = sum(len(v["items"]) for v in manifest.values())
    for k, v in manifest.items():
        print(f"  {k}: {len(v['items'])}")
    print("TOTAL", total)

if __name__ == "__main__":
    main()
