#!/usr/bin/env python3
"""Build the categorized 3D asset library from downloaded CC0 packs.

- Resolves each curated model inside the extracted KayKit pack roots.
- Copies GLB models directly; converts GLTF -> GLB via gltf-pipeline.
- Renders a shaded reference PNG per model (tools/render_glb.py).
- Copies each pack's CC0 LICENSE into the category folder.
- Writes tools/manifest.json consumed by the README generator.
"""
import os, sys, json, shutil, subprocess, glob

REPO = "/home/user/Model"
OUT = os.path.join(REPO, "assets")
REND = os.path.join(REPO, "tools", "render_glb.py")

PACKS = {
    "adventures": "/tmp/ktest/KayKit-Character-Pack-Adventures-1.0-main",
    "skeletons":  "/tmp/packs/KayKit-Character-Pack-Skeletons-1.0-main",
    "dungeon":    "/tmp/packs/KayKit-Dungeon-Remastered-1.0-main",
    "city":       "/tmp/packs/KayKit-City-Builder-Bits-1.0-main",
    "furniture":  "/tmp/packs/KayKit-Furniture-Bits-1.0-main",
    "hexagon":    "/tmp/packs/KayKit-Medieval-Hexagon-Pack-1.0-main",
    "space":      "/tmp/packs/KayKit-Space-Base-Bits-1.0-main",
}

# category -> dict(title, blurb, pack, models=[(name, description)])
CURATED = {
 "01-characters": {
   "title": "Characters",
   "blurb": "Stylized low-poly humanoid and undead characters for RPG/action prototypes.",
   "items": [
     ("adventures","Barbarian","Stylized low-poly barbarian; rugged fantasy melee fighter."),
     ("adventures","Knight","Plate-armored knight with sword and shield; frontline defender."),
     ("adventures","Mage","Robed spellcaster with staff; ranged magic user."),
     ("adventures","Rogue","Lightly armored rogue; agile melee/stealth."),
     ("adventures","Rogue_Hooded","Hooded rogue variant for stealthier silhouettes."),
     ("skeletons","Skeleton_Warrior","Undead skeleton warrior with blade and shield."),
     ("skeletons","Skeleton_Mage","Undead skeleton caster with staff."),
   ],
 },
 "02-environments-dungeon": {
   "title": "Environments — Dungeon",
   "blurb": "Modular dungeon kit: floors, walls, stairs, columns and set-dressing props.",
   "items": [
     ("dungeon","floor_tile_large","Large stone floor tile; dungeon ground."),
     ("dungeon","wall","Straight stone wall segment."),
     ("dungeon","wall_doorway","Wall segment with a doorway opening."),
     ("dungeon","wall_window_open","Wall segment with an open window."),
     ("dungeon","stairs","Stone staircase for vertical traversal."),
     ("dungeon","column","Round support column."),
     ("dungeon","pillar_decorated","Decorated pillar with trim."),
     ("dungeon","torch_lit","Wall torch, lit (emissive light-source prop)."),
     ("dungeon","chest_gold","Golden treasure chest; loot container."),
     ("dungeon","barrel_large","Large wooden barrel; storage prop."),
     ("dungeon","table_long","Long wooden table; furniture / set dressing."),
     ("dungeon","banner_red","Red hanging banner; decoration."),
   ],
 },
 "03-buildings-city": {
   "title": "Buildings & City",
   "blurb": "Modular city buildings, roads and street infrastructure.",
   "items": [
     ("city","building_A","City building, variant A."),
     ("city","building_C","City building, variant C."),
     ("city","building_E","City building, variant E."),
     ("city","building_G","City building, variant G."),
     ("city","streetlight","Street light pole."),
     ("city","road_straight","Straight road tile for city streets."),
     ("city","watertower","Elevated water tower."),
     ("city","firehydrant","Fire hydrant; street prop."),
   ],
 },
 "04-vehicles": {
   "title": "Vehicles",
   "blurb": "Low-poly city vehicles for traffic and gameplay.",
   "items": [
     ("city","car_sedan","Sedan car."),
     ("city","car_taxi","Taxi cab."),
     ("city","car_police","Police car."),
     ("city","car_hatchback","Hatchback car."),
     ("city","car_stationwagon","Station wagon."),
   ],
 },
 "05-props-furniture": {
   "title": "Props & Furniture",
   "blurb": "Interior furniture and decorative props for buildings and interiors.",
   "items": [
     ("furniture","armchair","Armchair."),
     ("furniture","couch","Couch / sofa."),
     ("furniture","bed_double_A","Double bed, variant A."),
     ("furniture","cabinet_medium","Medium storage cabinet."),
     ("furniture","chair_A","Chair, variant A."),
     ("furniture","table_medium","Medium table."),
     ("furniture","lamp_standing","Standing floor lamp."),
     ("furniture","rug_rectangle_A","Rectangular rug."),
     ("furniture","shelf_A_big","Large shelf / bookcase."),
     ("furniture","book_set","Set of books; decoration."),
   ],
 },
 "06-terrain-vegetation": {
   "title": "Terrain & Vegetation",
   "blurb": "Hexagonal terrain tiles, trees, rocks, mountains and sky decoration.",
   "items": [
     ("hexagon","hex_grass","Hexagonal grass terrain tile."),
     ("hexagon","hex_water","Hexagonal water tile."),
     ("hexagon","hex_road_A","Hexagonal road tile, variant A."),
     ("hexagon","hex_river_A","Hexagonal river tile, variant A."),
     ("hexagon","tree_single_A","Single tree, variant A."),
     ("hexagon","trees_A_large","Large tree cluster."),
     ("hexagon","mountain_A","Mountain terrain piece."),
     ("hexagon","hill_single_A","Single hill."),
     ("hexagon","rock_single_A","Single rock / boulder."),
     ("hexagon","cloud_big","Large cloud (sky decoration)."),
   ],
 },
 "07-scifi-space": {
   "title": "Sci-Fi & Space",
   "blurb": "Modular sci-fi base modules, cargo, landers and surface structures.",
   "items": [
     ("space","basemodule_A","Sci-fi base module, variant A."),
     ("space","basemodule_C","Sci-fi base module, variant C."),
     ("space","cargo_A","Cargo container."),
     ("space","containers_A","Stackable storage containers."),
     ("space","lander_A","Spacecraft lander."),
     ("space","spacetruck","Surface transport truck."),
     ("space","solarpanel","Solar panel array."),
     ("space","windturbine_tall","Tall wind turbine."),
   ],
 },
}

