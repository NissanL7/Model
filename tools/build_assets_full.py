#!/usr/bin/env python3
"""Expand the library to ALL models in the CC0 KayKit packs.

- Enumerates every .glb/.gltf in each pack, auto-classifies into a category.
- glTF -> GLB via gltf-pipeline; GLB copied as-is.
- Renders a reference PNG per model (parallel, tools/render_glb.py).
- Copies each pack's CC0 license into every category that uses it.
- Writes tools/manifest.json (auto-generated descriptions) for the README generator.
"""
import os, sys, json, glob, shutil, subprocess
from multiprocessing import Pool

REPO = "/home/user/Model"
OUT = os.path.join(REPO, "assets")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

PACKS = {
    "adventures": "/tmp/ktest/KayKit-Character-Pack-Adventures-1.0-main",
    "skeletons":  "/tmp/packs/KayKit-Character-Pack-Skeletons-1.0-main",
    "dungeon":    "/tmp/packs/KayKit-Dungeon-Remastered-1.0-main",
    "city":       "/tmp/packs/KayKit-City-Builder-Bits-1.0-main",
    "furniture":  "/tmp/packs/KayKit-Furniture-Bits-1.0-main",
    "hexagon":    "/tmp/packs/KayKit-Medieval-Hexagon-Pack-1.0-main",
    "space":      "/tmp/packs/KayKit-Space-Base-Bits-1.0-main",
    "prototype":  "/tmp/packs/KayKit-Prototype-Bits-1.0-main",
}

CATS = {
 "01-characters":          ("Characters", "Stylized low-poly humanoid and undead characters for RPG/action prototypes."),
 "02-environments-dungeon":("Environments — Dungeon", "Modular dungeon kit: floors, walls, stairs, columns and set-dressing props."),
 "03-buildings-city":      ("Buildings & City", "Modern modular city buildings, roads and street infrastructure."),
 "04-vehicles":            ("Vehicles", "Low-poly city vehicles for traffic and gameplay."),
 "05-props-furniture":     ("Props & Furniture", "Interior furniture and decorative props."),
 "06-terrain-vegetation":  ("Terrain & Vegetation", "Hexagonal terrain tiles, trees, rocks, mountains, water and sky decoration."),
 "07-scifi-space":         ("Sci-Fi & Space", "Modular sci-fi base modules, cargo, landers and surface structures."),
 "08-buildings-medieval":  ("Buildings — Medieval", "Medieval hexagon buildings, castles, towers, walls and structures."),
 "09-weapons-and-items":   ("Weapons & Items", "RPG weapons, shields and handheld items for the character packs."),
 "10-prototype-greybox":   ("Prototype / Greybox", "Greyboxing primitives and blockout pieces for level prototyping."),
}

ADV_CHARS = {"Barbarian","Knight","Mage","Rogue","Rogue_Hooded"}
SKEL_CHARS = {"Skeleton_Warrior","Skeleton_Mage","Skeleton_Rogue","Skeleton_Minion"}
HEX_NATURE = ("hex_","tree","mountain","hill","rock","cloud","water","waterlily","waterplant","grass","coast","river")

def strip_name(path):
    b = os.path.basename(path)
    for ext in (".glb", ".gltf"):
        if b.endswith(ext):
            b = b[:-len(ext)]
    if b.endswith(".gltf"):
        b = b[:-len(".gltf")]
    return b

def classify(pack, name, path):
    if pack == "adventures":
        return "01-characters" if name in ADV_CHARS else "09-weapons-and-items"
    if pack == "skeletons":
        return "01-characters" if (name in SKEL_CHARS or "/Characters/" in path) else "09-weapons-and-items"
    if pack == "dungeon":   return "02-environments-dungeon"
    if pack == "city":      return "04-vehicles" if name.startswith("car_") else "03-buildings-city"
    if pack == "furniture": return "05-props-furniture"
    if pack == "space":     return "07-scifi-space"
    if pack == "prototype": return "10-prototype-greybox"
    if pack == "hexagon":
        return "06-terrain-vegetation" if name.lower().startswith(HEX_NATURE) else "08-buildings-medieval"
    return "05-props-furniture"

