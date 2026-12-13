# AutomationTestToolset.AutomationTestToolset

Automation test discovery and execution toolset.

Wraps the IAutomationControllerManager API (the same backend the Session
Frontend uses) to let MCP clients list available tests, run them, and
retrieve results. Owns the automation controller lifecycle, handling session
discovery, worker communication, and test execution polling.

Typical workflow:
1. DiscoverTests() once per session to initialize workers and load the test list.
2. ListTests() to find tests by name or tag.
3. RunTests() with the desired test names.
4. GetTestStatus() / GetTestResults() to monitor and retrieve results.
5. StopTests() to abort if needed.

Call via `call_tool` with `toolset_name="AutomationTestToolset.AutomationTestToolset"` and `tool_name` set to the short name shown below.
Params marked `?` are optional. `ref<X>` means `{"refPath": "..."}`.
A capitalised type outside `ref<...>` is an enum if `../ENUMS.md` lists it, otherwise a struct.
For exact schemas use `describe_tools` with `tool_names=["AutomationTestToolset.AutomationTestToolset.<ToolName>", ...]`, several tools per call.

## Known quirks

- **New session:** in a new editor session, `RunTests` returns nothing until `DiscoverTests` has run; `RunTestsByFilter` then runs a group.

## Tools

- `DiscoverTests(bForceRediscover?: bool = false)`
  Initialize automation worker discovery and load the test list. Must be called once before...
- `GetTestResults()`
  Get detailed results for the current or most recent test run. Requires DiscoverTests() to have...
- `GetTestStatus()`
  Get a lightweight status snapshot of the automation controller. Requires DiscoverTests() to...
- `ListTests(nameFilter?: string = "", tagFilter?: string = "", limit?: int = 200)`
  List available automation tests. Requires DiscoverTests() to have completed
- `RunTests(testNames: [string])`
  Run a set of automation tests by name. Requires DiscoverTests() to have completed. Starts...
- `RunTestsByFilter(filterExpression: string)`
  Run automation tests selected by a filter expression. Requires DiscoverTests() to have...
- `StopTests()`
  Stop all currently running tests. Requires DiscoverTests() to have completed. If a RunTests...
