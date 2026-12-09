# Verification log: color

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 91 rules. Verbatim sentences and URLs live in notes/wp3a-web-standards.md, notes/wp3b-platform-guidance.md and notes/self-verification.md.

## (a) Corrections

- **COL-87** (must-rule maybe, decided 2026-12-08): ink drawn over a PDF or photo keeps fixed colours. Apple HIG Apple Pencil and Scribble: "you want to prevent the dynamic adjustment of colors so that the markup remains sharp and visible". Patch in patches/color.json.
None. All numeric claims recomputed or fetched match the canon exactly (see table).

## Confirmed as stated (fetched/computed 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| COL-22 | 4.5:1 / 3:1 AA; #999 on white = 2.85:1 | WCAG 2.2 1.4.3; computed 2.849:1 |
| COL-23 | 3:1 non-text AA; #e5e5e5 on white = 1.26:1 | WCAG 2.2 1.4.11; computed 1.260:1 |
| COL-27 | oklch(65% 0 0): black 6.49:1, white 3.23:1; crossover near L 0.56; APCA Lc 58 vs WCAG 2.8:1 on #f97316; contrast-color() Baseline 2026 (Chrome 147, Firefox 146, Safari 26); MDN's #2277d3 black-text warning | computed: 6.4925 / 3.2345 / crossover Y=0.1791 → OKLCH L 0.5637 / 2.8031:1; official apca-w3.js from apcacontrast.com gives −58.41 (magnitude 58; minus = light-on-dark convention); MDN banner "Since April 2026"; MDN page carries the #2277d3 sentence verbatim |
| COL-28 | white on #3b82f6 = 3.68:1 | computed 3.678:1 |
| COL-35 | oklch() Chrome 111, Firefox 113, Safari 15.4; Baseline since May 2023 | MDN oklch banner "available across browsers since May 2023" + BCD |
| COL-48 | @supports (color: oklch(0 0 0)) is a well-formed declaration-syntax query | MDN @supports grammar; exact example inferred-valid, not quoted from MDN |
| COL-79 | AAA 7:1 / 4.5:1 with the same exemptions as 1.4.3 | WCAG 2.2 1.4.6 |
| COL-88 | documented system-colour values fluctuate between releases; use the API for the named purpose | Apple HIG Color (markdown alternate): "Avoid hard-coding system color values in your app ... may fluctuate from release to release"; "Avoid redefining the semantic meanings of dynamic system colors" |
| COL-89 | Liquid Glass: tint one primary action's background, symbols/labels monochrome; monochrome bars over colourful content | Apple HIG Color: "apply color to the background rather than to symbols or text ... Refrain from adding color to the background of multiple controls"; "prefer a monochromatic appearance for toolbars and tab bars" |
| COL-90 | five key colours, each a 13-tone palette; container/on-role pairing | developer.android.com Material Design 3 in Compose: "tonal palette of 13 tones, which are used by Material 3 components"; key colours and role pairings present on the same page |
| COL-91 | colours darker/muted in bright light, brighter in dim light; P3 gradients can clip on sRGB; test both profiles | Apple HIG Color: "In bright surroundings, colors look darker and more muted. In dark environments, colors appear bright and saturated."; "Gradients that use P3 colors can also sometimes appear clipped on sRGB displays." |

## (b) Could not verify

- COL-27's APCA sign: the official algorithm outputs −58.41 for white-on-#f97316; the canon's "Lc 58" is correct as a magnitude. Whether to state the sign convention is an owner taste call (open-questions.md item 3).

## (c) Changes made

- WP2: 14 colour rules received their missing `check:` lines (patches/color.json), including the two `must` rules COL-88 and COL-90. No tier, basis, text or value changes.

## WP1 full pass (2026-12-08)

21 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 16, partly supported 5, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: COL-06, COL-72. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Quotes and per-rule notes: notes/wp1-batch-3.md.

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/color.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 5 rules refined, 1 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **COL-32** (must/std; P310; Meng To): changed values, check. `must` rule; delegated review: soften.
- **COL-73** (should/std; P094; Apple HIG): changed values.
- **COL-77** (consider/practice; delegated re-check): changed values. Re-checked 2026-12-08: Stale support line: MDN browser-compat-data now marks Safari 15.4 to 26.1 as partial (the control's minimum contrast is not kept) with full support from 26.2, and web-features no longer counts accent-color as Baseline.
- **COL-45** (should/consensus; delegated re-check): changed values. Re-checked 2026-12-08: The oklab default is a 2025 change to CSS Color 5 (Issue 10484), not part of color-mix() as first shipped, so the support line no longer ties it to the original versions.
- **COL-83** (should/std; Q126; Meng To): changed values.

Added:

- **COL-92** (should/std; P011; Apple HIG): Embed a colour profile in every bitmap image so its colours display as intended on each screen..
