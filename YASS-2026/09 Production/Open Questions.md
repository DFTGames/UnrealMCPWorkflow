---
tags:
  - gdd
  - production
status: draft
updated: 2026-12-13
---

# Open Questions

%% Undecided design questions. Once answered, move the decision into the relevant page, log it in the Changelog, and delete the question here. Questions that only concerned the Unity build (the Android identifier and rotation, the iOS pause, itch.io tokens and pop-ups, two accounts, name moderation, prefab references), the answered boss-contact question and the finished sound effects list were dropped on 2026-12-13 and are still in the Unity vault. %%

## Unreal version
- **Q:** Which of the engine's online APIs carries EOS ([[Technical Design#Online (EOS)]])?
  - [ ] Online Subsystem EOS (the older, widely documented interface)
  - [ ] Online Services EOS (the newer interface)
  - [ ] Epic's EOS SDK directly, behind our own interfaces
  - [ ] Other:
- **Q:** How are the models lit?
  - [ ] Lit, with one key and one rim light shared by the playfield (the current draft, [[Art Direction]])
  - [ ] Cel shaded, with a toon post-process or toon materials
  - [ ] Unlit flat colours and emissive panels, closest to the sprites
  - [ ] Other:
- **Q:** Should ships also bank (roll further about their length) when they move up and down? Every ship already has a fixed 30 degree display roll towards the camera ([[Art Direction#Visual style]]); this would add a moving roll on top of it. The 2010 original and the Unity version had nothing like it.
  - [ ] No: the fixed display roll and the tilt from aiming are the only rotations ([[Controls]])
  - [ ] Yes, a small cosmetic roll on top of the display roll that never touches the collision shape
  - [ ] Other:
- **Q:** Where is the Windows build distributed?
  - [ ] Nowhere: it is a tutorial project, built but not published
  - [ ] Epic Games Store
  - [ ] Steam
  - [ ] itch.io, as a download
  - [ ] Other:
- **Q:** Is a web build wanted once UE's web platform leaves experimental?
  - [ ] No, Windows only
  - [ ] Yes, revisit then
  - [ ] Other:

## Design
- **Q:** Health pickup: is the provisional 25 health right?
  - [ ] Keep 25
  - [ ] Other value:
- **Q:** Co-op (future): chain, pity timer and score are shared by all players, and the level-clear bonus is awarded once per surviving player. Shared or per player?
  - [ ] Shared, as now
  - [ ] Per player
  - [ ] Other:
- **Q:** The music clips are 30-second pieces that do not loop seamlessly. How are they looped?
  - [ ] Edit each into a true loop
  - [ ] Crossfade a track with itself
  - [ ] Other:
- **Q:** Every level uses the Level 1 music. Eight per-level themes, or fewer?
  - [ ] Eight per-level themes
  - [ ] A smaller set shared between settings
  - [ ] Other:
- **Q:** Is the provisional firing arc right: 35 degrees either way, with the ship's tilt showing that same angle?
  - [ ] Confirm 35 degrees
  - [ ] Other angle:
- **Q:** The level 5 spread fans +/-20 degrees around the aim, so it reaches up to 55 degrees. Allowed?
  - [ ] Yes, the spread may fan outside the arc
  - [ ] No, clamp the whole spread into the arc
  - [ ] Other:
- **Q:** Are the provisional prototype values (player speed and shots, enemy, boss and meteor health, speed and damage) right after playtesting?
  - [ ] Confirm them
  - [ ] Retune:
- **Q:** Are the provisional rules right: rammed meteors do not split; an invulnerable ship passes through enemies; shield-absorbed hits keep the no-damage boss bonus; unshielded ramming destroys non-boss enemies; meteors count as kills for the chain and kill count?
  - [ ] Confirm all of them
  - [ ] Change some:
- **Q:** The Frigate can be destroyed by ramming its shielded nose, for full points. Should its front shield turn away a ram as it turns away shots?
  - [ ] No, ramming destroys it as it destroys any non-boss enemy
  - [ ] Yes: the player is hurt and the Frigate is left intact
  - [ ] Other:
- **Q:** A mine shot down scores 50, extends the chain and adds to the kill count, though [[Scoring]] defines a kill as "any destroyed enemy or meteor". Is a mine a kill?
  - [ ] Yes, it counts as a kill
  - [ ] It scores but is not a kill (no chain, no kill count)
  - [ ] Other:
- **Q:** A Gunship or Sniper that is never killed holds its station into later waves and the boss fight. Should station-holding enemies leave?
  - [ ] No, they stay until killed
  - [ ] Yes, after a set time on station
  - [ ] Other:
- **Q:** The Dreadnought's turrets are a volley from three fixed muzzles, not separate destructible parts as [[Levels]] describes. Which?
  - [ ] Build destructible turrets (each its own part of the model)
  - [ ] Reword the design to the volley
  - [ ] Other:
- **Q:** Boss health runs 200 to 700 across the campaign, and the wave scripts get longer rather than faster. Is the curve right in playtesting?
  - [ ] Keep it
  - [ ] Retune:
- **Q:** Endless has no grace period at a cycle boundary: the dead boss's bullets can still take a life as the next cycle starts. Deliberate?
  - [ ] Yes, keep it
  - [ ] Make the boundary safe, as the campaign's is
  - [ ] Other:
- **Q:** By cycle 7 Endless draws from every level, and the speed and count multipliers cap at cycle 11. Does a long run need another source of escalation?
  - [ ] No, the score multiplier is enough
  - [ ] Yes:
- **Q:** Gameplay colour palette: the menus have one ([[Art Direction]]). Should the models' materials be bound to it too?
  - [ ] Yes, bind the models to the palette
  - [ ] No, keep the colours taken from the sprites
  - [ ] Other:

Back to [[00 GDD Home]]