SYN = {"hex":"hexagonal","gltf":"","obj":"","A":"A","tga":""}
def humanize(name):
    toks = [t for t in name.split("_") if t]
    out = []
    for t in toks:
        lt = t.lower()
        if lt in SYN and SYN[lt]:
            out.append(SYN[lt])
        elif len(t) == 1 and t.isalpha():
            out.append("variant " + t.upper())
        else:
            out.append(t)
    s = " ".join(out)
    return (s[0].upper() + s[1:] + ".") if s else name

def enumerate_pack(pack):
    root = PACKS[pack]
    items = []
    for p in glob.glob(os.path.join(root, "**", "*.glb"), recursive=True):
        items.append((strip_name(p), p, "glb"))
    for p in glob.glob(os.path.join(root, "**", "*.gltf"), recursive=True):
        items.append((strip_name(p), p, "gltf"))
    # dedupe by name (prefer glb)
    seen = {}
    for name, p, ext in items:
        if name not in seen or ext == "glb":
            seen[name] = (p, ext)
    return [(n, v[0], v[1]) for n, v in seen.items()]

def convert_gltf_to_glb(src, dst):
    subprocess.run(["gltf-pipeline", "-i", src, "-o", dst], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def _render_worker(task):
    from render_glb import render
    src, dst, elev, azim, size = task
    try:
        render(src, dst, elev, azim, size)
        return (src, True)
    except Exception as e:
        return (src, False, str(e)[-120:])

def main():
    # build the full plan
    plan = {}  # cat -> list of dict
    for pack in PACKS:
        for name, src, ext in enumerate_pack(pack):
            cat = classify(pack, name, src)
            plan.setdefault(cat, []).append({"name": name, "pack": pack, "src": src, "ext": ext})

    manifest = {}
    render_tasks = []
    for cat, meta in CATS.items():
        models_dir = os.path.join(OUT, cat, "models")
        refs_dir = os.path.join(OUT, cat, "references")
        os.makedirs(models_dir, exist_ok=True)
        os.makedirs(refs_dir, exist_ok=True)
        entries = []
        packs_used = set()
        for it in plan.get(cat, []):
            name = it["name"]
            dst_glb = os.path.join(models_dir, name + ".glb")
            if it["ext"] == "glb":
                shutil.copy2(it["src"], dst_glb)
            else:
                try:
                    convert_gltf_to_glb(it["src"], dst_glb)
                except Exception as e:
                    print("  convert fail", cat, name, e); continue
            ref = os.path.join(refs_dir, name + ".png")
            elev = 55 if name.lower().startswith(("hex_", "floor_")) else 18
            render_tasks.append((dst_glb, ref, elev, -60, 360))
            entries.append({"name": name, "desc": humanize(name), "pack": it["pack"],
                            "glb": f"models/{name}.glb", "ref": f"references/{name}.png"})
            packs_used.add(it["pack"])
        entries.sort(key=lambda e: e["name"].lower())
        for pk in packs_used:
            lics = glob.glob(os.path.join(PACKS[pk], "**", "LICENSE.txt"), recursive=True)
            if lics:
                shutil.copy2(lics[0], os.path.join(OUT, cat, f"LICENSE-{pk}.txt"))
        manifest[cat] = {"title": meta[0], "blurb": meta[1], "items": entries}
        print(f"  {cat}: {len(entries)} models")

    # original repo character asset (already in 01-characters/models)
    orig = os.path.join(OUT, "01-characters", "models", "character-3d-asset.glb")
    if os.path.exists(orig):
        ref = os.path.join(OUT, "01-characters", "references", "character-3d-asset.png")
        render_tasks.append((orig, ref, 15, -70, 360))
        manifest["01-characters"]["items"].append({
            "name": "character-3d-asset", "desc": "Original character asset uploaded to this repository (source/author not recorded).",
            "pack": "original", "glb": "models/character-3d-asset.glb", "ref": "references/character-3d-asset.png"})

    print(f"rendering {len(render_tasks)} references (parallel)...")
    with Pool(processes=6) as pool:
        fails = 0
        for res in pool.imap_unordered(_render_worker, render_tasks, chunksize=4):
            if not res[1]:
                fails += 1
                if fails <= 10:
                    print("  render fail", res)
        print(f"  render done, {fails} failures")

    json.dump(manifest, open(os.path.join(REPO, "tools", "manifest.json"), "w"), indent=2)
    total = sum(len(m["items"]) for m in manifest.values())
    print(f"manifest written: {total} models across {len(manifest)} categories")

if __name__ == "__main__":
    main()
