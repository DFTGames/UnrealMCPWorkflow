# UMGEditor.WidgetBlueprintEditorSubsystem (part 3 of 3)

- `SetWidgetMaterialTrackBrushPropertyPath(track: ref<MovieSceneWidgetMaterialTrack>, brushPropertyPath: [string])`
  Sets the brush property that a Widget Material track animates, and names the track after it. A...
- `ToggleWidgetAsVariable(widgetBlueprint: ref<WidgetBlueprint>, widget: ref<Widget>, bIsVariable: bool, bMarkBlueprintModified?: bool = true)`
  Sets the bIsVariable flag
- `WrapWidgets(widgetBlueprint: ref<WidgetBlueprint>, widgets: [ref<Widget>], wrapperClass: ref<PanelWidget>)`
  Wraps one or more widgets in a new panel widget of the specified class. Only the root-most...
