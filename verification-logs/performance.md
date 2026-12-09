# Verification log: performance

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 99 rules. Verdicts live in notes/wp3a-web-standards.md and notes/wp1-verdicts.md.

## (a) Corrections

- **PRF-48** (owner decision, open-questions.md item 23): `unless` added for canvas and WebGL scenes, which read a ViewTimeline or the section's position once per frame while on screen (VIS-26). Patch in patches/performance.json.
- **PRF-93** values: Lighthouse 800/1,400 node audit → retired in Lighthouse 13; insight has no node count. Patch with evidence in patches/performance.json; full quote in evidence-additions.md E1.
- **PRF-53** values: same Lighthouse node figures → same correction. Patch with evidence in patches/performance.json; full quote in evidence-additions.md E1.
- **PRF-97** values: 1.4 KiB and 10% → Lighthouse 13 Document request latency insight, main document only, 1,400 bytes, no percentage. Patch with evidence in patches/performance.json; full quote in evidence-additions.md E1.

## Confirmed as stated (fetched 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| PRF-01 | LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile | web.dev/articles/vitals: "LCP should occur within 2.5 seconds ... INP of 200 milliseconds or less ... CLS of 0.1. or less ... 75th percentile"; "INP became a stable Core Web Vital metric in 2024" (FID successor) |
| PRF-02 | throttled-test figures trace to Lighthouse config | GoogleChrome/lighthouse docs/throttling.md + core/config/constants.js (raw, both 200 OK); the December 2026 log's 412x823 / 562.5ms corrections stand |
| PRF-39 | interpolate-size experimental, limited availability | MDN "Limited availability"; BCD Chrome 129, Firefox false, Safari preview |
| PRF-81 | first frame within ~400ms of cold launch; no launch-screen logos unless fixed on first screen | WWDC 2019 session 423 transcript: "rendering our first frame within 400 milliseconds"; Apple HIG Launching: "don't include logos or other branding elements unless they're a fixed part of your app's first screen" (nuance: 400ms is a stated WWDC goal for the first frame; WWDC asks for interactivity by the end of the launch animation, so the rule's "first interactive frame" merges two targets — wording note, open-questions.md item 11) |
| PRF-09 | indicator thresholds | NN/g Response Times confirms the 1 s and 10 s limits; the 400ms delay and 500ms minimum are `practice` values, not claimed from NN/g |

## (b) Could not verify

- PRF-46's "web.dev leaves the page about 10ms of a 16.7ms frame": not re-fetched this pass; rests on the December 2026 log.
- PRF-48's passive-listener default claim: not fetched this pass.

## (c) Changes made

- WP2: no performance rule was missing a check.

## WP1 full pass (2026-12-08)

35 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 13, partly supported 22, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: PRF-01, PRF-02, PRF-37, PRF-45, PRF-71. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Value corrections (patches/performance.json): PRF-93 values: Lighthouse 800/1,400 node audit → retired in Lighthouse 13; insight has no node count; PRF-53 values: same Lighthouse node figures → same correction; PRF-97 values: 1.4 KiB and 10% → Lighthouse 13 Document request latency insight, main document only, 1,400 bytes, no percentage.
- Quotes and per-rule notes: notes/wp1-batch-1.md.

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/performance.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 8 rules refined, 4 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **PRF-48** (should/std; delegated re-check): changed values, unless. Re-checked 2026-12-08: Corrected against MDN browser-compat-data: wheel listeners on window, document and body default to passive only in Chrome (73) and Firefox (84); Safari never made wheel passive by default.
- **PRF-13** (should/opinion; P287; Meng To): changed values, check.
- **PRF-57** (should/practice; P293; Meng To): changed values, check.
- **PRF-72** (should/std; Q102; Meng To): changed values, check.
- **PRF-86** (consider/opinion; Q108, Q213; Meng To): changed values, check.
- **PRF-60** (should/consensus; Q112; Meng To): changed values.
- **PRF-62** (should/practice; Q113; Meng To): changed values, check.
- **PRF-52** (should/consensus; X1; delegated re-check): changed values.

Added:

- **PRF-100** (consider/practice; P283; Meng To): Before showing a WebGL effect, link all its programs and draw one real frame into a 1x1 viewport, so the first visible frame never stalls..
- **PRF-101** (consider/practice; P333; fluid-functionalism): Give an animating container its final display value before the transition starts, and animate only its size..
- **PRF-102** (should/std; P206; Apple HIG): Refresh changing content automatically at regular intervals, and keep manual refresh as an extra, never the only way to update..
- **PRF-103** (consider/practice; Q109; Meng To): When a 3D scene misses its frame budget, find the dominant cost by switching costs off one at a time before fixing anything..
