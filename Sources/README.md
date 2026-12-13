# Sources

Source files for content the engine imports but does not own.

## Blender/
One `.blend` per model, placed as the GDD's `YASS-2026/05 Art/Asset List.md` ("Blender sources") says, which also holds the model rules (names, size, facing, pivot, sockets, materials). This file holds only what the GDD leaves to it: how a model is laid out for the export, and the export settings.

**Layout in a `.blend`:** the model's mesh parts and `SOCKET_` empties sit in a collection named after the file (`PlayerShip.blend` holds a `PlayerShip` collection; collections inside it are included). Anything else in the file is ignored by the export, such as the `_Preview` collection of lights used only to look at the model.

## FBX export settings
Checked on the player ship (Blender 5.3.1 to UE 5.9, Interchange, 2026-12-13).

**Export with `Blender/export_to_fbx.py`**, never by hand. In Blender, with the model's `.blend` open, run it from the Scripting workspace: it exports the collection named after the file (`PlayerShip.blend` exports the `PlayerShip` collection) to `SM_<Model>.fbx` beside the `.blend`. It bakes each part (modifiers and world transform applied, hidden parts included), joins them into one mesh at the world origin, copies the sockets as its children, exports, and removes every copy, restoring the selection. It refuses, saying why, an unsaved file, a missing collection, a unit scale other than 1.0, a socket name that is not `SOCKET_` plus letters, digits and underscores (a Blender duplicate's `.001` fails it), a collision mesh (`UCX_` and similar), anything in the collection that is neither a mesh part, a `SOCKET_` empty nor an empty that parents other objects (a misnamed socket would otherwise vanish), a part or socket in a collection excluded from the view layer (its modifiers would be lost), a model with no geometry left after its modifiers, and an object already named `SM_<Model>`.

| Setting | Value | Why |
| ------- | ----- | --- |
| Scene units (set in the `.blend`, checked by the script) | Metric, unit scale 1.0, modelled in metres | 1 m in Blender imports as 100 cm, the GDD's unit |
| Selection | Selected only, Mesh and Empty | The joined mesh and its sockets, nothing from `_Preview` |
| Modifiers | Applied (each part is baked before the join) | A part's modifiers apply to that part only |
| Scale | Apply Unit Scale on, Apply Scalings "FBX Units Scale None", scale 1.0 | Correct size with no import scaling |
| Axes | Forward -Z, Up Y, **Apply Transform on** | Without Apply Transform every socket imports with a -90 degree roll |
| Smoothing | Face | Flat-shaded hard surface; the import keeps the file's normals |
| Leaf bones, animation | Off | Static meshes only |

**Import** (`EditorToolset.StaticMeshToolset.ImportFile`) into `/Game/YASS/Meshes/<Category>`, asset `SM_<Model>`: combine meshes on, import materials on, textures off, recompute normals **off** (keeps the flat shading), import collision **off** (the game's collision is its own primitives, never the mesh).

**What arrives:** the length is exact (the player ship is 110.5 cm), the nose is at +X, and the sockets keep their rotation: a test socket turned 20 degrees about X and 30 about Z arrived with the same directions, mirrored in Y (forward (0.866, -0.5, 0), up (0.171, 0.296, 0.94)). **Blender's +Y becomes the engine's -Y**, so a socket ending `_01` on Blender's +Y side is on the engine's -Y side. Materials arrive as material instances named after the Blender materials, in the mesh's folder; they stand in until the shared master material exists (`YASS-2026/05 Art/Asset List.md`, "Blender sources"). Nanite is on by default.
