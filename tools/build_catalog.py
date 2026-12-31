#!/usr/bin/env python3
"""Generate web/catalog.json for the 3D asset gallery site from tools/manifest.json.
Models + reference images are served from jsDelivr (GitHub CDN) pinned to the current commit,
so the deployed site stays tiny and needs no bundled binaries."""
import os, json, subprocess
from generate_readmes import PACK_INFO, packs_in, lic_short

REPO = "/home/user/Model"
WEB = os.path.join(REPO, "web")
REPO_SLUG = "NissanL7/Model"

def main():
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO).decode().strip()
    man = json.load(open(os.path.join(REPO, "tools", "manifest.json")))
    cats = []
    for cat, meta in man.items():
        items = meta["items"]
        if not items:
            continue
        pks = packs_in(meta)
        lics = []
        for p in pks:
            s = lic_short(p)
            if s not in lics: lics.append(s)
        cats.append({
            "id": cat,
            "title": meta["title"],
            "blurb": meta["blurb"],
            "license": "/".join(lics),
            "count": len(items),
            "type": meta.get("type", "glb"),
            "models": [
                {"name": it["name"], "desc": it["desc"],
                 "file": it.get("file"),
                 "ref_ext": os.path.splitext(it["ref"])[1] if it.get("ref") else ".png"}
                for it in items
            ],
        })
    cats.sort(key=lambda c: c["id"])
    # Protocol-relative so the deployed catalog loads over whatever scheme the site uses
    # (https in production). The viewer import map in index.html uses the same approach.
    cdn_base = f"//cdn.jsdelivr.net/gh/{REPO_SLUG}@{sha}/assets"
    catalog = {
        "repo": REPO_SLUG,
        "sha": sha,
        "cdn": cdn_base,
        "raw": f"https://raw.githubusercontent.com/{REPO_SLUG}/{sha}/assets",
        "github": f"https://github.com/{REPO_SLUG}/tree/{sha}/assets",
        "total": sum(c["count"] for c in cats),
        "categories": cats,
    }
    os.makedirs(WEB, exist_ok=True)
    out = os.path.join(WEB, "catalog.json")
    json.dump(catalog, open(out, "w"), separators=(",", ":"))
    sz = os.path.getsize(out)
    print(f"wrote {out} ({sz/1024:.0f} KB) — {catalog['total']} models, {len(cats)} categories, sha {sha[:10]}")

if __name__ == "__main__":
    main()
