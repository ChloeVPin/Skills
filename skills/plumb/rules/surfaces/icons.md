# Surfaces: Icons
Icons are one family, weighted like the text beside them.

- **SUR-43** `must` `std` Take every icon from one set, at one stroke weight and corner style per product.
  values: base grid 24x24; sizes from tokens; native apps: SF Symbols on iOS and Material Symbols on Android, never a web icon set
  why: Sets differ in grid, stroke and corners, so mixed or hand-drawn glyphs look assembled from parts.
  check: Grep icon imports; expect one library.
- **SUR-44** `must` `consensus` Never use emoji, Unicode symbols or HTML entities as interface icons.
  why: Text glyphs render differently on each platform and never match the icon set.
  check: Grep markup for arrow, check, cross, warning and star characters and for emoji in buttons, nav and feature lists.
  unless: Emoji as user content, such as messages and reactions.
- **SUR-45** `should` `practice` Ship icons as inline SVG with width and height attributes, never as an icon font.
  values: <svg width='16' height='16' viewBox='0 0 24 24'>
  why: Icon fonts show letters or boxes until loaded, and unsized SVG renders at 300x150 before CSS arrives.
  check: Grep <svg tags without width and height; grep icon-font classes.
- **SUR-46** `should` `consensus` Draw icons with currentColor in one opaque colour, and fade the whole SVG with opacity.
  values: stroke='currentColor' fill='none'; :disabled{opacity:.4}; strip hard-coded fills on import
  why: One asset then follows text colour through every state, and translucent strokes darken where they cross.
  check: Grep SVG sources for hex fill or stroke values and rgba strokes.
  unless: Full-colour brand logos and file-type icons.
- **SUR-47** `should` `std` Match icon stroke width to the weight of the adjacent text.
  values: on a 24px grid: 1.5px beside weight 400; 2px beside 500-600; 2.5px beside 700
  why: A hairline icon beside a semibold label looks mismatched.
  check: Compare each button's font-weight with its icon's stroke-width.
- **SUR-48** `should` `practice` Specify stroke in rendered pixels when an icon is drawn below its grid size.
  values: vector-effect: non-scaling-stroke; Lucide absoluteStrokeWidth; or use the set's native 16px grid
  why: A 24px-grid icon shown at 16px scales stroke-width 2 down to about 1.33px.
  check: Measure the painted stroke at each rendered size.
- **SUR-49** `should` `consensus` Size inline icons at 1em to 1.25em of their text, on the set's native grid sizes.
  values: 16, 20, 24px; tokens such as --icon-sm: 16px, --icon-md: 20px, --icon-lg: 24px; icon to label gap 8px; one drawing serves 0.75x to 1.25x of its grid (a 16px grid covers 12 to 20px)
  why: Arbitrary scales blur strokes and oversized icons dominate their label.
  check: Collect rendered icon sizes; all are on the token list.
- **SUR-50** `should` `consensus` Use outline icons at rest and the filled variant for the selected state, never both styles side by side otherwise.
  values: build both variants from one skeleton, with the fill edge where the outline stroke ended
  why: Fill then works as a state signal, and mixed styles in one group carry unequal weight.
  check: In each nav, toolbar and list, only the active item is filled.
  unless: Icons at 14px or smaller, where filled glyphs stay clearer.
- **SUR-51** `should` `consensus` Test every icon at its smallest rendered size and swap in a simplified glyph if it blurs.
  values: 16px and 20px
  why: Detail drawn for 24px turns to mush at 16px, and open shapes stop reading as closed.
  check: Screenshot icons at 1x at their smallest size, in both themes. Blur a row of icons by 1px at final size; each one stays distinct.
- **SUR-52** `should` `std` Centre asymmetric icons optically, and fix the offset in the SVG itself.
  values: play triangle: shift toward its point by about 1/6 of its width (about 1-2px at 16px)
  why: Triangles, arrows and carets have a visual centre away from their bounding box, and fixing the asset once avoids per-use hacks.
  check: View the icon in a circle at 4x zoom.
