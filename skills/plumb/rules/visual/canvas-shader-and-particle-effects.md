# Visual effects, imagery and 3D: Canvas, shader and particle effects
Run the cheapest renderer that fits, stop it when unseen, and keep the real page underneath.

- **VIS-20** `should` `consensus` Choose the cheapest renderer that fits: CSS first, 2D canvas from about 40 particles, WebGL only for thousands or true depth.
  values: CSS: transform-style: preserve-3d with rotateX/rotateY for flips and orbits; masks and radial gradients for pointer spotlights. Canvas 2D: ~40+ particles. WebGL/WebGPU: thousands of instances, refraction, depth; check navigator.gpu and fall back to WebGL2. Use real 3D rotation in an explanatory figure only when the motion is the explanation; a slide or needle swing stays 2D.
  why: Each GPU context costs memory and battery, and most effects need none.
  check: Count canvas elements and getContext('webgl') calls; for each, confirm the effect needs more than CSS or 2D canvas can do.
- **VIS-21** `should` `practice` Pause every animated effect when it is offscreen or the tab is hidden, and show a static frame under reduced motion.
  values: IntersectionObserver to start and stop requestAnimationFrame; document visibilitychange to pause video, audio, timers and workers (most browsers already pause requestAnimationFrame in background tabs); matchMedia('(prefers-reduced-motion: reduce)') renders one authored still. Render secondary passes at reduced size: reflections about 768x432, volumetrics at half resolution. Cap each simulation step at 64ms so a resumed tab does not jump.
  why: An unseen loop drains battery, and motion some users cannot tolerate must be optional.
  check: Scroll the effect out of view and confirm in the Performance panel that rAF callbacks stop; enable reduced motion and confirm nothing moves.
