# Surfaces

Surfaces covers depth, shadows, borders, radius, translucency, icons and images. The canon keeps surfaces quiet: one depth strategy, edges that adapt to any background, corners that nest, and icons weighted like text.

Principles:
- Depth is a system: one strategy, one light source, one small scale.
- Every edge has one job: shadows show height, borders show structure and state.
- Corners belong to one family and nest concentrically.
- Effects need a function; decoration stacked on decoration is removed.
- Icons and images are real assets from one source, checked at final size in both themes.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/surfaces/depth-model.md` | Depth model: Decide how the product shows layers before styling any edge. | 11 | 4 |
| `rules/surfaces/shadows.md` | Shadows: Shadows imitate one light source, quietly. | 13 | 0 |
| `rules/surfaces/borders.md` | Borders: Lines carry structure and state. | 13 | 2 |
| `rules/surfaces/radius.md` | Radius: Corners form one family and nest concentrically. | 6 | 2 |
| `rules/surfaces/translucency-and-texture.md` | Translucency and texture: Blur, glass and texture need a functional reason. | 13 | 0 |
| `rules/surfaces/icons.md` | Icons: Icons are one family, weighted like the text beside them. | 27 | 4 |
| `rules/surfaces/images-and-media.md` | Images and media: Every image renders, is framed on purpose and keeps a clean edge. | 15 | 3 |

Quick tells:
- Parent and child with the same border-radius and a small gap
- Opaque 1px border plus a wide soft shadow on every card
- Coloured glow: box-shadow: 0 0 Npx with a saturated colour
- border-left: 4px solid accent on a rounded card
- Emoji or Unicode arrows used as icons; two icon libraries imported
- Cards inside cards; every section boxed
- z-index: 9999 and hand-written box-shadow values
- Broken or placeholder image src; photos with no edge on a matching background
- filter: invert() on images in the dark theme; hand-drawn browser chrome with three coloured dots
