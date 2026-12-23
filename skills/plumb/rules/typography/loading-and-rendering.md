# Typography: Loading and rendering
A font that loads late, shifts the layout or silently fails undoes every other choice.

- **TYP-60** `should` `consensus` Load every weight and style the design uses, and nothing else.
  values: At most 4 font files; warn above 160 KiB; font-synthesis: none only on display and icon faces Define weight tokens only for weights the loaded files contain.
  why: Missing faces get synthesized with distorted letterforms, and unused files cost bytes.
  check: Compare font-weight values in CSS with the weights declared in @font-face; check the network panel for font files no element uses. Set font-synthesis: none in a test build; any text that changes was using a synthesized bold or italic.
- **TYP-61** `should` `std` Declare font-display on every @font-face: swap by default, optional where any layout shift is unacceptable.
  values: swap: a very short block period (the spec recommends 100ms or less; web.dev's table lists 0ms), then swaps whenever the font arrives. fallback: about 100ms block, 3s swap window. optional: about 100ms block, no swap. block: 2 to 3s of invisible text. web.dev suggests swap for brand type and optional for body text.
  why: Without it text can stay invisible while the font downloads.
  check: Find @font-face blocks that lack font-display.
- **TYP-62** `should` `std` Pair each web font with a metric-matched fallback face.
  values: @font-face { font-family: 'Inter Fallback'; src: local('Arial'); size-adjust: 107%; ascent-override: 90%; descent-override: 22%; line-gap-override: 0% } (generate the numbers from the font files; do not guess) Pick a fallback of the same class (sans for sans, serif for serif). Support: size-adjust in Chrome 92, Firefox 92, Safari 17. ascent-override, descent-override and line-gap-override in Chrome 87 and Firefox 89 only; Safari has not shipped them, so there only size-adjust applies.
  why: A fallback with different metrics reflows the page when the web font arrives.
  check: Block the font request and reload; text should occupy the same lines and height.
- **TYP-63** `must` `consensus` Verify in the rendered page that the intended font loaded.
  values: Automation: CDP CSS.getPlatformFontsForNode returns the face that painted each node.
  why: A failed font request silently turns the whole design into its fallback.
  check: document.fonts.check('1em "Family Name"') returns true; the DevTools Rendered Fonts panel names the intended family. Verify before judging any screenshot; the first name in font-family proves nothing.
- **TYP-64** `consider` `consensus` Choose a variable font when using several weights or custom axes, and static files for one or two weights.
  values: CSS font-weight accepts any number from 1 to 1000, such as 450 or 550; a variable font renders the part of that range its wght axis covers.
  why: A variable file is not automatically smaller, but it removes weight-swap jumps and allows in-between weights.
  check: Count the weights and custom axes each family renders. Three or more weights or any custom axis: serve a variable font covering the range. One or two weights: serve static files. Compare transferred bytes for the choice.
- **TYP-65** `should` `consensus` Set antialiased font smoothing once on the root element.
  values: html { -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale }
  why: macOS otherwise renders text heavier than designed, and per-element settings are inconsistent.
  check: Computed -webkit-font-smoothing on html is antialiased; no per-element overrides.
  unless: Both properties are non-standard and act only on macOS; MDN advises against relying on them, so treat this as a cosmetic house choice.
- **TYP-103** `should` `std` Serve web fonts as WOFF2 and subset large families with unicode-range.
  values: src: url(font.woff2) format('woff2'); unicode-range per script. Latin fonts hold roughly 100 to 1,000 glyphs, CJK over 10,000. Check the font license before subsetting.
  why: WOFF2 compresses about 30 percent better than WOFF, and subsets keep unused glyphs off the wire.
  check: Network panel shows only .woff2 font requests.
- **TYP-104** `should` `practice` Preload only fonts needed for first paint, and preconnect to a third-party font origin with crossorigin.
  values: <link rel="preload" as="font" type="font/woff2" crossorigin href="...">; <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>. Inline @font-face declarations in the document head where possible.
  why: Preloading takes bandwidth from other resources and ignores unicode-range, so it pays off only for critical files.
  check: List the preload links: each as=font preload is a file needed for first paint (verify against what renders above the fold) and carries type and crossorigin. Third-party font origins have a preconnect with crossorigin. Load the page and confirm no font double-fetches and no CORS warnings.
