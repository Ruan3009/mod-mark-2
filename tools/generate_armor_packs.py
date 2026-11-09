#!/usr/bin/env python3
"""Generate Bedrock item/attachable JSON from development/armor_registry.json."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "development" / "armor_registry.json"
RP = ROOT / "development" / "resource_pack"
BP = ROOT / "development" / "behavior_pack"


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def build_files(registry):
    if registry.get("schema_version") != 1:
        raise ValueError("Unsupported armor registry schema_version")
    generated = {}
    atlas = {
        "resource_pack_name": "modular_armor",
        "texture_name": "atlas.items",
        "texture_data": {}
    }
    seen_items = set()
    seen_icons = set()

    for armor_set in registry.get("sets", []):
        namespace = armor_set["namespace"]
        prefix = armor_set["item_prefix"]
        texture = armor_set["texture"]
        enchanted_texture = armor_set.get(
            "enchanted_texture", "textures/misc/enchanted_actor_glint"
        )
        glow_texture = armor_set.get("glow_texture")
        glow_material = armor_set.get("glow_material", "entity_emissive_alpha")
        render_controller = armor_set.get(
            "render_controller", "controller.render.armor.v2"
        )
        glow_render_controller = armor_set.get("glow_render_controller")

        for part in armor_set["parts"]:
            part_name = part["part"]
            item_id = f"{namespace}:{prefix}_{part_name}"
            if item_id in seen_items:
                raise ValueError(f"Duplicate item identifier: {item_id}")
            seen_items.add(item_id)

            icon_key = part["icon_key"]
            if icon_key in seen_icons:
                raise ValueError(f"Duplicate icon key: {icon_key}")
            seen_icons.add(icon_key)
            atlas["texture_data"][icon_key] = {
                "textures": part.get("icon_texture", texture)
            }

            item = {
                "format_version": "1.26.30",
                "minecraft:item": {
                    "description": {
                        "identifier": item_id,
                        "menu_category": {
                            "category": "equipment",
                            "group": part["menu_group"]
                        }
                    },
                    "components": {
                        "minecraft:icon": {
                            "textures": {"default": icon_key}
                        },
                        "minecraft:max_stack_size": 1,
                        "minecraft:wearable": {
                            "slot": part["slot"],
                            "protection": part.get("protection", 0)
                        },
                        "minecraft:tags": {
                            "tags": [
                                "minecraft:is_armor",
                                "minecraft:trimmable_armors"
                            ]
                        }
                    }
                }
            }

            attachable = {
                "format_version": "1.8.0",
                "minecraft:attachable": {
                    "description": {
                        "identifier": item_id,
                        "materials": {
                            "default": "armor",
                            "enchanted": "armor_enchanted",
                            **({"glow": glow_material} if glow_texture else {})
                        },
                        "textures": {
                            "default": texture,
                            "enchanted": enchanted_texture,
                            **({"glow": glow_texture} if glow_texture else {})
                        },
                        "geometry": {
                            "default": part["geometry"],
                            **({"glow": part["glow_geometry"]} if glow_texture and part.get("glow_geometry") else {})
                        },
                        "scripts": {
                            "parent_setup": (
                                f"v.{part['layer_variable']} = 0.0;"
                            )
                        },
                        "render_controllers": [render_controller] + ([glow_render_controller] if glow_texture and glow_render_controller else [])
                    }
                }
            }

            item_path = (
                f"development/behavior_pack/items/"
                f"{armor_set['key']}_{part_name}.json"
            )
            attachable_path = (
                f"development/resource_pack/attachables/"
                f"{armor_set['key']}_{part_name}.json"
            )
            generated[item_path] = dump(item)
            generated[attachable_path] = dump(attachable)

    atlas["texture_data"]["mark2_diagnostic_book"] = {
        "textures": "textures/items/mark2_diagnostic_book"
    }

    generated["development/behavior_pack/items/diagnostic_book.json"] = dump({
        "format_version": "1.26.30",
        "minecraft:item": {
            "description": {
                "identifier": "mark2:diagnostic_book",
                "menu_category": {"category": "items"}
            },
            "components": {
                "minecraft:icon": {"textures": {"default": "mark2_diagnostic_book"}},
                "minecraft:max_stack_size": 1,
                "minecraft:display_name": {
                    "value": "Livro de Diagnóstico Mark II"
                }
            }
        }
    })
    generated["development/resource_pack/textures/item_texture.json"] = dump(atlas)
    return generated


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true",
                        help="Fail if generated files differ from the registry.")
    args = parser.parse_args()
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    generated = build_files(registry)
    mismatches = []
    for relative, content in generated.items():
        target = ROOT / relative
        if args.check:
            if not target.is_file() or target.read_text(encoding="utf-8") != content:
                mismatches.append(relative)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            print(f"Generated {relative}")
    if mismatches:
        raise SystemExit("Generated files are out of date: " + ", ".join(mismatches))
    if args.check:
        print(f"Registry check passed: {len(generated)} generated files match.")


if __name__ == "__main__":
    main()
