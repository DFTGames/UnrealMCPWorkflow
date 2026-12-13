# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem (part 18 of 22)

- `SetMaterialParameter(instance: ref<CustomizableObjectInstance>, parameterName: string, value?: ref<MaterialInterface> = null)`
  Sets the value of a Material parameter of an instance, as one undo step
- `SetNodeComment(objectOrMacro: ref<Object>, nodeName: string, comment: string)`
  Sets the comment of a node: the text of a comment box, or the comment bubble shown above any...
- `SetNodePosition(objectOrMacro: ref<Object>, nodeName: string, position: Vector2D)`
  Moves a node in the graph editor
- `SetNodeProperties(objectOrMacro: ref<Object>, nodeName: string, properties: object)`
  Sets properties of a node, as listed in its Properties, as one undo step. The node updates as...
