# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem (part 8 of 22)

- `GetInstancedStructParameter(instance: ref<CustomizableObjectInstance>, parameterName: string)`
  Returns the value of a InstancedStruct parameter of an instance, or no value if it raises
- `GetLayoutInfo(objectOrMacro: ref<Object>, nodeNameOrPinPath: string, layoutIndex: int, direction?: string = "")`
  Returns a UV layout: its settings and its blocks, with the Ids the block functions take
- `GetLayoutUVInfo(objectOrMacro: ref<Object>, nodeNameOrPinPath: string, layoutIndex: int, direction?: string = "")`
  Returns what a UV layout's layout editor shows of its mesh: the grid cells its UVs fall in...
- `GetMacro(macroLibrary: ref<CustomizableObjectMacroLibrary>, macroName: string)`
  Returns a macro of a Macro Library, to pass to the graph functions to edit its graph, as a...
