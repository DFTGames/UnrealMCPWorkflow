# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem (part 17 of 22)

- `SetLayoutProperties(objectOrMacro: ref<Object>, nodeNameOrPinPath: string, layoutIndex: int, properties: object, direction?: string = "")`
  Sets settings of a UV layout (its Properties), as its layout editor does, as one undo step: a...
- `SetMacroProperties(macroLibrary: ref<CustomizableObjectMacroLibrary>, macroName: string, properties: object)`
  Sets settings of a macro, as one undo step. Nothing is set if any setting cannot be
- `SetMacroVariableProperties(macroLibrary: ref<CustomizableObjectMacroLibrary>, macroName: string, variableName: string, properties: object, direction?: string = "")`
  Sets settings of an input or an output of a macro, as one undo step. Nothing is set if any...