def build_index(pack_root):
    """basename -> (abspath, ext) for glb/gltf under a pack root."""
    idx = {}
    for ext in ("glb", "gltf"):
        for p in glob.glob(os.path.join(pack_root, "**", "*." + ext), recursive=True):
            b = os.path.splitext(os.path.basename(p))[0]
            if b.endswith(".gltf"):           # dungeon pack ships "name.gltf.glb"
                b = b[:-len(".gltf")]
            idx.setdefault(b, (p, ext))
    return idx

def convert_gltf_to_glb(src, dst):
    subprocess.run(["gltf-pipeline", "-i", src, "-o", dst],
                   check=True, capture_output=True)

def main():
    manifest = {}
    for cat, meta in CURATED.items():
        models_dir = os.path.join(OUT, cat, "models")
        refs_dir = os.path.join(OUT, cat, "references")
        os.makedirs(models_dir, exist_ok=True)
        os.makedirs(refs_dir, exist_ok=True)
        entries = []
        packs_used = set()
        for pack, name, desc in meta["items"]:
            root = PACKS[pack]
            idx = build_index(root)
            if name not in idx:
                print(f"  !! MISSING {cat}/{name} in {pack}")
                continue
            src, ext = idx[name]
            dst_glb = os.path.join(models_dir, name + ".glb")
            if ext == "glb":
                shutil.copy2(src, dst_glb)
            else:
                convert_gltf_to_glb(src, dst_glb)
            ref_png = os.path.join(refs_dir, name + ".png")
            r = subprocess.run([sys.executable, REND, dst_glb, ref_png, "18", "-60", "512"],
                               capture_output=True, text=True)
            if r.returncode != 0:
                print(f"  !! RENDER FAIL {cat}/{name}: {r.stderr[-200:]}")
            entries.append({"name": name, "desc": desc, "pack": pack,
                            "glb": f"models/{name}.glb", "ref": f"references/{name}.png"})
            packs_used.add(pack)
            print(f"  + {cat}/{name} ({ext}->{dst_glb.split('/')[-1]})")
        # copy licenses + pack cover images for packs used
        for pack in packs_used:
            lics = glob.glob(os.path.join(PACKS[pack], "**", "LICENSE.txt"), recursive=True)
            if lics:
                shutil.copy2(lics[0], os.path.join(OUT, cat, f"LICENSE-{pack}.txt"))
            icon = os.path.join(PACKS[pack], "icon.png")
            if os.path.exists(icon):
                shutil.copy2(icon, os.path.join(OUT, cat, f"cover-{pack}.png"))
        manifest[cat] = {"title": meta["title"], "blurb": meta["blurb"], "items": entries}

    # original repo character asset -> 01-characters
    orig = os.path.join(REPO, "character-3d-asset.glb")
    if os.path.exists(orig):
        dst = os.path.join(OUT, "01-characters", "models", "character-3d-asset.glb")
        shutil.copy2(orig, dst)
        ref = os.path.join(OUT, "01-characters", "references", "character-3d-asset.png")
        subprocess.run([sys.executable, REND, dst, ref, "15", "-70", "512"], capture_output=True)
        manifest["01-characters"]["items"].append({
            "name": "character-3d-asset", "desc": "Original character asset uploaded to this repository (source/author not recorded).",
            "pack": "original", "glb": "models/character-3d-asset.glb", "ref": "references/character-3d-asset.png"})
        print("  + 01-characters/character-3d-asset (original)")

    with open(os.path.join(REPO, "tools", "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    print("manifest written")

if __name__ == "__main__":
    main()
