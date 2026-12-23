# Surfaces: Translucency and texture
Blur, glass and texture need a functional reason.

- **SUR-36** `should` `consensus` Use blur and glass only where layers truly overlap: chrome that content scrolls under, or a dismissed background.
  values: backdrop-filter: blur(20px) saturate(180%) on sticky bars and sheets; native apps: use the system materials instead of a hand-built glass effect; on the web apply glass only over a busy backdrop; backdrop-filter is Baseline since September 2024; add -webkit-backdrop-filter for older Safari
  why: Decorative glass costs contrast and rendering time, and depth without real layering is ornament.
  check: Grep backdrop-filter; each use sits over scrolling or dismissed content.
- **SUR-37** `should` `practice` Design a translucent panel text-first, with a tinted backing that stays legible when blur is unavailable.
  values: e.g. fill rgba(15,23,42,.45), text #e2e8f0; body text no darker than #cbd5e1; panel parts: backdrop blur with saturate, translucent fill at alpha 0.08 to 0.18, a hairline edge brighter than the fill, layered shadow
  why: Glass that depends on blur becomes unreadable when the background changes or the filter is unsupported.
  check: Disable backdrop-filter in dev tools and re-measure text contrast over the busiest background.
- **SUR-38** `should` `practice` Never stack one translucent surface on another.
  why: Stacked translucency compounds whatever is behind and destroys legibility.
  check: Check ancestors of each backdrop-filter element for another one.
- **SUR-39** `should` `practice` Give each component one decorative treatment, never blur, glow, gradient, border, shadow and noise together.
  why: Layers doing the same decorative job compete with the content.
  check: Count effects per component: gradient border, inner ring, glow, noise; expect at most one beyond its edge.
- **SUR-40** `should` `practice` Use grid, stripe or noise backgrounds only when the subject calls for them, and keep texture under 5% opacity.
  values: texture opacity < 0.05
  why: A decorative grid is generic tech texture, and strong texture costs reading.
  check: Grep repeating-linear-gradient and grid backgrounds behind heroes.
  unless: A real canvas, map, blueprint or measuring tool.
- **SUR-41** `should` `practice` Build decorative layers as pseudo-elements with content set, a positioned parent and a z-index behind the label.
  values: parent{position:relative;z-index:1} ::before{content:'';position:absolute;inset:0;z-index:-1}
  why: A pseudo-element without content does not render, and without a positioned parent it anchors to a distant ancestor.
  check: Grep ::before and ::after blocks missing content.
- **SUR-42** `consider` `practice` Fade to transparent with several colour stops along an easing curve.
  why: A plain two-stop fade to transparent shows a visible edge.
  check: grep gradients that fade to transparent: flag two-stop fades. Each fade carries several colour stops along an easing curve. Render side by side with a two-stop fade and confirm no visible edge remains.
- **SUR-71** `consider` `practice` Build a progressive blur from stacked backdrop-filter layers, each masked to its own band.
  values: blur 0.5, 1, 2, 4, 8, 16, 32, 64px; each layer masked over overlapping 12.5% bands; pointer-events: none; z-index below modals
  why: A single blur ends in a hard line, while stacked bands fade the blur into the content.
  check: Inspect the blur component: stacked backdrop-filter layers stepping through the documented values (0.5, 1, 2, 4, 8, 16, 32, 64px), each masked to its own overlapping band of about 12.5%, pointer-events: none, z-index below modals. Render and confirm no hard blur line. Dense tools and low-power targets may use one solid bar instead.
  unless: Dense tools and low-power targets, where one solid bar is cheaper.
- **SUR-72** `consider` `practice` Give the fixed or sticky element at each viewport edge its own opaque background-color.
  values: Sample point: edge centre, 4px inside; strip more than 10px deep; fallback is the body background; colour body only, not html and body differently
  why: An opaque background at each edge gives the browser one clear colour to show. Safari 26 on iOS appears to tint its status and address bars from the element at the centre of each edge, though Apple does not document it.
  check: Read the computed background-color of the fixed or sticky element at each viewport edge: it is set and fully opaque. Where a device with Safari 26 on iOS is to hand, compare the top and bottom browser bars with the header and footer colours; Apple does not document this tinting, so treat a mismatch as a prompt to look, not a failure.
- **SUR-87** `should` `std` In native Apple apps, keep Liquid Glass on the control and navigation layer and out of the content layer.
  values: Glass: tab bars, toolbars, sidebars, a few key custom controls. Content layer: standard materials (ultra-thin, thin, regular, thick)
  why: Glass marks what floats above content, so glass inside the content blurs that hierarchy.
  check: List the views that use a Liquid Glass effect; each one is navigation, a control, or a system alert or popover.
  unless: Sliders and toggles, which take a glass look while pressed, and tvOS image views and buttons in focus.
- **SUR-88** `should` `std` Use the more opaque material wherever a translucent surface holds much text or fine detail.
  values: Regular glass for alerts, sidebars and popovers; clear glass only over photos and video, with a 35% dark dimming layer when the content behind is bright
  why: Thicker materials give text more contrast, while thin ones mainly keep the background in view.
  check: Place the surface over the brightest and busiest content it can meet and check text contrast.
- **SUR-89** `should` `std` Choose a system material by its stated purpose, never by the colour it happens to show.
  values: Match the material or vibrancy style to its documented use; put system vibrant colours on top of it; Windows 11: background Acrylic on transient, light-dismiss surfaces such as flyouts and context menus; in-app Acrylic on supporting panes that overlap content, such as a navigation pane; Smoke only to dim what lies beneath a modal dialog; Mica, an opaque material tinted with the desktop colour that shows active and inactive window states, as the base layer behind the app's long-lived main window (Microsoft Learn, Mica material)
  why: System settings change how a material looks, so a choice made by eye breaks on another device or setting.
  check: Turn on Reduce Transparency and Increase Contrast and confirm the surface still reads correctly. On Windows, list each surface's backdrop: background Acrylic appears only on light-dismiss surfaces, in-app Acrylic only on supporting panes, and Mica on the main window.
  unless: Web interfaces, which have no system materials.
- **SUR-94** `should` `std` Give every element that uses backdrop-filter a partly transparent background.
  values: background-color: rgb(255 255 255 / .3); backdrop-filter: blur(10px)
  why: The filter acts on what lies behind the element, so an opaque background hides the effect completely.
  check: Grep backdrop-filter and check the computed background alpha of each match is below 1.
