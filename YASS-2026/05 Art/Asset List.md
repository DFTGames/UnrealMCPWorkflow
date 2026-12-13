---
tags:
  - gdd
  - art
status: draft
updated: 2026-12-13
---

# Asset List

%% Every art asset the game needs. Engine assets live under Content/YASS; Blender sources under Sources/Blender. "Reference" is the Unity version's file the model is built from, under D:\git\Tutorials\UnityMCPWorkflow\Assets\_Game. %%

## 3D models (made in Blender)
| Asset | Reference (Unity) | Engine location | Status |
| ----- | ----------------- | --------------- | ------ |
| Player ship | `Sprites/Ships/PlayerShip.png` | `Meshes/Ships/SM_PlayerShip` | First pass imported |
| Dart, Weaver, Swarm drone, Gunship, Diver, Mine Layer, Frigate, Sniper | `Sprites/Ships/<Name>.png` | `Meshes/Ships/SM_<Name>` | Not started |
| Hive Carrier, Rock Crusher, Sunforge, Frost Lancer, Dreadnought, Tempest, Singularity Engine, The Overmind | `Resources/Bosses/<Name>.png`; the Hive Carrier's core also `Sprites/Bosses/HiveCarrierCore.png` | `Meshes/Bosses/SM_<Name>` (loaded per fight) | Not started |
| Splitting meteor (all sizes, scaled per size by the meteor data) | `Sprites/Hazards/MeteorSplitting.png` | `Meshes/Hazards/SM_MeteorSplitting` | Not started |
| Solid meteor | `Sprites/Hazards/MeteorSolid.png` | `Meshes/Hazards/SM_MeteorSolid` | Not started |
| Proximity mine | `Sprites/Hazards/Mine.png` | `Meshes/Hazards/SM_Mine` | Not started |
| Health, weapon, shield, extra-life pickups | `Sprites/Pickups/Pickup<Name>.png` | `Meshes/Pickups/SM_Pickup<Name>` | Not started |

**Every boss's core is its own mesh part with its own material**, so it can glow, open and close, and be left out of the hit flash ([[Art Direction#Visual effects]]); its position is where the art puts it, and that is where the weak point is ([[Hive Carrier]]).

## Reused from the Unity version
Imported unchanged (the icon apart, which is converted), from `D:\git\Tutorials\UnityMCPWorkflow\Assets\_Game`.

| Asset | Unity location | Engine location |
| ----- | -------------- | --------------- |
| Level backdrops (8), 2048x1152, unlit, darkening baked in | `Resources/Backgrounds/` | `Textures/Backgrounds/` (loaded per level) |
| Endless skies (6) | `Resources/Skies/` | `Textures/Skies/` (loaded as the ring turns) |
| UI artwork: panel, button, field, toggle, checkmark, slider back, fill and handle, star dot | `Sprites/UI/UI*.png`, `StarDot.png` | `UI/Textures/` |
| Logo (1252x424, the wordmark and tagline as one lockup) | `Sprites/UI/Logo.png` | `UI/Textures/` |
| Title backdrop | `Sprites/UI/TitleBackdrop.png` | `UI/Textures/` |
| Game icon | `Icons/Icon_256.png` and the smaller sizes, combined into one multi-size `.ico` | The project's Windows icon (`Build/Windows/Application.ico`) |
| Music and sound effects | `Audio/Music/`, `Audio/SFX/` | `Audio/Music/`, `Audio/SFX/` ([[Audio Direction]]) |

## Procedural (materials and Niagara)
| Asset | Engine location | Status |
| ----- | --------------- | ------ |
| Engine exhaust | `VFX/NS_EngineExhaust` (one system, parameters per ship) | Not started |
| Player and enemy shots | `Materials/` and `VFX/` | Not started |
| Shield bubble | `Materials/M_ShieldBubble` | Not started |
| Beams and warning lines (Sniper and three bosses): a white hot shaft, a wide soft glow and a flare over the muzzle, all additive | `Materials/M_Beam` | Not started |
| Starfield | `VFX/NS_Starfield` | Not started |
| Explosions, muzzle flash, pickup sparkle, shield ripple, boss explosion | `VFX/` | Not started |

All engine paths are under `Content/YASS/`.

## Blender sources
- **Every model's source lives in `Sources/Blender/`**, in the folder matching its engine location (`Sources/Blender/Ships/PlayerShip.blend` for `Meshes/Ships/SM_PlayerShip`), with the exported FBX beside it. The `.blend` is the master copy: a model is changed there and exported again, never edited in the engine.
- **Modelled at game size in metres** (one unit, [[Technical Design#Units and axes]]), so the world sizes below are the sizes in Blender, and the import needs no scaling.
- **Facing:** a ship's nose points along the screen direction it flies: the player's to screen right (+X in the engine), every enemy's and boss's to screen left. The pivot is the centre of its collision shape on the gameplay plane.
- **Made level:** a ship is modelled wings level, top up. Its display roll towards the camera is applied by the actor, not built into the model ([[Art Direction#Visual style]]); preview it in Blender by looking from about 30 degrees above the side.
- **Names** are PascalCase without spaces or articles: `SM_RockCrusher`, `SM_Overmind`, `RockCrusher.blend`.
- **Pivot:** Blender's world origin is the model's pivot, so the centre of its collision shape is built there.
- **Sockets** are empties in the model's collection, named with the `SOCKET_` prefix; the export parents them to the mesh, and the FBX import turns them into mesh sockets named without the prefix: `SOCKET_Exhaust`, `SOCKET_Muzzle`, and on bosses `SOCKET_Bay` for launches. Socket names are unique per mesh (and Blender's object names are unique anyway), so a model with several of one kind numbers them, `SOCKET_Exhaust_01`, `SOCKET_Exhaust_02`, and the code finds them by prefix.
- **Materials** are flat colours and emissive panels, named `M_<Model>_<Part>`; the engine side uses one shared master material with instances, so the hit flash parameter exists on every hull.
- The export settings and anything else a model's import needs are written in `Sources/README.md`, so a model exported later imports the same way.

## Target world sizes
Each model keeps the size its sprite had on the 10-unit-tall playfield, measured across its length:

| Model | World size (units) |
| ----- | ------------------ |
| Player ship | 1.1 wide |
| Dart | 0.85 wide |
| Weaver | 0.75 wide |
| Swarm drone | 0.6 wide |
| Gunship | 1.7 wide |
| Diver | 0.95 wide |
| Mine Layer | 1.1 wide |
| Frigate | 2.0 wide |
| Sniper | 1.0 wide |
| Proximity mine | 0.45 across |
| Bosses | 3.6 to 5.2 wide, growing with the level |
| Meteors | 1.0 across at scale 1 (scaled per size by the meteor data) |
| Pickups | 0.55 across |
| Backdrop | 23.5 x 13.2 at the gameplay plane (covers 4:3 to 21:9), scaled up in proportion to its distance behind it |

Back to [[00 GDD Home]]
