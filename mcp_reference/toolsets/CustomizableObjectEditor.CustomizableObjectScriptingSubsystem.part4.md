# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem (part 4 of 22)

- `CompileCustomizableObject(object: ref<CustomizableObject>, bGatherReferences?: bool = false)`
  Compiles a Customizable Object in the background, so the editor stays responsive. Compile the...
- `CreateCustomizableObject(assetPath: string, parentObject?: ref<CustomizableObject> = null, parentGroupNode?: string = "", bMakeUniqueName?: bool = false)`
  Creates a Customizable Object asset, with a graph holding its base Object node
- `CreateCustomizableObjectInstance(assetPath: string, object: ref<CustomizableObject>, bMakeUniqueName?: bool = false)`
  Creates a Customizable Object instance asset, as the Customizable Object's "Create New...
