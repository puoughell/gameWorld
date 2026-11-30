# Shared-topology fighter

`Fighter_SharedTopology.blend` contains a 1.69 m, +Z-up, -Y-forward fighter placeholder derived from Blender's CC0 Human Base Meshes asset.

## Body

- Object: `Fighter_Body`
- 4,763 vertices / 9,522 triangles
- UV layer: `UVMap`
- Shape keys: `Body_Normal`, `Body_Brawny`, `Face_Asian`, `Face_European`
- All named shape keys share the same post-decimation topology and vertex order.

## Hair variants

- `Hair_01_VanguardCrop` is visible by default. It contains a fitted scalp shell and an asymmetric, heroic side-swept short style.
- `Hair_02_RangerFlow` is hidden by default. It contains a fitted scalp shell with layered fringe, side locks, crown locks and longer nape locks.
- Enable exactly one child collection under `Hair_Variants` to switch styles.
- Each shell and lock mesh contains driven `Conform_Face_Asian` and `Conform_Face_European` shape keys.
- Lock roots retain a Shrinkwrap safety constraint. Both body face keys were tested at `1.0`; measured minimum clearance is approximately 2.4–4 mm with no detected penetrating vertices.

## Notes

- The earlier placeholder shorts and placeholder hair were removed.
- The three character GLBs under `reference/lol_character` were used only for internal, high-level style study. Their geometry is not included in this asset.
- The source base mesh is CC0. Provenance is recorded in the project-level `asset-register.csv`.
