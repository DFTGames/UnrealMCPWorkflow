# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project is

YASS 2026 for **Unreal Engine 5.9**: a 2.5D remake of the Unity version of the same game (`D:\git\Tutorials\UnityMCPWorkflow`), built through the Unreal MCP server as tutorial material, as the Unity version was built through Unity MCP. 3D models on a flat gameplay plane, rules entirely 2D, Windows only, EOS for sign-in, stats and leaderboards.

**The design is the Obsidian vault in `YASS-2026/`, and it is authoritative**: when the game and the vault disagree, the vault wins until it is deliberately changed. Start at `YASS-2026/00 GDD Home.md`; the technical rules are in `08 Technical/Technical Design.md`. A design decision made while working goes into the vault page it belongs to, with a line in `09 Production/Changelog.md`. The Unity project is a reference to read, never to change.

**Before searching the code, read `Docs/code-map.md`**, and keep it current in the same change as any code change it lists.

## Build and test

The engine is the launcher install at `F:\Program Files\Epic Games\UE_5.9` (older engines are installed elsewhere: do not use them). Build with the editor closed; with it open, Live Coding (`LiveCoding.Compile`) handles function-body changes only, and new classes or reflected members need the editor closed and a full build.

```powershell
$UE = "F:\Program Files\Epic Games\UE_5.9\Engine"
$P  = "F:\UE5PRJ\Yass2026UE\YASS.uproject"
& "$UE\Build\BatchFiles\Build.bat" YASSEditor Win64 Development -Project="$P" -WaitMutex   # editor target
& "$UE\Build\BatchFiles\Build.bat" YASS Win64 Development -Project="$P" -WaitMutex         # game target
& "$UE\Build\BatchFiles\Build.bat" -ProjectFiles -Project="$P" -Game                       # regenerate the solution

# All project tests, headless
& "$UE\Binaries\Win64\UnrealEditor-Cmd.exe" "$P" -ExecCmds="Automation RunTests YASS." -TestExit="Automation Test Queue Empty" -unattended -nullrhi -nosplash -nosound -log -abslog="<log path>"
```

- **Filter with `YASS.`, not `YASS`**: the filter is a substring match, and plain `YASS` also picks up engine tests. One spec or one case: `RunTests YASS.Core.Units` (or a longer path).
- **The exit code says nothing about failures**: it is 0 when tests fail. Read the log: count `Result={Success}` and `Result={Fail}` lines, and check the `Found N automation tests` line matches what you expect.
- Specs are `BEGIN_DEFINE_SPEC` with `EAutomationTestFlags::EditorContext | EAutomationTestFlags::ProductFilter`, named under `YASS.` (`YASS.Core.*` for rules).

## Architecture

The architecture is the GDD's `08 Technical/Technical Design.md` (Units and axes, Camera, Architecture, Modules, Maps, Data, Online): read the section before writing code in its area. What most often goes wrong:

- **Rules go in `YASSCore`**, which depends on `Core` only (no `Engine`, no `UObject`) and is what the specs test. A rule the GDD specifies (a score, a timer, a damage value) never lives in a Blueprint or an actor.
- **Convert units only through `YASS::Units`** (`YassUnits.h`); the GDD's numbers are in units (1 unit = 100 cm) and stay that way in data.
- **A camera component must leave `bOverrideAspectRatioAxisConstraint` off**, or the fixed vertical field of view in `DefaultEngine.ini` is lost.
- **Do not enable an EOS plugin yet**: which engine API carries EOS is an open question in the GDD.

## Secrets

EOS ids and the client secret are in `DoNotCommit/EOS-Secrets.txt`. Point at that file; never copy its values into the vault, code, committed config, commit messages or tool output, and never put them in `DefaultEngine.ini`. `.gitignore` already ignores any `*Secrets*` file under `Config/` except `*Secrets*.template.ini`, but no engine config layer reads such a file: the EOS integration will have to load it itself (see the GDD's `EOS Setup.md`).

## Art and Blender

Every gameplay model is made in Blender (through the Blender MCP server) from the Unity sprite of the same thing (`D:\git\Tutorials\UnityMCPWorkflow\Assets\_Game\Sprites`, bosses in `Resources/Bosses`). Sources go in `Sources/Blender/`, mirroring `Content/YASS/Meshes/`, with the exported FBX beside the `.blend`; the model rules are in the GDD's `05 Art/Asset List.md` ("Blender sources"), and the export settings in `Sources/README.md`. UI art, backdrops, skies, icon and audio are reused from the Unity project as they are.

## Editor and MCP

- The Unreal MCP plugin (`ModelContextProtocol`) is enabled for the editor only: it is on by default in 5.9 for every target, and a game build must not carry an MCP server. Its tool reference is `mcp_reference/`, generated on 2026-12-13 from the UE 5.9 release (120 toolsets, 2,357 tools), with the raw dump in `mcp_reference/_raw/` (git-ignored); how to use it is in the generated block at the end of this file. Re-run the UE 5.9 reference generator after any engine update (see `C:\Users\pino\.claude\project-rules\unreal-engine.md`).
- `PythonScriptPlugin` is enabled for the editor so `execute_python` works.

## Conventions

- Every source file (C++, C#, Python) starts with `// Copyright DFT Games Studios. All Rights Reserved.` (`#` in Python).
- Logging: `LogYASS` (declared in `YASS.h`).
- Casing: `YASS` for modules, module files, namespaces, log categories and test paths (`YASSCore`, `YASS::Units`, `LogYASS`, `YASS.Core.Units`); `Yass` for type names and other files (`YassUnits.h`, `FYassUnitsSpec`, `UYassFlowSubsystem`).
- Git: the repository is public, `https://github.com/DFTGames/UnrealMCPWorkflow` (MIT), rooted at this folder. `.gitattributes` sends assets, models, images and audio to Git LFS. The editor locks loaded assets: read `C:\Users\pino\.claude\knowledge\unreal-editor-git.md` before any command that rewrites the working tree.

<!-- BEGIN unreal-mcp-reference (generated; edits inside this block are overwritten) -->
## Unreal MCP (UE 5.9)

Before the first Unreal MCP call in a session, read `mcp_reference/RULES.md`. In
short: find the toolset in `mcp_reference/INDEX.md`, read its signatures in
`mcp_reference/toolsets/`, then call the tool with `call_tool` (full toolset name,
short tool name). Do not call `describe_toolsets`; for schemas the files
leave out, make one `describe_tools` call covering all the tools you need.
Chain multi-step work in one `execute_python` script: it is unsandboxed,
but this project approved it, so do not ask first.
<!-- END unreal-mcp-reference -->
