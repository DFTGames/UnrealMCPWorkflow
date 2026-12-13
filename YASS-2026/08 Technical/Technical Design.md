---
tags:
  - gdd
  - technical
status: draft
updated: 2026-12-13
---

# Technical Design

%% The Unreal Engine 5.9 version of YASS 2026. The Unity version's design (Unity 6, URP 2D, UGS) is in the original vault at D:\git\Tutorials\UnityMCPWorkflow\YASS-2026; this page replaces it for the Unreal build. %%

## Engine and plugins
- **Unreal Engine 5.9.** The project is a tutorial for building a game through the **Unreal MCP** server, as the Unity version was for Unity MCP.
- **Enhanced Input** only: one Input Mapping Context per scheme (gamepad, mouse and keyboard) over shared Input Actions ([[Controls]]).
- **UMG with CommonUI** for every screen, so gamepad and keyboard navigation, the Back action and input routing between the game and the menus come from one system ([[UI Flow and Screens]]).
- **Niagara** for every particle effect, including engine exhaust ([[Art Direction]]).
- **Epic Online Services (EOS)** for sign-in (Epic Account), stats and leaderboards. The EOS product already exists in the Developer Portal; what has to be set up there is on [[EOS Setup]].
- **Future:** online co-op for up to 4 players with Photon Fusion 3 for Unreal (shared authority: each actor has one owning player who writes it, and a Master Client coordinates room-wide decisions).
- **Blender** for every 3D model, with the source files kept in the repository's `Sources/` folder ([[Asset List]]).

## Target platforms
**Windows** (64-bit). Mobile is out of scope for this version, and so is the web: UE 5.9's web platform is experimental, and the Unity version's itch.io sign-in has no counterpart here. Whether to add the web later is an [[Open Questions|open question]].

## Units and axes
- **All distances in this GDD are in units, and one unit is one metre: 100 Unreal units (cm).** The gameplay pages keep the Unity version's numbers unchanged (player speed 8 units/s is 800 cm/s), so the design reads the same in both versions and the conversion lives in code, in one place.
- **The game is 2.5D: 3D models, 2D rules.** Everything that plays sits on one vertical **gameplay plane**. Screen right is **+X**, up is **+Z**, and **Y is depth**: the camera sits on the +Y side looking towards -Y, and backdrops lie behind the plane at negative Y.
- Gameplay never uses depth. Positions and velocities are 2D in the rules layer and mapped onto the plane by the presentation layer; collision shapes are simple primitives centred on the plane.

