# Color: Dark mode and theming
Dark is a second palette with its own tuning.

- **COL-52** `must` `consensus` Build the dark palette on purpose: swap semantic roles, then tune and remeasure every pair.
  values: :root{--bg:var(--neutral-50)} .dark{--bg:var(--neutral-950)}; design both themes together; recipe: tinted dark paper, lighter steps for elevation, tinted light ink, lighter and less saturated accent, hue unchanged
  why: Inverting or mirroring the light ramp gives harsh contrast, neon accents and dark steps that collapse together.
  check: No filter: invert; dark tokens are not the light list reversed one for one.
- **COL-53** `should` `consensus` In dark themes, show elevation with lighter surfaces of one hue.
  values: base e.g. #121212; raised steps about +7%, +9%, +12% lightness; same hue for all surfaces; about +3% L per elevation level in OKLCH; on iOS use system background sets, which lighten on raised surfaces Apple calls the two sets base and elevated; Material 3 uses tonal overlays that strengthen with elevation, with shadows as a second cue.
  why: Shadows barely register on dark grounds, so lightness has to carry depth.
  check: Each higher layer has a higher L than its parent.
- **COL-54** `should` `consensus` Use a near-black base with tonal steps between page, panel and raised surfaces.
  values: base #0a0a0a-#171717, optionally tinted warm or cool to suit the brand
  why: Flat pure black leaves no room for a darker shadow or a clear surface hierarchy.
  check: Grep dark tokens for #000 as the page background.
  unless: OLED-first products that choose true black on purpose.
- **COL-55** `should` `consensus` Set dark-theme text in off-white.
  values: #E0E0E0 to #EDEDED, or white at 87% alpha on a solid surface; #ededed on #0a0a0a is 16.9:1; ink L 0.92-0.96
  why: Pure white on near-black glares and tires the eye over long reading.
  check: Grep dark tokens for color: #fff on body text.
- **COL-56** `should` `consensus` Lower chroma and retune lightness for accent and status colours on dark, then remeasure.
  values: one or two steps less vivid; saturation down 10-20%; chroma down 0.02-0.04 and L up 0.05-0.10; #2563eb on #0a0a0a is 3.8:1 and fails
  why: Colours that pass on white vibrate or fail on dark surfaces.
  check: Dark accent C is lower than light accent C; every pair is remeasured.
- **COL-57** `should` `practice` Build dark themes as a full tonal system and confine vivid accents to signals.
  values: vivid accent on status dots, progress, active borders, focus and key labels only
  why: Black plus neon has no surface hierarchy, and an accent flooded across surfaces stops marking state.
  check: List the dark theme's surface tokens and their chroma: surfaces stay low-chroma neutrals. Count vivid-accent uses and verify each is one of the named signal roles (status dots, progress, active borders, focus, key labels); a vivid accent used as a surface fill is a failure.
- **COL-58** `should` `practice` Use one theme-switching mechanism for every token.
  values: one of: prefers-color-scheme, a .dark class or data-theme attribute, or light-dark() with color-scheme light-dark() works only where color-scheme: light dark is set; Chrome 123, Firefox 120, Safari 17.5.
  why: Mixing a media query with a class leaves a half-themed page when the user overrides the system setting.
  check: Grep for tokens defined under both @media (prefers-color-scheme) and .dark.
- **COL-59** `should` `std` Set color-scheme on the root element to match the active theme.
  values: html{color-scheme:dark} or :root{color-scheme:light dark}; <meta name="color-scheme" content="light dark"> Place the meta tag before any CSS so the first paint uses the right scheme.
  why: Scrollbars, form controls and other browser-drawn parts then render with correct colours.
  check: getComputedStyle(document.documentElement).colorScheme matches the theme.
- **COL-60** `should` `practice` Follow the system colour scheme by default, offer a manual toggle, and never switch theme on scroll.
  why: Some users want a mode that differs from the OS, and a scroll-driven flip disorients.
  check: Toggle the OS setting and the in-app control; both work and the choice persists.
  unless: Native Apple apps: HIG says to avoid an app-specific appearance setting and follow the system. A media-focused app may be dark only.
- **COL-61** `should` `practice` Set explicit background-color and color on native select elements.
  values: select{background-color:var(--surface);color:var(--text)}
  why: Windows dark mode otherwise renders option lists with unreadable contrast.
  check: Open a select on Windows in dark mode.
- **COL-62** `consider` `practice` Style ::selection from the palette.
  values: ::selection{background:var(--accent-a5);color:var(--text)}
  why: The default selection blue clashes with a tuned theme.
  check: Select text in both themes and check legibility.
- **COL-63** `should` `practice` Verify borders, dividers and state changes stay visible in both themes.
  why: An edge tuned for one theme disappears in the other.
  check: Screenshot each component in both themes and compare edges.
- **COL-64** `should` `std` Supply dark-theme variants of images, illustrations and logos, or dim them.
  values: filter: brightness(0.9) on images with white backgrounds
  why: Bright media on a dark page glares, and dark logos vanish.
  check: Check every logo and illustration on the dark surface.
- **COL-77** `consider` `practice` Set accent-color so native checkboxes, radios, ranges and progress bars carry the brand accent.
  values: :root { accent-color: var(--accent) } Support: Chrome 93, Firefox 92, Safari 26.2; Safari 15.4 to 26.1 and Chrome for Android tint controls without keeping minimum contrast, so it is not Baseline (MDN browser-compat-data).
  why: Unstyled native controls render in the browser default blue beside a themed interface.
  check: Render a native checkbox and range input and compare their fill with the primary button.
- **COL-86** `must` `std` Declare color-scheme: light dark on the root before using light-dark() in any token.
  values: :root { color-scheme: light dark } --bg: light-dark(#fff, #111); a manual toggle sets color-scheme: light or dark on the root
  why: light-dark() returns its first colour everywhere unless the element has a colour scheme that can be dark.
  check: grep light-dark(; the root or an ancestor must set color-scheme.
- **COL-87** `must` `std` On Apple platforms, give every custom colour light, dark and increased-contrast variants, even in a single-appearance app.
  values: Asset catalog Color Set with Any, Dark and High Contrast appearances; the increased-contrast variant must differ visibly
  why: Apple HIG requires colours to work in all three contexts, and Liquid Glass adapts between light and dark on its own.
  check: Turn on Increase Contrast in light and dark; every custom colour changes and text stays legible. Markup drawn over a PDF or photo keeps its colours when the appearance switches.
  unless: Ink and markup that people draw on top of existing content such as a PDF or a photo, which keep fixed colours in every appearance so the marks stay visible.