- **SUR-53** `consider` `practice` Use round line caps on stroked icons.
  values: stroke-linecap: round; stroke-linejoin: round
  why: Butt caps look clipped at stroke ends.
  check: grep icon SVGs for stroke-linecap and stroke-linejoin: flag butt or square values. Round is the default; a set designed with square caps is recorded as the rule's stated exception.
  unless: A set designed with square caps.
- **SUR-54** `consider` `practice` Place even-sized glyphs in even-sized boxes.
  why: An odd icon in an even box lands on a half pixel and renders soft or snaps after motion.
  check: (box - icon) / 2 is a whole number.
- **SUR-55** `should` `practice` Avoid the rounded-square icon tile stacked above every feature heading.
  values: set icon and heading side by side, or place the icon in flow with no container
  why: It is the stock generated feature-card pattern and outweighs the text.
  check: Look for grids of cards that each open with a tinted icon tile.
- **SUR-56** `should` `practice` Show third-party brands with their official marks, in equal boxes on one centre line.
  values: local SVG files; e.g. Simple Icons; 64x64 boxes in a logo row; no logo wall without real customers; black marks such as GitHub, Apple and X turn white on dark grounds; one colour treatment per logo set; size a landscape mark to about 70% of the tile width; a brand mark in a logo row is information, not decoration, so each takes the brand name as its accessible name (A11-17): alt on an img, or role="img" with aria-label on an inline SVG or icon element; icon-set marks such as Simple Icons arrive with no name, as in Meng To's company-logos demo, whose five iconify-icon marks have none
  why: Redrawn or text-approximated logos are inaccurate and misrepresent the integration.
  check: Compare each brand mark with the official asset. Each mark in the row has the brand name as its name in the accessibility tree.
- **SUR-57** `consider` `std` Avoid hand gestures and region-specific objects in icons for international products.
  why: Gestures can offend, and objects such as mailboxes look different by region.
  check: Inventory the icons in the international product and flag hand-gesture glyphs and region-specific objects (such as mailbox shapes that differ by country). Each hit is replaced with a neutral equivalent and recorded.
- **SUR-73** `should` `practice` Before drawing a missing icon, measure the existing set and match its stroke, caps, joins, radii, grid and padding.
  values: Record stroke width, linecap, linejoin, corner radius, grid step, padding, diagonal angle (0, 45, 90 degrees) from at least 3 icons sharing a viewBox
  why: An icon drawn from memory of a style looks foreign beside icons drawn to exact numbers.
  check: Diff the new SVG's stroke attributes and viewBox against three neighbours from the set.
  unless: No set exists yet; then pick a full construction first (SUR-43).
- **SUR-74** `should` `consensus` Fit each glyph to a keyline by its shape, letting round shapes overshoot square ones by about 10%.
  values: 24 grid with 2 units of padding: circle 20, square 18, landscape 20x16, portrait 16x20; artwork inside about 80% of the canvas
  why: A circle and a square of equal width look unequal, because the circle covers less area.
  check: Overlay the keyline shapes on each icon; every glyph touches one of them.
- **SUR-75** `should` `practice` Place straight stroke edges on whole pixels at the icon's native size.
  values: 2px stroke: centres on whole pixels; 1px stroke: centres on half pixels; 1.5px stroke: centres on quarter pixels; anchor points on the set's grid step
  why: A stroke edge that lands between pixels renders as a soft grey line.
  check: Render at 100% on a 1x screen and zoom the screenshot; horizontal and vertical strokes show no grey fringe.
- **SUR-76** `should` `practice` Keep separate parts of an icon at least one stroke width apart, and never under 1px.
  values: Measure from ink, including round caps; one cut width across the set where a badge clips a base
  why: Smaller gaps fill in at small sizes and turn two shapes into one blob.
  check: Render at the smallest size and confirm every gap is still visible.
