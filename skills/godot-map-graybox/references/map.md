# Graybox checklist

- Start with a sketch labelled **player radius, intended clear width, eye height, route time, goal and alternate route**.
- Plan primitive collision to match the visible playable bounds. Use consistent masks and sample contact at seams and steps. For agents, make [baked navigation geometry and agent margins](https://docs.godotengine.org/en/stable/tutorials/navigation/navigation_using_navigationmeshes.html) explicit.
- At each junction list what should be readable in the main camera and any alternate view. A landmark should be recognized, not merely unobstructed.
- Proof order when testing is approved: spawn and return; traversal on actual collider; AI path; controls/camera under repeated switching or cornering; device performance separately from editor playback.
