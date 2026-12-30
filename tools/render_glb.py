#!/usr/bin/env python3
"""Render a GLB/GLTF to a shaded PNG reference image using matplotlib (no GPU).
Samples the embedded texture per-face when available; manual Lambert shading.

Usage:
    python3 render_glb.py <input.glb|.gltf> <output.png> [elev] [azim] [size]
"""
import sys
import numpy as np
import trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def face_colors(mesh):
    n = len(mesh.faces)
    base = np.array([0.82, 0.82, 0.84])
    try:
        vis = mesh.visual
        uv = getattr(vis, "uv", None)
        img = getattr(getattr(vis, "material", None), "baseColorTexture", None)
        if uv is not None and img is not None:
            arr = np.asarray(img.convert("RGB")) / 255.0
            h, w = arr.shape[:2]
            fuv = uv[mesh.faces].mean(axis=1)
            px = np.clip((fuv[:, 0] * w).astype(int), 0, w - 1)
            py = np.clip(((1 - fuv[:, 1]) * h).astype(int), 0, h - 1)
            return np.clip(arr[py, px], 0, 1)
    except Exception:
        pass
    return np.tile(base, (n, 1))


def render(path, out, elev=18, azim=-60, size=512):
    mesh = trimesh.load(path, force="mesh")
    V = np.asarray(mesh.vertices, dtype=float)
    F = np.asarray(mesh.faces)
    V = V - V.mean(axis=0)
    s = np.abs(V).max()
    if s > 0:
        V = V / s
    cols = face_colors(mesh)
    if len(cols) != len(F):
        cols = np.tile(np.array([0.82, 0.82, 0.84]), (len(F), 1))
    tris = V[F]

    nrm = mesh.face_normals
    el = np.radians(elev); az = np.radians(azim)
    L = np.array([np.sin(az) * np.cos(el), np.sin(el), np.cos(az) * np.cos(el)]); L /= np.linalg.norm(L)
    L2 = np.array([-0.4, 0.8, 0.5]); L2 /= np.linalg.norm(L2)
    diff = np.clip(nrm @ L, 0, 1) * 0.6 + np.clip(nrm @ L2, 0, 1) * 0.3
    intensity = np.clip(0.45 + diff, 0, 1.15)[:, None]
    shaded = np.clip(cols * intensity, 0, 1)

    fig = plt.figure(figsize=(size / 100, size / 100), dpi=100)
    ax = fig.add_subplot(111, projection="3d")
    pc = Poly3DCollection(tris, facecolors=shaded, edgecolors=(0, 0, 0, 0.04), linewidths=0.08)
    ax.add_collection3d(pc)
    ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.15); ax.set_zlim(-1.15, 1.15)
    try:
        ax.set_box_aspect((1, 1, 1))
    except Exception:
        pass
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    fig.patch.set_alpha(0.0); ax.patch.set_alpha(0.0)
    fig.savefig(out, transparent=True, dpi=100)
    plt.close(fig)


if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    elev = float(sys.argv[3]) if len(sys.argv) > 3 else 18
    azim = float(sys.argv[4]) if len(sys.argv) > 4 else -60
    size = int(sys.argv[5]) if len(sys.argv) > 5 else 512
    render(src, out, elev, azim, size)
    print("OK", out)
