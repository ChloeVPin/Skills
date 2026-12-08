# Typography

Typography governs how text is sized, spaced, wrapped, loaded and chosen. The canon favors a small fixed set of roles, readable defaults with exact values, and text that survives real content.

Principles:
- Every piece of text belongs to a named role; nothing is sized by feel.
- Readability limits are fixed numbers: size, measure and leading have floors and ranges.
- Spacing depends on size: large type gets tighter, small type gets looser.
- Text length is unknown, so every slot defines how it wraps, truncates or breaks.
- Product UI wants quiet, stable type; brand pages want a deliberate typeface choice.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/typography/scale-and-hierarchy.md` | Scale and hierarchy: Decide the text roles once, then make every element use one of them. | 17 | 1 |
| `rules/typography/reading-text.md` | Reading text: Size, measure and leading decide whether paragraphs get read. | 19 | 8 |
| `rules/typography/tracking-weight-and-case.md` | Tracking, weight and case: Spacing and weight need different settings at different sizes. | 15 | 3 |
| `rules/typography/wrapping-truncation-and-overflow.md` | Wrapping, truncation and overflow: Text length is unknown at build time, so every slot needs a plan for long content. | 15 | 2 |
| `rules/typography/numerals-punctuation-and-details.md` | Numerals, punctuation and details: Small settings that separate finished text from default text. | 16 | 2 |
| `rules/typography/choosing-typefaces.md` | Choosing typefaces: Pick few faces, give each a job, and match the choice to the kind of surface. | 6 | 0 |
| `rules/typography/loading-and-rendering.md` | Loading and rendering: A font that loads late, shifts the layout or silently fails undoes every other choice. | 8 | 1 |
| `rules/typography/scripts-and-platforms.md` | Scripts and platforms: Latin defaults and fixed sizes break in other scripts and under user text settings. | 11 | 4 |

Quick tells:
- Five or more near-identical font sizes on one screen (14, 15, 16, 17, 18px)
- line-height set in px, or 1.5 on a 72px headline
- Paragraphs running the full width of a wide screen with no max-width
- A tracked uppercase eyebrow above every section heading
- background-clip: text gradients on headings or metrics
- Gray body text under 14px, or any text under 12px
- Three periods and straight quotes in UI strings
- Numbers that jitter when they update (no tabular-nums)
- A single italic or second-color word inside a headline
- letter-spacing or line-height written in percent, or a literal \u2019 on the page
