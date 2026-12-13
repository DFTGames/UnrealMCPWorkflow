# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem (part 15 of 22)

- `SetEnumParameter(instance: ref<CustomizableObjectInstance>, parameterName: string, value: string)`
  Sets the value of a Enum parameter of an instance, as one undo step
- `SetExternalPinSource(objectOrMacro: ref<Object>, nodeName: string, sourceObject: ref<CustomizableObject>, exposePinNodeName: string)`
  Sets the Expose Pin node an External Pin node takes its value from, as its details panel does:...
- `SetFloatParameter(instance: ref<CustomizableObjectInstance>, parameterName: string, value: float)`
  Sets the value of a Float parameter of an instance, as one undo step
- `SetInstanceCustomizableObject(instance: ref<CustomizableObjectInstance>, object: ref<CustomizableObject>)`
  Makes an instance an instance of another Customizable Object. The values of the parameters the...
