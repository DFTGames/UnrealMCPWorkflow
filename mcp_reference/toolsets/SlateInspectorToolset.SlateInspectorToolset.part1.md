# SlateInspectorToolset.SlateInspectorToolset

Slate UI automation toolset.

Exposes snapshot, screenshot, and interaction tools for driving the
Unreal Editor UI programmatically.  Registered via UToolsetRegistry
so the ModelContextProtocol plugin picks them up automatically.

A shallow root observer (depth 0) continuously tracks top-level
windows.  Before working with a specific window or panel, call
Observe() on it to get deep widget coverage, then Unobserve() when
done.  Observers walk their subtree every ~100ms, assigning refs to
newly appeared widgets and keeping the ref cache current.

Input simulation uses direct Slate event APIs (ProcessKeyCharEvent,
ProcessMouseButtonDownEvent, etc.).

The one-shot action tools (Click, Hover, Scroll, Drag) leave no input held.
MouseDown, TouchStart and KeyDown do, so each needs its matching release;
ReleaseHeldInput drains whatever is left.

Call via `call_tool` with `toolset_name="SlateInspectorToolset.SlateInspectorToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["SlateInspectorToolset.SlateInspectorToolset.<ToolName>", ...]`, several tools per call.

- `AnalogInput(key: string, value: float, userIndex?: int = -1)`
  Send an analog axis value along the target user's focus path; 1D axes only, send 0 afterwards...
- `Click(ref: string, params?: SlateInspectorToolsetClickParams = {"button": "left", "bDoubleClick": false, "modifiers": {"bShift": false, "bCtrl": false, "bAlt": false, "bCmd": false}, "position": {"x": 0.5, "y": 0.5}})`
  Click a Slate widget identified by its ref. Returns false without clicking when the target...
- `Drag(startRef: string, endRef: string, params?: SlateInspectorToolsetDragParams = {"modifiers": {"bShift": false, "bCtrl": false, "bAlt": false, "bCmd": false}, "button": "left", "waypoints": {"points": []}, "startPosition": {"x": 0.5, "y": 0.5}, "endPosition": {"x": 0.5, "y": 0.5}, "moveByX": 0, "moveByY": 0})`
  Drag from one Slate widget to another (mouse down, stepped move, release). Both ends are...
- `FillForm(fields: [SlateInspectorToolsetFormField])`
  Fill multiple Slate form fields at once
- `Focus(ref: string, userIndex?: int = 0)`
  Set Slate keyboard/navigation focus to a widget, e.g. before gamepad navigation in PIE
- `GetUMGInfo(ref: string)`
  Resolve a Slate widget ref back to the UMG UWidget that created it (for UMG and PIE UIs)...
- `HitTest(ref: string, params?: SlateInspectorToolsetHitTestParams = {"position": {"x": 0.5, "y": 0.5}, "grid": 1})`
  Report whether a widget is reachable by pointer input, without changing anything. Returns JSON...
- `Hover(ref: string, params?: SlateInspectorToolsetHoverParams = {"position": {"x": 0.5, "y": 0.5}})`
  Hover over a Slate widget, triggering any hover state or tooltip. Returns false without...
- `KeyDown(key: string, userIndex?: int = -1)`
  Press a key and leave it held; pair with KeyUp. Same key specs and gamepad routing as...
- `KeyUp(key: string, userIndex?: int = -1)`
  Release a key held by an earlier KeyDown for the same Slate user. Same key specs and gamepad...
- `LastRefusal()`
  Why the last action tool refused, as JSON {seq, tool, target, reason}; seq is 0 when nothing...
- `ListObservers()`
  List all active observers as a JSON array for debugging. Each entry includes the observer...
- `MouseDown(ref: string, button?: string = "left", modifiers?: SlateInspectorToolsetModifierKeys = {"bShift": false, "bCtrl": false, "bAlt": false, "bCmd": false})`
  Press a mouse button at a widget's center and leave it held; idempotent for a button this...
- `MouseMove(x: float, y: float, modifiers?: SlateInspectorToolsetModifierKeys = {"bShift": false, "bCtrl": false, "bAlt": false, "bCmd": false})`
  Move the pointer to an absolute screen position; a button held by MouseDown stays held, so...
- `MouseMoveTo(ref: string, offsetX?: float = 0, offsetY?: float = 0, modifiers?: SlateInspectorToolsetModifierKeys = {"bShift": false, "bCtrl": false, "bAlt": false, "bCmd": false})`
  Move the pointer to a widget's center plus an offset; a held button stays held. Use MouseMove...
- `MouseUp(button?: string = "left", modifiers?: SlateInspectorToolsetModifierKeys = {"bShift": false, "bCtrl": false, "bAlt": false, "bCmd": false})`
  Release a mouse button at the pointer, to its captor or whatever lies under it; safe without a...
- `Observe(ref: string, maxDepth?: int = 30)`
  Register an observer on a widget subtree so its refs are continuously kept up to date (~100ms...
