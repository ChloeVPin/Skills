# Visual effects, imagery and 3D: Imagery and illustration
Use pictures as evidence, hold one style across the set, and inspect anything generated.

- **VIS-08** `should` `consensus` Use media only as evidence of the product, place or people; remove stock photos, abstract shape filler and icon tiles.
  values: Fill an image slot in this order: the user's own images, captures of the real product, the product built in HTML, verified licensed photographs, generated stills only on request, then type at full scale. Never write an image URL from memory.
  why: Generic visuals carry no product meaning and are the quickest sign of a generated page.
  check: For each image ask what fact it shows about this product; grep for rounded grey icon chips repeated across a feature grid.
- **VIS-09** `should` `consensus` Never assemble a pictorial scene, mascot or fake photograph from SVG or CSS primitives; use real artwork, a photo or abstract graphics.
  values: Authored vector stays fine for marks, icons, diagrams, data graphics, linework and geometric patterns.
  why: Piles of primitive shapes read as placeholder clip art however much grain is added.
  check: Inspect inline SVGs larger than about 200px: dozens of circle, rect and path elements forming people, landscapes or objects fail. Flag any inline SVG 120px or larger with three or more curves or fills and no text, unless it is a chart, map or diagram of real data.
  unless: A written style spec fixes palette, stroke weights and colour coverage, and the output is measured against it (see VIS-10).
- **VIS-10** `should` `consensus` Define an illustration style as numbers before drawing: outline weights, ink colour, palette size, colour coverage and one shading device.
  values: Axes: geometric/organic, flat/dimensional, detailed/minimal, abstract/representational, corners, endpoints. Example spec: outlines 2.5/2/1.5px by role, ink #1e1b1b (never #000), colour under 7% of the card, or black masses 20 to 40% of painted area. Palette is a subset of the product palette with dark-mode variants. Technical line drawing: one ink, one stroke weight (1 unit on a 560x440 canvas), hierarchy by opacity (1 primary, 0.32 secondary, 0.18 hatch, 0.14 guides), meaning by dash pattern. Monochrome solids: four tones about 3% apart in luminance with exactly one lit accent.
  why: Named, measurable axes let several people or several prompts produce a set that matches.
  check: Parse the SVGs: stroke-width values and fill colours must fall inside the spec's lists; measure colour coverage from a rendered bitmap.
- **VIS-11** `should` `consensus` Keep one light direction, crop logic, colour grade and rendering style across every image and depicted object on a page.
  values: Illustration sets: one extrusion or shadow direction (for example always down-right), faces shaded from one ramp with the top lightest. Never repeat a frame; a crop or mirror counts as a repeat. Apply one declared photo treatment per theme in CSS to every photograph.
  why: Mixed lighting cues and treatments break the sense of one authored point of view.
  check: Place all images side by side: shadows fall the same way, saturation and contrast match, 3D and flat styles are not mixed.
- **VIS-12** `must` `consensus` Inspect every generated image for anatomy, stray lettering, logos, lighting and context, and never substitute it for real people.
  values: For identity-matched generation pass a screenshot as reference image; isolate subjects with a matting pass and export RGBA PNG. Open a found photograph at full size, at least 1600px wide, and reject it if it shows another business's name, sign or logo, a recognisable landmark, or a face that could pass as the client's staff. Licences: CC0, CC BY, CC BY-SA, public domain.
  why: Generated imagery often has defects, and synthetic people where real ones are expected destroy trust.
  check: Zoom to 200%: count fingers, read any text in the image, compare shadow direction with the page's other imagery.
- **VIS-13** `should` `practice` Show other companies' logos as current official artwork in original colour and proportion, sized by eye for equal presence.
  values: object-fit: contain; equal-width tracks; include only the marks the scene needs; no monogram placeholders.
  why: Outdated, stretched or recoloured marks misrepresent the brand, and raw bounding boxes make a row look uneven.
  check: Compare each logo with the brand's press kit; inspect for object-fit: contain and unchanged aspect ratio.
- **VIS-14** `must` `std` Give informative images a text equivalent and hide decorative ones from assistive technology.
  values: Informative: alt text or adjacent caption. Decorative img: alt="". Decorative canvas, SVG or overlay: aria-hidden="true" and pointer-events: none. Never omit alt: some screen readers then read the file name. role="presentation" has narrower support than alt="". Prefer a CSS background for pure decoration.
  why: Meaning carried only by a picture is lost to screen reader users and when the image fails to load.
  check: Query img:not([alt]), and canvas or decorative svg without aria-hidden; each empty state or error illustration has adjacent text saying the same thing.
- **VIS-15** `should` `opinion` In posters and static art keep text near 10% of the composition and every element inside the canvas margins.
  values: About 90% visual, 10% essential text; no paragraphs; write a short named visual direction before executing. Sparse conceptual illustration: 65 to 95% quiet field, marks covering 2 to 8%. Recompose for a new aspect ratio instead of cropping.
  why: The composition carries the meaning in an art piece, and clipped or colliding elements look careless.
  check: Render the piece and check no text or shape touches or crosses the edge and no two elements overlap by accident.
