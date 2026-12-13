# WidgetStaticAnalysisToolset.WidgetStaticAnalysisToolset

AI assistant static-analysis tools over UMG widgets: widget tree descriptions, property override
tracing, and binding/event/delegate connection maps.
Load this when analyzing existing UMG / Widget Blueprint (UserWidget-based) UI assets.

Call via `call_tool` with `toolset_name="WidgetStaticAnalysisToolset.WidgetStaticAnalysisToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["WidgetStaticAnalysisToolset.WidgetStaticAnalysisToolset.<ToolName>", ...]`, several tools per call.

- `DescribeWidget(widgetBlueprint: ref<WidgetBlueprint>, startWidget?: ref<Widget> = null, maxDepth?: int = -1, propertyNameFilter?: string = "", bSkipDefaultValues?: bool = true, bIncludeFullDescription?: bool = false, bIncludeComposedColors?: bool = false)`
  Full structured description of every widget in the tree (or the subtree rooted at StartWidget)...
- `GetViewModelConnectionMap(viewModelClass: ref<MVVMViewModelBase>, scopeFilter?: string = "")`
  Reverse-searches every Widget Blueprint whose MVVM View references ViewModelClass, and returns...
- `GetWidgetConnectionMap(widgetBlueprint: ref<WidgetBlueprint>, scopeFilter?: string = "")`
  Maps every connection on WidgetBlueprint (MVVM field bindings, event bindings, delegates, and...
- `GetWidgetTreeDepth(widgetBlueprint: ref<WidgetBlueprint>, startWidget?: ref<Widget> = null)`
  Returns the maximum depth of the widget tree. Depth: root with no children = 0; root +...
- `TraceWidgetPropertyOverrides(widgetBlueprint: ref<WidgetBlueprint>, propertyNameFilter?: string = "", widgetNameFilter?: string = "")`
  Traces every statically-discoverable write to a widget property across the whole tree, merging...
