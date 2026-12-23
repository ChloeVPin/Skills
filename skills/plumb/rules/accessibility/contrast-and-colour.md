# Accessibility: Contrast and colour
Text and controls must stay legible for low vision, colour blindness and user contrast settings.

- **A11-38** `must` `std` Give text at least 4.5:1 contrast against its background, and large text at least 3:1.
  values: WCAG 1.4.3 (AA): 4.5:1 and 3:1. 1.4.6 (AAA): 7:1 and 4.5:1. Muted, secondary, caption and footnote text are held to the same ratio. Never round a measured ratio up: 4.47:1 fails 4.5:1.
  why: People with low vision often have difficulty reading text that does not contrast with its background, and good contrast keeps text readable in sunlight and glare.
  check: Run an automated contrast audit, then measure the lightest grey text token against each surface it appears on.
  unless: Text in an inactive control, pure decoration, invisible text, text inside a picture with significant other visual content, or a logo.
- **A11-39** `must` `std` Treat text as large only from 24px regular or 18.66px bold.
  values: WCAG 1.4.3 (AA) large scale: 18pt = 24 CSS px; 14pt bold = 18.67 CSS px, which WCAG rounds to about 18.5. WCAG gives bold no numeric weight; treat it as 700.
  why: The 3:1 allowance exists for 18pt and 14pt bold type, and applying it to smaller text fails conformance.
  check: For every text style using a pair below 4.5:1, read computed font-size and font-weight.
- **A11-40** `must` `std` Hold placeholder text to the same 4.5:1 ratio as body text.
  values: WCAG 1.4.3 (AA). ::placeholder { color: <token at 4.5:1 or more> }. Truly disabled controls are exempt from contrast minimums.
  why: Placeholders often carry format hints that users must read.
  check: Measure the computed ::placeholder colour against the input background.
- **A11-41** `must` `std` Give control boundaries, meaningful icons, state indicators and chart marks at least 3:1 against adjacent colours.
  values: WCAG 1.4.11 (AA). A border needs 3:1 only where it is what identifies the control. Inactive controls and unmodified browser defaults are exempt. Applies to input borders, checkbox and switch outlines, icons that carry meaning, focus rings and chart segments.
  why: A control whose edge or state cannot be seen cannot be found or read.
  check: Measure input border colour against the page surface; measure standalone icon colour against its background.
- **A11-42** `should` `consensus` Measure contrast on the real surface, at the rendered size and weight, for every state and theme.
  values: Check default, hover, active, selected and error states; text on images and translucent or blurred surfaces; light and dark themes. Report each failure as measured ratio against required ratio. On translucent or blurred panels measure against the brightest region of the backdrop, and add a scrim under the text when it fails. On textured or gradient surfaces measure the rendered result. Automated engines skip text over images and gradients, so check those by hand. Scroll-scrubbed text can come to rest at any scroll position, so words not yet revealed meet the text contrast floor too: dim them no lower than 4.5:1 (3:1 for large text) and reveal to full ink. A blend mode is not a scrim: text set with mix-blend-mode (difference, exclusion and the like) over media takes a different colour over each tone, so we work out or sample the blended colour over each region the text crosses and hold each to the text ratio (COL-22). Meng To's editorial-portfolio-chapters demo shows the failure: its difference-blended headline crosses a multi-tone hero.
  why: A pair that passes on white can fail on a tinted card, on hover, over an image or in dark mode.
  check: For each text token list every background token it can sit on and compute each ratio. Stop a scroll-scrubbed reveal halfway and measure the dimmest unrevealed word. For blended text, sample the rendered text and its ground in the lightest and darkest regions it crosses.
- **A11-43** `must` `std` Never signal meaning by colour or motion alone; add text, an icon, a shape, a pattern or an underline.
  values: WCAG 1.4.1 (A). Status: icon plus label. Errors: icon plus message. Charts: direct labels, shapes or patterns, and no red/green-only pairs. Chart second encodings: solid, dashed and dotted lines for series; patterns or outlines for bars; marker shapes for scatter; printed values in heatmap cells; signed values and arrows for change. Toggles differ by fill, shape or an inner mark. A moving glow is never the only loading or selection cue.
  why: About one man in twelve of Northern European descent has a red-green deficiency, and colour is absent in greyscale and replaced by the user's palette in forced colours mode.
  check: View the page in greyscale: every status, error, selection and chart series is still distinguishable.
- **A11-44** `should` `std` Underline links inside body text, or give them 3:1 contrast against surrounding text plus a non-colour cue on hover and focus.
  values: WCAG 1.4.1 (A), technique G183: 3:1 between link and surrounding text is sufficient. The current G183 text does not require the hover and focus cue; we keep it as a default. The link colour still needs 4.5:1 against the background under 1.4.3 (AA).
  why: Colour alone does not mark a link for users who cannot see the hue difference.
  check: Inspect a in running text: text-decoration-line is underline, or the link-to-text ratio is at least 3:1 and hover and focus add a non-colour cue.
  unless: Links that page design and context make evident, such as navigation.
- **A11-45** `should` `std` Test in forced-colours mode and keep system colours; never set forced-color-adjust: none on controls.
  values: @media (forced-colors: active) { … }; system colours such as Highlight, ButtonText, CanvasText. Colours are replaced with system colours, box-shadow and text-shadow are forced to none, and gradient backgrounds are removed, so state needs a border or outline. Example: [aria-selected="true"] { outline: 2px solid Highlight; outline-offset: -2px }; .button { border: 2px solid currentColor }; .card { border: 1px solid CanvasText }; links underlined. Draw icons as inline SVG in currentColor. Consider hiding decorative canvas, WebGL and shader layers under forced-colors: active and prefers-reduced-transparency: reduce, leaving the static background in place (Meng To).
  why: Windows high-contrast users replace the palette, and custom overrides bring back the colours they removed.
  check: Emulate forced-colors: active in DevTools rendering: every control boundary, focus ring and selected state remains visible.
  unless: Chart marks may set forced-color-adjust: none when every mark is repainted in system colours and series differ by dash pattern or outline.
- **A11-46** `should` `consensus` Honour prefers-contrast: more with stronger text, solid surfaces and defined borders, set separately for light and dark themes.
  values: @media (prefers-contrast: more) { … }. Widen lightness gaps by at least 0.15 OKLCH L, for example blue-600 to blue-900 in light and blue-400 to blue-200 in dark. Under prefers-reduced-transparency: reduce, make translucent surfaces solid and drop backdrop-filter; the query has limited browser availability, so treat it as an enhancement. Native equivalents: thicken custom strokes under Bold Text, give button-like views a visible shape under Button Shapes, opt photos and video out of Smart Invert, and show the first frame when animated images are off.
  why: Users who ask for more contrast need more than the AA minimum on text and edges.
  check: Emulate prefers-contrast: more and prefers-reduced-transparency: reduce: borders appear and blur is removed.
- **A11-47** `consider` `practice` Gate releases on WCAG 2 ratios and add APCA Lc values as a second reading on mid-tone and dark surfaces.
  values: APCA: compare the absolute Lc value by use; body text aims near Lc 75 to 90. APCA large text starts at 36px regular or 24px bold.
  why: WCAG 2 is the conformance standard, while APCA predicts perceived legibility better where the ratio misleads.
  check: Record both figures for each text pair; any pair failing WCAG 2 fails regardless of its Lc.
