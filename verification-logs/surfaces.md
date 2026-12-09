# Verification log: surfaces

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 98 rules. Verdicts live in notes/wp3a-web-standards.md, notes/wp3b-platform-guidance.md and notes/self-verification.md.

## (a) Corrections

None applied. One scope note recorded for the owner.

## Confirmed as stated (fetched 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| SUR-17 | dark themes replace depth shadows with a ring or lighter fill (M3 reference) | Android "Material Design 3 in Compose": "Material 3 represents elevation mainly using tonal color overlays"; "Elevation overlays in dark themes have also changed to tonal color overlays in Material 3." |
| SUR-28 | unprefixed mask-image Baseline since December 2023; keep the prefixed copy for older browsers | MDN mask-image: "Baseline Widely available" (status confirmed; the December 2023 date unverified — open-questions.md item 4) |
| SUR-74 | artwork about 80% of canvas with 10% margin; glyphs resized by visual weight | Apple HIG Icons (markdown alternate): the visual-weight sentence applies to interface icons generally; **scope note**: the 80%/10% margin sentence sits in the macOS document-icons section ("Define a margin that measures about 10% of the image canvas ... the image occupies about 80% of the image canvas"), not in the general interface-icon guidance. The canon's disagreements entry cites it as HIG (Icons) support for a keyline rule; the owner may want the scope noted. No rule-text change proposed (the rule itself is practitioner keyline guidance) |
| SUR-53 | round line caps (Lucide-style sets) | rests on the December 2026 log (docs/verification/surfaces.md records Lucide's 24px canvas, 2px stroke, round caps); not re-fetched |

## (b) Could not verify

- SUR-57 (culturally neutral imagery): recorded as HIG-confirmed in the December 2026 log; not re-fetched this pass.

## (c) Changes made

- WP2: 8 surfaces rules received their missing `check:` lines (patches/surfaces.json): SUR-02, SUR-28, SUR-31, SUR-35, SUR-42, SUR-53, SUR-57, SUR-71. No tier, basis, text or value changes.

## WP1 full pass (2026-12-08)

15 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 10, partly supported 5, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: SUR-43, SUR-60. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Quotes and per-rule notes: notes/wp1-batch-5.md.

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/surfaces.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 4 rules refined, 14 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **SUR-28** (consider/consensus; delegated re-check): changed text, values. Re-checked 2026-12-08: unprefixed mask-image is Baseline since December 2023 (Chrome 120, Firefox 53, Safari 15.4), so the prefixed copy is required only where a project still supports Chrome before 120 or Safari before 15.4; the text, values and check now say so.
- **SUR-89** (should/std; P322; UI UX Pro Max): changed values, check.
- **SUR-72** (consider/practice; delegated re-check): changed why, check. Re-checked 2026-12-08: The check passed or failed on browser behaviour no first-party source describes: WebKit's Safari 26.0 feature post and Apple's Safari 26 release notes say nothing about tinting the bars from page content.
- **SUR-56** (should/practice; Q115; Meng To): changed values, check.

Added:

- **SUR-99** (consider/std; P101; Apple HIG): Consider alternating row backgrounds in wide tables with many columns, so the eye can follow a row across..
- **SUR-100** (consider/std; P108; Apple HIG): Divide resizable panes with a 1px line and a wider invisible drag area, and thicken the line only between heavily ruled content..
- **SUR-101** (consider/std; P024; Apple HIG): Mark an unavailable item or action with the slash variant of its own icon, not a different glyph..
- **SUR-102** (consider/std; P092; Apple HIG): Point a disclosure triangle to the trailing side when collapsed and down when open, and a disclosure button down when collapsed and up when open..
- **SUR-103** (consider/std; P134, P135; Apple HIG): On Apple platforms, show toolbar actions as standard system symbols without borders, and use a text label only where no symbol fits..
- **SUR-104** (consider/std; P209; Apple HIG): Draw a rating control as whole symbols at a fixed gap, never stretching or squeezing them to fill the width..
- **SUR-105** (should/std; P001; Apple HIG): Keep words out of an app icon unless the brand depends on them, and never add labels such as Play, Watch or New..
- **SUR-106** (should/std; P002; Apple HIG): Build an app icon from one simple drawn idea on a plain or gradient ground, never a photo, screenshot or copied interface control..
- **SUR-107** (should/std; P004; Apple HIG): On Apple platforms, ship app icon layers without baked-in highlights, shadows, bevels, blurs or glows, and let the system add them..
- **SUR-108** (should/std; P005; Apple HIG): On Apple platforms, keep an app icon's shapes the same in its dark, clear and tinted variants, and change only the colours..
- **SUR-109** (should/std; P006; Apple HIG): Use one icon design on every platform the app ships on, and let each platform's mask set the outer shape..
- **SUR-110** (should/std; P063; Apple HIG): Play video in the platform's own player, and model any custom player on that player's controls and behaviour..
- **SUR-111** (should/std; P064; Apple HIG): Show video at its own aspect ratio: never stretch it, and never export it with letterbox or pillarbox bars inside the frame..
- **SUR-112** (should/practice; Q104; Meng To): Never put box-shadow on an element that also carries clip-path; cast the shadow from an unclipped parent with filter: drop-shadow(), or clip a background child..
