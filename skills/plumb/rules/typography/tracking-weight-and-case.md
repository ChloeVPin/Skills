# Typography: Tracking, weight and case
Spacing and weight need different settings at different sizes.

- **TYP-24** `should` `consensus` Set letter-spacing in em by size: negative on large headings, zero on body, slightly positive on small text.
  values: 24px and up: -0.01em to -0.02em; display 48px and up: to -0.03em; body: 0; 12px and below: +0.01em Regular-width display faces take -0.02em to -0.04em; condensed or very heavy faces take 0 to -0.015em. Set tracking per size step, never one value for all headings.
  why: Default tracking looks loose as type grows and cramped when tiny, and em scales with size.
  check: grep letter-spacing values in px; inspect computed letter-spacing on h1 and on body.
  unless: Faces with optical sizes or built-in size tracking, such as SF Pro, which the system already tracks positive above 24pt.
- **TYP-25** `must` `consensus` Never track tighter than -0.04em, and stop before any two glyphs touch.
  why: Crushed tracking destroys letter shapes and is a common fault in generated hero text.
  check: Zoom the rendered heading to 400% and inspect pairs such as 'rn', 'tt' and 'ff'.
- **TYP-26** `should` `consensus` Leave body text at normal tracking, and never exceed 0.05em on running text.
  why: Wide tracking breaks word shapes and slows reading.
  check: Computed letter-spacing on p, li and td is 0 or normal.
- **TYP-27** `should` `research` Track short uppercase labels at 0.05em to 0.08em.
  values: letter-spacing: 0.05em on a 12px uppercase label Uppercase display type over 40px: 0 to +0.03em.
  why: Capitals set at default spacing look cramped at small sizes.
  check: grep uppercase label styles: letter-spacing computes between 0.05em and 0.08em; uppercase display type over 40px sits at 0 to +0.03em. Flag values outside either band.
- **TYP-28** `should` `consensus` Default labels, buttons and headings to sentence case, and use uppercase labels sparingly, never above every heading.
  values: Default label: body face, one step smaller, sentence case, no tracking.
  why: A tracked uppercase eyebrow over each section is the most common template signature.
  check: Count elements with text-transform: uppercase; flag one sitting before most h2 elements, and any that repeats the headline.
- **TYP-29** `must` `research` Never set sentence-length text in capitals.
  values: Flag 80 or more characters of running uppercase Capitals stay under one line.
  why: Readers recognize words by shape, and capitals remove it.
  check: Scan string files and rendered pages for runs of 80 or more characters set in capitals (literal uppercase, text-transform: uppercase or small-caps). Each hit must sit on one line as a label; any multi-line uppercase block is a failure.
- **TYP-30** `should` `consensus` Store strings in natural case and apply capitals with text-transform.
  values: text-transform: uppercase
  why: Screen readers and translators get real words, and a restyle needs no copy edit.
  check: grep source strings for words of four or more capitals that are not acronyms.
- **TYP-31** `must` `consensus` Use weight 400 or heavier below 18px, and weights 100 to 300 only at 28px and above.
  why: Thin strokes vanish at small sizes, more so on low-density screens.
  check: Flag computed font-weight under 400 on any element smaller than 28px.
- **TYP-32** `should` `opinion` Avoid an italic word or an oversized italic serif as the device that makes a headline feel editorial.
  values: Also covers a single word set in a second color, weight, highlight or underline. Set the whole headline one way, and keep two faces out of one headline.
  why: Both have become reflexive moves in generated landing pages.
  check: Scan headlines for a single italic word, an oversized italic serif, or one word changed by colour, weight, highlight or underline against the rest of the headline. Each is a failure unless the context is a real editorial setting, a quote or a title of works; two faces in one headline are always a failure.
  unless: Real editorial contexts, quotes and titles of works.
- **TYP-78** `should` `practice` Give any uppercase display heading that can wrap a line-height of at least 1.0.
  values: line-height 1.02 to 1.08 recommended for wrapping caps
  why: Below 1.0, capitals on one line collide with the line above as soon as the heading wraps.
  check: At 320px find uppercase headings that render on two or more lines and read line-height / font-size.
  unless: A caps lockup that cannot wrap at 320px.
- **TYP-79** `should` `practice` Convert design-file type units before writing CSS: percent tracking becomes em, percent line-height becomes a unitless number.
  values: letter-spacing -2% becomes -0.02em; line-height 150% becomes 1.5
  why: CSS reads a percent letter-spacing differently or drops it, so a pasted value silently changes the design.
  check: grep letter-spacing values ending in % and line-height values ending in %.
- **TYP-80** `should` `research` Emphasize with bold or italic, never both on the same words, and use bold only in sans-serif UI text.
  why: Stacked emphasis shouts, and many sans italics are too faint to register as emphasis.
  check: Find elements whose computed style has both font-style: italic and font-weight 600 or more.
- **TYP-81** `consider` `research` Use small caps only when the font ships real small-cap glyphs.
  values: font-variant-caps: small-caps; font-synthesis-small-caps: none; add 0.05em tracking. System UI fonts ship none.
  why: Browsers fake missing small caps by shrinking capitals, which leaves thin, pale letters.
  check: Set font-synthesis-small-caps: none; if the text falls back to lowercase, the font has no small caps.
- **TYP-82** `consider` `opinion` Pull large headlines left by about 0.05em so round or diagonal first letters line up with the text below.
  values: margin-left: -0.05em (range -0.04em to -0.06em) on display sizes
  why: Side bearings grow with size, so a 96px headline starts visibly inside the edge of the body text.
  check: Draw a vertical guide on the body text edge; the first stroke of the headline should touch it.
- **TYP-101** `consider` `research` Set text read at a glance large and in a regular-width face; avoid condensed faces there.
  values: Applies to single words read in a glance (dashboards, watches, car displays). In that study uppercase single words were read faster than lowercase; this does not extend to sentences.
  why: In an NN/g-reported study condensed text took 11.2 percent longer to read at a glance, and smaller text was slower.
  check: For glance surfaces (dashboards, watches, car displays), measure text sizes and face widths: text read at a glance is large and set in a regular-width face. Flag condensed faces or small sizes on those elements; single-word uppercase is acceptable there, sentences are not.
