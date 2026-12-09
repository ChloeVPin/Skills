# Verification log: motion

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 134 rules. Verbatim sentences live in notes/wp3a-web-standards.md, notes/wp3b-platform-guidance.md and notes/self-verification.md.

## (a) Corrections

None.

## Confirmed as stated (fetched 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| MOT-08 | avoid oscillation around 0.2 Hz | Apple HIG Motion: "avoid showing an oscillation that has a frequency of around 0.2 Hz because people can be very sensitive to this frequency" (scope note: the sentence sits under Platform considerations > visionOS; the canon applies it to loaders everywhere — open-questions.md item 12) |
| MOT-50 | bounce 0 by default; bounce near 0.3 suits the end of a gesture; caution above about 0.4 | WWDC23 "Animate with springs" transcript: "When you're not sure, use a spring with bounce 0"; "you should be cautious about using values higher than around 0.4". The canon already cites this session, not HIG Motion |
| MOT-104 | auto-advancing carousels need a stop button; hover/focus pausing alone does not meet 2.2.2 | APG Carousel pattern: "If the carousel can automatically rotate, it also: Has a button for stopping and restarting rotation."; WCAG 2.2 Understanding 2.2.2 (both fetched) |
| MOT-33 | @starting-style shipped broadly; transition-behavior limited availability | BCD: @starting-style Chrome 117 / Firefox 129 / Safari 17.5; MDN transition-behavior still "not Baseline" |
| MOT-35 | interpolate-size experimental, limited availability | MDN "Limited availability"; BCD Chrome 129, Firefox false, Safari preview |
| MOT-73 | 2.3.3 is AAA; motion can be disabled unless essential | WCAG 2.2 2.3.3 (Level AAA): "Motion animation triggered by interaction can be disabled, unless the animation is essential..." |
| MOT-105/108 | scroll-driven animations Baseline 2026, newly available | MDN animation-timeline banner: "Baseline 2026 Newly available" (exact month not in the banner; BCD lists Firefox 159, possibly future-dated) |
| MOT-117 | 2.2.2 (A): automatic, >5s, parallel with other content; essential-motion and loaders-shown-alone exempt | WCAG 2.2 2.2.2 text + exemption clause |
| MOT-131/132 | Material 3 duration and easing tokens | material-components-android docs/theming/Motion.md (github.com, 200 OK) — Google's official repo, the same source the December 2026 log used after m3.material.io proved JS-walled. All five MOT-132 beziers match the table exactly — (0.2, 0, 0, 1), (0, 0, 0, 1), (0.3, 0, 1, 1), (0.05, 0.7, 0.1, 1), (0.3, 0, 0.8, 0.15) — and emphasized on-screen is the stated two-segment path |

## (b) Could not verify

- MOT-84's cross-document view-transition Firefox version: not re-fetched this pass; the December 2026 log already recorded MDN's "limited availability" as what the rule states.
- The "emphasized" default curve and other web-specific M3 guidance: m3.material.io remains JS-walled; read only through a render proxy this pass (method note in REPORT.md). Left as previously recorded.
## (c) Changes made

- WP2: MOT-21 received its missing `check:` line (patches/motion.json). No tier, basis, text or value changes.

## WP1 full pass (2026-12-08)

16 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 12, partly supported 4, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: MOT-46, MOT-73. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Quotes and per-rule notes: notes/wp1-batch-6.md.

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/motion.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 16 rules refined, 5 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **MOT-132** (consider/std; P242; Material 3): changed text, values, check.
- **MOT-50** (should/consensus; P244; Material 3): changed unless.
- **MOT-02** (must/consensus; source audit): changed check, unless. Source audit follow-up: keeps platform-supplied animations on standard components (Apple HIG Motion); decided in the delegated review.
- **MOT-84** (should/consensus; delegated re-check): changed values. Re-checked 2026-12-08: MDN browser-compat-data now lists Firefox 162 for the @view-transition at-rule; Firefox 162 is in beta, so cross-document view transitions are still limited availability (web-features 3.49.0: not Baseline).
- **MOT-88** (should/practice; delegated re-check): changed values. Re-checked 2026-12-08: Corrected against web-features: view-transition types shipped in Safari 18.2 and Firefox 147 (Baseline 13 January 2026); Safari 18 and Firefox 144 are the versions for the :active-view-transition selector, which the value had given for types.
- **MOT-69** (must/research; Q105; Meng To): changed values.
- **MOT-74** (must/consensus; Q106; Meng To): changed values.
- **MOT-112** (must/consensus; Q110; Meng To): changed values.
- **MOT-113** (should/practice; Q120, Q209; Meng To): changed values, check.
- **MOT-115** (consider/opinion; Q121; Meng To): changed values, check.
- **MOT-48** (must/std; Q125; Meng To): changed values.
- **MOT-114** (should/consensus; Q127; Meng To): changed values, check.
- **MOT-134** (should/std; Q203; Meng To): changed values, check.
- **MOT-81** (consider/practice; Q217; Meng To): changed values, check.
- **MOT-83** (should/consensus; Q221; Meng To): changed values, check.
- **MOT-109** (should/practice; Q225; Meng To): changed values, check.

Added:

- **MOT-135** (should/practice; P270; Meng To): Let a visitor's own input take over a self-playing product demo: stop the scripted playback and never overwrite what they set..
- **MOT-136** (consider/practice; P298; Meng To): While a modal is open or a critical task is under way, freeze any decorative motion that competes with it for attention..
- **MOT-137** (should/std; P159; Apple HIG): When people scrub across a page control, switch pages with no scroll animation, and animate the page change only on a tap..
- **MOT-138** (consider/std; P243; Material 3): When building for Material 3 Expressive, move elements with its spring tokens: spatial springs for movement and size, effects springs for colour and opacity..
- **MOT-139** (consider/practice; Q212; Meng To): Put a skip link just before a long pinned or scroll-scrubbed sequence, pointing to the content that follows it..
