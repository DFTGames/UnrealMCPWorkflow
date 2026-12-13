# Sources

Source files for content the engine imports but does not own.

## Blender/
One `.blend` per model, in the folder matching its engine location under `Content/YASS/Meshes/` (`Blender/Ships/PlayerShip.blend` for `Meshes/Ships/SM_PlayerShip`), with the exported FBX beside it. The `.blend` is the master copy: change a model here and export it again.

The rules for models (names, size, facing, pivot, sockets, materials) are in the GDD: `YASS-2026/05 Art/Asset List.md`, section "Blender sources". This file holds only what the GDD leaves to it: the export settings.

## FBX export settings
_To be recorded with the first model, once its import into UE 5.9 has been checked for scale, facing and sockets._
