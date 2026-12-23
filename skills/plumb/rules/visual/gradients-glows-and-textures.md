# Visual effects, imagery and 3D: Gradients, glows and textures
A few parameters decide whether a CSS light effect looks clean or cheap.

- **VIS-16** `should` `practice` Draw glows with radial-gradient(), and avoid scaling and blurring a solid rectangle.
  values: background: radial-gradient(closest-side, rgb(120 160 255 / .25), transparent);
  why: Blurred filled boxes band visibly and cost a large filter pass.
  check: grep filter: blur( on elements with a solid background-color used as a glow.
- **VIS-17** `should` `practice` Prevent banding in long fades: use eased multi-stop gradients, and fade to dark with a gradient layer instead of a mask.
  values: Generate 8 to 16 stops from an easing curve (stops such as 0%, 9.99%, 19.07%...); overlay background-image: linear-gradient(transparent, <bg>) for scroll fades. Decorative gradient: radial, four to six stops in one hue, mixed in OKLCH with ground chroma under 0.12. Add static dither to every dark gradient: about +-1/255 triangular noise after tone mapping. Fade a soft ground into the page over about 120px.
  why: Two-stop fades and masks over dark colours show steps and a hard edge.
  check: View the fade on a dark theme at 100% zoom on an 8-bit display; visible stripes fail.
- **VIS-18** `should` `practice` Size a blurred decorative layer larger than its container so the blur's soft edge never shows.
  values: Extend past each side by at least the blur radius, for example 1496px wide in a 1440px viewport with filter: blur(50px); clip with overflow: hidden on the parent.
  why: A blur edge inside the viewport reveals the layer's rectangle.
  check: Resize the viewport from 320 to 1920px and look for a visible straight edge in the glow.
- **VIS-19** `consider` `consensus` Apply grain, dither and halftone only to backdrops and low-priority fills, never over text or controls.
  values: Ordered dither: 4x4 Bayer matrix, cells 5 to 10px. Keep the texture layer below content with pointer-events: none. One texture family per page, generated once as a static tile, never animated. Opacity: at most 0.08 page-wide, 0.15 on one card. Grid dots or plus marks: one band at 12 to 18% ink. Visible grain: feTurbulence fractalNoise baseFrequency 0.85 with an feColorMatrix alpha row of "0 0 0 9 -4". Build from CSS or a data-URI SVG, with no image request. Behind a UI fragment use a soft field, never a grid, dot or dither pattern. A full-viewport flash or tint layer sits directly above the effect canvas and below text and controls, never over the type (Meng To); A11-62 still limits abrupt brightness jumps.
  why: Texture adds material to an empty ground and adds noise to anything that must be read.
  check: Inspect stacking order: no texture or flash layer above text; contrast of text over the textured ground still meets 4.5:1.
  unless: The subject is non-technical (see VIS-02); then use flat grounds.
