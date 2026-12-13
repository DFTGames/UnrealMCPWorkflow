# SkeletalMeshModelingTools.SkeletalMeshConversionSubsystem

Python and MCP access to the content browser's Convert to Skeletal Mesh action. Errors raise as "[Code:Argument] Message",
which Python gets as an exception.

Call via `call_tool` with `toolset_name="SkeletalMeshModelingTools.SkeletalMeshConversionSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SkeletalMeshModelingTools.SkeletalMeshConversionSubsystem.<ToolName>", ...]`, several tools per call.

- `ConvertStaticMeshToSkeletalMesh(staticMesh: ref<StaticMesh>, options: SkeletalMeshConversionOptions)`
  Converts a static mesh to a skeletal mesh bound to a single bone, with a new skeleton or an...
