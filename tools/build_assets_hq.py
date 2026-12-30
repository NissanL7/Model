#!/usr/bin/env python3
"""Add a HIGH-QUALITY PBR showcase from KhronosGroup/glTF-Sample-Assets.

These are the industry-standard high-fidelity PBR benchmark models (full
metal/rough PBR, 2K-4K textures) -- a step up in quality from the low-poly
packs. Added at FULL quality: the original glTF-Binary .glb is downloaded
verbatim (no conversion, no downscaling). Each model's official screenshot
is used as the reference image, and its per-model license + author (CC0 /
CC-BY 4.0 only) is recorded for attribution.

Files are fetched individually via the GitHub blobs API (the repo is 1.8 GB,
so we pull only the curated models, not the whole tarball).
"""
import os, json, re, urllib.request, base64

REPO = "/home/user/Model"
OUT = os.path.join(REPO, "assets", "19-pbr-showcase")
REPO_SLUG = "KhronosGroup/glTF-Sample-Assets"
API = f"https://api.github.com/repos/{REPO_SLUG}"
HDR = {"User-Agent": "arena-agent", "Accept": "application/vnd.github.raw"}

# curated flagship high-quality PBR models (CC0 / CC-BY 4.0 only -- commercial safe)
CURATED = ["Avocado","BoomBox","WaterBottle","Lantern","FlightHelmet","Corset",
           "ToyCar","CarConcept","IridescentDishWithOlives","AnisotropyBarnLamp",
           "MaterialsVariantsShoe","Fox"]

def api(url, raw=True, binary=False):
    h = dict(HDR)
    if not raw: h["Accept"] = "application/vnd.github+json"
    r = urllib.request.Request(url, headers=h)
    data = urllib.request.urlopen(r, timeout=60).read()
    return data if binary else data.decode("utf-8","replace")

def get_tree():
    d = json.loads(api(API + "/git/trees/HEAD?recursive=1", raw=False))
    m = {}
    for t in d.get("tree", []):
        m[t["path"]] = t.get("sha")
    return m

def parse_readme(md):
    desc = re.search(r"## Description\s*\n+(.+?)(?:\n\n|\n##)", md, re.S)
    legal = re.search(r"## Legal\s*\n+(.+?)(?:\n\n|\n##|<!--)", md, re.S)
    d = (desc.group(1).strip() if desc else "").replace("&copy;","(c)")
    d = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", d)   # strip md links -> text
    d = re.sub(r"\s+"," ", d).strip()
    l = (legal.group(1).strip() if legal else "").replace("&copy;","(c)")
    l = re.sub(r"\s+"," ", l).strip()
    # author: "(c) YEAR, AUTHOR." 
    am = re.search(r"\(c\)\s*\d{4},\s*([^.]+)\.", l)
    author = am.group(1).strip() if am else ""
    # license short
    if "Zero" in l: lic = "CC0 1.0"
    elif "Non Commercial" in l or "NonCommercial" in l: lic = "CC-BY-NC 4.0"
    elif "Attribution 4.0" in l: lic = "CC-BY 4.0"
    elif "Apache" in l: lic = "Apache-2.0"
    else: lic = l[:40]
    return d, author, lic

def main():
    os.makedirs(os.path.join(OUT,"models"), exist_ok=True)
    os.makedirs(os.path.join(OUT,"references"), exist_ok=True)
    tree = get_tree()
    items, attrib = [], ["# Attribution — High-Quality PBR Showcase\n",
        "Models from [KhronosGroup/glTF-Sample-Assets](https://github.com/KhronosGroup/glTF-Sample-Assets). "
        "Licenses are per-model; CC-BY 4.0 models require the attribution below.\n"]
    for n in CURATED:
        glb_path = f"Models/{n}/glTF-Binary/{n}.glb"
        shot_path = f"Models/{n}/screenshot/screenshot.jpg"
        if glb_path not in tree:
            print("  MISSING glb", n); continue
        # full-quality model, verbatim
        glb = api(API + f"/git/blobs/{tree[glb_path]}", binary=True)
        open(os.path.join(OUT,"models",n+".glb"),"wb").write(glb)
        ref = None
        if shot_path in tree:
            shot = api(API + f"/git/blobs/{tree[shot_path]}", binary=True)
            open(os.path.join(OUT,"references",n+".jpg"),"wb").write(shot)
            ref = f"references/{n}.jpg"
        md = api(API + f"/contents/Models/{n}/README.md")
        d, author, lic = parse_readme(md)
        if len(d) > 140: d = d[:137].rsplit(" ",1)[0] + "…"
        desc = f"{d} — © {author}, {lic}." if author else f"{d} — {lic}."
        items.append({"name": n, "desc": desc, "pack": "gltf-samples",
                      "license": lic, "author": author,
                      "glb": f"models/{n}.glb", "ref": ref})
        attrib.append(f"- **{n}** — © {author or 'unknown'}, {lic}. Source: `Models/{n}` in glTF-Sample-Assets.")
        print(f"  + {n} ({lic}) {len(glb)/1048576:.1f}MB")

    open(os.path.join(OUT,"ATTRIBUTION.md"),"w").write("\n".join(attrib)+"\n")

    man_path = os.path.join(REPO,"tools","manifest.json")
    man = json.load(open(man_path))
    man["19-pbr-showcase"] = {
        "title": "High-Quality PBR Showcase",
        "blurb": "High-fidelity PBR benchmark models (full metal/rough PBR, high-res textures) — a higher-quality tier than the low-poly packs. Full-quality originals; per-model CC0/CC-BY licenses.",
        "items": items,
    }
    json.dump(man, open(man_path,"w"), indent=2)
    print(f"added {len(items)} HQ models; manifest categories now {len(man)}")

if __name__ == "__main__":
    main()
