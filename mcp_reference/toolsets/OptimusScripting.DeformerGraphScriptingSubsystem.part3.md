# OptimusScripting.DeformerGraphScriptingSubsystem (part 3 of 3)

- `SetBindingDataType(deformer: ref<OptimusDeformer>, pinPath: string, dataType: string)`
  Sets the data type of a binding and its pins, which removes their links
- `SetComment(deformer: ref<OptimusDeformer>, nodePath: string, comment: string)`
  Set Comment
- `SetComponentBindingSource(deformer: ref<OptimusDeformer>, bindingName: string, componentSource: string)`
  Changes the kind of component a binding reads from
- `SetDataInterfaceSetting(deformer: ref<OptimusDeformer>, nodePath: string, settingName: string, value: string)`
  Sets a setting of a data interface node, as listed in FDeformerGraphNodeInfo::Settings. The...
- `SetFunctionSettings(deformer: ref<OptimusDeformer>, graphPath: string, category: string, bIsPublic: bool)`
  Set Function Settings
- `SetKernelAdditionalSources(deformer: ref<OptimusDeformer>, nodePath: string, sourcePaths: [string])`
  Sets the shader source assets the kernel includes before its own source, e.g. to share HLSL...
- `SetKernelBindingOptions(deformer: ref<OptimusDeformer>, nodePath: string, bindingName: string, bSupportAtomic: bool, bSupportRead: bool)`
  Sets the options of an output binding
- `SetKernelExecutionDomain(deformer: ref<OptimusDeformer>, nodePath: string, executionDomain: string)`
- `SetKernelGroupSize(deformer: ref<OptimusDeformer>, nodePath: string, groupSize: IntVector)`
- `SetKernelName(deformer: ref<OptimusDeformer>, nodePath: string, kernelName: string)`
- `SetKernelSource(deformer: ref<OptimusDeformer>, nodePath: string, source: string)`
  Sets the HLSL source. Errors in it are only reported by Compile
- `SetLoopCount(deformer: ref<OptimusDeformer>, nodePath: string, count: int)`
- `SetNodePosition(deformer: ref<OptimusDeformer>, nodePath: string, position: Vector2D)`
- `SetPinValue(deformer: ref<OptimusDeformer>, pinPath: string, value: string)`
  Sets the value of a pin whose FDeformerGraphPinInfo::bHasValue is true
- `SetPreviewMesh(deformer: ref<OptimusDeformer>, previewMesh: ref<SkeletalMesh>)`
- `SetResourceComponentBinding(deformer: ref<OptimusDeformer>, resourceName: string, bindingName: string)`
  Sets the component binding that sizes a resource, which also resets its data domain to the...
- `SetResourceDataDomain(deformer: ref<OptimusDeformer>, resourceName: string, dataDomain: string)`
  Set Resource Data Domain
- `SetResourceDataType(deformer: ref<OptimusDeformer>, resourceName: string, dataType: string)`
  Set Resource Data Type
- `SetVariableDataType(deformer: ref<OptimusDeformer>, variableName: string, dataType: string)`
  Changes the type, which resets the default value and removes links the new type cannot keep
- `SetVariableDefaultValue(deformer: ref<OptimusDeformer>, variableName: string, defaultValue: string)`
