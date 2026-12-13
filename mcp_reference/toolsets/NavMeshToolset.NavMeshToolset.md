# NavMeshToolset.NavMeshToolset

Answers read-only questions about AI navigation meshes in a live session and the level
editor: which navmeshes and agents exist, whether they are built, what shaped or carved
them, and whether an agent can stand at or travel between points. Tools raise script
errors on invalid targets (unknown world, agent, or navigation data).

Call via `call_tool` with `toolset_name="NavMeshToolset.NavMeshToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["NavMeshToolset.NavMeshToolset.<ToolName>", ...]`, several tools per call.

- `DescribeNavMesh(bIncludeNonDefaultProperties: bool, navData: ref<NavigationData>, agentName: string, world: ref<World>)`
  Dumps the full generation and query configuration of one navmesh
- `DescribePolyAtLocation(point: Vector, navData: ref<NavigationData>, agentName: string, world: ref<World>)`
  Describes the navmesh polygon nearest a location
- `FindDistanceToWall(point: Vector, maxDistance: float, navData: ref<NavigationData>, agentName: string, world: ref<World>)`
  Measures the distance from a point to the nearest navmesh wall (walkable-space boundary)
- `FindPath(start: Vector, end: Vector, areaCostOverrides: [NavMeshToolsetAreaCostOverride], excludedAreaClasses: [ref<NavAreaBase>], bAllowPartialPath: bool, costLimit: float, maxPathPoints: int, navData: ref<NavigationData>, agentName: string, world: ref<World>)`
  Finds a path between two points. Area cost overrides and exclusions apply to this query only;...
- `GetActorNavInfo(actor: ref<Actor>, bIncludeNonDefaultProperties: bool)`
  Deep navigation report for one actor: everything navigation-relevant it carries and, when it...
- `GetNavMeshBuildStatus(navData: ref<NavigationData>, agentName: string, world: ref<World>)`
  Reports whether navmesh building is up to date and what rebuild work is pending or suspended...
- `GetNavigationSystemInfo(world: ref<World>, bIncludeNonDefaultProperties: bool)`
  Reports the state of a world's navigation system
- `GetReachableArea(origin: Vector, maxCost: float, maxPolyCenters: int, navData: ref<NavigationData>, agentName: string, world: ref<World>)`
  Computes the navmesh region reachable from an origin within a path-cost budget, connectivity...
- `GetTileInfo(location: Vector, navData: ref<NavigationData>, agentName: string, world: ref<World>)`
  Describes the navmesh tile containing a location
- `ListNavAgentActors(classFilter: ref<Pawn>, center: Vector, radius: float, maxResults: int, world: ref<World>)`
  Lists pawns as navigation agents, each with the navmesh it resolves to
- `ListNavAreas(world: ref<World>)`
  Lists the concrete nav area classes in the process (engine and game); abstract, deprecated...
- `ListNavBoundsVolumes(world: ref<World>)`
  Lists every registered navigation bounds region and its supported agents. Navmesh only...
- `ListNavData(world: ref<World>)`
  Lists the navigation data actors registered with the world's navigation system. Non-Recast...
- `ListNavInvokers(world: ref<World>)`
  Reports the navigation invokers driving tile generation. On invoker-driven maps navmesh only...
- `ListNavLinks(center: Vector, radius: float, source: ENavMeshToolsetLinkSource, maxResults: int, navData: ref<NavigationData>, agentName: string, world: ref<World>)`
  Lists nav links from three sources: nav link proxy actors, custom link components, and links...
- `ListNavModifiers(center: Vector, radius: float, maxResults: int, bIncludeNonDefaultProperties: bool, world: ref<World>)`
  Lists the nav modifier volumes and components (area carvers) shaping the navmesh
- `ListSupportedAgents(world: ref<World>)`
  Lists the agent configs a world supports and the live navigation data each one resolves to
- `ListWorlds()`
  Lists the worlds a navmesh tool call can target (editor, PIE server, PIE clients, game)
- `ProjectPointToNavMesh(point: Vector, horizontalExtent: float, verticalExtent: float, bAllAgents: bool, navData: ref<NavigationData>, agentName: string, world: ref<World>)`
  Projects a point onto navigation data: does walkable space exist here, and where exactly
- `QueryNavOctree(center: Vector, radius: float, maxResults: int, world: ref<World>)`
  Queries the navigation octree for the elements contributing geometry or modifiers around a...
- `RaycastNavMesh(start: Vector, end: Vector, navData: ref<NavigationData>, agentName: string, world: ref<World>)`
  Casts a ray across the navmesh surface and reports where walkable space ends
