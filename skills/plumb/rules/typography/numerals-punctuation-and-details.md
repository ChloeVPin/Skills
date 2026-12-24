# Typography: Numerals, punctuation and details
Small settings that separate finished text from default text.

- **TYP-44** `must` `consensus` Apply tabular numerals to numbers that update in place or align in columns.
  values: font-variant-numeric: tabular-nums Numeric table columns: font-variant-numeric: tabular-nums lining-nums, right-aligned.
  why: Proportional digits make columns ragged and make changing values jitter.
  check: Counters, timers, prices and numeric table cells compute tabular-nums; animate a counter and watch for width change.
  unless: Phone numbers, version numbers and figures in prose stay proportional.
- **TYP-45** `should` `practice` Align numeric columns with tabular numerals in the interface face before switching to monospace.
  why: Digits align without changing the typeface or weakening what monospace means.
  check: grep numeric columns for monospace families: each must first try font-variant-numeric: tabular-nums in the interface face. Switch to monospace only where the face lacks tabular figures; record the reason. Render aligned columns and confirm digits line up.
- **TYP-46** `should` `practice` Turn on slashed zero wherever users read or copy IDs, keys and codes.
  values: font-variant-numeric: slashed-zero
  why: Users must never confuse 0 with O in a value they retype.
  check: List the fields where users read or copy IDs, keys and codes and confirm each sets font-variant-numeric: slashed-zero (or a face whose zero is slashed). Render 0 beside O in each and confirm they are distinguishable.
- **TYP-47** `should` `std` Use high-level font properties in place of raw feature or variation tags wherever a property exists.
  values: font-weight: 650, not font-variation-settings: 'wght' 650; font-variant-numeric: tabular-nums, not font-feature-settings: 'tnum'
  why: The raw settings are meant for cases no property covers, and font-variation-settings overrides font-weight wherever it sits in the cascade.
  check: grep font-feature-settings and font-variation-settings; each hit must be a custom axis, a stylistic set or a feature with no property of its own.
- **TYP-48** `should` `research` Leave kerning, contextual alternates and optical sizing at their defaults.
  values: font-kerning: auto; font-optical-sizing: auto; no hard-coded opsz
  why: The font's designer tuned them, and turning them off degrades spacing and stroke weight.
  check: grep font-kerning: none, font-optical-sizing: none and 'opsz'.
- **TYP-49** `should` `research` Use typographic characters: curly quotes, the single ellipsis character and an en dash for ranges.
  values: “ ” ‘ ’; … (U+2026); 2010–2020 in tables, schedules, page ranges and tight labels; in running text, ranges of dates and times take 'to' (WRI-114); straight quotes stay in code and in foot and inch marks. Em dash only for a sentence break; hyphen for compounds; write "from 1 to 10", never "from 1–10"; never a double hyphen. Real ©, ™ and ® characters. Loading and progress labels end with the ellipsis character (Loading…).
  why: Keyboard stand-ins look unfinished.
  check: grep UI strings for three consecutive periods and for straight quotes outside code and foot or inch marks.
- **TYP-50** `should` `consensus` Move link underlines clear of descenders and keep skip-ink on.
  values: text-underline-offset: 3px; text-decoration-thickness: from-font or 1px; text-decoration-skip-ink: auto Relative alternative: text-underline-offset: 0.18em; text-decoration-thickness: 0.07em. text-underline-position: from-font.
  why: An underline that touches descenders looks accidental.
  check: grep link styles for the three properties: text-underline-offset (about 3px, or 0.18em relative), text-decoration-thickness (from-font or 1px, or 0.07em), and text-decoration-skip-ink kept on. Render words with descenders (g, y, p) and confirm the underline clears or skips them.
- **TYP-51** `should` `practice` Keep text selectable, and keep selected text legible, including gradient-filled text.
  values: user-select: none only on drag surfaces; ::selection { -webkit-text-fill-color: <solid color> } on gradient text Optional: ::selection { background: var(--accent); color: var(--accent-ink) }. Never set pointer-events: none on copy so that an effect behind it receives the pointer; our fix is to listen on a shared ancestor, with pointer-events: none on the effect layer itself (INT-12).
  why: Selection is a reading and copying tool.
  check: Select all on the page; every word stays readable while highlighted. Drag-select each block of copy with a mouse: the selection follows the pointer.
