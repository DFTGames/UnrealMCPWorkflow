# SequencerScripting.MovieSceneFolderExtensions

Organizes movie scene folders, their display names, colors and sorting orders, and their child folders, tracks, and object bindings.
Null inputs and inaccessible assets raise script errors. Child folders and tracks must belong to the same movie scene as the folder.

Call via `call_tool` with `toolset_name="SequencerScripting.MovieSceneFolderExtensions"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SequencerScripting.MovieSceneFolderExtensions.<ToolName>", ...]`, several tools per call.

- `AddChildFolder(targetFolder: ref<MovieSceneFolder>, folderToAdd: ref<MovieSceneFolder>)`
  Add a child folder to the target folder. The child must belong to the target folder's movie...
- `AddChildObjectBinding(folder: ref<MovieSceneFolder>, inObjectBinding: MovieSceneBindingProxy)`
  Add a guid for an object binding to this folder
- `AddChildTrack(folder: ref<MovieSceneFolder>, inTrack: ref<MovieSceneTrack>)`
  Add a track to this folder. The track must belong to the folder's movie scene
- `GetChildFolders(folder: ref<MovieSceneFolder>)`
  Get the child folders of a given folder
- `GetChildObjectBindings(folder: ref<MovieSceneFolder>)`
  Get the object bindings contained by this folder
- `GetChildTracks(folder: ref<MovieSceneFolder>)`
  Get the tracks contained by this folder
- `GetFolderColor(folder: ref<MovieSceneFolder>)`
  Get the display color of the given folder
- `GetFolderName(folder: ref<MovieSceneFolder>)`
  Get the given folder's display name
- `GetSortingOrder(folder: ref<MovieSceneFolder>)`
  Get the sorting order of the given folder. A negative value means the folder has no custom...
- `RemoveChildFolder(targetFolder: ref<MovieSceneFolder>, folderToRemove: ref<MovieSceneFolder>)`
  Remove a child folder from the given folder
- `RemoveChildObjectBinding(folder: ref<MovieSceneFolder>, inObjectBinding: MovieSceneBindingProxy)`
  Remove an object binding from the given folder
- `RemoveChildTrack(folder: ref<MovieSceneFolder>, inTrack: ref<MovieSceneTrack>)`
  Remove a track from the given folder
- `SetFolderColor(folder: ref<MovieSceneFolder>, inFolderColor: LinearColor)`
  Set the display color of the given folder
- `SetFolderName(folder: ref<MovieSceneFolder>, inFolderName: string)`
  Set the name of the given folder
- `SetSortingOrder(folder: ref<MovieSceneFolder>, sortingOrder: int)`
  Set the sorting order of the given folder. Siblings that each have a custom order sort by it...
