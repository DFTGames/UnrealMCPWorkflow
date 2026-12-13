---
tags:
  - gdd
  - art
status: draft
updated: 2026-12-13
---

# Art Direction

%% Put reference images in _Attachments. The Unity version's sprites, under D:\git\Tutorials\UnityMCPWorkflow\Assets\_Game\Sprites, are the reference for every model. %%

## Visual style
**Stylised 3D in a 2.5D view.** Every ship, boss, meteor, mine and pickup is a **3D model**, built in Blender from the Unity version's sprite of the same thing, so the two versions read as the same game: the same silhouette, the same colour regions, the same proportions. The model adds what a sprite could only paint, volume and light, and it modernises the 2010 look rather than copying its pre-rendered 3D sprites.
- **Hard-surface, mid-poly, flat colour regions** taken from the sprite, with **emissive panels** for the glows the sprites painted in (cockpits, vents, a boss's core). No hand-painted textures are needed; a model's colours are its materials.
- **Silhouette first.** The camera sees every model from the side, at one fixed angle ([[Technical Design#Camera]]), so a model is judged by how it reads from there; what faces away from the camera matters only as far as the display roll, the tilt and the narrow perspective reveal it.
- **Display roll: every ship is shown rolled 30 degrees about its length, top turned towards the camera.** Seen exactly side-on, a ship's wings are edge-on and it reads as a thin line; rolled, it shows its wings and canopy as the Unity sprites did, which were drawn from slightly above. The roll is presentation only: it is set on the actor's mesh, never built into the model (models are made level, [[Asset List#Blender sources]]), and the collision shape and the 2D rules never see it. The mesh's sockets roll with it, so the exhaust and the muzzle stay on the rolled model. One angle for every ship and boss, so they all read as seen from the same place. Meteors, mines and pickups are not rolled: they have no level to roll from. _Provisional: the angle is tuned on the first playable build._
- **Lit, but simply:** one key light and a rim light shared by the whole playfield, set once in `L_Level`. A level's mood comes from its backdrop and from tinting those two lights, not from per-level lighting rigs. _Provisional until the first models are in._
- **The UI artwork and the backdrops are reused** from the Unity version as they are ([[Asset List]]).

## Engines
- Every ship (player and enemies) has its engine exhaust as a **Niagara effect**, never modelled into the ship. A model has no flames or glow at its nozzles; it has `Exhaust` sockets (numbered when there are several) where the effect attaches ([[Asset List#Blender sources]]).
- Exhaust simulates in the ship's **local space**, so the flame stays attached to the ship without trailing artefacts.
- The player's exhaust is **dynamic**: idle at rest and stronger (more, faster, larger particles) the faster the ship is actually moving, easing smoothly between the two. A ship pushed against a screen edge is not moving, so its engine idles. Enemy exhaust holds a steady level.
- Exhaust draws behind every gameplay object, so it never covers bullets ([[#Rendering conventions]]).
- The player's exhaust tilts with the ship's aim tilt ([[Controls]]); because it is in local space, a fast aim change swings the whole plume rather than letting it trail. Revisit in playtesting if it reads badly.
- Colours: player orange-yellow; Dart orange-red; Weaver pink-violet.

## Carried over from the original
- Painted nebula backgrounds in magenta, purple and orange, with suns and star fields.
- Orange tracer bullets and big fiery explosions.
- Per-player HUD: heart lives, health bar, kill count, player name (the Epic display name when signed in, nothing otherwise).

## Level settings
Each of the 8 levels has its own backdrop and palette; see [[Levels]]. The backdrop belongs to the level's
data, not to a map, so changing a level's sky means changing its definition.

## Endless skies
An Endless run does not wear the campaign's backdrops. Those are landmarks, painted to tell one level from
another, and cutting between them every cycle announced that the mode is a loop and broke the run's continuity.

A run drifts instead through a **ring of six skies of its own**, each held for a while and then dissolved into
the next, the last leading back to the first. The ring runs on its own slow clock, deliberately unrelated to
the waves, the cycles and the boss, so the change never lines up with anything the player is watching.

The art is authored for blending, which is a requirement of the transition rather than a separate style choice:
soft and hazy, dark, **no focal point or landmark**, and matched to its neighbours in composition and value so
that only the hue really changes. Their brightness is normalised to one value, or the run would visibly pulse
as it drifts. A dissolve of zero seconds is rejected in code: the sky may never cut again.

## Production
- **3D models: made in Blender** by Claude, through the Blender MCP server, from the Unity sprites as reference. Every model's source `.blend` file is kept in the repository's `Sources/` folder, and the exported file the engine imports sits beside it ([[Asset List]]).
- **Reused from the Unity version:** the UI artwork (panels, buttons, slider parts, checkmarks, the logo, the title backdrop), the eight level backdrops and the six Endless skies, and the game icon. They are imported unchanged; where each came from is recorded in the Unity version's Asset List.
- **Procedural, as before:** bullets, the shield bubble, the beams, the starfield and the UI fills, made as materials and Niagara effects rather than art.
- See [[Asset List]] for every asset and its source.

## Screen and orientation
- **Landscape**, designed at a **16:9** reference.
- The playfield has a **fixed visible height**; the horizontal view widens or narrows with the aspect ratio (supported from 4:3 to 21:9).
- The HUD keeps inside the visible area at every supported aspect ratio, scaled by the UI's DPI rule rather than by the window's pixel size.

## Visual effects
Small and large explosions; a multi-stage explosion for boss deaths; a white hit flash on damaged enemies; muzzle flashes; a sparkle when collecting a pickup; a ripple when the shield absorbs a hit; screen shake when the player is hit and when a boss dies (can be turned off in Settings). All effects are **pooled Niagara systems**.

The Unity version's tuning carries over as the starting point. Explosions burst from a point with a wide spread of particle speeds, which reads as a blast; only the shield ripple emits from a ring, tracing the bubble's edge. The boss goes out in four bursts over about 0.6 seconds, whose particles burn out by around 2.4 seconds. Explosions use the player's orange-yellow, sparkles gold, the ripple the accent magenta. Effects draw in front of the player ship and its shield: an explosion on the ship, or a ripple on its bubble, must not be hidden behind it.

**Hit flash:** damaged things flash for 80 ms, fading linearly. The flash is a material parameter (`HitFlash`) that brightens the model's own colours (about 2.4x) rather than tinting them white, so pale models still visibly flash. It is applied to the hull only, never to a boss's core or the player's shield bubble, whose colours mean something.

**Screen shake** is a pool of "trauma" that events add to and time drains (about 0.6 s from full), squared into the displacement so a shake tails off softly and several hits build rather than restarting: a hit adds 0.45, losing a life 0.7, a boss dying 1.0, up to 0.45 units on each axis of the gameplay plane (so about 0.64 diagonally). It moves the camera within its own plane only, never towards or away from the playfield.

## Rendering conventions
- **Everything that plays sits on the gameplay plane, at depth zero.** No layer is pushed towards the camera: under perspective any depth offset moves a model on screen away from where its collision shape is (a ship 1 unit in front of the plane, near the edge of the view, would be drawn about 0.4 units off its hitbox).
- **Opaque models** (ships, bosses, meteors, mines, pickups) are drawn with the depth buffer. Two of them only overlap when they touch, which is a collision the rules resolve at once, so their brief interpenetration is accepted rather than sorted.
- **Translucent and additive materials** (shots, beams, the shield, effects) are drawn **without depth testing**, so a hull's thickness can never hide them, and are ordered among themselves by translucency sort priority, in the Unity version's order: player shots, then enemy shots, then beams, then the shield, then effects. Exhaust is the exception: it is at depth zero like everything else but keeps its depth test, so the ship's own hull covers it where they overlap, and it has the lowest sort priority, so it never covers a bullet.
- **A beam has a band to itself, and that is not fussiness.** Its three layers are additive, so their order among themselves genuinely does not matter: addition is commutative. That argument stops at the edge of the additive set. An enemy shot is translucent rather than additive, and two translucent surfaces at the same priority and depth can swap from frame to frame, so a bullet crossing a beam would punch a hole through it on some frames and not others.
- **Backdrops are unlit**, on planes far behind the gameplay plane and scaled to cover the view at their depth; any darkening is baked into the texture. The Endless dissolve is one material blending two textures, never two overlapping planes.
- **Boss models are loaded per fight.** Only one boss is ever in play, so each boss's model and materials are soft-referenced and loaded while that boss is being fought ([[Technical Design#Maps]]).

## Colour palette
The menu palette, taken from the nebula backdrops (magenta and purple) and the player's orange-yellow ship. _Provisional: gameplay models are not yet bound to it._

| Role | Hex | Used for |
| ---- | --- | -------- |
| Background | `#120A1E` | Menu backdrop |
| Panel | `#1E1033` (95% alpha) | Screens drawn over the game |
| Text | `#F2E9FF` | Body text and button labels |
| Accent | `#FF4FC3` | Logo, headings, slider fills, pressed buttons, and the title's sign-in button, which is the one place it is used as a button's own background: it has to be the brightest thing on the screen. Red was considered and rejected, because nothing else in this palette is red and it would read as something being wrong rather than as an invitation |
| Secondary | `#FFB13B` | Highlights that must not read as "danger": slider handles, checkmarks, Sector Clear |
| Button | `#2A1A47` | Button background |
| Button hover / selected | `#46246E` / `#5B2E8C` | Mouse-over and keyboard or gamepad selection |
| Button disabled | `#241A33` (50% alpha) | Locked entries such as Endless |

Back to [[00 GDD Home]]
