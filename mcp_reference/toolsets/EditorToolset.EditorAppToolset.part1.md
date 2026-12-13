# EditorToolset.EditorAppToolset

Tools for querying and modifying Unreal Editor state: asset imaging,
actor, asset, and asset-editor selection, scene outliner folder selection, viewport camera,
content browser navigation, content browser collections, and Play-In-Editor session control.

Call via `call_tool` with `toolset_name="EditorToolset.EditorAppToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.EditorAppToolset.<ToolName>", ...]`, several tools per call.

Known quirks for this toolset: see `EditorToolset.EditorAppToolset.md`.

- `AddAssetsToCollection(collection: ContentBrowserCollectionInfo, assetPaths: [string])`
  Adds assets to the specified collection
- `CaptureAssetImage(assetPath: string)`
  Renders a thumbnail for the specified asset (e.g. static meshes, skeletal meshes, skeletons...
- `CaptureEditorImage()`
  Captures an image of the entire editor application as the user sees it. Fails with an error...
- `CloseEditorForAsset(assetPath: string, unsavedChanges: EEditorCloseUnsavedChanges)`
  Closes every asset editor open for the specified asset
- `CreateCollection(collectionName: string, shareType: ECollectionScriptingShareType)`
  Creates a new static collection
- `DestroyCollection(collection: ContentBrowserCollectionInfo)`
  Deletes the specified collection
- `ExitEditor(bDiscardUnsavedChanges?: bool = false)`
  Requests a shutdown of the editor application. The request is queued for the next editor tick...
- `FocusOnActors(actors: [ref<Actor>])`
  Repositions the level editor camera to focus on the specified actors. Cannot be called while...
- `GetActiveEditorModes()`
  Returns the IDs of the currently active editor modes. More than one mode can be active at...
- `GetAssetEditorSelection(asset: ref<Object>)`
  Gets what is selected inside the asset editor for the given asset (e.g. selected graph nodes...
- `GetAssetThumbnails(assetPaths: [string])`
  Returns the assets' existing cached thumbnails (the images the Content Browser shows) without...
- `GetCameraTransform()`
  Returns the position and rotation of the level viewport camera
- `GetCollectionAssets(collection: ContentBrowserCollectionInfo)`
  Returns the assets in the specified collection
- `GetContentBrowserPath()`
  Gets the current path of the active content browser
- `GetOpenAssets()`
  Gets the list of assets currently open in asset editors
- `GetPivotLocation()`
  Gets the current location of the editor's transform-gizmo pivot
- `GetSelectedActors()`
  Gets the currently selected actors in the level editor
- `GetSelectedAssets()`
  Gets the list of assets selected in the content browser
- `GetSelectedOutlinerFolders()`
  Gets the folder paths selected across all open scene outliners
- `GetShowFlag(flagName: string)`
  Reads whether a named engine show flag is currently enabled on the active level editor...
- `GetVisibleActors()`
  Returns all actors in the current level whose bounds intersect the viewport frustum
- `IsPIERunning()`
  True for active PIE or simulation, including online login before world creation. A queued...
- `ListCollections()`
  Lists all collections in the content browser
- `ListEditorModes()`
  Lists the IDs of all registered editor modes (e.g. "EM_Default", "EM_Landscape"...
- `ListShowFlags()`
  Lists every engine show flag with its display name and editor group
- `OpenEditorForAsset(assetPath: string)`
  Opens an asset editor for the specified asset
- `RemoveAssetsFromCollection(collection: ContentBrowserCollectionInfo, assetPaths: [string])`
  Removes assets from the specified collection
- `ScreenCoordsToWorld(coords: Vector2D, traceDistance?: float = 100000)`
  Finds the world position of the nearest solid object at a given set of normalized view space...
- `SelectActors(actors: [ref<Actor>], bSelectSelectionParents?: bool = false)`
  Selects the specified actors in the current scene
- `SelectAssetEditorObjects(asset: ref<Object>, objects: [ref<Object>])`
  Sets what is selected inside the asset editor for the given asset, replacing the current...
- `SelectAssets(assetPaths: [string])`
  Selects the specified assets in the content browser. Completes once the content browser has...
- `SelectOutlinerFolders(folderPaths: [string])`
  Selects the specified folders in every open scene outliner. Replaces the existing folder...
- `SetCameraTransform(translation?: Vector = null, rotation?: Rotator = null)`
  Sets the position and/or rotation of the level viewport camera. Anything not provided keeps...
- `SetContentBrowserPath(path: string)`
  Navigates the active content browser to the specified folder path
