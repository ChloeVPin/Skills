# Verification log: accessibility

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 111 rules, no renumbering. Verbatim sentences and URLs live in notes/wp3a-web-standards.md, notes/wp3b-platform-guidance.md and notes/self-verification.md.

## (a) Corrections

- **A11-85** (must-rule maybe, decided 2026-12-08): controls that fade during playback are allowed when pointer, tap, key press or focus brings them back. Apple HIG Pointing devices: "Let people use the pointer to reveal and hide controls that automatically minimize or fade out." The touch and keyboard triggers come from A11-27. Patch in patches/accessibility.json.
None this pass. One sub-verdict was itself corrected before publication: the WP3a agent initially flagged A11-39's "WCAG rounds to about 18.5" as unsupported after grepping only the normative spec; the Understanding document for 1.4.3 states verbatim "1pt = 1.333px, therefore 14pt and 18pt are equivalent to approximately 18.5px and 24px" (https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). A11-39 confirmed, no patch.

## Confirmed as stated (fetched 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| A11-29 | tabs activate on focus only when panels show without latency (disagreements note) | APG Tabs: "It is recommended that tabs activate automatically when they receive focus as long as their associated tab panels are displayed without noticeable latency." Both automatic and manual activation are defined |
| A11-38 | 1.4.3 (AA) 4.5:1 / 3:1 large; 1.4.6 (AAA) 7:1 / 4.5:1 | WCAG 2.2 https://www.w3.org/TR/WCAG22/#contrast-minimum |
| A11-39 | large scale = 18pt (24px) or 14pt bold (18.66px, ~18.5 per Understanding) | WCAG 2.2 dfn + Understanding 1.4.3 |
| A11-41 | 1.4.11 (AA) 3:1; inactive components and unmodified user-agent appearance exempt | WCAG 2.2 https://www.w3.org/TR/WCAG22/#non-text-contrast |
| A11-31/32/33 | 2.4.11 (AA) not entirely hidden; 2.4.12 (AAA) no part hidden; 2.4.13 (AAA) 2px-perimeter area and 3:1 state change | WCAG 2.2 |
| A11-45 | forced-colors: box-shadow/text-shadow forced to 'none'; non-url background-image forced to 'none' | MDN https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors |
| A11-46 | prefers-reduced-transparency "Limited availability" (Safari unsupported); prefers-contrast broadly available (Chrome 96, Firefox 101, Safari 14.1) | MDN + BCD |
| A11-48/49 | 2.5.8 (AA) 24x24 CSS px with the 24px-circle spacing exception; 2.5.5 (AAA) 44x44 | WCAG 2.2 |
| A11-52/53 | 1.4.10 (AA) 320 CSS px width / 256 px height; 320px = 1280px at 400% zoom (Note 1); 1.4.4 (AA) 200% resize | WCAG 2.2 |
| A11-54 | 3.3.8 (AA) object-recognition and personal-content exceptions; 3.3.9 (AAA) omits both | WCAG 2.2 |
| A11-56 | 3.2.6 (A) consistent help order; four mechanism names match | WCAG 2.2 |
| A11-57 | 2.3.3 is Level AAA | WCAG 2.2 |
| A11-61 | 2.2.2 (A): automatic, >5 seconds, parallel with other content; essential-motion exemption | WCAG 2.2 |
| A11-63/64 | role=status implicit aria-live=polite, aria-atomic=true; role=alert assertive/atomic; alerts do not move focus; screen readers do not announce pre-load alerts | WAI-ARIA 1.2 https://www.w3.org/TR/wai-aria-1.2/ + APG Alert pattern |
| A11-01/02/03 | native-element position consistent with APG; note: the APG's explicit "strongly encouraged to use a native host language" sentence exists for links, not buttons — the canon cites WCAG 4.1.2/2.1.1 here, not the APG, so no overstatement exists in the rule files | APG button/link patterns |

## (b) Could not verify

- The WCAG definition of "motion animation" excluding colour and opacity changes (cited by MOT-73 and docs/verification/motion.md): not found on the WCAG 2.2 Recommendation page this pass; likely in the Understanding doc or glossary. Left as previously recorded.
- aria-sort mechanics for INT-113 (interaction topic) were not fetched this pass.

## (c) Changes made

- WP2: A11-96 received its missing `check:` line (patches/accessibility.json). No tier, basis, text or value changes.

## WP1 full pass (2026-12-08)

6 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 1, partly supported 5, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: A11-58, A11-93. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Quotes and per-rule notes: notes/wp1-batch-3.md.

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/accessibility.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 13 rules refined, 7 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **A11-15** (must/std; P194; Apple HIG): changed values. `must` rule; delegated review: soften.
- **A11-20** (must/std; P240; Apple HIG): changed values. `must` rule; delegated review: soften.
- **A11-25** (should/practice; P273, Q116; Meng To): changed text, values, check.
- **A11-31** (should/std; P217, Q131; Apple HIG, Hallmark): changed values, check, unless.
- **A11-42** (should/consensus; P276, Q123; Meng To): changed values, check.
- **A11-45** (should/std; P294; Meng To): changed values.
- **A11-63** (must/std; P278; Meng To): changed values. `must` rule; delegated review: soften.
- **A11-81** (should/practice; P080, Q210; Apple HIG, Meng To): changed values, check.
- **A11-94** (should/practice; Q124; Meng To): changed values.
- **A11-89** (should/practice; Q201; Meng To): changed values, check.
- **A11-64** (should/std; Q202; Meng To): changed values, check.
- **A11-35** (should/practice; Q222; Meng To): changed values, check.
- **A11-58** (must/std; X2; delegated re-check): changed values.

Added:

- **A11-112** (consider/practice; P356; fluid-functionalism): When a whole card selects a checkbox or radio, draw the keyboard focus ring around the card, not the small control inside..
- **A11-113** (should/std; P084; Apple HIG): Write each chart description as context followed by the actual value, never with subjective words, ambiguous formats or colour names..
- **A11-114** (should/std; P197; Apple HIG): Label every gauge or meter with its current value and both ends of its range, and expose all three to screen readers..
- **A11-115** (should/std; P241; Apple HIG): Expose every grouping that is shown only visually, such as an image and its caption or a card's parts, to assistive technology..
- **A11-116** (should/practice; P277; Meng To): Build a process or scroll timeline as an ordered list whose steps each carry a heading, and draw its line and dots on top..
- **A11-117** (should/practice; P261; Meng To): Give a scripted or self-playing product demo a text transcript of its steps and a replay that runs the same way every time..
- **A11-118** (consider/practice; Q129; Hallmark): Keep a decorative glyph added with CSS content out of the accessible name of the link or control it decorates..