- **TYP-52** `should` `consensus` Create emphasis with weight or size, and avoid gradient-filled text on headings and metrics.
  why: Gradient fills lower legibility and are a mark of generated UI.
  check: grep background-clip: text.
- **TYP-53** `must` `std` Keep every word as live text, and build drop caps, outlines and shadows in CSS.
  values: ::first-letter, initial-letter, -webkit-text-stroke, text-shadow WCAG 1.4.5 (AA) exempts logotypes and essential presentations. initial-letter: Chrome 110, Safari with -webkit- prefix, no Firefox; keep a ::first-letter fallback.
  why: Readers who need another font size, colour, typeface or line spacing cannot change text inside an image.
  check: No img, and no svg with outlined text, shows words, apart from logotypes, essential presentations and pictures with significant other visual content.
- **TYP-54** `consider` `consensus` Trim text boxes to cap height and baseline to center labels in buttons and badges, as an enhancement.
  values: text-box: trim-both cap alphabetic on a display: block span inside the control (Chrome 133, Safari 18.2, Firefox 154; Baseline newly available in 2026). Trim the flex item, never the flex container. Fallback: balance top and bottom padding by eye.
  why: Fonts reserve space above and below glyphs, so labels can sit off-center in tight containers.
  check: For buttons and badges whose labels sit off-center, confirm text-box: trim-both cap alphabetic on a display: block span inside the control, never on the flex container. Check browser support against the target list (Chrome 133, Safari 18.2, Firefox 154); where unsupported, balance padding by eye and measure the difference.
- **TYP-86** `should` `practice` In JSX text and quoted attributes, write typographic characters as real UTF-8 or as a braced string expression.
  values: <p>Don’t</p> or <p>Don{"\u2019"}t</p>
  why: A bare \uXXXX escape in a JSX text node or quoted attribute prints the backslash sequence literally on the page.
  check: grep JSX text nodes and quoted attributes for \u20 outside braces; search the rendered page for the literal string \u.
- **TYP-87** `should` `research` Use the closing single quote for every apostrophe, and keep foot, inch and arc marks as straight quotes.
  values: ’70s and rock ’n’ roll take U+2019; 6'&nbsp;10" stays straight; dimensions use × (U+00D7); subtraction uses − (U+2212)
  why: Smart-quote engines turn word-initial apostrophes the wrong way and curl measurement marks into quotes.
  check: grep for U+2018 directly before a digit or at the start of a contraction, where it may only open a quotation, and for curly quotes used as foot, inch or arc marks.
- **TYP-88** `should` `std` Underline links inside running text at rest, and never underline non-link text for emphasis.
  values: a { text-decoration: underline } inside p and li; navigation and button-like links may omit it. WCAG 1.4.1 (A), failure F73: a link marked by color alone fails unless it has 3:1 contrast with the surrounding text. An underline that appears only on hover or focus does not fix it.
  why: Color alone does not mark a link for everyone, and an underline on plain text invites a click.
  check: Computed text-decoration-line on a inside p is underline; grep <u> and text-decoration: underline on non-links.
  unless: Navigation, tabs and card titles where position marks the link.
- **TYP-89** `should` `practice` Set inline code at about 0.9em of the surrounding text.
  values: code { font-size: 0.9em }
  why: Some monospace faces look larger than sans faces at the same font-size, so unscaled inline code shouts.
  check: Compare x-height of inline code with the words around it at 400% zoom.
- **TYP-90** `consider` `practice` Use lining figures for UI data, and check that a display face does not ship old-style figures by default.
  values: font-variant-numeric: lining-nums tabular-nums on data; old-style (oldstyle-nums) only in long-form prose. If the face ignores lining-nums, set figures in the body face.
  why: Old-style figures dip below the baseline and misalign in tables, prices and metrics.
  check: Render 0123456789 in each face; digits 3, 4, 5, 7 and 9 must sit on the baseline.
