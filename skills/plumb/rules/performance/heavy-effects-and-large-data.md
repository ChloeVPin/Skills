# Performance: Heavy effects and large data
Canvas, WebGL, video and big datasets need explicit limits and a fallback.

- **PRF-56** `must` `consensus` Give every canvas or WebGL effect a still fallback for load, failure, context loss and reduced motion.
  values: Show a poster image first and swap in the canvas once it draws; listen for webglcontextlost; replace the canvas with the poster under prefers-reduced-motion. In the webglcontextlost handler call preventDefault, stop the loop and show the still. Only where the effect needs high performance, create the context with failIfMajorPerformanceCaveat: true, so that creation can fail instead of running slowly.
  why: Shaders fail on some devices, and the page must still read correctly without them.
  check: Disable WebGL in browser flags and reload: the poster shows and no content is missing.
- **PRF-57** `should` `practice` Initialise WebGL contexts and WASM modules only when their container nears the viewport.
  values: IntersectionObserver with a rootMargin of about one viewport; dynamic import() for the effect module; for a decorative effect, a small gate module imports the heavy one only when the visitor can see it: the GPU API it needs (WebGPU in the Meng To recipe), matchMedia('(hover: hover) and (pointer: fine)') when it follows the cursor, prefers-reduced-motion and prefers-reduced-transparency not set to reduce, a visible document and a focused window (Meng To add-shader-cursor-trail); visitors who fail the gate never download the effect bundle
  why: Compiling shaders at load competes with the content the user came for.
  check: Load the page without scrolling: no WebGL context exists for below-the-fold effects, and their modules are not fetched. Emulate prefers-reduced-motion: reduce, then scroll to the effect: the network panel shows no request for its module.
- **PRF-58** `should` `practice` Cap canvas pixel ratio at 2, and at 1.5 for full-screen or shader-heavy scenes.
  values: renderer.setPixelRatio(Math.min(devicePixelRatio, 2)). Buffer size = CSS size times the chosen ratio; noise, particles and ray marching at half resolution and 30fps or less. Pick the cap after the shader is final, and debounce canvas resize by about 120ms.
  why: A 3x phone screen draws nine times the pixels of 1x.
  check: Read canvas.width / canvas.clientWidth on a 3x device: 2 or less.
- **PRF-59** `should` `practice` Limit a page to one hero effect and at most four live WebGL contexts.
  values: <= 4 contexts. Share one renderer across several canvases where possible. Many small instances, such as avatars, render from one shared context into an offscreen canvas and blit into 2D canvases. Past the cap, unmount the context farthest from the viewport and show its poster.
  why: Desktop Chromium and WebKit keep 16 contexts and drop the oldest, and each one holds GPU memory.
  check: Count canvas elements holding a WebGL context after scrolling the full page.
- **PRF-60** `should` `consensus` Scale effect quality from measured frame time, and simplify when the rate falls below 50fps.
  values: Target 60fps. If frames exceed about 21 to 24ms, lower the pixel ratio first, then particle count and blur layers. Quality changes must never alter behaviour. Downgrade the technique before removing the motion. Use hysteresis: drop to alternate-frame rendering when average frame work passes 14ms and restore below 9ms. On native, also reduce effects under Low Power Mode or a raised thermal state. Meng To's scroll-worlds reference adds: start sampling frame time only after shader warm-up; downgrade on a sustained run of misses, not single frames (its example: 120 frames above 22ms); do not swing between tiers, and raise quality again only after a long stable interval or a reload.
  why: Fixed quality tuned on a laptop overloads phones and wastes headroom on fast machines.
  check: With 4x CPU throttle, watch the effect: the pixel ratio or detail drops and the frame rate recovers.
- **PRF-61** `should` `practice` Dispose GPU resources on teardown: geometries, materials, textures, render targets and the renderer.
  values: geometry.dispose(); material.dispose(); texture.dispose(); renderer.dispose(). Pool short-lived objects, cap particle counts and avoid allocating inside the frame loop. Disposing a loaded model means traversing it: geometry, each material, and each texture on each material. Raw WebGL: delete programs, buffers, textures and framebuffers, then call WEBGL_lose_context.loseContext(). Decode textures with createImageBitmap and close each bitmap.
  why: three.js does not release these objects on its own, so each revisit can leak GPU memory; in raw WebGL, do not wait for the garbage collector to do it.
  check: Mount and unmount the scene ten times: renderer.info.memory counts return to their starting values.
- **PRF-62** `should` `practice` Agree target devices and download budgets before building a 3D experience, and ship compressed textures and geometry.
  values: KTX2 textures sized to on-screen pixel coverage, Draco or Meshopt geometry, glTF/GLB, levels of detail switched by screen size with hysteresis. Meshopt is the default geometry codec; use Draco when only triangle meshes need shrinking. KTX2 uses ETC1S or UASTC. Budget textures by decoded GPU memory as well as transfer size, about width x height x 4 bytes x 1.33 with mipmaps (Meng To): a 4K JPEG can still take roughly 85 MB decoded (4096 x 4096 x 4 x 1.33 bytes: about 89 million bytes, or 85 MiB), however small the file; KTX2 stays compressed on the GPU, which changes this materially, so confirm with renderer and browser memory figures.
  why: 3D assets are the largest files on the page, and retrofitting compression is costly.
  check: List model and texture transfer sizes against the agreed budget, with each texture's estimated decoded memory beside its transfer size.
