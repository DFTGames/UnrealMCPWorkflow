---
tags:
  - gdd
  - gameplay
status: review
updated: 2026-12-13
---

# Controls

%% Must stay in sync with the project's Enhanced Input assets: the Input Actions and the two Input Mapping Contexts under Content/YASS/Input. %%

## Schemes
- **Gamepad:** twin-stick. Left stick moves; the right stick aims and fires automatically when deflected beyond a **30% dead zone**. The **right trigger** fires straight forward (to the right) for players who prefer not to aim.
- **Mouse and keyboard:** WASD or arrow keys move, the mouse aims, the left mouse button fires. The aim is the direction from the ship to the point where the cursor meets the gameplay plane ([[Technical Design]]), so it is right however the perspective camera sees the ship.

Touch is not supported: this version targets Windows only. The Unity version's floating virtual sticks are described in its own GDD.

## Input mapping
| Action | Keyboard and mouse | Gamepad |
| ------ | ------------------ | ------- |
| Move | WASD / arrow keys | Left stick |
| Aim | Mouse position | Right stick |
| Fire (aimed) | Left mouse button | Right stick beyond 30% dead zone |
| Fire (forward) | | Right trigger |
| Pause | Esc | Start / Menu |
| Confirm (menus) | Enter | A / Cross (south button) |
| Back (menus) | Esc | B / Circle (east button) |

Menu screens are driven by their buttons rather than by a dedicated key: on Game Over, Retry is selected when the panel opens, so Confirm retries. Esc in a level with nothing open opens the pause menu.

**There is no on-screen pause button.** Esc and the gamepad's Start button are the pause, and a button in the corner would be permanent clutter on the screen the player is trying to read.

**Losing focus pauses a level**: alt-tabbing or switching to another window means the player has stopped playing, and a ship that dies while they are away is not a fair death. Coming back does not unpause; the pause menu is theirs to leave when they are ready. Never in the editor's Play In Editor session, where focus belongs to the editor's own panels in turn.

If the right stick is deflected while the trigger is held, the shot follows the stick.

## Firing arc and aim tilt
This is a side-scroller, so the ship fires **within a forward arc of 35 degrees either way**, never behind itself (free 360-degree aiming belongs to top-down games).
- **Shots travel along the ship's nose:** the aim is clamped into the arc, and the ship's visible tilt is that same angle, so what the ship points at is what it hits.
- **Aiming outside the arc** clamps to its edge; aiming behind is mirrored onto the forward half (up-and-back fires up-and-forward, straight back fires straight ahead).
- The tilt is a rotation **within the gameplay plane** (about the depth axis), applied on top of the ship's fixed display roll ([[Art Direction#Visual style]]): the roll is about the mesh's own length, on the mesh, and the tilt turns the whole ship within the plane, so the nose still points where the shots go. The visuals (the ship's mesh and its engine exhaust) ease into the tilt and back to level when firing stops. The collision shape never rotates.
- The level 5 spread fans +/-20 degrees around that direction, so its outer shots can sit outside the arc. _Provisional._

## Feel and responsiveness
_To be tuned in playtesting._

Back to [[00 GDD Home]]
