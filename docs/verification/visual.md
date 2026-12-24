# Visual: verification log

75 rules (60 checked, 15 added). Basis at the time: standard 21, research 0, consensus 18, practice 30, opinion 6.
Sources fetched in this pass: three.js manual (How to dispose of objects, Color management, Responsive design) and docs (OutputPass); MDN (WebGL best practices, Optimizing canvas, requestAnimationFrame, OffscreenCanvas, Page Visibility API, prefers-reduced-motion, getContext, Image file type and format guide); web.dev (Optimize LCP, Replace animated GIFs with video); WCAG 2.2 Understanding 2.3.1, 1.4.5, 1.1.1; W3C WAI Images Tutorial (decorative images); Apple HIG Layout (device table did not load). Khronos WebGL wiki (HandlingContextLost) refused automated access; context-loss guidance was taken from MDN instead.

Most rules in this topic are art direction. They are labelled consensus (three or more credible voices), practice or opinion; only platform behaviour and WCAG carry "standard".

## (a) Corrections

| Rule | Old | New | Source |
|---|---|---|---|
| VIS-25 | Size canvas backing store from clientWidth/clientHeight times devicePixelRatio | Use ResizeObserver devicePixelContentBoxSize (device-pixel-content-box), fall back to rounded client size times DPR; resize at frame start, not in the observer | https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices |
| VIS-49 | "last pass is OutputPass; FXAA after it, SMAA before it"; renderer.setSize() | OutputPass ends the chain; passes that need sRGB input (FXAA) follow it; setSize(w, h, false) so CSS keeps display size | https://threejs.org/docs/pages/OutputPass.html, https://threejs.org/manual/en/responsive.html |
| VIS-21 | visibilitychange listed as the way to stop rAF in hidden tabs | rAF already pauses in background tabs in most browsers; the handler is for timers, media and workers | https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame |
| VIS-05 | no exceptions stated | unless: logotypes and text inside pictures with significant other content (WCAG 1.4.5, AA) | https://www.w3.org/WAI/WCAG22/Understanding/images-of-text.html |
| VIS-14 | values only | adds: never omit alt, role=presentation has narrower support, prefer CSS background for decoration | https://www.w3.org/WAI/tutorials/images/decorative/ |
| VIS-52, VIS-23, VIS-48 | n/a | values extended: webglcontextlost; refresh rates 60 to 144Hz; LinearSRGBColorSpace for EXR maps, NoColorSpace default | MDN, three.js manual |
| VIS-50 | must | consider, basis opinion (zero credible voices) | count of vetted voices |
| VIS-51 | must | consider, basis opinion (zero credible voices) | count of vetted voices |

## (b) Not verified

- VIS-35 device sizes (iPhone Pro 402x874, Pro Max 440x956, iPad Pro 11in 834x1210, MacBook Pro 14in 1512x982, macOS chrome 38px, banner inset 18pt): the HIG Layout page loaded without its device specification table.
- VIS-49: SMAA placement before OutputPass and the <tonemapping_fragment> chunk name are not on the fetched pages (colorspace_fragment is).
- VIS-27 optics values (index 1.46, F0 0.04), VIS-29 field-of-view ranges, VIS-54 animation timings, VIS-37 and VIS-60 film timings: practitioner numbers, no primary source.
- VIS-39, VIS-44, VIS-46, VIS-47 (zero baseline, 1-2-5 ticks, dual axes, aggregation thresholds): well known in data visualisation writing, but no research source was fetched, so they stay consensus or practice.
- VIS-20's "about 40 particles" threshold has no primary source.
- The three.js manual advises against renderer.setPixelRatio() and for sizing the buffer by hand; no canon rule contradicted it, and VIS-67 now states the cap.

## (c) Weakest rules

- VIS-50, VIS-51: zero credible voices.
- VIS-02 (effects only for technical subjects), VIS-15 (10% text in posters), VIS-34, VIS-60: taste, labelled opinion.
- VIS-04 and VIS-10: the principle has consensus; the listed style recipes and example numbers are taste.
- VIS-07: a single source and an ethical position, kept at must as practice.
- VIS-46 (no dual axes) and VIS-41 (no scaled viewBox) are must-level on one voice each.
- VIS-62 overlaps the performance topic's LCP rules; it is kept here because hero media is the usual LCP element.

## Second pass, 8 December 2026

19 `std` rules whose own text names no standard were read sentence by sentence against their references: 12 supported, 7 partly supported, none unsupported. The `must` rules only partly supported are VIS-48, VIS-49, VIS-52, VIS-74. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **VIS-64**: a video counts towards LCP by its poster or its first frame (web.dev, updated 4 September 2025).
- **VIS-21**: the resume step is clamped to 1/30s, as in PRF-52 and MOT-81, and the reduced-motion clause covers decorative effects only.
- **VIS-26**: says where its progress value comes from. In Chrome 156 a ViewTimeline's `currentTime` matched the rule's formula times 100 inside the section and ran past 0-100 outside it, so it needs a clamp.
- **VIS-48**, **VIS-49**, **VIS-67**, **VIS-74**, **VIS-75**: three pages of the three.js manual had moved; the links now point at `/manual/pages/`.

