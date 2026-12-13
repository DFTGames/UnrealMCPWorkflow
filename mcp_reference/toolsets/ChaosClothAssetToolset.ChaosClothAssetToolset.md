# ChaosClothAssetToolset.ChaosClothAssetToolset

Provides tools for creating and assigning ChaosClothAsset clothing data to skeletal meshes.
Replicates the workflow available via the SkeletalMesh Editor viewport context menu.

Call via `call_tool` with `toolset_name="ChaosClothAssetToolset.ChaosClothAssetToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["ChaosClothAssetToolset.ChaosClothAssetToolset.<ToolName>", ...]`, several tools per call.

- `AssignClothingToSection(skeletalMeshPath: string, clothingAssetName: string, lodIndex: int, sectionIndex: int, clothingLodIndex: int)`
  Binds a clothing asset to a specific LOD and section on the skeletal mesh. Mirrors the...
- `ConvertClothingAssetCommonToChaosClothAsset(skeletalMeshPath: string, clothingAssetName: string, outputPackagePath: string, assetName: string)`
  Converts a legacy UClothingAssetCommon (the cloth asset created via...
- `CreateClothingAsset(skeletalMeshPath: string, chaosClothAssetPath: string)`
  Creates a UChaosClothAssetSKMClothingAsset from a Chaos Cloth/Outfit Asset and adds it to the...
- `GetLiveClothSimulationStats()`
  Returns the live solver counts for every clothing simulation running in PIE - the figures the...
- `GetSectionClothing(skeletalMeshPath: string, lodIndex: int, sectionIndex: int)`
  Returns the name of clothing bound for a specific LOD section (if any)
- `ListClothingAssets(skeletalMeshPath: string)`
  Returns information about all Clothing Assets on a skeletal mesh. Use AssetName with...
- `RemoveClothingFromSection(skeletalMeshPath: string, lodIndex: int, sectionIndex: int)`
  Removes the clothing binding from a specific LOD section on the skeletal mesh. Mirrors the...
