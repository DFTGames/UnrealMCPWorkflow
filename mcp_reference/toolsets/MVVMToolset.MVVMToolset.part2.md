# MVVMToolset.MVVMToolset (part 2 of 3)

- `ListBindableWidgetProperties(widgetBlueprint: ref<WidgetBlueprint>, widget: ref<Widget>)`
  Lists the bindable property paths available on a widget (binding source/destination...
- `ListBindingConversionOptions(widgetBlueprint: ref<WidgetBlueprint>, sourcePropertyPath: string, destinationPropertyPath: string, sourceContext?: ref<Object> = null, destinationContext?: ref<Object> = null)`
  Reports whether SourcePropertyPath and DestinationPropertyPath bind directly, and/or which...
- `ListClassBindableFields(targetClass: ref<Object>, accessorClass?: ref<Object> = null)`
  Lists every field on TargetClass valid as an MVVM binding source or destination
- `ListConversionFunctions(widgetBlueprint: ref<WidgetBlueprint>)`
  List Available Conversion functions for a WidgetBlueprint that bind a Source Property to a...
- `ListPropertyPathBindableFields(widgetBlueprint: ref<WidgetBlueprint>, propertyPath: string, context?: ref<Object> = null)`
  Resolves PropertyPath against Context and describes that single field. Unlike...
- `ListViewConditions(widgetBlueprint: ref<WidgetBlueprint>)`
  List all conditions on the WidgetBlueprint's View
- `ListViewModels(searchPath: string)`
  List all ViewModel under the search path
- `ListWidgetViewBindings(widgetBlueprint: ref<WidgetBlueprint>)`
  List all view bindings on the WidgetBlueprint (including possible conversion functions)
- `ListWidgetViewEventBindings(widgetBlueprint: ref<WidgetBlueprint>)`
  List all event bindings currently configured on the WidgetBlueprint's View, along with their...
- `ListWidgetViewEvents(widgetBlueprint: ref<WidgetBlueprint>)`
  List Available Event Properties for a WidgetBlueprint (i.e. a Multicast Delegate)
- `ListWidgetViewModelExtensions(widgetBlueprint: ref<WidgetBlueprint>)`
  List the Viewmodel Extensions of the panels and list views in the WidgetBlueprint's widget...
- `ListWidgetViewModels(widgetBlueprint: ref<WidgetBlueprint>)`
  List all view models used by a widget Blueprint
- `ReadPreviewWidgetProperty(widgetBlueprint: ref<WidgetBlueprint>, widgetName: string, propertyName: string)`
  Exports a property value from the live design-time preview widget of an open WidgetBlueprint...
- `RemoveViewCondition(widgetBlueprint: ref<WidgetBlueprint>, condition: ref<MVVMBlueprintViewCondition>)`
  Removes a condition from the WidgetBlueprint's View. Not supported during PIE
- `RemoveWidgetViewBinding(widgetBlueprint: ref<WidgetBlueprint>, bindingId: string)`
  Removes View Binding on the WidgetBlueprint
