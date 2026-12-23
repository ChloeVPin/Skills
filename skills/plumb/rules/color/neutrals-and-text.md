# Color: Neutrals and text
Greys do most of the work, so keep them consistent and readable.

- **COL-17** `should` `consensus` Use one neutral family with one temperature across every surface, border and text level.
  values: pure grey (chroma 0), or a tint of chroma 0.005-0.02 at the accent hue held across the whole ramp; OKLCH targets: light paper L 0.92-0.98 at chroma 0.005-0.015; dark paper L 0.12-0.18 at chroma 0.008-0.015; five to nine neutrals between paper and ink; warm greys suit services, cool greys suit software
  why: A warm grey border on a cool grey panel looks wrong even when nobody can name why.
  check: Convert every neutral to OKLCH; hue is constant and chroma stays within one band.
- **COL-18** `must` `consensus` On a coloured surface, tint secondary text, borders and shadows toward that surface's hue.
  values: a lighter or darker step of the surface hue, or the foreground colour at a measured lower contrast; never the neutral muted token on a coloured field; use the field's own ink at full strength, or about 70% if it still passes
  why: Neutral grey on colour looks dirty.
  check: Inspect secondary text on tinted panels: it takes the panel's hue or the panel's own ink, never the neutral muted token.
- **COL-19** `should` `practice` Set body copy in the primary text colour and keep muted tiers for labels and metadata.
  why: Greying paragraphs to separate them from headings costs readability.
  check: Computed color of p and li equals the primary text token.
- **COL-20** `should` `consensus` Use a near-black ink for text and reserve the lightest grey for placeholders and disabled states.
  values: ink e.g. #171717 or oklch(0.2 0.01 H); never #000000
  why: Pure black on white is harsh, and placeholder greys fail as reading text.
  check: Grep for color: #000 and color: black.
- **COL-21** `consider` `opinion` Limit a page to three background tokens: main ground, a slightly darker alternate of the same hue, one near-black.
  values: alternate: same hue within 20 degrees, 0.06-0.15 lower lightness; at most one dark section per page; main ground covers at least 55% of page height; alternate never under L 0.70; the dark section is about one screen tall, mid-page or later, never directly under the hero
  why: A different ground per section fragments the page.
  check: Count distinct section background colours.
  unless: Product UI with a defined elevation stack.
