# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem (part 5 of 22)

- `CreateMacroLibrary(assetPath: string, macroName: string, bMakeUniqueName?: bool = false)`
  Creates a Macro Library asset holding one macro, with an empty graph and no inputs or outputs
- `DeleteCustomizableObject(assetPath: string)`
  Deletes a Customizable Object asset. Refuses, listing them, while other assets reference it...
- `DeleteCustomizableObjectInstance(assetPath: string)`
  Deletes a Customizable Object instance asset. Refuses, listing them, while other assets...
- `ExportInstanceParameters(instance: ref<CustomizableObjectInstance>)`
  Returns all the parameter values of an instance and its state as text, as the instance...
