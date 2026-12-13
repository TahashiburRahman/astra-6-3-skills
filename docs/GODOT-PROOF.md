# Beacon Return: playable Godot graybox

Beacon Return is a short, original 3D courier loop. Take the north gate to the amber relay, then bring its signal back to the mint dock. The east spur is a closed route; stepping off the platform loses the run. The [map graybox workflow](../skills/godot-map-graybox/SKILL.md) drove the route and checks; the [scene architecture workflow](../skills/godot-scene-architecture/SKILL.md) drove ownership and the replacement test.

## Play it

Open [project.godot](../examples/godot-graybox/project.godot) in Godot 4 and press **F6** on `session/session.tscn` or **F5** from anywhere. From this repository root, you can also run:

```sh
godot --path examples/godot-graybox
```

Use **WASD** or **arrow keys** to move and **R** to restart at any point. No jump button, add-ons, external assets, or downloads other than Godot. Tested with Godot 4.7.2; other Godot 4 versions were not checked.

## Route and dimensions

```text
NORTH (-Z)
   Amber relay + beacon, raised landing (y = 1 m)
                     |
             ramp over 4 m
                     |
       [shoulder] 2.2 m gate [shoulder]
                     |
             north or east? ---- east spur ---- CLOSED wall
                     |                       (backtrack; void at side)
        spawn / mint dock (locked until relay)
SOUTH (+Z)
```

The player decides between the marked north route and the east spur; at the spur wall, the safe choice is to backtrack rather than walk off the edge. The amber beacon is the main landmark. The dock is the return cue.

| Item | Model dimensions and assumptions |
| --- | --- |
| Units and actor | 1 unit = 1 m, Y up, north −Z. Feet at actor origin, 0.33 m collision radius, 1.60 m collider height, 4.0 m/s movement, no jump. The actor has no eye camera. |
| Clearance and seams | Main slab is 5 m wide. Gate is 2.20 m clear, leaving 1.54 m after capsule width. Adjacent slabs at z = 0 meet flush. Ramp runs from z = −4 to −8 and rises 1 m (14.0°); its flat landing starts at y = 1 m. |
| Camera and time | One elevated orthographic follow camera, 10 m above and 5 m south of actor feet on the route. No mode switching. Direct round trip is about 27 m, roughly 7 seconds of held movement before allowing for turns or exploring; this is an estimate, not a human playtime. |

## Ownership and replacements

```text
BeaconReturn (session)
├── DirectionalLight3D / Camera3D
├── HUD (CanvasLayer)
└── Run (replaced by R)
    ├── RelayRoute (geometry, spawn marker, relay and dock areas)
    └── Courier (CharacterBody3D)
        ├── Hull (capsule collider)
        └── Appearance (visual-only PackedScene)
```

| Owner | Data and lifetime |
| --- | --- |
| Session | Composes map and actor, injects the appearance, connects the two map signals, tracks landed relay/delivered/lost state, updates camera and HUD. On restart, disconnects the old map signals, removes the run from the tree and queues it for freeing before creating a new run. |
| Map | Owns primitive geometry, collision surfaces, spawn and trigger locations, and landmark visuals. Emits local events; it does not decide whether the run is won. |
| Actor | Owns motion and its capsule collision. The visual-only child has no physics or input. |
| HUD | Displays the text passed by the session; no game rules. Camera and HUD survive restart; run actors, trigger state, body motion and objective reset. |

The suite replaces the map with a scene variant whose geometry and markers are translated +20 m in X, and replaces the courier's appearance with an amber cylinder. The same capsule and full trigger-driven route still work. The map check proves that the session uses the new map's spawn and events; it does not establish compatibility with an arbitrary map layout.

## Engine evidence

Run from the repository root. The temporary data directory keeps Godot from relying on writable home-directory access in a sandbox.

```sh
proof_data="$(mktemp -d)"
XDG_DATA_HOME="$proof_data" godot --headless --path examples/godot-graybox --quit-after 120
XDG_DATA_HOME="$proof_data" godot --headless --path examples/godot-graybox \
  --physics-ticks-per-second 60 --fixed-fps 60 --script res://tests/route_test.gd
rm -rf -- "$proof_data"
```

On Linux, **Godot 4.7.2.stable.official.ed1daf0bf** booted the main scene and exited normally. The script independently instantiated that same scene, injected physical-key events instead of moving the actor directly, and reported **`Beacon Return: 21 passed, 0 failed`** on three consecutive runs.

| Check | What the engine exercised |
| --- | --- |
| Spawn and early dock | Grounded at the map spawn; dock trigger rejects delivery before collecting the relay. |
| Door and seams | Off-center approach stops at shoulder collision. Center approach crosses the floor joints and ramp base, gains height mid-ramp, and reaches the raised landing. Descent returns to level floor. |
| East dead end and loss | Eastward input hits the spur wall. Moving north off the spur falls past the failure threshold. |
| Objective and return | Collision-area entry at the relay arms return and hides beacon; physical dock entry wins. |
| Repeated restart and swaps | R frees the old run and restores the actor and objective after both win and loss. The shifted map and replacement visual complete another round trip. |
| Camera sight lines | The camera frustum and occlusion rays clear the center of the dock from spawn and the beacon from the approach. The camera follows the actor without a mode change. |

**Not verified:** rendered appearance, text/landmark legibility to a person, interactive human play, platform exports, physical devices, touch/controller input or performance. No AI agents or navigation meshes were needed or tested.