### Detail added

The level and basis did not change unless listed above.

- Apple HIG: VIS-45.
- Meng To: VIS-19, VIS-21, VIS-22, VIS-24, VIS-25, VIS-26, VIS-37, VIS-53, VIS-66, VIS-67, VIS-70, VIS-72, VIS-73.

### Notes

- The three.js manual is library documentation, so it is `std` only for rules about three.js itself.

## Fact check, 22 December 2026

- **VIS-64**: the page behind the LCP claim is now cited.
- **VIS-67**: relight-windblown-portraits removed, because its cap is larger than its photograph.

Added: VIS-78, VIS-82, VIS-83.

## Second check, 22 December 2026

- **VIS-19**: Meng To speaks of a flash, not of a tint.
- **VIS-25**: Meng To's half-pixel tolerance is measured to the centre of a rail, so the sentence that measured it to an edge was removed.
- **VIS-64**: `std` to `practice`, as PRF-35, because web.dev advice is not a standard.

References added: VIS-64.

## Two-checker pass, 23 December 2026

- **VIS-05**: "one target box and three labels" was in no source. The reason now covers both links and readable text.
- **VIS-12**: two voices back each half, so the rule is now `should` and `practice`. The 1600px floor had no source.
- **VIS-32**: "nothing under 11px" contradicted the 12px floor of TYP-14.
- **VIS-39**: the check failed a correct chart with negative values. It now looks at where the bars start.
- **VIS-52**: no standard asks for a recognisable fallback, but three practitioners do, so the basis is now `consensus`.
- **VIS-61**: a flash is a pair of opposing changes, so the check counts pairs.
- **VIS-65**: the 10s and 30s throttling figures describe a later stage, since inactive tabs slow timers from the start.
- **VIS-69**: WebGL 1 has its own extension for float targets.

References added: VIS-69.

## Third check, 23 December 2026

- **VIS-52**: a lost context does not make creation fail, and "usually a blank box" had no source.
- **VIS-61**: WCAG has a second exemption, so "exempt only when" became "exempt when".
- **VIS-62**: the reason now matches PRF-70: an image named only in CSS or JavaScript is found later.

References added: VIS-62.

## Second round, 23 December 2026

- **VIS-23**: the rate of 10 had no source.
- **VIS-68**: MDN says up to 1ms or longer. The check lets asynchronous reads through and names the fourth call.

## Second round, third check, 23 December 2026

- **VIS-23**: the formula needs seconds, and requestAnimationFrame gives milliseconds. MDN's advice is not a specification, so the basis is `practice`.
- **VIS-68**: these are best practices on MDN, and the specification allows the calls, so the basis is `practice`.

References added: VIS-23.

## Third round, 23 December 2026

- **VIS-08**: the ranking was never measured.
- **VIS-10**: the example mixed two styles, and the monochrome one had no vetted source.
- **VIS-17**: eased stops do not cure banding, noise does. Most of the numbers had no vetted source.
- **VIS-18**: a blur reaches about three times its radius, not once.
- **VIS-20**: `requestAdapter()` returns a promise, so a test for null never fails.
- **VIS-29**: the focal lengths had no vetted source and missed the rule's own formula. Only metals need reflections.
- **VIS-31**: two voices, so the basis is `practice`. A directional light's shadow does not shrink with height.
- **VIS-40**: the capacity numbers had no vetted source and contradicted Disagreements.
- **VIS-42**: "the first thing to fail" was never measured.
- **VIS-47**: two limits had no vetted source, and an average does hide peaks.
- **VIS-54**: the numbers are one unverified author's, so the basis is `opinion`.
- **VIS-57**: assistive technology can read SVG text.

References added: VIS-18, VIS-20, VIS-35, VIS-44.

## Third round, confirmation, 23 December 2026

- **VIS-17**: the sample was the two-stop fade that the rule itself forbids.

## Fourth round, 23 December 2026

- **VIS-09**: the check failed logos, linework and patterns, which the values allow.
- **VIS-27**: the SVG route bends lines across the flat face, which the rule forbids, and no source gives 8 to 16 taps.
- **VIS-34**: on a dark ground the strongest contrast is the lightest part, not the darkest.
- **VIS-38**: the ban on free ends is from a checklist for pipes, and the node limit is one unvetted author's.
- **VIS-46**: `y2` is also an ordinary attribute, and two units of one measure may share a chart.
- **VIS-50**: a canvas fixed behind the page has no edge that meets it, and its pixels must be read in the frame that draws them.
- **VIS-55**: two equal end frames are a stutter. A clean loop differs by one normal step.
- **VIS-63**: the check failed the PNG touch and manifest icons that SUR-83 asks for.
- **VIS-71**: whole pixels sharpen images but blur a 1px line, and a profile does not show scaling or `shadowBlur`.

References added: VIS-46.

## Fifth round, 23 December 2026

- **VIS-14**: the check asked to hide charts drawn on a canvas.
