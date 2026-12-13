---
tags:
  - gdd
  - audio
status: approved
updated: 2026-12-13
---

# Audio Direction

Sound effects were a highlighted feature of the original ("a beautiful set of SFX"), so audio feedback is a priority. New audio is AI generated.

## Music
- Style: driving electronic (synthwave or darksynth).
- Tracks: one per level (8), a boss theme, a menu theme and a game-over sting.
- Adaptive: each level track has intensity layers that build as waves escalate and when the boss arrives.

## First music set (Google Lyria 3 Clip, looping clips)
Menu theme, Level 1 track, boss theme. Tracks crossfade on map and boss transitions. Adaptive intensity layers come later.

**Reused from the Unity version:** the three 30-second clips (menu theme, Level 1 track, boss theme), imported from its `Assets/_Game/Audio/Music/` into `Content/YASS/Audio/Music/` and looped. The title plays the menu theme; a level starts on its own track and crossfades to the boss theme when the boss warning sounds, over 1.5 seconds with both tracks briefly audible rather than one cutting to the other. Music plays as a **UI sound**, so pausing the game does not silence it. Lyria does not generate seamless loops, so the clips were asked for a steady piece with no fade at either end; a true seamless loop needs editing the clip, which is not done yet.

## Sound effects (ElevenLabs Sound Effects V2)
| Event | Description | Status |
| ----- | ----------- | ------ |
| Player shot | Short punchy laser blip | Done |
| Enemy shot | Lower, softer energy pulse | Done |
| Small explosion | Enemy destroyed | Done |
| Large explosion | Big meteor or large enemy destroyed | Done |
| Meteor break | Rock cracking and splitting | Done |
| Player hit | Metallic impact with alarm edge | Done |
| Shield hit | Energy ripple | Done |
| Life lost | Heavy explosion with a descending tone | Done |
| Pickup | Bright chime | Done |
| Weapon upgrade | Rising power-up sweep | Done |
| Boss warning | Siren | Done |
| Boss explosion | Long multi-stage explosion | Done |
| UI move / UI confirm | Soft clicks | Done |
| Game over | Short sombre sting | Done |
| Sector clear | Short triumphant fanfare | Done |

## Mixing
Two **sound classes**, **Music** and **SFX**, under a Master class; the Settings screen controls their volumes through a sound class mix that is pushed when the game starts and adjusted whenever a slider moves. The slider's value is applied directly as the class's linear volume: half the slider is about -6 dB, and zero is silence rather than a quiet hum. (The Unity version had to convert to decibels because its mixer took them; a sound class mix takes the linear value.)

The saved volumes are in force from the moment the game opens, not from the moment the player visits the Settings screen: the game instance applies them on start-up, before the title's music begins.

Repeated sounds are limited by **sound concurrency** settings, per sound: shots 60 ms apart, explosions 40 ms, player and shield hits 100 ms, with a small repeating pitch variation so a stream of shots is not one flat note. Twelve effect voices play at once. When they are all busy, the voice given up is never a long one such as the four-second boss explosion, which must survive the shots fired over it: it gets a higher priority, or a concurrency group of its own.

**Reused from the Unity version:** every sound effect in the table above, imported from its `Assets/_Game/Audio/SFX/` into `Content/YASS/Audio/SFX/`, one file per entry, named after it. A data asset (`DA_SoundSet`) maps each game event to its sound, so replacing a sound means importing the file and pointing that row at it.

Back to [[00 GDD Home]]
