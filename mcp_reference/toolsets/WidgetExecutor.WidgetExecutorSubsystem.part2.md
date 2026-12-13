# WidgetExecutor.WidgetExecutorSubsystem (part 2 of 2)

- `TouchEnd(request: WidgetExecutorTouchEndRequest)`
  Lift a finger TouchStart put down. Eg: {"request": {"touchIndex": 0}}
- `TouchMove(request: WidgetExecutorTouchRequest)`
  Move a finger TouchStart put down. Eg: {"request": {"screenPosition": {"x": 640, "y": 360}...
- `TouchStart(request: WidgetExecutorTouchRequest)`
  Debugging only: put a finger down on a widget, or a screen point when Ref is None, and leave...
- `Type(request: WidgetExecutorTypeRequest)`
  Type text into a widget, focusing it first, and optionally press Enter after. Appends to...
