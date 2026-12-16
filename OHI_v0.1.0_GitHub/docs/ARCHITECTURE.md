# Architecture / Arkkitehtuuri

## Modular design — separation of concerns

OHI uses a small modular Python package, a state machine for movement, and composition for the application. This is intentionally not an entity-component system or a large framework: there is only one scene and one player. The goal is to preserve behaviour and introduce new modules only when features require them.

```text
OHI/
├── main.py                  # optional launcher
├── ohi/
│   ├── __main__.py          # python -m ohi
│   ├── config.py            # paths and camp geometry
│   ├── movement.py          # pure walking logic
│   ├── player.py            # sitting / standing
│   ├── game.py              # input and main loop
│   ├── rendering.py         # scene and sprite rendering
│   └── audio.py             # campfire audio
├── assets/
│   ├── characters/ohi/      # unchanged sprites
│   ├── scenes/camp/         # unchanged background and flame
│   └── audio/camp/          # unchanged crackles
├── tests/                   # unittest and regression fixtures
├── docs/                    # documentation and preview
└── .github/workflows/       # automatic tests
```

## Data flow

`game.py` reads directional input and elapsed time, calls `Ohi.update(direction, dt)`, then passes the current player state to the renderer. The player and walking state machine use no Pygame APIs. Audio is independent of the character's movement. Neither renderer nor audio changes the player's state.

## Why anchor the supporting foot?

The approved movement is deliberately discrete: while a sprite is displayed, the horizontal position is constant. At a transition, the position advances by the difference in the two measured foot coordinates. Example from version 14: `left_contact → left_support` uses coordinates 139 and 94, so the player moves 45 logical pixels. A foot at x=500+139=639 remains at x=545+94=639. Mirroring applies the sign of direction. The two added lift poses preserve the original cycle distance and timing. Do not interpolate the horizontal position between images: this would reintroduce sliding. The original source's nominal speed is 170 logical pixels/second.

`Walker` has idle, prep, loop and edge states. `Ohi` adds sitting/standing and delegates walking to `Walker`. Sitting, moving, stopping, turning and edge return remain as in version 14.

## Next scene

New scene artwork should be added under `assets/scenes/<scene-id>/`. When a second scene exists, extract scene-specific coordinates into scene data and add a world/transition module to select scenes. Do not change the accepted character assets or movement just to add a background. Scene transitions are not implemented yet; the current head-out condition is only a boundary stop.

## Regression strategy

`tests/fixtures/v14_trace.json` is captured from the original version 14 implementation, prior to restructuring. It stores both inputs and observed outputs. Asset SHA-256 values were captured from the original ZIP. The regression test compares position, pose, direction, timing, edge and sitting state at each update. Asset tests intentionally fail if a baseline file is replaced; legitimate replacements require a reviewed baseline update. Headless rendering checks resource loading and rendering, not subjective visual quality.
