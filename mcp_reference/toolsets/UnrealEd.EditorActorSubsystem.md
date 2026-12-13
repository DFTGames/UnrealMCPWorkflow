# UnrealEd.EditorActorSubsystem

Actors of the open level's editor world for scripts. The one tool resolves actor descriptors to loaded actors.
Placement, duplication, selection, replacement and destruction are Blueprint and Python only.

Call via `call_tool` with `toolset_name="UnrealEd.EditorActorSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["UnrealEd.EditorActorSubsystem.<ToolName>", ...]`, several tools per call.

- `GetActorsForActorDescs(actorDescs: [ActorDesc])`
  Finds the loaded actor of each actor descriptor in the editor world
