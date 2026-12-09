# Verification log: typography

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 107 rules. Verbatim sentences and URLs live in notes/wp3a-web-standards.md and notes/wp3b-platform-guidance.md.

## (a) Corrections

- **TYP-18** (owner decision, open-questions.md item 21): a display heading of up to two lines may keep TYP-17's 1.0-1.1. The two-line limit follows the Apple HIG Typography sentence the rule already cites: "If you need to display three or more lines of text, avoid tight leading even in areas where height is limited." Patch in patches/typography.json.
- **TYP-61** values: "swap: no block period" → a very short block period, 100ms or less recommended (CSS Fonts 4). Patch with evidence in patches/typography.json; full quote in evidence-additions.md E1.

Earlier pass: one attribution check resolved in the canon's favour: the 1.5x heading-whitespace rule (TYP-72) is USWDS guidance, and docs/evidence.md line 9 already cites "U.S. Web Design System: Typography" — correct. The GOV.UK Design System headings and spacing pages were fetched and contain no such rule; docs/disagreements.md also attributes it to USWDS correctly.

## Confirmed as stated (fetched 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| TYP-01 | M3 defines a type scale of named roles (display, headline, title, body, label × large/medium/small) | developer.android.com Material Design 3 in Compose: "The naming and grouping have been simplified to: display, headline, title, body, and label, with large, medium, and small sizes for each." |
| TYP-14 | Material label small is 11sp | same page, type-scale table: "labelSmall New Roboto Medium, 11/16" |
| TYP-34 | text-wrap: pretty Chrome 117, Safari 26, Firefox none; MDN warns of a performance cost | BCD text-wrap.pretty: chrome 117, firefox false, safari 26; MDN: "pretty has a negative effect on performance, so it should be only used for longer blocks of text when the layout is more important than speed." |
| TYP-54 | text-box: trim-both Chrome 133, Safari 18.2, Firefox 154; Baseline newly available 2026 | MDN banner "Baseline 2026 — Newly available. Since August 2026"; BCD matches all three versions |
| TYP-62 | metric-override fallbacks: size-adjust widely available; ascent-override limited | MDN: size-adjust "Baseline Widely available"; ascent-override "Limited availability" |
| TYP-72 | at least 1.5x whitespace above a heading as below | USWDS Typography: "Use at least 1.5 times the amount of whitespace above the heading as below it." (attribution correct in canon) |
| TYP-95 | macOS ramp 26/32, 22/26, 17/22, 15/20, 13/16 bold, 13/16, 12/15, 11/14, 10/13; tvOS 76/96, 57/66, 48/56, 38/46, 29/36, 25/32 | Apple HIG Typography markdown alternate: every pair matches the macOS and tvOS built-in text-style tables exactly (nuance: current tvOS default weight is Medium) |
| TYP-101 | condensed text 11.2% slower at a glance; single uppercase words read faster | NN/g Glanceable Reading: "Lowercase lettering required 26% more time for accurate reading than uppercase, and condensed text required 11.2% more time than regular." Caveat the canon already keeps: single words only, "don't necessarily apply to scanning or reading longer text" |
| TYP-106 | enlarge important content first; keep primary elements toward the top | Apple HIG Typography: "Prioritize important content when responding to text-size changes."; "keep primary elements toward the top of a view even when the font size is very large" |
| TYP-107 | avoid Ultralight/Thin/Light for interface text; prefer Regular/Medium/Semibold/Bold | Apple HIG Typography: "avoid Ultralight, Thin, and Light font weights, which can be difficult to see, especially when text is small." |

## (b) Could not verify

- Nothing in this topic ended unverified; TYP-29's research basis (NN/g word-shape reading) was not re-fetched this pass — it rests on the December 2026 log.

## (c) Changes made

- WP2: 26 typography rules received their missing `check:` lines (patches/typography.json), including the `must` rule TYP-29. No tier, basis, text or value changes.

## WP1 full pass (2026-12-08)

16 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 6, partly supported 10, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: TYP-39, TYP-69, TYP-92, TYP-93, TYP-99. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- TYP-99, measured 2026-12-08 in a browser test (`wp5-cache/browser-test/fluid.html`): on a 1280px-wide window, calc(1rem + 1vw) grows 1.556x at 200% zoom and 2.11x at 300%, so a rem term does reach double size, but only past the 200% step. WCAG's Understanding 1.4.4 and failure F94 ask that text can reach 200% by some zoom or text-size setting, not by the 200% step. The patch keeps the vw term no larger than the rem term at 1280px and tests the doubling at 300% zoom (open-questions.md item 17).
- Value corrections (patches/typography.json): TYP-61 values: "swap: no block period" → a very short block period, 100ms or less recommended (CSS Fonts 4).
- Quotes and per-rule notes: notes/wp1-batch-6.md.

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/typography.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 3 rules refined, 4 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **TYP-94** (should/practice; P008; Apple HIG): changed text, values, check.
- **TYP-51** (should/practice; Q117; Meng To): changed values, check.
- **TYP-10** (should/consensus; Q204; Meng To): changed values, check.

Added:

- **TYP-108** (should/practice; P248; Meng To): When splitting text into letters for animation, group each word's letters in one unbreakable span so lines break only between words..
- **TYP-109** (should/practice; P275; Meng To): Split animated text into words or letters, never into measured or hand-set lines, so the browser keeps control of wrapping..
- **TYP-110** (consider/practice; P340; fluid-functionalism): Scroll long lines of code sideways inside the block instead of wrapping them, and wrap only logs and command output..
- **TYP-111** (should/practice; Q130; Hallmark): Treat container query units in a font size as viewport units: pair them with a rem term and hold the result to TYP-99's zoom test..
