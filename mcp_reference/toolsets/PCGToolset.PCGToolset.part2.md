# PCGToolset.PCGToolset (part 2 of 2)

- `SpawnGraphInstance(graph: ref<PCGGraph>, name: string, transform: object, jsonParams?: string = "")`
  Spawns a PCG Volume with associated Graph Instance into the scene, optionally with Graph Param...
- `UpdateCommentBox(graph: ref<PCGGraph>, commentId: string, nodes: [ref<PCGNode>], comment?: string = "", color?: LinearColor = {"r": 1, "g": 1, "b": 1, "a": 1})`
  Updates an existing comment box with new nodes and value. Note: If the bounding box of the...
- `UpdateNode(node: ref<PCGNode>, jsonParams?: string = "", nodeTitle?: string = "")`
  Updates a node by changing its params and/or title
- `WaitForGraphInstance(executionSource: ref<Object>)`
  Returns an async result for the source's current generation, without starting or restarting...
