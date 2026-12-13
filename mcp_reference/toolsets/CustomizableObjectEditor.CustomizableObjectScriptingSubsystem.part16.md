# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem (part 16 of 22)

- `SetInstanceState(instance: ref<CustomizableObjectInstance>, state: string)`
  Sets the state of an instance, as the instance editor's state selector does, as one undo step
- `SetInstancedStructParameter(instance: ref<CustomizableObjectInstance>, parameterName: string, value: FInstancedStruct)`
  Sets the value of a InstancedStruct parameter of an instance, as one undo step
- `SetLayoutBlockProperties(objectOrMacro: ref<Object>, nodeNameOrPinPath: string, layoutIndex: int, blockIds: [string], properties: object, direction?: string = "")`
  Sets the same field values on blocks of a UV layout, as the layout editor does on the selected...