- **VIS-54** `should` `practice` Animate a character as separate parts turning on real pivots, with small idle loops on different periods.
  values: Pivots: stem base, hinge, neck. Breathing 1 to 2% over 3 to 5s; head tilt 2 to 6 degrees over 4 to 5s; blink closes in about 110ms, holds 30 to 50ms, reopens in about 190ms, every 2 to 4.5s at irregular intervals. Child parts follow the parent delayed 60 to 150ms at 0.3 to 0.6 strength. Squash keeps volume: width scale = 1 / sy^0.6. Never mirror left and right limbs. When unsure, halve the amplitude.
  why: Parts that slide in straight lines or stop all at once read as a cut-out, and oversized idles read as nervous.
  check: Step the animation frame by frame: no part snaps between drawings, and no frame has every part at rest.
  unless: Reduced motion is requested; then hold the resting pose (see VIS-21).
- **VIS-55** `should` `practice` Close every loop: make the last frame equal the first and choose idle periods that divide the loop length.
  values: Everything that leaves, extends or is thrown must retract, settle or fade before the end. When chaining rendered clips, start each from the previous clip's real last frame.
  why: A mismatch at the seam shows as a visible jump on every repeat.
  check: Difference the first and last frames of the export; the result should be blank.
- **VIS-56** `should` `practice` Draw a technical or isometric figure as opaque solids painted back to front, with no see-through edges.
  values: Fill faces with the ground colour when the style is line-only. Keep parts convex, split concave shapes, and order each overlapping pair by a separating plane. Reorder groups when depth changes instead of redrawing. No stroked art under a translucent fill.
  why: Visible far edges make a solid ambiguous, so the reader cannot tell which face is in front.
  check: Compute depth order from the geometry and compare with DOM paint order; look for any line crossing a nearer solid.
  unless: An exploded or cutaway view is the stated subject.
- **VIS-57** `consider` `consensus` Illustrate a concept by drawing the structure it acts on, without stock icon stand-ins or lettering inside the drawing.
  values: Name the one construction relationship first: alignment, proportion, assembly, routing, tangency or intersection. Example: cache key as a pin-tumbler lock. Put names in a short HTML read-out beside the drawing. If text is required: the user's exact words, at most three labels and six words in total, with stroke="none" on SVG text.
  why: A magnifier or gear only names the idea, while a drawn mechanism shows how it works, and baked-in text cannot be translated or read aloud.
  check: Remove every label; the drawing should still show the relationship. Search the SVG for <text> and for generic icon shapes.
  unless: The drawing is a product UI illustration (see VIS-33) or a chart.
- **VIS-58** `should` `consensus` Compose each illustration around one focal mark, and test that it reads at thumbnail width.
  values: Reads at 200 to 240px wide; mascots at 28 to 40px as one solid silhouette. An interactive figure's rest state is a composition with non-uniform values and one bright mark. Derive a compact version from the same geometry. Dense explanatory figures must also show something true in every region at 4x zoom.
  why: Illustrations are seen first in cards, feeds and link previews, where fine detail is gone.
  check: Downscale the render to 240px wide and to greyscale; the subject must still be identifiable. Delete any guide or hatch whose removal changes nothing.
- **VIS-59** `should` `practice` Check every transparent cutout on a light and a dark ground, and never ship a crop of a comp as an asset.
  values: Native PNG alpha; pixels outside the subject have alpha exactly 0; white paint stays solid; interior holes clear. No chroma keying. Regenerate each raster region at 1.5x or more of displayed size with UI text, radius, shadow and transform removed. Split layers by what varies: swappable content, moving parts, structure. For video, confirm the codec carries alpha.
  why: Halos, filled holes and baked-in corner radius or shadow show up only when the asset meets a different background.
  check: Composite the asset over #fff and #000 and inspect edges at 8x zoom.
- **VIS-62** `should` `std` Put the hero image in the HTML as an img with fetchpriority="high", and never lazy-load it.
  values: LCP target: 2.5s or less at the 75th percentile; images set by CSS background, JavaScript or data-src are not discoverable and need <link rel="preload" as="image" fetchpriority="high">; use fetchpriority="high" on one or two images at most
  why: The preload scanner finds only images in the markup, and lazy loading always delays the largest paint.
  check: View source for the hero img: src or srcset present, fetchpriority="high", no loading="lazy".
- **VIS-63** `should` `std` Serve photographs as AVIF or WebP with a fallback, icons and diagrams as SVG, and screenshots as lossless PNG or WebP.
  values: <picture> with two or three <source type> entries and a final <img> carrying width, height and alt; PNG as the transparent fallback, JPEG as the photo fallback
  why: Modern formats compress far better than JPEG or PNG, vectors stay sharp at any size, and lossy compression smears interface text.
  check: List image requests by type in the Network panel; no photograph ships as PNG and no icon as a raster file.
- **VIS-64** `should` `practice` Ship looping animation as a muted inline video, never as an animated GIF.
  values: <video autoplay loop muted playsinline> with a WebM source first and an MP4 source second; a video counts for LCP by its poster or its first frame, whichever paints first
  why: Video codecs cut the file by most of its size: web.dev's sample 3.7 MB GIF became a 551 KB MP4 and a 341 KB WebM.
  check: Search the build for .gif files over about 100 KB; since Lighthouse 13 they are flagged under the Improve image delivery insight (formerly the 'Use video formats for animated content' audit).
  unless: Tiny loops of a few frames where a video element costs more than it saves.
