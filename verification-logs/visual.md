# Verification log: visual

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 75 rules. Verdicts live in notes/wp1-verdicts.md.

## (a) Corrections

- **VIS-64** values: "a video without a poster is not an LCP candidate" → counts by poster or first frame (web.dev LCP, updated 4 Sep 2025); check: names the Lighthouse 13 Improve image delivery insight. Patch with evidence in patches/visual.json; full quote in evidence-additions.md E1.
- **VIS-21** and **VIS-26** (owner decisions, open-questions.md items 20, 22 and 23): VIS-21 clamps its resume step to 1/30s like PRF-52 and MOT-81, and its reduced-motion clause covers decorative effects only (A11-58 keeps spinners). VIS-26 says where its progress value comes from. Browser test 2026-12-08 (Chrome 156, a 400px section in a 768px viewport): `new ViewTimeline({subject}).currentTime` equalled VIS-26's formula times 100 at 5.82, 40.07, 65.75, 82.88 and 100.00, and read -62.67 and 108.56 outside the range, so it needs a clamp. `ViewTimeline` is Baseline newly available since 27 October 2026 (web-features 3.49.0).

Earlier pass: five rules carry dead reference URLs that need patching in docs/evidence.md (the generated rule files were not touched):

| Rule | Dead URL (404, checked 2026-12-08 with curl and the fetch tool) | Live route |
|---|---|---|
| VIS-48 | https://threejs.org/manual/en/color-management.html | https://threejs.org/manual/pages/color-management.html |
| VIS-49 (second ref) | same as VIS-48 | same |
| VIS-67 | https://threejs.org/manual/en/responsive.html | https://threejs.org/manual/pages/responsive.html |
| VIS-74 | https://threejs.org/manual/en/how-to-dispose-of-objects.html | https://threejs.org/manual/pages/how-to-dispose-of-objects.html |
| VIS-75 | same as VIS-48 | same |

The three.js manual moved to a hash-routed single-page app; the `#en/` routes serve the app shell (200) and the content is still published (it is quoted in three.js forum threads and the docs/pages/OutputPass.html route still returns 200). Re-read 2026-12-08 at the direct page URLs (`/manual/pages/<name>.html`, the same files as `manual/pages/` in mrdoob/three.js): all five rules' core claims are on the pages; details in open-questions.md, second round.

## Confirmed as stated

- VIS-49's first reference, https://threejs.org/docs/pages/OutputPass.html: 200 OK (2026-12-08).

## Basis flag (shared with WP1)

The three.js manual is library documentation: authoritative for three.js, not a general standard. The canon's own precedent (docs/sources.md on greensock/gsap-skills: "Authoritative for the GSAP API; it is library usage, not general motion-design guidance") supports keeping these rules `std` only because they are three.js-specific rules; the owner may prefer a note. VIS-67's second reference (MDN WebGL best practices) is 200 OK.

## (b) Could not verify

- The moved manual pages' current wording (sentence-level), per above.

## (c) Changes made

- WP2: no visual rule was missing a check.

## WP1 full pass (2026-12-08)

19 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 12, partly supported 7, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: VIS-48, VIS-49, VIS-52, VIS-74. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Value corrections (patches/visual.json): VIS-64 values: "a video without a poster is not an LCP candidate" → counts by poster or first frame (web.dev LCP, updated 4 Sep 2025); check: names the Lighthouse 13 Improve image delivery insight.
- Quotes and per-rule notes: notes/wp1-batch-4.md, notes/wp1-verdicts.md (first pass).

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/visual.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 14 rules refined, 16 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **VIS-21** (should/practice; Q205, Q213; Meng To): changed text, values, check.
- **VIS-26** (should/practice; Q224; Meng To): changed values, check.
- **VIS-45** (should/practice; P083; Apple HIG): changed values, check.
- **VIS-19** (consider/consensus; P304; Meng To): changed values, check.
- **VIS-22** (should/practice; P296, P297, Q218; Meng To): changed values, check.
- **VIS-25** (must/consensus; P253, P308, Q223; Meng To): changed values, check. `must` rule; delegated review: soften.
- **VIS-53** (should/practice; P286; Meng To): changed values, check.
- **VIS-66** (should/std; P282, Q206; Meng To): changed values, check.
- **VIS-73** (consider/std; P281; Meng To): changed values.
- **VIS-24** (should/practice; Q118; Meng To): changed values, check.
- **VIS-70** (should/std; Q207; Meng To): changed values.
- **VIS-37** (consider/practice; Q211; Meng To): changed values.
- **VIS-67** (should/std; Q214; Meng To): changed values, check.
- **VIS-72** (consider/std; Q216; Meng To): changed values, check.

Added:

- **VIS-76** (consider/practice; P306; Meng To): Spawn and recycle 3D particles in a volume carried ahead of the camera along its line of sight, not in a band centred on it..
- **VIS-77** (should/practice; P289; Meng To): Keep a pointer effect's last client coordinates and recompute its local position after scroll and resize, even while the pointer stays still..
- **VIS-78** (should/practice; P290; Meng To): Clear a pointer-following effect on pointerleave, pointercancel and window blur, and start it under the pointer on entry, never sweeping in..
- **VIS-79** (should/practice; P291; Meng To): Map pointer input for an image effect to the part of the image actually shown once fitted and cropped, not to the element's box..
- **VIS-80** (consider/practice; P301; Meng To): Scale fixed pixel point sizes by the drawing buffer's pixel ratio exactly once, and check them on a 2x display..
- **VIS-81** (consider/std; P029; Apple HIG): Teach people to read an unfamiliar chart form the first time they meet it, for example by introducing its parts one at a time..
- **VIS-82** (should/std; P031; Apple HIG): Give every chart of one dataset, such as a preview and its expanded view, one chart type and the same colours, marks, annotations and layout..
- **VIS-83** (should/std; P078; Apple HIG): Show a chart's key values and main message without interaction, and keep scrubbing, tapping and hovering for extra detail..
- **VIS-84** (should/std; P079; Apple HIG): When chart marks are too small to target, make the whole plot area the hit target and let people scrub across it to read values..
- **VIS-85** (consider/std; P082; Apple HIG): Align a chart's leading edge with the content around it, and keep axis and grid-line labels from sticking out past that edge..
- **VIS-86** (consider/std; P199; Apple HIG): Use a segmented capacity meter only when the range is small, filling whole segments, and a continuous bar for large ranges..
- **VIS-87** (consider/std; P200; Apple HIG): Change a meter's fill colour when its value reaches a significant level, such as very low or very high, and state the level in text..
- **VIS-88** (should/std; P017; Apple HIG): When copy or images depict people, show a range of ages, bodies, abilities and backgrounds, and never assign roles by stereotype..
- **VIS-89** (consider/practice; Q111; Meng To): In a multi-chapter 3D scroll page, load chapter assets ahead in the scroll direction, and keep the chapter just left loaded until scrolling back is safe..
- **VIS-90** (consider/practice; Q215; Meng To): When an effect changes only part of its canvas, confine each draw to that region with a scissor rectangle or a smaller viewport..
- **VIS-91** (consider/practice; Q220; Meng To): Size motion-blur streaks from a fixed shutter time, and draw none when no time has passed..
