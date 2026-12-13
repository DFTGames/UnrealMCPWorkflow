# GASToolsets.GameplayCueToolset

Provides tools for inspecting, executing, and managing gameplay cues and their notify assets.

Call via `call_tool` with `toolset_name="GASToolsets.GameplayCueToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["GASToolsets.GameplayCueToolset.<ToolName>", ...]`, several tools per call.

- `AddCueTag(cueTag: string, comment?: string = "")`
  Adds a new gameplay cue tag to the project. This should ONLY be called after getting explicit...
- `CreateCueNotifyAsset(cueTag: string, packagePath: string, assetName: string, bIsActor: bool)`
  Creates a new GameplayCueNotify Blueprint asset at the specified content browser location...
- `ExecuteCueOnSelectedActor(cueTag: string, normalizedMagnitude: float, location: Vector, normal: Vector)`
  Executes a gameplay cue non-replicated on the currently selected actor in the editor. Useful...
- `FindCueTagsWithoutNotifies()`
  Returns gameplay cue tags that have no GameplayCueNotify of their own
- `GetCueInfo(cueTag: string)`
  Returns information about a specific gameplay cue, including its notify asset. Only notifies...
- `ListCues(parentTag: string)`
  Returns gameplay cue tags registered in the project
- `RemoveCueTag(cueTag: string)`
  Removes a gameplay cue tag from the project. This should ONLY be called after getting explicit...
