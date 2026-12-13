# Code map

Where things live, one line each. Read this before searching the code; add what a search finds. Explanations belong in the GDD (`YASS-2026/08 Technical/Technical Design.md`), not here.

## Project
- `YASS.uproject`: modules `YASSCore`, `YASS`, `YASSTests`; plugins CommonUI, PythonScriptPlugin (editor), ModelContextProtocol (editor), ModelingToolsEditorMode (editor); AndroidFileServer off.
- `Source/YASS.Target.cs`, `Source/YASSEditor.Target.cs`: game and editor targets (the editor target adds `YASSTests`).
- `.gitignore`, `.gitattributes`: ignored paths (secrets, build output) and LFS rules.
- `.mcp.json`: Claude Code's connection to the editor's Unreal MCP server (`http://127.0.0.1:8000/mcp`); `mcp_reference/` is its generated tool reference.
- `Config/DefaultEngine.ini`: `LocalPlayer.AspectRatioAxisConstraint=AspectRatio_MaintainYFOV` (fixed vertical FOV; cameras must not override it).
- `Config/DefaultInput.ini`: Enhanced Input player input and input component classes.
- `Config/DefaultGame.ini`: project name, company, copyright notice.

## YASSCore (rules, Core only)
- `Source/YASSCore/YASSCore.Build.cs`: deps Core.
- `Source/YASSCore/Public/YassUnits.h`: `YASS::Units::CentimetresPerUnit`, `ToCentimetres`, `ToUnits` (1 unit = 100 cm).
- `Source/YASSCore/Private/YASSCoreModule.cpp`: module registration.

## YASS (game)
- `Source/YASS/YASS.Build.cs`: deps Core, CoreUObject, Engine, InputCore, EnhancedInput, YASSCore; private UMG, Slate, SlateCore, CommonUI, Niagara.
- `Source/YASS/Public/YASS.h`, `Source/YASS/Private/YASS.cpp`: primary game module, `LogYASS`.

## YASSTests (editor, Automation Specs)
- `Source/YASSTests/YASSTests.Build.cs`: private deps Core, CoreUObject, Engine, YASSCore, YASS.
- `Source/YASSTests/Private/YassUnitsSpec.cpp`: `YASS.Core.Units` spec.
- `Source/YASSTests/Private/YASSTestsModule.cpp`: module registration.

## Content and sources
- `Content/`: everything goes under `Content/YASS/` (meshes, textures, audio, VFX and UI in the GDD's Asset List; data assets in its Technical Design, "Data").
- `Content/YASS/Meshes/Ships/SM_PlayerShip` (sockets `Exhaust_01`, `Exhaust_02`, `Muzzle`) and its stand-in material instances `M_PlayerShip_*`.
- `Sources/Blender/`: Blender masters and exported FBX; export settings in `Sources/README.md`.
- `Sources/Blender/export_to_fbx.py`: `export_model(model, filepath)` (run inside Blender); usage in `Sources/README.md`, "FBX export settings".
- `Sources/Blender/Ships/PlayerShip.blend`: collections `PlayerShip` and `_Preview`.

## Data flows
- Model to engine: `PlayerShip.blend` → `export_to_fbx.export_model` → `SM_PlayerShip.fbx` → `EditorToolset.StaticMeshToolset.ImportFile` (settings in `Sources/README.md`) → `/Game/YASS/Meshes/Ships/SM_PlayerShip`.