- **PRF-63** `consider` `opinion` Render a static generated background once, keep it as an image and release the graphics context.
  values: canvas.toBlob() or toDataURL(), then replace the canvas with an img. Bake each still as it nears the viewport, at no more than 2 device pixels and about 1.5 megapixels.
  why: A still image costs nothing per frame, while an idle context still holds memory.
  check: No requestAnimationFrame loop runs for a background that never changes.
- **PRF-64** `consider` `opinion` Choose the chart renderer by data volume: SVG below about 1,000 points, canvas above, aggregation above 10,000.
  values: < 1,000 SVG; >= 1,000 canvas with downsampling; > 10,000 aggregate or sample and offer drill-down. Scatter: < 500 SVG, 500 to 5,000 canvas at 0.6 to 0.8 opacity, > 5,000 hexbin. Network graphs: SVG up to 100 nodes.
  why: Each SVG mark is a DOM node, and thousands of them make pan, zoom and hover sluggish.
  check: Count all elements inside the chart's svg, nested ones included; above 1,000 means the wrong renderer.
- **PRF-65** `consider` `opinion` Cluster dense map points at low zoom, and cap streaming charts to the last 60 to 300 seconds.
  values: Clustering on the map source; large geodata as vector tiles (MVT, PMTiles); streaming charts on canvas with a ring buffer and a pause control.
  why: Unbounded markers and ever-growing series slow rendering a little more every second.
  check: Leave a live chart running for ten minutes: memory and frame time stay flat.
- **PRF-73** `should` `practice` Estimate fragment shader cost as pixels times samples, and cut samples before resolution.
  values: Budget about one texture tap plus two noise evaluations per pixel. Avoid 13, 25 and 121-tap kernels; bake costly patterns into a texture; bound ray-march steps. Log UNMASKED_RENDERER_WEBGL from the WEBGL_debug_renderer_info extension before trusting a frame time.
  why: Every texture tap and noise call runs once per covered pixel, so area multiplies each one.
  check: Count texture2D and noise calls in the fragment shader, including loop iterations.
- **PRF-84** `consider` `opinion` For scroll-scrubbed video, encode with a short keyframe interval and never seek while a seek is pending.
  values: libx264 -crf 20 -g 8 -keyint_min 8 -sc_threshold 0 -pix_fmt yuv420p -movflags +faststart -an; phones: scale=720:-2 -g 4 -crf 23. Play from a blob URL so video.seekable.end(0) > 0. Set currentTime only after seeked, taking the latest target. Poster is the first frame.
  why: Long keyframe gaps make each seek decode many frames, and a new seek aborts the one still running.
  check: Scrub quickly on a phone: frames follow the scroll with no freeze, and the poster shows until the first frame paints.
  unless: A sequence under about 100 frames, where an image sequence on canvas is simpler.
- **PRF-85** `consider` `opinion` Cut 3D draw calls by merging static geometry, instancing repeats and switching detail by distance.
  values: Three.js: mergeGeometries for static meshes sharing a material; InstancedMesh from 50 identical objects; BatchedMesh for mixed geometry; LOD. Read renderer.info.render.calls.
  why: Each draw call carries fixed CPU cost, so thousands of small meshes stall a scene the GPU could draw easily.
  check: Log renderer.info.render.calls per frame before and after.
- **PRF-86** `consider` `opinion` Enable shadows only on the key light and main meshes, with a tight shadow frustum and a stable light set.
  values: Switch a light off through intensity or visible, never by removing it or toggling castShadow. Fit the directional light shadow camera to the objects that need shadows. When nothing that casts a shadow moves, render the shadow map once and redraw it only when a caster or the light changes (Meng To's scroll-worlds demo; three.js: light.shadow.autoUpdate = false, then light.shadow.needsUpdate = true for each redraw). When a shadow changes slowly, redraw its map on a timer rather than every frame (Meng To's light-threejs-backgrounds city redraws its fixed sun's shadow map every 1.2s and a slowly sweeping roof lamp's every 0.12s).
  why: Each shadow-casting light renders the scene again, and adding or removing a light recompiles every material.
  check: Count lights with castShadow = true, and watch for shader recompiles when lights toggle. With a static scene, the shadow pass does not run every frame.
- **PRF-87** `consider` `opinion` Raycast against an explicit list of pickable objects, non-recursively.
  values: raycaster.intersectObjects(pickables, false), or a dedicated layer.
  why: Testing every mesh in the scene on each pointer move scales with scene size.
  check: grep for intersectObjects(scene.children: recursive defaults to true, so only an explicit false skips descendants.
