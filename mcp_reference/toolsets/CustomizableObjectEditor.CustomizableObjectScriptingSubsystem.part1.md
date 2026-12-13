# CustomizableObjectEditor.CustomizableObjectScriptingSubsystem

Creates, edits, inspects and compiles Customizable Objects and their graphs, and creates and edits Macro Libraries.

A Customizable Object graph flows into its base Object node, which cannot be removed: component nodes link to its
Components pin. A child Customizable Object is attached to a Group node of its parent's graph.

Workflow: GetGraphInfo, GetNodeTypeInfo for a node type's pins and property names, AddNode, SetNodeProperties, AddLink,
CompileCustomizableObject.
Use the recommended node types (ListNodeTypes with bOnlyRecommended), those the graph editor's context menu offers. Some
are one type with a property preset: a switch is a UCONodeSwitch with a PinType, a boolean AND or OR a UCONodeBoolLogicOp
with an Operation.

The graph functions take a Customizable Object, or a macro of a Macro Library (GetMacro), whose graph they edit.

Nodes and pins are addressed by name, as the functions return them:
- Node: the node's name, e.g. "CustomizableObjectNodeObject_0", not its title
- Pin:  "NodeName.PinName", e.g. "CustomizableObjectNodeObject_0.Components"; the pin's display name is also accepted.
When a node has several pins of one direction with the same name, each is "NodeName.PinName#N", N counting from
0 in the node's pin order; the unnumbered name is then rejected as ambiguous. Returned pin paths are numbered so.
An input and an output pin can have the same path: functions taking a pin of either direction then need its Direction.
A pin's settings and editing options are in its node's PinDetails (FCustomizableObjectScriptingNodeInfo::PinDetails).

Node types are node class names from ListNodeTypes, e.g. "UCustomizableObjectNodeFloatParameter".
Values are in Unreal text export format, e.g. "0.5", "(R=1,G=0,B=0,A=1)" or "/Game/Meshes/SKM_Body.SKM_Body".
A macro (a Macro Instance node's ParentMacro) is given and returned by its Name, in the node's ParentMacroLibrary.
Asset paths may be content browser virtual paths (e.g. "/All/Game/...").
The object's own settings (compile options...) are GetCustomizableObjectInfo's Properties, set with SetCustomizableObjectProperties.
UV layouts are read with GetLayoutInfo and GetLayoutUVInfo, and edited with SetLayoutProperties and the layout block functions.
As in the content browser, objects in folders the user cannot see are not found, read-only folders cannot be edited, and an
object cannot reference an asset the project's asset reference policy refuses (e.g. free content referencing paid content).

Instances: CreateCustomizableObjectInstance, then GetCustomizableObjectInstanceInfo for its parameters and their values, the
typed Set...Parameter functions (SetFloatParameter, SetEnumParameter...), and UpdateCustomizableObjectInstance to generate
it. As with the instance's own functions, its object does not need to be compiled to set and read its values, which are not
checked against it: an update ignores, with a warning, a parameter the object does not have, a value of another type or an
unknown option, and the editor drops the values of parameters the object does not have when it compiles. Parameters without
a value read as the compiled object's defaults.

CompileCustomizableObject, UpdateCustomizableObjectInstance and BakeCustomizableObjectInstance work in the background, so the
editor stays responsive: they return a result that completes once the work ends.

BakeCustomizableObjectInstance turns an instance into regular assets (meshes, materials, textures), which it saves.

Every change is one undo step. Errors raise, with a message starting with "[Code:Argument]". Assets are not saved, except
by BakeCustomizableObjectInstance.

Call via `call_tool` with `toolset_name="CustomizableObjectEditor.CustomizableObjectScriptingSubsystem"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["CustomizableObjectEditor.CustomizableObjectScriptingSubsystem.<ToolName>", ...]`, several tools per call.

- `AddAutomaticLayoutBlocks(objectOrMacro: ref<Object>, nodeNameOrPinPath: string, layoutIndex: int, direction?: string = "")`
  Adds the automatic blocks (GetLayoutUVInfo's AutomaticBlocks) to a UV layout's blocks, as the...
- `AddComment(objectOrMacro: ref<Object>, comment: string, position: Vector2D, size: Vector2D, color: LinearColor)`
  Adds a comment box: a frame with a title, to group and describe the nodes inside it. It has no...
- `AddLayoutBlock(objectOrMacro: ref<Object>, nodeNameOrPinPath: string, layoutIndex: int, min: IntPoint, max: IntPoint, properties: object, direction?: string = "")`
  Adds a block to a UV layout, with a new Id, as the layout editor's Add Block does, as one undo...
