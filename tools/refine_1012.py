#!/usr/bin/env python3
"""Rebuild the Mark II 1.0.12 fit/icon refinement from the 1.0.11 .mcaddon.
Requires Pillow: python -m pip install Pillow
Usage: python tools/refine_1012.py input_1.0.11.mcaddon output_1.0.12.mcaddon
"""
import argparse
import io
import json
import zipfile
from pathlib import Path
from PIL import Image

VERSION = [1, 0, 12]

def read_pack(data):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        return {n: z.read(n) for n in z.namelist() if not n.endswith("/")}

def scale_cube(cube, px, sx, sy=1.0, sz=1.0, cy=0.0):
    ox, oy, oz = cube["origin"]
    wx, wy, wz = cube["size"]
    cube["origin"] = [px + (ox - px) * sx, cy + (oy - cy) * sy, oz * sz]
    cube["size"] = [wx * sx, wy * sy, wz * sz]

def edit_geometry(files):
    path = "models/entity/mark2_v11_2_armor.geo.json"
    geo = json.loads(files[path])
    for model in geo["minecraft:geometry"]:
        ident = model["description"]["identifier"]
        for bone in model["bones"]:
            name = bone["name"]
            cubes = bone.get("cubes", [])
            if not cubes:
                continue
            if ident == "geometry.mark2.v11_2.helmet" and name == "head":
                for cube in cubes:
                    scale_cube(cube, 0.0, 0.97, 1.07, 0.98, 28.0)
            elif ident == "geometry.mark2.v11_2.chestplate" and name in {
                "left_upper_arm_bone", "right_upper_arm_bone",
                "left_forearm_bone", "right_forearm_bone",
                "left_shoulder_flap_hinge", "right_shoulder_flap_hinge",
            }:
                px = bone.get("pivot", [0, 0, 0])[0]
                for cube in cubes:
                    scale_cube(cube, px, 0.98, 1.0, 0.97)
            elif ident == "geometry.mark2.v11_2.leggings" and name in {
                "left_thigh_bone", "right_thigh_bone",
                "left_lower_leg_bone", "right_lower_leg_bone",
            }:
                px = bone.get("pivot", [0, 0, 0])[0]
                for cube in cubes:
                    scale_cube(cube, px, 0.98, 1.0, 0.97)
            elif ident == "geometry.mark2.v11_2.boots" and name in {
                "left_foot_bone", "right_foot_bone",
            }:
                px = bone.get("pivot", [0, 0, 0])[0]
                for cube in cubes:
                    scale_cube(cube, px, 0.98, 1.0, 0.97)
    files[path] = json.dumps(geo, separators=(",", ":"), ensure_ascii=False).encode()

def edit_icons(files):
    boots_path = "textures/items/mark2_boots.png"
    boots = Image.open(io.BytesIO(files[boots_path])).convert("RGBA")
    for x0 in (9, 20):
        for y in (22, 23, 24):
            for x in range(x0, x0 + 3):
                r, g, b, a = boots.getpixel((x, y))
                if a:
                    boots.putpixel((x, y), (178, 176, 185, 255) if r > 220 and g > 230 and b > 235
                                   else (148, 147, 155, 255))
    for y in range(32):
        for x in range(32):
            r, g, b, a = boots.getpixel((x, y))
            if a and b > r * 1.25 and b > 120 and g > 100:
                boots.putpixel((x, y), (148, 147, 155, a))
    out = io.BytesIO()
    boots.save(out, format="PNG", optimize=True)
    files[boots_path] = out.getvalue()

    helmet_path = "textures/items/mark2_helmet.png"
    helmet = Image.open(io.BytesIO(files[helmet_path])).convert("RGBA")
    for y in range(32):
        for x in range(32):
            r, g, b, a = helmet.getpixel((x, y))
            if a and b > r * 1.25 and b > 120 and g > 100:
                helmet.putpixel((x, y), (143, 143, 143, 255))
    for xy, color in {
        (12, 17): (40, 165, 225, 255),
        (11, 17): (125, 220, 250, 180),
        (19, 17): (40, 165, 225, 255),
        (20, 17): (125, 220, 250, 180),
    }.items():
        helmet.putpixel(xy, color)
    out = io.BytesIO()
    helmet.save(out, format="PNG", optimize=True)
    files[helmet_path] = out.getvalue()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with zipfile.ZipFile(args.source) as outer:
        packs = {n: outer.read(n) for n in outer.namelist() if n.endswith(".mcpack")}
    if set(packs) != {"Mark_II_Resource.mcpack", "Mark_II_Behavior.mcpack"}:
        raise ValueError("Unexpected .mcaddon pack structure")
    built = {}
    for pack_name, data in packs.items():
        files = read_pack(data)
        manifest = json.loads(files["manifest.json"])
        manifest["header"]["version"] = VERSION
        for module in manifest.get("modules", []):
            module["version"] = VERSION
        for dep in manifest.get("dependencies", []):
            if "uuid" in dep:
                dep["version"] = VERSION
        files["manifest.json"] = json.dumps(manifest, ensure_ascii=False, indent=2).encode()
        if pack_name == "Mark_II_Resource.mcpack":
            edit_geometry(files)
            edit_icons(files)
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for name, payload in files.items():
                z.writestr(name, payload)
        built[pack_name] = buf.getvalue()
    with zipfile.ZipFile(args.output, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as outer:
        for name, payload in built.items():
            outer.writestr(name, payload)
    # Re-open the result and check JSON and synchronized manifests.
    with zipfile.ZipFile(args.output) as outer:
        with zipfile.ZipFile(io.BytesIO(outer.read("Mark_II_Resource.mcpack"))) as rp, \
             zipfile.ZipFile(io.BytesIO(outer.read("Mark_II_Behavior.mcpack"))) as bp:
            for z in (rp, bp):
                for name in z.namelist():
                    if name.endswith(".json"):
                        json.loads(z.read(name))
                assert json.loads(z.read("manifest.json"))["header"]["version"] == VERSION
            dependency = json.loads(bp.read("manifest.json"))["dependencies"][0]
            assert dependency["version"] == VERSION
    print(f"Created and validated: {args.output}")

if __name__ == "__main__":
    main()
