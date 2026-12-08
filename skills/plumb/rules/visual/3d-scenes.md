# Visual effects, imagery and 3D: 3D scenes
Treat a 3D scene as one lit world with a restrained camera.

- **VIS-28** `should` `practice` Keep one renderer and one scene for the whole page, and move camera, light and fog between authored chapter poses.
  values: One WebGL context; per-chapter camera pose, light and fog values interpolated by scroll progress; variants such as seasons as blended parameter sets on the same assets. At each camera stop check for three depth planes, one dominant focus, a clear zone for copy and a fallback poster that matches the live frame.
  why: One scene with several framings is cheaper than several scenes and keeps spatial continuity.
  check: Count WebGLRenderer instances or canvas contexts: more than one for the same world fails.
- **VIS-29** `should` `practice` Build a hero 3D object from real geometry with a physically based material, one key light plus ambient, and only slight motion.
  values: Perspective camera; directional plus ambient or environment light; slow rotation and float. Metals: metalness 1, colour in the specular tint, finish set by roughness, lit by a dark studio HDR environment. fov = 2*atan(sensorHeight / (2*focalLength)). Field of view 45 to 55 degrees for product close-ups, about 75 for general scenes, never above 90 or below 30. A screen in a product shot is an emissive surface with only a faint Fresnel reflection. Model in real metres from published dimensions. Metalness near 1 for metals and near 0 for stone, wood, cloth, paint and skin.
  why: Real lighting on real geometry gives depth, and restrained motion keeps the object secondary to the copy.
  check: Inspect materials: metalness is 0 or 1, an environment map is set, and the idle animation stays within a few degrees.
- **VIS-30** `should` `practice` Bound pointer-driven 3D motion, return to the authored pose on leave, and hold that pose on touch devices.
  values: Yaw about +-0.7 rad mapped from pointer x; about 0.58 rad/s extra spin while hovered; return by the shortest angular path on pointerleave; split hero parallax across small camera shift, look-at shift and object rotation; matchMedia('(pointer: coarse)') keeps the still pose. Card tilt at most 14 degrees under perspective about 1100px.
  why: Unbounded rotation loses the composed view, and touch users must never need to drag to see content.
  check: Move the pointer to each corner and off the element: the subject stays in frame and settles back; test on a phone for a complete still view.
- **VIS-31** `should` `consensus` Make visible light sources agree with scene lighting: align the sky sun with the key light, and drive beam and patch together.
  values: Equirectangular 360x180 sky rotated so its sun matches the directional light; environment lighting derived from the same sky; beam and landing patch driven by one aperture parameter. Rotate the HDRI so a calm area sits behind the subject. Bloom isolates emissive highlights and never lifts the whole frame. A floating object keeps a floor shadow that shrinks as it rises.
  why: Shadows that disagree with the visible sun are the first thing that makes a scene look fake.
  check: Compare shadow direction with the sun position in a screenshot; change the light preset and confirm beam and patch change in the same frame.
- **VIS-48** `must` `std` Mark colour textures as sRGB and leave data textures linear.
  values: sRGB: base colour, emissive, sheen and specular colour, matcaps, canvas or video used as colour. Linear: normal, roughness, metalness, AO, displacement, alpha, masks. three.js: texture.colorSpace = THREE.SRGBColorSpace for colour maps; NoColorSpace for data. Upload packed data textures as raw bytes so alpha is never premultiplied. Linear-sRGB (LinearSRGBColorSpace) for OpenEXR environment or light maps. NoColorSpace is the texture default.
  why: A wrongly tagged texture is gamma-converted twice or not at all, which washes out colour or distorts shading.
  check: Log colorSpace for every loaded texture and compare against its role.
- **VIS-49** `must` `std` Finish every custom shader and post-processing chain with tone mapping and output colour conversion, and resize camera, renderer and chain together.
  values: three.js: OutputPass ends the chain and applies the renderer's tone mapping and colour space; a pass that needs sRGB input, such as FXAA, follows it; SMAA goes before it; custom fragment shaders include <tonemapping_fragment> and <colorspace_fragment>. Renderer antialias does not reach post-processed output; give the composer a multisampled target. On resize: camera.aspect, updateProjectionMatrix(), renderer.setSize(w, h, false), composer.setSize(). Tone-map bright cores instead of clamping. Screen captures: expose page white near 0.9.
  why: A chain without an output stage shows linear values as dark, oversaturated colour, and a missed resize stretches the frame.
  check: Toggle the post chain off and on; mid-grey and saturated colours should match. Resize the window and check circles stay round.
- **VIS-74** `must` `std` Dispose geometries, materials, textures and render targets yourself when a three.js object leaves the scene.
  values: geometry.dispose(); material.dispose(); texture.dispose(); renderTarget.dispose(); skeleton.dispose() when unshared; imageBitmap.close() for bitmap textures; renderers and controls cannot be reused after dispose()
  why: Removing a mesh frees no GPU memory, and disposing a material leaves its textures allocated.
  check: Mount and unmount the scene ten times; renderer.info.memory geometries and textures return to the same counts.
- **VIS-75** `should` `std` Load 3D models as glTF 2.0 and keep three.js colour management enabled.
  values: GLTFLoader; THREE.ColorManagement.enabled = true (the default); working space Linear-sRGB, display output sRGB; a darker whole scene means a missing output conversion, a lighter one a double conversion
  why: Many model formats do not define colour space reliably, and a wrong tag shifts colour in ways lighting cannot fix.
  check: Open the model in an online glTF viewer and compare its colours with the page's render.
