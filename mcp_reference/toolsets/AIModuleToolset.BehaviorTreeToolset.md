# AIModuleToolset.BehaviorTreeToolset

Inspect and edit BehaviorTree assets in the editor: create trees and blackboards, build,
rearrange, and traverse the node graph, configure nodes, and manage blackboard keys.

Call via `call_tool` with `toolset_name="AIModuleToolset.BehaviorTreeToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["AIModuleToolset.BehaviorTreeToolset.<ToolName>", ...]`, several tools per call.

- `AddBlackboardKey(blackboard: ref<BlackboardData>, keyName: string, keyType: ref<BlackboardKeyType>, bInstanceSynced?: bool = false)`
  Adds a key to the blackboard. Same as BlackboardEditingSubsystem.AddKey
- `AddComposite(parent: ref<BehaviorTreeGraphNode>, compositeClass: ref<BTCompositeNode>, index?: int = -1)`
  Adds a composite as a child of a composite (or root) parent
- `AddDecorator(owner: ref<BehaviorTreeGraphNode>, decoratorClass: ref<BTDecorator>, index?: int = -1)`
  Adds a decorator subnode to an owner
- `AddRootComposite(behaviorTree: ref<BehaviorTree>, compositeClass: ref<BTCompositeNode>)`
  Adds the tree's single root composite
- `AddRootDecorator(behaviorTree: ref<BehaviorTree>, decoratorClass: ref<BTDecorator>, index?: int = -1)`
  Adds a root-level decorator, used when the tree is referenced as a subtree
- `AddService(owner: ref<BehaviorTreeGraphNode>, serviceClass: ref<BTService>, index?: int = -1)`
  Adds a service subnode to a composite owner
- `AddTask(parent: ref<BehaviorTreeGraphNode>, taskClass: ref<BTTaskNode>, index?: int = -1)`
  Adds a task as a child of a composite parent
- `CreateBehaviorTree(folderPath: DirectoryPath, assetName: string)`
  Creates a new BehaviorTree asset, ready to edit
- `CreateBlackboardData(folderPath: DirectoryPath, assetName: string)`
  Creates a new BlackboardData asset
- `GetAllowedBlackboardKeys(node: ref<BTNode>, selectorPropertyName: string)`
  Returns the blackboard keys a node's key selector accepts, matching the editor's key dropdown:...
- `GetBlackboard(behaviorTree: ref<BehaviorTree>)`
  Returns the tree's blackboard asset
- `GetBlackboardKeyNames(blackboard: ref<BlackboardData>)`
  Returns the blackboard's own key names, not including parent-chain keys
- `GetChildGraphNodes(parent: ref<BehaviorTreeGraphNode>)`
  Returns the child graph nodes of a composite (or root) parent, in sibling order
- `GetDecoratorGraphNodes(owner: ref<BehaviorTreeGraphNode>)`
  Returns the decorator subnode graph nodes attached to a graph node
- `GetNodeInstance(node: ref<BehaviorTreeGraphNode>)`
  Returns the behavior node instance that a graph node wraps. This is the object that holds the...
- `GetRootGraphNode(behaviorTree: ref<BehaviorTree>)`
  Returns the tree's root graph node
- `GetServiceGraphNodes(owner: ref<BehaviorTreeGraphNode>)`
  Returns the service subnode graph nodes attached to a graph node
- `GetSubtree(node: ref<BTNode>)`
  Returns the BehaviorTree run by a RunBehavior task node instance
- `MoveGraphNode(parent: ref<BehaviorTreeGraphNode>, child: ref<BehaviorTreeGraphNode>, newIndex: int)`
  Reorders a child among its siblings
- `MoveSubnode(owner: ref<BehaviorTreeGraphNode>, subnode: ref<BehaviorTreeGraphNode>, index: int)`
  Reorders an existing decorator or service among its siblings without recreating it, so its...
- `RemoveBlackboardKey(blackboard: ref<BlackboardData>, keyName: string)`
  Removes one of the blackboard's own keys. Same as BlackboardEditingSubsystem.RemoveKey: raises...
- `RemoveGraphNode(node: ref<BehaviorTreeGraphNode>)`
  Removes a composite/task graph node, with its children and subnodes. The root cannot be...
- `RemoveSubnode(owner: ref<BehaviorTreeGraphNode>, subnode: ref<BehaviorTreeGraphNode>)`
  Removes a decorator or service subnode from its owner
- `SetBlackboard(behaviorTree: ref<BehaviorTree>, blackboard: ref<BlackboardData>)`
  Sets the tree's blackboard asset
- `SetNodeBlackboardKey(node: ref<BTNode>, selectorPropertyName: string, keyName: string)`
  Sets which blackboard key a node's key selector points at, by name, resolving the binding...
