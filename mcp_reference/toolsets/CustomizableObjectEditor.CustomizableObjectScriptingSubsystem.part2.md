# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem (part 2 of 22)

- `AddLink(objectOrMacro: ref<Object>, outputPinPath: string, inputPinPath: string)`
  Links an output pin to an input pin, as the graph editor does. An input pin that is not an...
- `AddMacro(macroLibrary: ref<CustomizableObjectMacroLibrary>, macroName: string)`
  Adds a macro to a Macro Library, with an empty graph and no inputs or outputs, as one undo...
- `AddMacroVariable(macroLibrary: ref<CustomizableObjectMacroLibrary>, macroName: string, variableName: string, direction: string, pinType: string)`
  Adds an input or an output to a macro, as one undo step. Macro Instance nodes get its pin once...
- `AddNode(objectOrMacro: ref<Object>, nodeType: string, properties: object, position: Vector2D)`
  Adds a node