- **SUR-77** `should` `practice` Lint every icon file against the set's spec and reject transforms, ids, inline styles, masks and clip paths.
  values: Checks: viewBox, stroke width, caps, joins, grid, padding; at most 3 decimals in path data
  why: Leftover editor output breaks recolouring with currentColor and causes id collisions when icons are inlined.
  check: Grep icon files for transform=, id=, style=, <mask and <clipPath.
- **SUR-78** `should` `std` Use the conventional glyph for each standard action.
  values: close: x; delete: bin; search: magnifier; done: checkmark; share: platform share glyph; reserve the ellipsis for More
  why: People recognise scissors, a bin and a magnifier without a label, and an unusual glyph forces them to guess.
  check: List icon-only buttons and compare each glyph with the platform's standard for that action.
- **SUR-79** `should` `practice` Within one menu group give every item an icon or give none.
  values: Reserve an empty icon slot when a group must mix (LAY-21)
  why: Icons on only some rows push labels out of alignment and imply those rows are special.
  check: In each menu group, count rows with and without a leading icon; one count is zero.
- **SUR-80** `should` `practice` Show a trailing chevron only on rows that navigate to a new screen.
  values: Navigation row: chevron. Dialog or sheet: no glyph or an ellipsis in the label. External link: an up-right arrow.
  why: A chevron promises a push forward, so on a row that opens a dialog or toggles a value it misleads.
  check: Click every row that carries a chevron; each one changes the view or route.
- **SUR-84** `must` `std` Give every icon and graphic needed to understand the content at least 3:1 contrast against adjacent colours.
  values: WCAG 2.2 SC 1.4.11 (AA): 3:1, not rounded; applies to text characters used as symbols such as x and >; decorative and disabled icons are exempt
  why: People with low contrast sensitivity cannot make out a pale status icon or dropdown arrow.
  check: Measure the icon colour against its background with a contrast checker.
  unless: Logos, decoration and inactive controls.
- **SUR-90** `must` `std` Give every icon-only control a text alternative, and hide decorative icons from assistive technology.
  values: aria-label on the button, or visually hidden text; aria-hidden="true" on the svg when a visible label sits beside it; native: accessibility label
  why: A screen reader announces nothing useful for an unlabelled glyph, so the control cannot be used.
  check: List buttons and links whose only child is an svg or img and confirm each has an accessible name.
- **SUR-91** `should` `std` Put text inside an icon only when it carries the meaning, and localise any character it shows.
  values: Formatting icons such as bold may show a character; for a passage of text draw abstract lines and supply a mirrored version for right-to-left
  why: A Latin letter inside a glyph means nothing to readers of another script.
  check: Search the icon set for glyphs that contain letters and check each has localised variants.
- **SUR-92** `should` `std` With a variable icon font, set the optical size axis to the rendered size and lower the grade on dark backgrounds.
  values: Material Symbols: font-variation-settings 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24; opsz 20 to 48; wght 100 to 700; GRAD -25 on dark; animate FILL from 0 to 1 for selection
  why: Optical size adjusts stroke weight to the drawn size, and a lower grade cuts the glare of light glyphs on dark.
  check: Inspect font-variation-settings where the icon size differs from 24px and in the dark theme.
  unless: Static SVG icon sets.
- **SUR-102** `consider` `std` Point a disclosure triangle to the trailing side when collapsed and down when open, and a disclosure button down when collapsed and up when open.
  values: triangle at the leading edge of its label: pointing right when collapsed in left-to-right text, mirrored to point left in right-to-left (LAY-68, A11-11); label a triangle with what it reveals, such as Advanced Options; a disclosure button sits beside the control whose options it reveals, as in the macOS Save sheet (Apple HIG); the default marker of <details> follows the same convention (HTML Standard, CSS Counter Styles); aria-expanded on custom controls (A11-15)
  why: The glyph's direction tells people whether content is hidden or shown before they click.
  check: Toggle each disclosure control in left-to-right and right-to-left layouts: a collapsed triangle points toward the text and an open one down; a disclosure button points down, then up.
