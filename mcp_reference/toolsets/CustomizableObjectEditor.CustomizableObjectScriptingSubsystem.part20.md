# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem (part 20 of 22)

- `SetPinProperties(objectOrMacro: ref<Object>, pinPath: string, properties: object, direction?: string = "")`
  Sets settings of a pin, as listed in its Properties (in its node's PinDetails), as the node's...
- `SetPinType(objectOrMacro: ref<Object>, pinPath: string, pinType: string, pinSubType?: string = "None", direction?: string = "")`
  Changes the type or subtype of a pin, as the "Pin Type" and "Pin Subtype" entries of the pin's...
- `SetPrimitiveParameter(instance: ref<CustomizableObjectInstance>, parameterName: string, value: FInstancedStruct)`
  Sets the value of a Primitive parameter of an instance, as one undo step
