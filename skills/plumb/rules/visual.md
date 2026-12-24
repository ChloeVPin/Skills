# Visual effects, imagery and 3D

This topic covers illustration, product imagery, faux UI, CSS light effects, shaders, particles and 3D scenes. The canon treats every one as optional: it must have a job, a budget and a fallback before it ships.

Principles:
- An effect earns its place by doing a job for the reader; otherwise remove it.
- Pictures are evidence of the real product, place or people, never filler.
- The real page stays underneath every effect: live text, real links, a static fallback.
- A set of images or objects shares one style spec and one light.
- Every animated effect has a cap, a pause condition and a reduced-motion still.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/visual/deciding-whether-an-effect-belongs.md` | Deciding whether an effect belongs: Start by asking what the effect does for the reader, then cut whatever has no answer. | 8 | 2 |
| `rules/visual/imagery-and-illustration.md` | Imagery and illustration: Use pictures as evidence, hold one style across the set, and inspect anything generated. | 17 | 1 |
| `rules/visual/gradients-glows-and-textures.md` | Gradients, glows and textures: A few parameters decide whether a CSS light effect looks clean or cheap. | 4 | 0 |
| `rules/visual/canvas-shader-and-particle-effects.md` | Canvas, shader and particle effects: Run the cheapest renderer that fits, stop it when unseen, and keep the real page underneath. | 22 | 4 |
| `rules/visual/3d-scenes.md` | 3D scenes: Treat a 3D scene as one lit world with a restrained camera. | 8 | 3 |
| `rules/visual/product-shots-device-frames-and-faux-ui.md` | Product shots, device frames and faux UI: Depict the real product, simplified to the story, inside chrome with true proportions. | 8 | 1 |
| `rules/visual/data-graphics.md` | Data graphics: Charts are evidence, so the encoding must be honest and readable without a lookup. | 11 | 1 |

Quick tells:
- Gradient text, glow borders or stacked backdrop-filter with no stated purpose.
- A <canvas> that keeps animating offscreen or ignores prefers-reduced-motion.
- Hero scene or 'photo' assembled from SVG circles and rectangles.
- Headline or button text baked into an image or drawn only in canvas.
- Phone or browser mockup with wrong bar heights, a shrunken notification or content under the status area.
- Invented dashboard screenshot filled with made-up names and numbers.
- Images on one page lit from different directions or mixing flat and glossy 3D styles.
- setInterval particle emitters, constant-factor lerps and hard-coded effect coordinates.
- Chart with rotated tick labels, dual y-axes for different measures or zeros drawn where data is missing.
- Hard rectangular edge where a shader glow meets the canvas boundary.
