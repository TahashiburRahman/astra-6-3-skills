## Same controller, another map
Prompt: "Organize a fictional Godot platformer so a second area doesn't require editing the player."
Expected: Compose a second map scene through a consistent spawn/exit contract and keep input in the actor.

## Loading UI was attached to the wrong owner
Prompt: "The fictional HUD disappears after replacing a map."
Expected: Assign HUD ownership to session, not map, and plan replacement/removal checks without claiming a run.
