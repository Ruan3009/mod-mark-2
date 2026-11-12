#!/usr/bin/env python3
"""Structural verifier for Iron Man Mark II Bedrock addon v1.0.13."""
import io
import json
import sys
import zipfile
from pathlib import Path

EXPECTED = [1, 0, 13]
PACKS = ("Mark_II_Resource.mcpack", "Mark_II_Behavior.mcpack")

def load_pack(data: bytes):
    z = zipfile.ZipFile(io.BytesIO(data))
    bad = z.testzip()
    if bad:
        raise ValueError(f"CRC failure: {bad}")
    files = {n: z.read(n) for n in z.namelist()}
    for name, raw in files.items():
        if name.endswith(".json"):
            json.loads(raw)
    return files

def main(path: str):
    with zipfile.ZipFile(path) as outer:
        bad = outer.testzip()
        if bad:
            raise ValueError(f"outer ZIP CRC failure: {bad}")
        if set(outer.namelist()) != set(PACKS):
            raise ValueError("unexpected .mcaddon structure")
        rp = load_pack(outer.read(PACKS[0]))
        bp = load_pack(outer.read(PACKS[1]))

    rm = json.loads(rp["manifest.json"])
    bm = json.loads(bp["manifest.json"])
    assert rm["header"]["version"] == EXPECTED
    assert bm["header"]["version"] == EXPECTED
    assert all(x["version"] == EXPECTED for x in rm["modules"] + bm["modules"])
    assert any(
        x.get("uuid") == rm["header"]["uuid"] and x.get("version") == EXPECTED
        for x in bm.get("dependencies", [])
    )

    armor = json.loads(rp["models/entity/mark2_v11_2_armor.geo.json"])
    glow = json.loads(rp["models/entity/mark2_v11_2_glow.geo.json"])
    ids = {g["description"]["identifier"] for f in (armor, glow)
           for g in f["minecraft:geometry"]}
    for name in (
        "attachables/mark2_helmet.json",
        "attachables/mark2_chestplate.json",
        "attachables/mark2_leggings.json",
        "attachables/mark2_boots.json",
    ):
        desc = json.loads(rp[name])["minecraft:attachable"]["description"]
        assert desc["geometry"]["default"] in ids
        assert desc["geometry"]["glow"] in ids

    assert "textures/entity/mark2_thruster_pixel.png" in rp
    print("OK: manifests, JSON, geometry references, thruster texture and ZIP CRC")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: verify_v1_0_13.py addon.mcaddon")
    main(sys.argv[1])
