# Unity -> Meta Quest 3 / 3S build

The browser build in `10_vr/` already runs in the Quest browser. Use Unity when you want baked lighting, real
furniture assets and a standalone app for a client session. **These are setup notes, not a tested project** - Unity
was not available where this repository was built.

1. Unity 6 LTS (or 2022.3 LTS), 3D URP template, Android build support.
2. Packages: XR Plugin Management + OpenXR (enable the Meta Quest feature group), XR Interaction Toolkit (import the
   Starter Assets sample), glTFast (`com.unity.cloud.gltfast`) if importing the `.glb` directly.
3. Import `projects/<name>/09_visuals/blender/<name>.fbx` (after the Blender pass) or `10_vr/model.glb`.
   Scale 1 unit = 1 m; the model is already Y-up.
4. Add the "XR Origin (XR Rig)" prefab from the Starter Assets. Place it in the living room at floor level.
5. Select every object whose name contains `_floor__` or `_stairs__`: add a Mesh Collider and a `Teleportation Area`.
   Give walls Mesh Colliders so the ray does not pass through.
6. Group objects by the level prefix (`GF_`, `FF_`) under empty parents; add a simple UI button or controller
   binding that hides `*_ceiling__*` and upper levels for a dollhouse view.
7. Lighting: one directional light as sun, mark the building static, bake lightmaps (Progressive GPU), add reflection
   probes in main rooms. Target 72 fps on Quest: under about 300k triangles visible, few real-time lights.
8. Build Settings -> Android, texture compression ASTC, IL2CPP, ARM64. Build and Run to the headset (developer mode).
9. Test against `projects/<name>/10_vr/vr_test_checklist.md` and record the device and build number.
