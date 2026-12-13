# UMGEditor.WidgetBlueprintEditorSubsystem (part 2 of 3)

- `ListWidgetAnimations(widgetBlueprint: ref<WidgetBlueprint>)`
  Lists the animations of a widget blueprint in the order of the Animations tab
- `ListWidgetBlueprints(folderPath: string)`
  Lists widget blueprints in a content folder
- `ListWidgetClasses(filter?: string = "")`
  Lists available widget classes, optionally filtered by name substring
- `MoveUIComponent(widgetBlueprint: ref<WidgetBlueprint>, widgetName: string, componentClassToMove: ref<UIComponent>, relativeToComponentClass: ref<UIComponent>, bMoveAfter: bool)`
  Moves a UI component before or after another component on the same widget
- `MoveWidget(widgetBlueprint: ref<WidgetBlueprint>, widget: ref<Widget>, newParent: ref<PanelWidget>, childIndex?: int = -1)`
  Moves a widget to a new parent panel at the specified position, within one widget blueprint...
- `MoveWidgetAnimation(widgetBlueprint: ref<WidgetBlueprint>, animation: ref<WidgetAnimation>, newIndex: int)`
  Moves a widget animation to a new position in the blueprint's animation list (the order of the...
- `RemovePaletteFavorite(entryName: string)`
  Removes a Palette entry from the Favorites category and saves the per-project user settings
- `RemoveUIComponent(widgetBlueprint: ref<WidgetBlueprint>, widgetName: string, componentClass: ref<UIComponent>)`
  Removes a UI component of the given class from the named widget
- `RemoveWidget(widgetBlueprint: ref<WidgetBlueprint>, widget: ref<Widget>)`
  Removes a widget and its children from the tree
- `RemoveWidgetAnimation(widgetBlueprint: ref<WidgetBlueprint>, animation: ref<WidgetAnimation>)`
  Deletes a widget animation from a widget blueprint. An open editor that shows the animation...
- `RemoveWidgetBinding(animation: ref<WidgetAnimation>, bindingGuid: string)`
  Removes a binding and its tracks from a widget animation
- `RenameWidget(widgetBlueprint: ref<WidgetBlueprint>, widget: ref<Widget>, newDisplayName: string)`
  Renames a widget and updates the references to it. Returns updated widget info, or an empty...
- `RenameWidgetAnimation(widgetBlueprint: ref<WidgetBlueprint>, animation: ref<WidgetAnimation>, newName: string)`
  Renames a widget animation, its movie scene and its display label, and updates the graph nodes...
- `ReplaceWidgetWithChild(widgetBlueprint: ref<WidgetBlueprint>, widgetToReplace: ref<Widget>)`
  Replaces a panel widget with its first child, removing the panel from the tree. The widget to...
- `ReplaceWidgetWithNamedSlot(widgetBlueprint: ref<WidgetBlueprint>, widgetToReplace: ref<Widget>, namedSlot: string, bWarnAndAskUser?: bool = false)`
  Replaces a host widget with the content of one of its named slots. The host must implement...
- `ReplaceWidgetWithTemplate(widgetBlueprint: ref<WidgetBlueprint>, widgetToReplace: ref<Widget>, templateClass: ref<Widget>)`
  Replaces a widget instance in the blueprint's widget tree with a new instance created from a...
- `SetNamedSlotContent(widgetBlueprint: ref<WidgetBlueprint>, slotName: string, widgetClass: ref<Widget>, widgetName: string, hostWidget?: ref<Widget> = null)`
  Moves or adds content for a named slot. Use this to set new widget based on WidgetClass or...
- `SetPaletteCategory(widgetBlueprint: ref<WidgetBlueprint>, category: string)`
  Sets the category the widget blueprint is listed under in the designer Palette, and rebuilds...
- `SetTransformMask2D(section: ref<MovieScene2DTransformSection>, channels: WidgetAnimation2DTransformChannels)`
  Sets which channels of a 2D transform section are active, as the Active Channels menu of the...
- `SetWidgetAnimationDisplayLabel(animation: ref<WidgetAnimation>, displayLabel: string)`
  Sets the label the Animations tab shows for a widget animation. The animation's name does not...
- `SetWidgetAnimationLength(animation: ref<WidgetAnimation>, lengthSeconds: float)`
  Sets the playback range of a widget animation to start at 0 and last LengthSeconds
