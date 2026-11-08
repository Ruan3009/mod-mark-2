# Modular armor implementation

The Bedrock integration is generated from one registry file:

- \`development/armor_registry.json\`: armor sets, item IDs, slots, geometry IDs, textures, icons, and player-bone bindings.
- \`tools/generate_armor_packs.py\`: generates Behavior Pack item definitions, Resource Pack attachables, and the item texture atlas.
- \`development/resource_pack/models/entity/\`: hand-authored geometry stays here. The generator never edits geometry or animation files.

## Add another armor set

1. Add a new object to \`sets\` in \`development/armor_registry.json\`.
2. Give it a unique \`key\`, \`namespace\`, and \`item_prefix\`.
3. Add four \`parts\`: \`helmet\`, \`chestplate\`, \`leggings\`, and \`boots\`.
4. Set each part's geometry identifier, icon key, icon texture, slot, layer visibility variable, and binding map.
5. Add the new geometry file to the Resource Pack. Use the matching player bones as anchors:
   - helmet: \`head\` bound to \`'head'\`
   - chestplate: \`body\` bound to \`'body'\`, arms bound to \`'leftarm'\` and \`'rightarm'\`
   - leggings and boots: legs bound to \`'leftleg'\` and \`'rightleg'\`
6. Run \`python tools/generate_armor_packs.py\` to create the item and attachable JSON.
7. Run \`python tools/generate_armor_packs.py --check\` to verify generated files.

Do not copy the Mark II geometry into another armor set. Each set points to its own geometry identifiers and texture paths while reusing the same item/attachable generation rules.

## Rendering strategy

- First validation stage is static rendering: no attachable animation controllers are connected.
- Each attachable uses the Bedrock armor material pair and \`controller.render.armor.v2\`.
- \`parent_setup\` hides the matching vanilla player armor layer to avoid skin/vanilla armor showing through.
- Geometry anchors use explicit model bindings. The leg slots are not inferred from \`q.item_slot_to_bone_name\`; their player bones are named explicitly.
- Animation JSON and the original full Mark II rig remain preserved and are not rewritten by this generator.

## Important

The generated icon atlas currently points to the existing Mark II texture as a temporary placeholder. Replace each \`icon_texture\` with a dedicated pixel-art icon texture when those images are created. This is separate from the 3D armor texture.
