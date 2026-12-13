# GameplayTagsToolset.GameplayTagsToolset

Provides tools for reading and managing gameplay tags in INI tag source files via the project's GameplayTagsManager.

Call via `call_tool` with `toolset_name="GameplayTagsToolset.GameplayTagsToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["GameplayTagsToolset.GameplayTagsToolset.<ToolName>", ...]`, several tools per call.

- `AddTag(tagName: string, devComment: string, tagSource: string)`
  Adds a new gameplay tag to the project. This should ONLY be called after getting explicit...
- `AddTagSource(sourceName: string, tagRoot: string)`
  Creates a new tag list source that tags can then be added to. Its file is written when the...
- `FindReferencersByTag(tagName: string)`
  Returns assets that reference a gameplay tag
- `GetTagInfo(tagName: string)`
  Returns detailed information about a specific gameplay tag
- `ListTagSourceRoots()`
  Returns the directories a new tag source can be created in: the project's Config/Tags...
- `ListTagSources()`
  Returns every gameplay tag source, sorted by name
- `ListTags(parentTag: string)`
  Returns gameplay tags registered in the project
- `ListTagsInSource(tagSource: string)`
  Returns all gameplay tags defined in a specific tag source
- `MoveTags(tagsToMove: [string], targetTagSource: string)`
  Moves a set of gameplay tags from their current INI source to a different one. This should...
- `RemoveTag(tagName: string)`
  Removes a gameplay tag from the project. This should ONLY be called after getting explicit...
- `RenameTag(oldTagName: string, newTagName: string)`
  Renames a gameplay tag, updating all references in the project. This should ONLY be called...
