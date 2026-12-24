# Color: Contrast
Measure every pair where it actually renders.

- **COL-22** `must` `std` Hold normal text to 4.5:1 and large text to 3:1 against its background in every theme.
  values: 4.5:1 body; 3:1 for large text, meaning 18pt (24px) or 14pt bold (about 18.66px) and up; placeholders, secondary text and text in hover or focus states count; ratios are never rounded, so 4.499:1 fails; #999 on white is 2.85:1
  why: This is the WCAG 2 AA floor, and muted text in dark themes commonly falls under it.
  check: Run an automated contrast audit in light and dark; spot-check muted and placeholder text.
  unless: Disabled controls, pure decoration and logotypes.
- **COL-23** `must` `std` Give input boundaries, focus rings, icons that carry meaning and chart marks at least 3:1.
  values: 3:1 against adjacent colours; a Tailwind 300-step border on white is under 3:1; #e5e5e5 on white is 1.26:1; covers toggle tracks and knobs, check marks and radio fills. A boundary needs 3:1 only when it is what identifies the control; pure dividers, disabled controls and unmodified browser-default styles are exempt. Hover changes need no 3:1 step.
  why: Non-text parts needed to find or operate a control must be visible, and decorative border steps are too pale.
  check: Measure the input border colour against the surface behind it.
- **COL-24** `must` `std` Measure contrast against the surface the element sits on, including cards, overlays and translucent layers.
  values: for translucent headers and scrims, test against the lightest and darkest content that can scroll behind; measure the composited colour after alpha and opacity; the same hex at 80% alpha is a different colour
  why: Measuring against the page when text sits on a card or mixed colour gives the wrong number.
  check: Read computed colours from the rendered page; composite any alpha before measuring.
- **COL-25** `must` `std` Check every semantic foreground and background pair in every theme and every state.
  values: states: rest, hover, active, focus, selected, disabled, error; dark-theme pass also covers images, charts, shadows, focus rings, visited links and the flash of the wrong theme at load WCAG 1.4.3 covers text in hover and focus states; disabled controls are exempt.
  why: WCAG 1.4.3 also covers hover and focus text, and Apple asks for sufficient contrast in all appearances.
  check: Generate a pair-by-state matrix per theme and measure each cell.
- **COL-26** `should` `practice` Fix a failing pair by changing lightness only, holding hue and chroma.
  values: failing oklch(0.65 0.09 250) on oklch(0.75 0.05 250), 1.45:1; fixed oklch(0.35 0.09 250), 5.10:1
  why: Lightness drives contrast, and holding hue stops a fix from becoming a palette change.
  check: Diff the fix: only the L channel changed.
  unless: The new lightness falls outside the gamut; then lower the chroma as well, and still hold the hue.
- **COL-27** `should` `practice` Choose dark or light text on a fill by measuring both options.
  values: oklch(65% 0 0): black 6.49:1, white 3.23:1; WCAG 2 neutral crossover near L 0.56; APCA can prefer the other polarity, so check it too; APCA Lc is a second reading, never a pass on its own: white on #f97316 is Lc 58 but 2.8:1. contrast-color() reaches 7:1 only on fills with luminance under 0.1 or over 0.3; give mid-tone fills an explicit on-colour token APCA is not part of WCAG 2.x. Its own documentation calls it beta and a candidate for WCAG 3, which is not yet a standard, so only the WCAG 2 ratio decides conformance. contrast-color() returns only black or white and is Baseline 2026 (Chrome 147, Firefox 146, Safari 26); MDN shows it picking unreadable black on #2277d3.
  why: Fixed lightness thresholds miss, because the crossover depends on the metric and the hue.
  check: Compute both ratios in code and pick the higher passing one.
- **COL-28** `must` `std` Verify button labels against their fill at 4.5:1, and use dark text on light fills such as yellow.
  values: solid fills on the 600 step; green and amber can still fail at 600; fail any label within 5% lightness and 0.05 chroma of its fill
  why: White on a mid-tone brand fill often fails; white on #3b82f6 measures 3.68:1.
  check: Measure label against fill for every solid button variant.
- **COL-29** `should` `practice` Keep the brand colour exact and move fills to a darker ramp step when white text fails on it.
  values: #3b82f6 stays as the 500 step; fills use 600; split roles when the brand hue is weak on controls: --brand #00AEEF for identity, --action #0047BB for buttons and links
  why: The brand value is often contractual, so change the role it plays and leave the value alone.
  check: The brand hex appears unchanged in the ramp; solid-fill tokens point at a passing step.
- **COL-30** `should` `practice` Keep body text off mid-lightness backgrounds.
  why: Near L 0.75 even pure black reaches only about APCA Lc 60, and APCA asks for at least Lc 75 for body text.
  check: For each surface token that holds paragraphs, compute the APCA Lc of black and of white text on it; at least one reaches 75.
  unless: Short labels on solid fills that pass 4.5:1.
- **COL-31** `should` `practice` In tinted callouts, colour the background and icon with the role and keep body copy neutral.
  why: Tinted prose on a tinted panel reads as decoration.
  check: Computed text colour inside alerts equals the neutral text token.