## Camera
- **Perspective, with a narrow field of view**, fixed in place. The playfield has a fixed visible height of **10 units at the gameplay plane** ([[Mechanics]]); the camera keeps its **vertical** field of view fixed (the Maintain Y-Axis FOV aspect ratio constraint), so the horizontal view widens or narrows with the aspect ratio, as the Unity version's did.
- The narrow field of view shows the models' volume while keeping the plane close to flat: a ship near the edge of the screen must not look as if it were seen from the side. The exact angle and distance are tuned on the first playable build. _Provisional starting point: 20 degrees vertical, which puts the camera about 28.4 units from the plane._
- **The camera never travels**: only screen shake moves it, within its own plane ([[Art Direction#Visual effects]]). Flight is shown by the backdrop and the starfield drifting left. A layer further behind the plane drifts more slowly on screen at the same world speed, so depth gives parallax for nothing.
- The mouse aims by **deprojecting** the cursor onto the gameplay plane, never by reading screen coordinates as world ones: under perspective the two only agree at the plane.

## Architecture
Principles, unchanged from the Unity version:
- **Game rules and state live in plain, testable C++**; actors and components only adapt them to the engine.
- **Multiplayer ready:** input is gathered into per-tick command structs and applied by the simulation rather than read by gameplay code; players are identified by an index or id, never assumed to be a singleton; game state is kept in data that could later become replicated state.
- **One fixed-step loop.** The engine has no fixed update of its own for gameplay, so the session runs an accumulator at **50 Hz** (the Unity version's 0.02 s step) from one ticking owner, calling `Tick(dt, commands, shots)` and the `Report*` event methods. Timing therefore does not depend on frame rate, and a later Fusion integration has one place to drive.
- **Online services sit behind interfaces** (`IAccountService`, `ILeaderboardService`), so the EOS implementation can be mocked in tests and swapped for another service.
- Snapshot and restore of the rules state (for prediction under Fusion) is deferred until co-op is scheduled; state is kept in a few small classes so it can be added then.

### Modules
| Module | Depends on | Holds |
| ------ | ---------- | ----- |
| `YASSCore` | `Core` only: no `Engine`, no `UObject` | The rules: `GameSession`, the wave director, boss brain, scoring, chain, weapon, shield, vitals, pickups and pity timer, difficulty settings, Endless cycles, `MenuStack`, `SettingsService`, asset residency rules. The equivalent of the Unity `YASS.Game.Core` assembly. |
| `YASS` | `YASSCore`, `Engine`, `EnhancedInput`, `UMG`, `CommonUI`, `Niagara`, the EOS online plugin | Actors, components, data assets, the game mode, subsystems, the EOS services, and the C++ base classes the Blueprints extend. |
| `YASSTests` (editor only) | Both | Automation Specs: rules tests against `YASSCore`, and asset and map checks against `YASS`. |

- **C++ rules, Blueprint presentation.** Blueprints subclass the C++ actors and widgets to supply meshes, effects, sounds and layout; they hold no rules. A Blueprint that decides something the design specifies (a score, a timer, a damage value) is a bug.
- **Deviation to avoid repeating:** in the Unity version the per-hazard health and fire timers, the boss brain and the wave director ended up in the engine layer rather than `GameSession`, and had to be moved before co-op. Here they start in `YASSCore`.

### Testing
- Rules are tested with **Automation Specs** in `YASSTests`, named under `YASS.`, run headless from the command line (`UnrealEditor-Cmd.exe YASS.uproject -ExecCmds="Automation RunTests YASS." -TestExit="Automation Test Queue Empty" -unattended -nullrhi`), or from the Session Frontend in the editor. The filter is `YASS.` with the dot, because it is a substring match and plain `YASS` also runs engine tests; and a run's exit code is 0 even when tests fail, so the log is what says whether they passed. The project's `CLAUDE.md` has the full commands.
- Tests that need a world (spawning a level, a boss fight) run as functional tests in a test map. Those are named under `Project.Functional Tests.` by the engine, so the command line needs a second filter for them; record the exact working form here once it has been run. Tests never touch the player's own saved settings or progress: they use in-memory stores.

## Maps
`L_Title` (menus) and `L_Level`, the one map the game is played in. **A level is data, not a map**: all eight campaign levels and an Endless run play in `L_Level`, which reads its `ULevelDefinition` from the run in progress.

- **Content is soft-referenced and loaded when needed.** One map plays everything, so a hard reference would pull the whole game's content in with it. The eight backdrops, the six Endless skies and the eight boss models are held by **soft object pointers** and loaded asynchronously through the streamable manager: a campaign level holds its own backdrop and boss and nothing else, and an Endless run holds one sky, loading the next shortly before its dissolve and releasing the old one once it ends. The rule (what is resident when) is `AssetResidency` in `YASSCore`; a `ContentCache` performs it, one per owner.
- **Both maps are edited by hand** in the editor (and through Unreal MCP). Editor utilities may build **assets** (data assets, the sound set), never the maps.
- **What crosses a map change** lives in a game instance subsystem (`UYassFlowSubsystem`): the chosen difficulty and mode, the run in progress, and the settings service. A level opened directly in the editor falls back to a difficulty set on its own game mode, so `L_Level` can still be played on its own.
- **Which screen is showing** is `MenuStack` (in `YASSCore`): a stack, because Settings is reachable from both the Title and Pause and must return where it came from. It also decides when the game is paused, and the menu router applies that with the engine's pause, unpausing when the map is left so a paused level cannot freeze the next one. Music plays as a UI sound, so pausing does not silence it ([[Audio Direction]]).
- **Settings** are held by `SettingsService` over an `ISettingsStore`; the engine implementation is a `USaveGame` slot. Fullscreen goes through the engine's game user settings ([[UI Flow and Screens]]). Alt+Enter changes the window without telling those settings, so the game reads the window mode back and saves it, rather than trusting what it last set.

## Data
Tuning lives in **Data Assets** (`UPrimaryDataAsset` subclasses), edited in the Details panel: enemies, meteors, bosses, levels and their waves, pickups, the player, difficulty settings and the campaign order. They are the Unreal counterpart of the Unity version's ScriptableObjects, and they hold the same values. The C++ rules read plain structs copied out of them, so `YASSCore` never sees a `UObject`.

| Asset type | Unity counterpart | Location |
| ---------- | ----------------- | -------- |
| `ULevelDefinition` | `LevelDefinition` | `Content/YASS/Data/Levels/` |
| `UBossDefinition` | `BossDefinition` | `Content/YASS/Data/Bosses/` |
| `UEnemyDefinition` | enemy ScriptableObjects | `Content/YASS/Data/Enemies/` |
| `UMeteorDefinition` | meteor ScriptableObjects | `Content/YASS/Data/Meteors/` |
| `UPlayerDefinition` | `Player.asset` | `Content/YASS/Data/` |
| `UCampaignDefinition` | `Campaign.asset` | `Content/YASS/Data/DA_Campaign` |

## Online (EOS)
- **Sign-in is an Epic Account**, through the Epic account portal: the game never sees a password ([[Scoring]]). EOS Connect then gives the game the product user id that stats and leaderboards are kept under.
- **A returning player is signed in from the session the machine remembers** (EOS persistent auth), while they read the title. Signing out deletes that remembered session.
- **Scores are EOS stats feeding EOS leaderboards**: six stats and six leaderboards, one per mode and difficulty, ids fixed ([[Scoring]], [[EOS Setup]]).
- **The engine side of EOS:** the services are reached through the engine's EOS online plugin. Which of the engine's two online APIs carries it is chosen when the first integration is built; see [[Open Questions]].
- The local best runs shown to a player without an account or a network are kept in a `USaveGame` slot of their own.

## Performance targets
60 frames per second at 1080p on a mid-range Windows PC. _Provisional until there is a playable build to profile._

Back to [[00 GDD Home]]
