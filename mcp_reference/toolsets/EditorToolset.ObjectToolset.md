# EditorToolset.ObjectToolset

Inspects and modifies the properties of Unreal Objects and Classes, including those defined by
Blueprints, and discovers classes and subclasses.

Call via `call_tool` with `toolset_name="EditorToolset.ObjectToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["EditorToolset.ObjectToolset.<ToolName>", ...]`, several tools per call.

## Known quirks

- (5.8) **`values`** in `SetProperties` is a JSON *string*, not an object; the examples below show what goes inside it.
- **Material on an actor:** `SetProperties` on the StaticMeshComponent with `{"OverrideMaterials": [{"refPath": "/Game/.../M_X.M_X"}]}`.
- **Texture settings:** `SetProperties` takes enum names, for example `{"CompressionSettings": "TC_EditorIcon", "LODGroup": "TEXTUREGROUP_UI", "MipGenSettings": "TMGS_NoMipmaps"}` for UI art; then `EditorToolset.AssetToolset.SaveAsset`.

## Tools

- `GetClass(instance: ref<Object>)`
  Returns the class of an Unreal object, resolving a Blueprint to its generated class and...
- `GetProperties(instance: ref<Object>, properties: [string])`
  Returns the values of one or more properties on an object
- `GetPropertySchema(instance: ref<Object>, root?: string = "", maxDepth?: int = 1)`
  Returns a JSON Schema of the properties on an object, with each property's type and...
- `ListProperties(instance: ref<Object>, root?: string = "", nameFilter?: string = "", maxDepth?: int = 1)`
  Returns the property names on an object as dotted paths relative to Root, one element per...
- `ResetProperties(instance: ref<Object>, properties: [string])`
  Resets properties on an object to the values of its template: the parent Blueprint's defaults...
- `SearchSubclasses(baseClass: ref<Object>, className?: string = "")`
  Finds all subclasses of a given class
- `SetProperties(instance: ref<Object>, values: string, bOverrideUnchangedValues?: bool = false)`
  Sets the values of properties on an object
