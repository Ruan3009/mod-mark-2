#!/usr/bin/env python3
"""Apply the Mark II v11.2 animation ground-sink corrections deterministically."""
from __future__ import annotations

import json
import math
from pathlib import Path

ROOT_CLIPS = [
    "rescue_hover_below_player",
    "rescue_controlled_descent_root",
    "rescue_player_fall_full_sequence",
    "flight_vertical_drop_brake",
    "flight_emergency_stabilize",
    "landing_two_stage",
    "landing_three_point",
    "landing_one_knee_left",
    "landing_one_knee_right",
    "landing_soft_stagger_left",
    "landing_soft_stagger_right",
    "landing_reverse_brace",
    "landing_side_drop_left",
    "landing_side_drop_right",
    "landing_rooftop_stick",
    "landing_platform_short_hop",
    "landing_low_hover_touchdown",
    "landing_uneven_ground_left",
    "landing_uneven_ground_right",
    "landing_recovery_from_roll",
    "evade_crouch",
    "recovery_after_balance_loss",
]
ALL_CLIPS = ROOT_CLIPS + ["assembly_sequence"]
MODEL_PATH = Path("mark2_v11_2_animation_v3_1_recovered.bbmodel")
EXPORT_PATH = Path("development/resource_pack/animations/mark2.animation.json")


def number_text(value: float) -> str:
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))
    return format(value, ".12g")


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_json(path: Path, data, indent=2):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


def get_position_keys(animator, label):
    keys = [
        key for key in animator.get("keyframes", [])
        if key.get("channel") == "position"
    ]
    keys.sort(key=lambda key: float(key["time"]))
    if not keys:
        raise AssertionError(f"Missing position keyframes: {label}")
    return keys


def set_source_vector(key, vector):
    points = key.get("data_points") or []
    if not points:
        raise AssertionError(f"Missing data_points at {key.get('time')}")
    point = points[0]
    point["x"], point["y"], point["z"] = map(number_text, vector)


def write_export_frame(frame, vector, label):
    vector = list(map(number_text, vector))
    if isinstance(frame, list):
        frame[:] = vector
        return
    if isinstance(frame, dict):
        found = False
        for field in ("pre", "post"):
            if isinstance(frame.get(field), list):
                frame[field] = vector[:]
                found = True
        if not found:
            raise AssertionError(f"Unsupported Bedrock frame structure: {label}")
        return
    raise AssertionError(f"Invalid Bedrock frame structure: {label}")