- **VIS-22** `should` `practice` Draw particles from a fixed recycled pool with a per-frame emission cap, and fade them at the volume boundary.
  values: Emit per distance travelled (about one grain per 7 to 12px of pointer path, remainder carried over), cap 14 emissions per frame. Fade: 1.0 - smoothstep(inner, outer, d) with inner < outer. Wrap depth with positive modulo; cap density by viewport width. Give each repeated item a stable phase, speed (+-20%) and size from a seeded function; never call a random function per frame. Pointer-trail labels: drop after at least 45ms and 14px of travel, at most 22 live.
  why: A fixed pool bounds memory and frame time; boundary fades hide the recycle pop.
  check: grep for setInterval emitters and arrays that only push; grep smoothstep( calls and confirm the first edge is the smaller one.
- **VIS-23** `should` `std` Smooth pointer and camera values with a frame-rate independent factor.
  values: k = 1 - Math.exp(-rate * dt); value += (target - value) * k; rate about 10 for object yaw. A 0.055 per-frame factor at 60Hz equals rate about 3.4. Displays run at 60, 75, 120 or 144Hz, so a fixed per-frame factor changes speed with the screen.
  why: A fixed per-frame lerp runs twice as fast on a 120Hz display.
  check: grep lerp calls with a constant factor inside requestAnimationFrame; throttle to 30fps and confirm the motion takes the same time.
- **VIS-24** `should` `practice` Keep the semantic element in the DOM beneath any canvas effect, and give each canvas one job.
  values: Render the existing <img> through one shader canvas layered above it; overlay gets aria-hidden="true" and pointer-events: none; keep the original mesh or element for picking. The SVG or DOM layer must read completely alone. Stack back SVG, effect canvas, front SVG in one positioned stage with a shared viewBox, since a canvas cannot be depth-tested against SVG.
  why: The original element supplies accessibility, the fallback and the hit target when the shader fails.
  check: Force WebGL context creation to fail: the image, text and controls must remain visible and usable.
- **VIS-25** `must` `consensus` Measure DOM rectangles after layout and font load before feeding positions to a shader, connector or cutout registration.
  values: await document.fonts.ready; getBoundingClientRect() in CSS pixels; re-measure in a ResizeObserver; pass as uniforms (for example uniform vec4 rects[4]). Size a canvas backing store from ResizeObserver devicePixelContentBoxSize (box: "device-pixel-content-box"); fall back to Math.round(clientWidth * devicePixelRatio). Resize at the start of the frame, never inside the observer callback. Measure glyph ink boxes with measureText actualBoundingBox from the loaded font.
  why: Guessed coordinates drift at other viewport sizes and after web fonts swap in.
  check: Resize the window and change zoom: effects and connector ends stay attached to their elements.
- **VIS-26** `should` `practice` Compute every frame of a scroll or timeline effect from one normalised progress value, with no timer chains.
  values: p = clamp((viewportH - sectionTop) / (viewportH + sectionH), 0, 1); stage beats with overlapping smoothstep(a, b, p) windows; seed any noise with a fixed value; rebuild the camera from a saved base pose each frame. Render film output frame by frame at fixed time steps and seed grain by frame number. Read any displayed number from the same model that moves the parts.
  why: A pure function of progress can reverse, seek, loop and freeze for screenshots; chained timers cannot.
  check: grep setTimeout and setInterval in effect code; scrub scroll backward and confirm the effect reverses exactly.
- **VIS-27** `should` `practice` Keep refraction and distortion on the curved edge of a glass surface, and leave the flat face clear.
  values: Rounded-box SDF lens, index about 1.46; offsetPx = thicknessPx * ray.xy / max(-ray.z, 0.15); chromatic split only at the shoulder; rim reflection stronger at grazing angles. Fresnel: F = 0.04 + 0.96 * pow(1 - dot(N, V), 5.0); dispersion from 8 to 16 wavelength taps. SVG route: feTurbulence plus feDisplacementMap at scale 8 to 14, on one hero element only.
  why: Distortion across the face makes labels behind or on the panel unreadable.
  check: Place a thin diagonal line, a bright frame and a dark area behind the panel: the line stays straight through the face and bends only at the rim, on both dark and bright grounds.
- **VIS-50** `consider` `opinion` Fade every shader term to exactly zero before it reaches a branch, a bounding shape or the canvas edge.
  values: Replace step() and if masks with smoothstep envelopes; use branches only where the term is provably near zero. Cell noise: offset + wobble + radius + tail under 0.5 cell, or sample the 3x3 neighbours. Fade periodic detail whose wavelength falls under 2.5 to 5 device pixels.
  why: Any term still non-zero at a boundary shows as a hard rectangle or seam where the canvas meets the page.
  check: Read back the outer 10 rows and columns of the canvas; every pixel must be 0.
- **VIS-51** `consider` `opinion` Confine a shader to the hero or one framed visual, and place interface only over even, subject-free fields.
  values: Never position: fixed, never behind body text, never one page-long canvas. Quiet fields can hold UI: grain gradient, mesh, silk. Focal effects stay clear of UI: orb, god rays, aurora, caustics.
  why: A moving field behind body copy lowers reading contrast and keeps the GPU busy for the whole page.
  check: Inspect each canvas: computed position is not fixed, height is at most one viewport, and no paragraph text overlaps a focal effect.
- **VIS-52** `must` `std` Ship a non-WebGL fallback that keeps the element recognisable, and make it forceable for testing.
  values: Fallback is a required input of the component, with a force flag. Mark the stage when GL runs so CSS hides the fallback art: .stage[data-gl] .fallback { display: none }. Guard every call when context creation returns null. The fallback poster matches the live frame. Listen for webglcontextlost and show the fallback when it fires.
  why: Context creation fails on blocked GPUs, old devices and lost contexts, and an untested fallback is usually a blank box.
  check: Force the fallback, or make getContext return null, and screenshot: the element must still read as itself.
- **VIS-53** `should` `practice` Author effects for a light page as ink on paper from the start; blend light-only canvases with screen on dark themes.
  values: Dark: mix-blend-mode: screen with premultiplied colour, alpha = largest channel. Light: normal blending; build from unfaded tones and fade the finished premultiplied result once. Give a glow on white a ground or surround to light. Drive ambient level from prefers-color-scheme.
  why: A glow designed for black turns into a grey smudge when it is inverted or faded onto white.
  check: Screenshot the effect in both colour schemes; neither may show a grey box or a washed-out core.
- **VIS-65** `must` `std` Drive every animation loop with requestAnimationFrame and compute motion from its timestamp.
  values: function frame(t) { const dt = t - last; last = t; ...; requestAnimationFrame(frame) }; the call is one-shot; background timers are throttled after about 10s in Chrome and 30s in Firefox
  why: The callback follows the display refresh rate and pauses in background tabs, which timers do not.
  check: grep for setInterval and setTimeout that write styles or draw to a canvas; expect none.
- **VIS-66** `should` `std` Handle webglcontextlost, and release a context you no longer need with WEBGL_lose_context.
  values: canvas.addEventListener('webglcontextlost', showFallback); gl.getExtension('WEBGL_lose_context').loseContext() on teardown; add no unload handler for it
  why: A context can be lost when the GPU runs out of memory, and an unreleased context holds that memory until collection.
  check: Call loseContext() from the console: the fallback appears and no error loop starts.
- **VIS-67** `should` `std` Cap the drawing buffer's total pixel count instead of rendering at full device pixel ratio.
  values: three.js manual example cap: 3840 x 2160 pixels in total, scaling width and height by sqrt(cap / pixels); heavy scenes may render at 1x; a smaller back buffer with constant CSS size trades sharpness for speed
  why: A 3x display has nine device pixels per CSS pixel, so full-ratio rendering costs nine times the fill work.
  check: Log canvas.width * canvas.height on a 3x phone and a 4K monitor; both stay under the cap.
- **VIS-68** `should` `std` Keep blocking WebGL calls out of the frame loop.
  values: Query limits once at start-up; read pixels asynchronously through a pixel pack buffer and a fence; check compile status only when linking fails
  why: getError, getParameter, checkFramebufferStatus and CPU readPixels stall the pipeline, about 1ms each or longer while the GPU catches up.
  check: Profile a frame: no getError, getParameter or readPixels calls appear inside the rAF callback.
- **VIS-69** `must` `std` Test for every WebGL extension before use, and stay within the limits all devices share.
  values: Safe minimums: MAX_TEXTURE_SIZE 4096, 8 fragment texture units, 4 vertex texture units, 16 vertex attributes, 64 fragment uniform vectors; float render targets need EXT_color_buffer_float
  why: getExtension returns null when a feature is missing, and a development GPU supports far more than a low-end phone.
  check: grep getExtension calls: each result is null-checked and has a degraded path.
- **VIS-70** `should` `std` Declare shader precision explicitly, with a mediump fallback where fragment highp is missing.
  values: #ifdef GL_FRAGMENT_PRECISION_HIGH / precision highp float; / #else / precision mediump float; / #endif; highp for integers passed between shaders; highp sampler2D for float textures on iOS; never test #ifdef GL_ES, which is always true
  why: Fragment highp is optional in WebGL 1, and precision mistakes work on desktop but fail on Android and iOS.
  check: Run the shader on a real Android and iOS device; grep shaders for GL_ES.
- **VIS-71** `should` `std` In 2D canvas, draw at whole-pixel coordinates and cache repeated shapes on an offscreen canvas.
  values: Math.floor() positions; pre-scale images once, never inside drawImage; separate canvases for static, slow and fast layers; avoid shadowBlur and per-frame text; batch paths into one stroke
  why: Fractional coordinates force extra anti-aliasing, and redrawing identical primitives every frame wastes the budget.
  check: Profile a frame in the Performance panel and look for drawImage scaling, shadowBlur and fillText in the loop.
- **VIS-72** `consider` `std` Set alpha: false on an opaque 2D canvas, and keep the default alpha on a WebGL canvas.
  values: canvas.getContext('2d', { alpha: false }); in WebGL write alpha 1.0 from the shader; prefer RGBA8 textures over RGB8
  why: An opaque 2D context skips blending with the page, while alpha: false on WebGL can be expensive on some platforms.
  check: grep getContext calls and compare the alpha option with the context type.
  unless: The 2D canvas must show the page through it.
- **VIS-73** `consider` `std` Move heavy canvas rendering to a worker with OffscreenCanvas when it competes with input on the main thread.
  values: const off = canvas.transferControlToOffscreen(); worker.postMessage({ canvas: off }, [off]); requestAnimationFrame works inside the worker; Baseline since March 2023
  why: A transferred canvas renders off the main thread, so scripting and scrolling stay responsive.
  check: Record a trace while the effect runs: draw calls appear on the worker thread.
