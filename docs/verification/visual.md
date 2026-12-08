# Visual: verification log

75 rules (60 checked, 15 added). Basis: standard 21, research 0, consensus 18, practice 30, opinion 6.
Sources fetched this session: three.js manual (How to dispose of objects, Color management, Responsive design) and docs (OutputPass); MDN (WebGL best practices, Optimizing canvas, requestAnimationFrame, OffscreenCanvas, Page Visibility API, prefers-reduced-motion, getContext, Image file type and format guide); web.dev (Optimize LCP, Replace animated GIFs with video); WCAG 2.2 Understanding 2.3.1, 1.4.5, 1.1.1; W3C WAI Images Tutorial (decorative images); Apple HIG Layout (device table did not load). Khronos WebGL wiki (HandlingContextLost) refused automated access; context-loss guidance was taken from MDN instead.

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
| VIS-50 | must | consider, basis opinion (credible_voices = 0) | backing_visual.json |
| VIS-51 | must | consider, basis opinion (credible_voices = 0) | backing_visual.json |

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