def get_model_transform(position, rotation, origin):
    x, y, z = [math.radians(float(v)) for v in rotation]
    cx, sx = math.cos(x), math.sin(x)
    cy, sy = math.cos(y), math.sin(y)
    cz, sz = math.cos(z), math.sin(z)
    rx = [[1, 0, 0, 0], [0, cx, -sx, 0], [0, sx, cx, 0], [0, 0, 0, 1]]
    ry = [[cy, 0, sy, 0], [0, 1, 0, 0], [-sy, 0, cy, 0], [0, 0, 0, 1]]
    rz = [[cz, -sz, 0, 0], [sz, cz, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    pos = translation(*position)
    pivot = translation(*origin)
    unpivot = translation(*[-float(v) for v in origin])
    return multiply(multiply(multiply(multiply(pos, pivot), multiply(multiply(rz, ry), rx)), unpivot), identity())


def identity():
    return [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


def translation(x, y, z):
    return [[1, 0, 0, float(x)], [0, 1, 0, float(y)], [0, 0, 1, float(z)], [0, 0, 0, 1]]


def multiply(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)]
        for i in range(4)
    ]


def transform_point(matrix, point):
    x, y, z = point
    return [
        matrix[0][0] * x + matrix[0][1] * y + matrix[0][2] * z + matrix[0][3],
        matrix[1][0] * x + matrix[1][1] * y + matrix[1][2] * z + matrix[1][3],
        matrix[2][0] * x + matrix[2][1] * y + matrix[2][2] * z + matrix[2][3],
    ]


def sample_channel(animator, group_id, channel, time, default):
    keys = [
        key for key in (animator or {}).get("keyframes", [])
        if key.get("channel") == channel
    ]
    keys.sort(key=lambda key: float(key["time"]))
    if not keys:
        return list(default)

    def point(key):
        data = key.get("data_points", [{}])[0]
        return [float(data.get(axis, 0)) for axis in ("x", "y", "z")]

    if time <= float(keys[0]["time"]):
        return point(keys[0])
    if time >= float(keys[-1]["time"]):
        return point(keys[-1])
    index = 0
    while index + 1 < len(keys) and float(keys[index + 1]["time"]) < time:
        index += 1
    left, right = keys[index], keys[index + 1]
    t0, t1 = float(left["time"]), float(right["time"])
    amount = (time - t0) / (t1 - t0)
    a, b = point(left), point(right)
    return [a[i] + (b[i] - a[i]) * amount for i in range(3)]


def sample_min_y(model, groups_by_id, elements_by_id, element_paths, clip, time):
    minimum = float("inf")
    for element in model["elements"]:
        if element.get("type") != "cube":
            continue
        matrix = identity()
        for group_id in element_paths[element["uuid"]]:
            group = groups_by_id[group_id]
            animator = clip.get("animators", {}).get(group_id)
            position = sample_channel(animator, group_id, "position", time, [0, 0, 0])
            rotation = sample_channel(animator, group_id, "rotation", time, group.get("rotation", [0, 0, 0]))
            matrix = multiply(
                multiply(
                    multiply(multiply(matrix, translation(*position)), translation(*group["origin"])),
                    rotation_matrix(rotation),
                ),
                translation(*[-float(v) for v in group["origin"]]),
            )
        for x in (element["from"][0], element["to"][0]):
            for y in (element["from"][1], element["to"][1]):
                for z in (element["from"][2], element["to"][2]):
                    minimum = min(minimum, transform_point(matrix, (x, y, z))[1])
    return minimum


def rotation_matrix(rotation):
    x, y, z = [math.radians(float(v)) for v in rotation]
    cx, sx = math.cos(x), math.sin(x)
    cy, sy = math.cos(y), math.sin(y)
    cz, sz = math.cos(z), math.sin(z)
    rx = [[1, 0, 0, 0], [0, cx, -sx, 0], [0, sx, cx, 0], [0, 0, 0, 1]]
    ry = [[cy, 0, sy, 0], [0, 1, 0, 0], [-sy, 0, cy, 0], [0, 0, 0, 1]]
    rz = [[cz, -sz, 0, 0], [sz, cz, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    return multiply(multiply(rz, ry), rx)


def main():
    model = load_json(MODEL_PATH)
    exported = load_json(EXPORT_PATH)
    if len(model.get("animations", [])) != 461:
        raise AssertionError("The integrated source must retain all 461 animations")
    if len(model.get("groups", [])) != 54 or len(model.get("elements", [])) != 225:
        raise AssertionError("Unexpected source geometry counts")
    if len(exported.get("animations", {})) != 461:
        raise AssertionError("The Bedrock export must retain all 461 animations")

    groups_by_name = {group["name"]: group for group in model["groups"]}
    groups_by_id = {group["uuid"]: group for group in model["groups"]}
    elements_by_id = {element["uuid"]: element for element in model["elements"]}
    clips = {clip["name"]: clip for clip in model["animations"]}
    root_id = groups_by_name["root"]["uuid"]

    def get_clip(suffix):
        full_name = "animation.mark2." + suffix
        if full_name not in clips or full_name not in exported["animations"]:
            raise AssertionError(f"Missing animation: {full_name}")
        return clips[full_name]

    # Keep the long descent arc, but make its final key land at the sole plane.
    descent = get_clip("rescue_controlled_descent_root")
    for key in get_position_keys(descent["animators"].get(root_id), descent["name"]):
        point = key["data_points"][0]
        point["y"] = number_text(float(point["y"]) + 18.0)

    # In every other affected clip, preserve upward recovery keys and cap downward
    # root motion at y=0. This avoids moving the wearable model through the floor.
    for suffix in ROOT_CLIPS:
        clip = get_clip(suffix)
        if suffix == "rescue_controlled_descent_root":
            continue
        for key in get_position_keys(clip["animators"].get(root_id), clip["name"]):
            point = key["data_points"][0]
            point["y"] = number_text(max(0.0, float(point["y"])))

    # The assembly animation now brings both legs in from their own sides.
    assembly = get_clip("assembly_sequence")
    for part, direction in (("left_leg", -1.0), ("right_leg", 1.0)):
        group_id = groups_by_name[part]["uuid"]
        for key in get_position_keys(assembly["animators"].get(group_id), assembly["name"]):
            point = key["data_points"][0]
            point["x"] = number_text(direction * abs(float(point["y"])))
            point["y"] = "0"

    # Mirror the exact source keyframes into Bedrock's X-mirrored animation export.
    for suffix in ROOT_CLIPS:
        clip = get_clip(suffix)
        source_keys = get_position_keys(clip["animators"].get(root_id), clip["name"])
        output_track = exported["animations"][clip["name"]]["bones"]["root"]["position"]
        output_frames = sorted(output_track.items(), key=lambda item: float(item[0]))
        if len(source_keys) != len(output_frames):
            raise AssertionError(f"Source/export key count mismatch: {clip['name']}")
        for key, (time_key, frame) in zip(source_keys, output_frames):
            point = key["data_points"][0]
            vector = [-float(point["x"]), float(point["y"]), float(point["z"])]
            write_export_frame(frame, vector, f"{clip['name']} root {time_key}")

    for part in ("left_leg", "right_leg"):
        group_id = groups_by_name[part]["uuid"]
        source_keys = get_position_keys(assembly["animators"].get(group_id), assembly["name"])
        output_track = exported["animations"][assembly["name"]]["bones"][part]["position"]
        output_frames = sorted(output_track.items(), key=lambda item: float(item[0]))
        if len(source_keys) != len(output_frames):
            raise AssertionError(f"Assembly source/export key count mismatch: {part}")
        for key, (time_key, frame) in zip(source_keys, output_frames):
            point = key["data_points"][0]
            vector = [-float(point["x"]), float(point["y"]), float(point["z"])]
            write_export_frame(frame, vector, f"{assembly['name']} {part} {time_key}")

    # Rebuild the outliner lookup so every cube is evaluated through its actual
    # parent chain, rather than assuming all parts are direct children of root.
    element_paths = {}

    def walk_outliner(nodes, parent_chain=()):
        for node in nodes or []:
            if isinstance(node, str):
                if node in elements_by_id:
                    element_paths[node] = parent_chain
            elif isinstance(node, dict) and node.get("uuid"):
                next_chain = parent_chain
                if node["uuid"] in groups_by_id:
                    next_chain = parent_chain + (node["uuid"],)
                walk_outliner(node.get("children", []), next_chain)

    walk_outliner(model.get("outliner", []))
    if len(element_paths) != 225:
        raise AssertionError(f"Expected 225 cube paths, found {len(element_paths)}")

    # Independent geometry sweep: 24 samples per second, all cube corners,
    # all 23 clips that previously reported ground-sink.
    minima = []
    for suffix in ALL_CLIPS:
        clip = get_clip(suffix)
        length = float(clip["length"])
        steps = max(1, math.ceil(length * 24))
        lowest = min(
            sample_min_y(model, groups_by_id, elements_by_id, element_paths, clip, length * i / steps)
            for i in range(steps + 1)
        )
        minima.append((suffix, lowest))
    failures = [(name, value) for name, value in minima if value < -0.05]
    if failures:
        raise AssertionError(f"Ground sink remains after correction: {failures}")

    # Ensure the side-entry direction is correct in both formats.
    for part, direction in (("left_leg", -1.0), ("right_leg", 1.0)):
        source_keys = get_position_keys(assembly["animators"][groups_by_name[part]["uuid"]], part)
        if direction * float(source_keys[0]["data_points"][0]["x"]) <= 0:
            raise AssertionError(f"{part} does not enter from its own side")
        if any(float(key["data_points"][0]["y"]) < -1e-6 for key in source_keys):
            raise AssertionError(f"{part} still enters below the floor")
        export_track = exported["animations"][assembly["name"]]["bones"][part]["position"]
        first_frame = sorted(export_track.items(), key=lambda item: float(item[0]))[0][1]
        first_point = first_frame if isinstance(first_frame, list) else first_frame.get("post", first_frame.get("pre"))
        expected_export_sign = -direction
        if expected_export_sign * float(first_point[0]) <= 0 or abs(float(first_point[1])) > 1e-6:
            raise AssertionError(f"Bedrock assembly direction mismatch for {part}")

    # Check source and export root tracks are above the floor and synchronized.
    for suffix in ROOT_CLIPS:
        clip = get_clip(suffix)
        source_keys = get_position_keys(clip["animators"][root_id], clip["name"])
        output_track = exported["animations"][clip["name"]]["bones"]["root"]["position"]
        output_frames = sorted(output_track.items(), key=lambda item: float(item[0]))
        for key, (_, frame) in zip(source_keys, output_frames):
            source_y = float(key["data_points"][0]["y"])
            point = frame if isinstance(frame, list) else frame.get("post", frame.get("pre"))
            if source_y < -1e-6 or abs(float(point[1]) - source_y) > 1e-6:
                raise AssertionError(f"Root source/export mismatch or ground sink: {clip['name']}")

    save_json(MODEL_PATH, model, indent="\t")
    save_json(EXPORT_PATH, exported, indent=2)
    lowest = min(value for _, value in minima)
    print(
        f"Corrected {len(ALL_CLIPS)} clips; sampled 225 cubes at 24 fps; "
        f"lowest Y={lowest:.4f}; preserved {len(model['animations'])} animations, "
        f"{len(model['groups'])} bones/groups and {len(model['elements'])} cubes."
    )


if __name__ == "__main__":
    main()
