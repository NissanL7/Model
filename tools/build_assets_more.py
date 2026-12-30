#!/usr/bin/env python3
"""Add MORE free 3D models from additional GitHub-hosted CC0/MIT sources:
  - Kenney starter kits (MIT, © Kenney): platformer, city-builder, racing, FPS
  - kit-cidade-lowpoly (CC0): Brazilian low-poly city kit (base models only)
Appends categories 14-18 to tools/manifest.json, renders references, copies licenses.
"""
import os, sys, json, glob, shutil, subprocess
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REPO = "/home/user/Model"
OUT = os.path.join(REPO, "assets")
NEW = "/tmp/newp"

CAT_PT_EN = {"agro":"agriculture","agua":"water","anexos":"annexes","beira_rio":"riverside",
 "comercial":"commercial","energia":"energy","industrial":"industrial","lazer":"leisure",
 "mobiliario":"furniture","parques":"parks","publicos":"public","residencial":"residential",
 "residuos":"waste","ruas":"streets","terreno":"terrain","transporte":"transport",
 "vegetacao":"vegetation","veiculos":"vehicles"}

def humanize(name):
    toks = [t for t in name.replace("-", "_").split("_") if t]
    out = []
    for t in toks:
        if len(t) == 1 and t.isalpha():
            out.append("variant " + t.upper())
        else:
            out.append(t)
    s = " ".join(out)
    return (s[0].upper() + s[1:] + ".") if s else name

NEW_CATS = {
 "14-kenney-platformer":  ("Kenney — 3D Platformer Kit", "CC0-style low-poly platformer kit: platforms, coins, bricks, character, flags (Kenney, MIT).", "kenney-platformer", f"{NEW}/Starter-Kit-3D-Platformer-main/models", f"{NEW}/Starter-Kit-3D-Platformer-main/LICENSE.md"),
 "15-kenney-city-builder":("Kenney — City Builder Kit", "Low-poly city kit: buildings, roads, pavements, trees (Kenney, MIT).", "kenney-city", f"{NEW}/Starter-Kit-City-Builder-main/models", f"{NEW}/Starter-Kit-City-Builder-main/LICENSE.md"),
 "16-kenney-racing":      ("Kenney — Racing Kit", "Low-poly racing kit: track pieces, trucks, motorcycle, decorations (Kenney, MIT).", "kenney-racing", f"{NEW}/Starter-Kit-Racing-main/models", f"{NEW}/Starter-Kit-Racing-main/LICENSE"),
 "17-kenney-fps":         ("Kenney — FPS Kit", "Low-poly FPS kit: blasters, walls, platforms, flying enemy (Kenney, MIT).", "kenney-fps", f"{NEW}/Starter-Kit-FPS-main/models", f"{NEW}/Starter-Kit-FPS-main/LICENSE.md"),
 "18-lowpoly-city-kit":   ("Low-Poly City Kit (kit-cidade)", "Brazilian low-poly city kit (CC0): streets, buildings, vehicles, vegetation, furniture and more.", "kit-cidade", f"{NEW}/kit-cidade-lowpoly-main/models", None),
}

def _render_worker(task):
    from render_glb import render
    src, dst, elev, azim, size = task
    try:
        render(src, dst, elev, azim, size); return (src, True)
    except Exception as e:
        return (src, False, str(e)[-120:])

def load_catalogo():
    p = f"{NEW}/kit-cidade-lowpoly-main/models/catalogo.json"
    try:
        cat = json.load(open(p))
        # key "categoria/id" -> categoria
        return {k.split("/")[-1]: v.get("categoria", "") for k, v in cat.items()}
    except Exception:
        return {}

def main():
    man_path = os.path.join(REPO, "tools", "manifest.json")
    manifest = json.load(open(man_path))
    cat_map = load_catalogo()
    render_tasks = []

    for cat, (title, blurb, pack, src_dir, lic) in NEW_CATS.items():
        mdir = os.path.join(OUT, cat, "models"); rdir = os.path.join(OUT, cat, "references")
        os.makedirs(mdir, exist_ok=True); os.makedirs(rdir, exist_ok=True)
        entries = []
        glbs = sorted(glob.glob(os.path.join(src_dir, "**", "*.glb"), recursive=True))
        for g in glbs:
            name = os.path.splitext(os.path.basename(g))[0]
            shutil.copy2(g, os.path.join(mdir, name + ".glb"))
            categoria = cat_map.get(name, "")
            if pack == "kit-cidade" and categoria:
                desc = f"{humanize(name)} ({CAT_PT_EN.get(categoria, categoria)})."
                flat = categoria in ("ruas", "terreno")
            else:
                desc = humanize(name); flat = name.startswith("road") or name.startswith("track")
            ref = os.path.join(rdir, name + ".png")
            render_tasks.append((os.path.join(mdir, name + ".glb"), ref, 55 if flat else 18, -60, 360))
            entries.append({"name": name, "desc": desc, "pack": pack,
                            "glb": f"models/{name}.glb", "ref": f"references/{name}.png"})
        # license
        if pack == "kit-cidade":
            lics = glob.glob(f"{NEW}/kit-cidade-lowpoly-main/LICENSE*")
            if lics: shutil.copy2(lics[0], os.path.join(OUT, cat, "LICENSE-kit-cidade.txt"))
        elif lic and os.path.exists(lic):
            shutil.copy2(lic, os.path.join(OUT, cat, f"LICENSE-{pack}.md"))
        manifest[cat] = {"title": title, "blurb": blurb, "items": entries}
        print(f"  {cat}: {len(entries)} models")

    print(f"rendering {len(render_tasks)} references...")
    with Pool(processes=6) as pool:
        fails = 0
        for res in pool.imap_unordered(_render_worker, render_tasks, chunksize=4):
            if not res[1]:
                fails += 1
                if fails <= 10: print("  render fail", res)
        print(f"  render done, {fails} failures")

    json.dump(manifest, open(man_path, "w"), indent=2)
    total = sum(len(v["items"]) for v in manifest.values())
    print(f"manifest updated: {total} models across {len(manifest)} categories")

if __name__ == "__main__":
    main()
