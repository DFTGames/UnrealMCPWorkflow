# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem (part 9 of 22)

- `GetMacroLibraryInfo(macroLibrary: ref<CustomizableObjectMacroLibrary>)`
  Returns the macros of a Macro Library, with their inputs and outputs
- `GetMaterialParameter(instance: ref<CustomizableObjectInstance>, parameterName: string)`
  Returns the value of a Material parameter of an instance, or no value if it raises
- `GetNodeInfo(objectOrMacro: ref<Object>, nodeName: string)`
  Returns a node with its pins, their links, and its settable properties
- `GetNodeTypeInfo(nodeType: string)`
  Returns a node type with the pins and settable properties of a new node of that type
- `GetPrimitiveParameter(instance: ref<CustomizableObjectInstance>, parameterName: string)`
  Returns the value of a Primitive parameter of an instance, or no value if it raises