- **COL-32** `must` `std` Place text over photos or gradients only on a calm region, solid box or scrim, and measure the worst spot.
  values: scrim: black or ink at 30-55% opacity under light text, confined to the text area; under dark text over a live 3D scene, a gradient in the page colour between canvas and copy, densest on the side that holds the copy and running top-down when the copy stacks (Meng To's example: near 94% opacity at the edge, 86% at 28% width, 29% at 65%); measure at the lightest image point under light text and the darkest under dark text
  why: Contrast varies across an image, so one measurement does not describe it.
  check: Sample the lightest and darkest pixels under the text at every breakpoint and crop, and over a moving scene with the camera at both extremes.
- **COL-33** `should` `practice` Give hover, active and focus states more contrast than the resting state.
  values: WCAG 1.4.11 does not require a 3:1 change on hover, but the component must not lose contrast with the colours next to it.
  why: A state change that lowers contrast is hard to notice.
  check: Compare contrast of rest and hover against the surface; hover is higher, unless the resting state is already at the maximum, as a black button on white is.
- **COL-34** `consider` `practice` Use the OKLCH lightness gap as a first estimate, then confirm by calculation.
  values: background L > 0.85 needs foreground L < 0.45; background L < 0.25 needs foreground L > 0.75
  why: The gap predicts contrast quickly but does not replace a measurement.
  check: For each pair judged by the lightness-gap estimate, run the full contrast computation and record estimate beside measured ratio. The pass or fail comes from the computed ratio; the estimate is logged only as the first pass.
- **COL-75** `should` `practice` Keep gradient text to one hue family, and check contrast at the weakest stop.
  values: stops within 40 degrees of OKLCH hue, both stops tokens; examples: #FFFFFF to #9B9B9B on dark, #000000 to #666666 on light
  why: A gradient is only as readable as its weakest end, and a hue sweep across letters reads as decoration.
  check: grep for background-clip: text; measure each stop against the ground at 4.5:1, or 3:1 for large text.
- **COL-76** `should` `std` Remap role tokens under prefers-contrast: more so small text reaches 7:1 and translucent surfaces turn opaque.
  values: @media (prefers-contrast: more) { :root { --text-muted: var(--text); --border: var(--text-muted) } }; small text 7:1; opaque borders and surfaces. Native: supply an increased-contrast variant of every custom colour, such as system blue 0,136,255 becoming 30,110,244 in light. 7:1 is the WCAG 1.4.6 (AAA) figure, and Apple HIG asks custom colours to aim for it on small text. prefers-contrast: Chrome 96, Firefox 101, Safari 14.1.
  why: People who ask the system for more contrast get nothing from a theme that ignores the request.
  check: Emulate prefers-contrast: more in devtools, or turn on Increase Contrast and Reduce Transparency together, and remeasure muted text and borders.
- **COL-79** `consider` `std` For WCAG AAA or small text in custom colours, raise text contrast to 7:1 and large text to 4.5:1.
  values: 7:1 normal text; 4.5:1 for 18pt or 14pt bold and larger; same exemptions as 1.4.3
  why: WCAG 1.4.6 (AAA) sets these ratios, and Apple HIG asks custom colour pairs to aim for 7:1 on small text.
  check: For projects targeting AAA, run the contrast audit at 1.4.6 thresholds: 7:1 for normal text and 4.5:1 for large text (18pt, 14pt bold and up). List every pair that passes AA but fails AAA; apply the same exemptions as 1.4.3.
  unless: Projects that target AA only.
- **COL-80** `must` `std` Treat contrast thresholds as hard floors and never round a measured ratio up to pass.
  values: Compare the unrounded ratio in code: ratio >= 4.5, ratio >= 3
  why: WCAG states that 4.499:1 does not meet 4.5:1 and 2.999:1 does not meet 3:1.
  check: Audit scripts compare raw floats; no toFixed() or Math.round() before the comparison.
- **COL-81** `must` `std` Give check marks, radio dots, toggle knobs and other state indicators 3:1 against the colours beside them.
  values: Check mark against box fill; knob against track; track against page; selected tab indicator against the bar
  why: WCAG 1.4.11 (AA) covers the parts that show a control state, and a state shown by hue alone also fails 1.4.1.
  check: Measure each indicator against its adjacent colour in the checked and unchecked states, in every theme.
  unless: Disabled controls.
- **COL-82** `must` `std` Use WCAG 2 contrast ratios to claim conformance, and treat APCA Lc values as an extra design reading.
  values: APCA guidance levels: Lc 90 preferred body text; Lc 75 minimum body; Lc 60 other content text; Lc 45 headlines; Lc 30 minimum for placeholder and disabled text; Lc 15 minimum for visible non-text. A pair can pass one metric and fail the other; ship only pairs that pass WCAG 2.
  why: APCA is not part of WCAG 2.x; its authors describe it as beta and a candidate for the unfinished WCAG 3.
  check: Every audited pair records its WCAG 2 ratio; any APCA figure sits beside it, never instead of it.
- **COL-83** `should` `std` Keep the interface usable in forced-colors mode: use system colour keywords and replace shadow-only edges with borders.
  values: @media (forced-colors: active) { .button { border: 2px solid ButtonText } }; keywords: Canvas, CanvasText, ButtonText, LinkText, Highlight. Make small fixes only; do not build a separate design. forced-color-adjust: none only where colour is the content, such as a swatch. Forced colours also set a gradient background-image to none, so a border drawn as a gradient on a masked pseudo-element vanishes: under forced-colors: active give the card a real 1px border in CanvasText and hide the decorative ring and glow (Meng To's gradient-border-flashlight demo). A gradient border built on a transparent real border (SUR-29's recipe) keeps its edge.
  why: Forced colours override author colours and remove box-shadow and non-URL background images.
  check: Emulate forced-colors: active in devtools; every control keeps a visible edge, focus ring and state.
