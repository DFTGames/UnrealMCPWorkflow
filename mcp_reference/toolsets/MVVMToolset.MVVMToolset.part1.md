# MVVMToolset.MVVMToolset

Toolset for authoring ModelViewViewModel (MVVM) data on UMG Widget Blueprints.

The Model-View-ViewModel pattern decouples a UMG widget's presentation (the View)
from the data and logic that drives it (the ViewModel). Bindings wire individual
widget properties to ViewModel properties so the UI reflects state changes
automatically, optionally routing values through conversion functions when the
source and destination types differ, and event bindings forward widget events
(multicast delegates) onto the ViewModel.

This toolset exposes an API to configure WidgetBlueprint's MVVM data:
- Author ViewModel Blueprints derived from UMVVMViewModelBase and add
typed properties to them.
- Discover ViewModels on disk, attach them to a WidgetBlueprint, and list
the ones currently registered on a widget.
- Create, list, and remove property-to-property view bindings between
widgets, ViewModels, and the WidgetBlueprint itself, optionally selecting
a conversion function when types don't match.
- Set the literal values or property paths of a binding's conversion
function arguments, or unbind an argument from its property path.
- Create event bindings from widget multicast delegates to ViewModel
handlers, enumerate the events available to bind, and set the literal
values or property paths an event binding sends.
- Add and list the Viewmodel Extensions of panels and list views, which
create an entry widget per ViewModel in an array and give each entry
its ViewModel.
- Create, list, and remove conditions that run a destination when a source
value compares true against a constant, and change their comparison.
- Repair MVVM state on a WidgetBlueprint by regenerating its binding graphs
to match the stored binding data.

Call via `call_tool` with `toolset_name="MVVMToolset.MVVMToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["MVVMToolset.MVVMToolset.<ToolName>", ...]`, several tools per call.

- `AddListViewViewModelExtension(widgetBlueprint: ref<WidgetBlueprint>, listViewWidgetName: string, entryViewModelName: string)`
  Adds a Viewmodel Extension to a list view (ListView, TileView or TreeView) and sets its Entry...
- `AddPanelViewModelExtension(widgetBlueprint: ref<WidgetBlueprint>, panelWidgetName: string, entryWidgetClass: ref<Object>, entryViewModelName: string)`
  Adds a Viewmodel Extension to an empty panel and sets its Entry Widget Class and Entry...
- `AddViewCondition(widgetBlueprint: ref<WidgetBlueprint>, sourcePropertyPath: string, destinationPropertyPath: string, operation: EMVVMConditionOperation, value: float, sourceContext?: ref<Object> = null, destinationContext?: ref<Object> = null, maxValue?: float = 0)`
  Adds a condition to the WidgetBlueprint's View: when the source value changes and compares...
- `AddViewModelProperty(viewModel: ref<Blueprint>, propertyName: string, propertyType: string, defaultValue: string)`
  Add a property to an existing ViewModel. The ViewModel is compiled automatically when it is...
- `AddViewModelToWidget(widgetBlueprint: ref<WidgetBlueprint>, viewModelClass: ref<Object>)`
  Adds a ViewModel to the WidgetBlueprint
- `ClearConversionFunctionArgumentPath(widgetBlueprint: ref<WidgetBlueprint>, bindingId: string, argumentName: string, bSourceToDestination?: bool = true)`
  Removes the property path bound to an input pin of a binding's conversion function, resetting...
- `CreateViewBinding(widgetBlueprint: ref<WidgetBlueprint>, sourcePropertyPath: string, destinationPropertyPath: string, sourceContext?: ref<Object> = null, destinationContext?: ref<Object> = null, conversionName?: string = "None")`
  Creates a View Binding from the SourceProperty to the Destination property. If ConversionName...
- `CreateViewEventBinding(widgetBlueprint: ref<WidgetBlueprint>, eventPropertyPath: string, destinationPropertyPath: string, eventContext?: ref<Object> = null, destinationContext?: ref<Object> = null)`
  Creates a View Event Binding from the EventProperty to the Destination property
- `CreateViewModel(viewModelName: string, packagePath: string, parentClass?: ref<Object> = null)`
  Creates a new ViewModel asset
- `FixupMVVMData(widgetBlueprint: ref<WidgetBlueprint>)`
  Attempts to fixup MVVM data. This function can be called if the MVVM Generated Blueprint...
- `GetWidgetPreviewActive(widgetBlueprint: ref<WidgetBlueprint>)`
  Reads the View Bindings design-time preview toggle state for a WidgetBlueprint
- `GetWidgetViewConfig(widgetBlueprint: ref<WidgetBlueprint>)`
  Returns the MVVM View configuration
