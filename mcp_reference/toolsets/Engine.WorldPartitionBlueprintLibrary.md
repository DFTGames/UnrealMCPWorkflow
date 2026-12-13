# Engine.WorldPartitionBlueprintLibrary

World Partition of the editor world for scripts: actor descriptors, actor loading and pinning, world bounds.

Call via `call_tool` with `toolset_name="Engine.WorldPartitionBlueprintLibrary"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["Engine.WorldPartitionBlueprintLibrary.<ToolName>", ...]`, several tools per call.

- `PinActors(inActorsToPin: [string])`
  Pins the actors with these GUIDs (FActorDesc.Guid) so the editor world's World Partition keeps...
- `UnpinActors(inActorsToUnpin: [string])`
  Unpins the actors with these GUIDs whoever pinned them, the Outliner included, so editor...
