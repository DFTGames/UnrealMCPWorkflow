---
tags:
  - gdd
  - production
status: review
updated: 2026-12-13
---

# Scope and Milestones

## Scope
**In:** single-player campaign (8 levels, 8 bosses), Endless mode, 3 difficulties, pickups (health, extra life, weapon upgrades, shield), EOS sign-in and online leaderboards, a Windows build. Every gameplay model made in Blender; UI art, backdrops, music and sound effects reused from the Unity version.

**Out (for now):** online co-op (architecture prepared for Photon Fusion 3 for Unreal), local co-op, touch controls, mobile and web builds, monetisation.

## Milestones
The Unity version reached the equivalent of M1 to M7 (its leaderboards with Unity Gaming Services rather than EOS); U0 is new to this version. This version starts again from the beginning, in the same order, so each tutorial step builds on a game that already plays.

| Milestone | Goal | Status |
| --------- | ---- | ------ |
| U0: Project setup | UE 5.9 project, the `YASS`, `YASSCore` and `YASSTests` modules, `L_Title` and `L_Level`, Enhanced Input, the camera and gameplay plane, the `Sources/` folder and its export settings | In progress: project, modules, targets, config, `Sources/` and the first spec done; FBX export settings found on the player ship; maps, camera and input assets to do |
| Prototype | Ship movement and twin-stick or mouse firing, Dart and Weaver, splitting and solid meteors, pickups, HUD and game over; the player ship, Dart, Weaver and meteor models; engine exhaust | Not started |
| M1: Level 1 slice | Wave system, Level 1 waves, Hive Carrier (model included), level-clear flow | Not started |
| M2: Game flow | Title, difficulty select, pause, settings, credits, game over and sector clear screens, in CommonUI with the reused UI art | Not started |
| M3: Game feel | Visual effects, sound effects, music, sound classes and mix | Not started |
| M4: Campaign skeleton | Level-to-level progression, carried run state, saved progress, campaign ending, Endless unlock rule | Not started |
| M5: Content | The remaining six enemies, levels 2 to 8 and their bosses, with their models | Not started |
| M6: Endless | Cycles of drawn waves and random bosses, escalating per cycle, the Endless skies | Not started |
| M7: EOS | Epic Account sign-in, stats and the six leaderboards, local best runs, the account screens ([[EOS Setup]]) | Not started |

Back to [[00 GDD Home]]
