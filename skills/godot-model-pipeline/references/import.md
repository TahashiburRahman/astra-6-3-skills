# Model and import checklist

- Use a meter-based kit unless the project has another deliberate convention. Document axis orientation: Godot's [3D importer](https://docs.godotengine.org/en/4.0/tutorials/assets_pipeline/importing_scenes.html) describes +Z as the front of oriented assets; a project controller can use a different forward convention. Align the visual import under a stable root.
- Set modular anchors consistently (e.g. floor corner) and define exact extents for seams and rotation. Put grounded actors at their feet. Keep Body/Collision separate from Visuals and sockets.
- Validate material slots, normals and UVs with the intended light and camera. Choose a target-specific budget rather than inventing a universal triangle count.
- Planned proof: grid snap/reimport preserves scene instances; another model can be swapped without changing gameplay bounds or forward direction; silhouettes remain distinct at the actual view scale.
