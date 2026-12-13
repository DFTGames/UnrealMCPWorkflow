# UMGEditor.WidgetBlueprintEditorSubsystem

Creates and edits UMG Widget Blueprints: builds and rearranges the widget tree,
manages named slots, UI components and widget animations, wraps and replaces widgets, and compiles.
Load this when working with UMG / Widget Blueprint (UserWidget-based) UI assets.

Call via `call_tool` with `toolset_name="UMGEditor.WidgetBlueprintEditorSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["UMGEditor.WidgetBlueprintEditorSubsystem.<ToolName>", ...]`, several tools per call.

- `AddPaletteFavorite(entryName: string)`
  Adds a Palette entry to the Favorites category and saves the per-project user settings. Open...
- `AddUIComponent(widgetBlueprint: ref<WidgetBlueprint>, widgetName: string, componentClass: ref<UIComponent>)`
  Adds a UI component of the given class to the named widget
- `AddWidgetToAnimation(widgetBlueprint: ref<WidgetBlueprint>, animation: ref<WidgetAnimation>, objectToBind: ref<Object>)`
  Binds a widget, or a panel slot with content, to a widget animation. Compiles the blueprint...
- `BindToEventProperty(widgetBlueprint: ref<WidgetBlueprint>, eventName: string, propertyName: string, propertyClass: ref<Object>, bShouldJumpToNode?: bool = false)`
  Adds a Blueprint event handler graph node bound to a widget's multicast delegate event...
- `CaptureWidgetThumbnail(widgetBlueprint: ref<WidgetBlueprint>)`
  Renders the designer preview at 256x256 and sets it as the blueprint's Content Browser...
- `CompileWidgetBlueprint(widgetBlueprint: ref<WidgetBlueprint>)`
  Compiles a widget blueprint. Returns false with error details if compilation fails. Errors...
- `CreateAndAddWidget(widgetBlueprint: ref<WidgetBlueprint>, widgetClass: ref<Widget>, widgetDisplayName: string, parentWidget?: ref<Widget> = null, childIndex?: int = -1)`
  Adds a widget to the tree at the specified position. When ParentWidget is null and no root...
- `CreateWidgetAnimation(widgetBlueprint: ref<WidgetBlueprint>, animationName: string, lengthSeconds?: float = 1)`
  Creates a widget animation the way the Animations tab's "+ Animation" button does: an empty...
- `CreateWidgetBlueprint(folderPath: string, assetName: string, parentClass: ref<UserWidget>)`
  Creates a new Widget Blueprint asset. Returns the blueprint or nullptr on failure
- `DuplicateWidgetAnimation(widgetBlueprint: ref<WidgetBlueprint>, animation: ref<WidgetAnimation>)`
  Duplicates a widget animation with its tracks and bindings, and adds the copy to the end of...
- `ExportWidgetPreviewToPNG(widgetBlueprint: ref<WidgetBlueprint>, filename: string)`
  Renders the designer preview and saves it as a PNG file (File > Export as PNG in the widget...
- `FindWidgetAnimation(widgetBlueprint: ref<WidgetBlueprint>, animationName: string)`
  Finds an animation of a widget blueprint by name
- `GetBindWidgetRequirements(widgetBlueprint: ref<WidgetBlueprint>)`
  Returns the BindWidget and BindWidgetAnim properties the blueprint's parent and skeleton...
- `GetContainerWidgetNavigationDoc(widgetClass: ref<Widget>)`
  Returns navigation/focus documentation for a container widget class - both layout panels...
- `GetNamedSlots(widgetBlueprint: ref<WidgetBlueprint>)`
  Returns available named slots and their content, if any (separate from tree hierarchy)
- `GetPaletteCategory(widgetBlueprint: ref<WidgetBlueprint>)`
  Returns the category the widget blueprint is listed under in the designer Palette
- `GetPaletteFavorites()`
  Returns the Palette entry names in the Favorites category, as stored in the per-project user...
- `GetTransformMask2D(section: ref<MovieScene2DTransformSection>)`
  Returns which channels of a 2D transform section are active (translation X/Y, rotation, scale...
- `GetWidgetAnimationBindingInfos(widgetBlueprint: ref<WidgetBlueprint>, animation: ref<WidgetAnimation>)`
  Lists the bindings of a widget animation with the widget each one animates and whether that...
- `GetWidgetAnimationBindings(animation: ref<WidgetAnimation>)`
  Lists the bindings of a widget animation
- `GetWidgetClassInfo(widgetClass: ref<Widget>)`
  Returns the Category, Description, and panel flag for a single widget class. Returns an empty...
- `GetWidgetMaterialTrackBrushPropertyPath(track: ref<MovieSceneWidgetMaterialTrack>)`
  Returns the brush property path of a Widget Material track. Empty when the track has none
- `GetWidgets(widgetBlueprint: ref<WidgetBlueprint>)`
  Returns blueprint info and all widgets in depth-first order. Children within each parent are...
