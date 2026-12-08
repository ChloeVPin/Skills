# Verification log: performance

Checked 2026-12-07 against web.dev, MDN, Chrome for Developers, Lighthouse source, Nielsen Norman Group, Laws of UX and Apple. 89 rules annotated, 10 added (PRF-90 to PRF-99). Original kept at canon_v2/performance.json.

## (a) Corrections

| Rule | Was | Now | Source |
|---|---|---|---|
| PRF-02 | Lighthouse mobile viewport 375 by 812; 562.5ms / 1474.56 / 675 kbps given as the profile | Emulated screen 412 by 823 at DPR 1.75; simulated preset 150ms RTT, 1.6 Mbps down, 750 Kbps up, 4x CPU, with 562.5 / 1474.56 / 675 labelled as the DevTools-applied equivalent | https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/core/config/constants.js ; https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/throttling.md |
| PRF-08 | Why: "Around 400ms is where a wait starts to break the user's flow" | 400ms keeps attention (Doherty); the flow limit is 1.0s (NN/g). Values now say percent-done plus cancel past 10s | https://www.nngroup.com/articles/response-times-3-important-limits/ ; https://lawsofux.com/doherty-threshold/ |
| PRF-13 | level must | level should, basis opinion. Laws of UX records that a deliberate delay can raise perceived value, so "never" is a house position | https://lawsofux.com/doherty-threshold/ |
| PRF-39 | interpolate-size: allow-keywords offered as an equal option | Enhancement only; experimental, not Baseline | https://developer.mozilla.org/en-US/docs/Web/CSS/interpolate-size |
| PRF-42 | "It also creates a stacking context and a containing block for fixed descendants" (unconditional) | Only when the named property would create one, such as transform | https://developer.mozilla.org/en-US/docs/Web/CSS/will-change |
| PRF-46 | 16.7ms treated as the page's budget at 60Hz | 16.7ms frame, about 10ms for page work after browser overhead | https://web.dev/articles/rendering-performance |
| PRF-71 | Why: "LCP is recorded when the element becomes visible" | Opacity-0 elements are not LCP candidates | https://web.dev/articles/lcp |
| PRF-81 | Launch screen "carries no text or logo" | No text; no logo unless fixed on the first screen. 400ms first frame confirmed | https://developer.apple.com/design/human-interface-guidelines/launching ; https://developer.apple.com/videos/play/wwdc2019/423/ |
| PRF-09 | Determinate progress "after about 3s" | "after about 3s, and always by 10s"; NN/g thresholds recorded in conflict | https://www.nngroup.com/articles/progress-indicators/ |

Additions to values, no prior error: PRF-01 (poor tiers TTFB > 1.8s, FCP > 3.0s; mobile and desktop split), PRF-27 (more than two fetchpriority images cancels the benefit), PRF-31 (10s idle close, crossorigin for fonts), PRF-45 (reads force layout only after a write in the same frame), PRF-48 (passive default on window, document, body; animation-timeline Baseline October 2026), PRF-50 (Safari still lacks scheduler.yield), PRF-53 (Lighthouse DOM thresholds), PRF-69 (about 40% shares), PRF-72 (1 in 10 desktop, 1 in 5 mobile navigations), PRF-78 (Long Animation Frames attribution).

Confirmed exact: LCP 2.5s / 4.0s, INP 200ms / 500ms, CLS 0.1 / 0.25, 75th percentile; TTFB 0.8s; FCP 1.8s; long task 50ms; LCP subparts under 10%; NN/g 0.1s / 1s / 10s; content-visibility Baseline 2024; 14 KB first round trip.

## (b) Not verified

- PRF-02: the 562.5ms / 1474.56 kbps / 675 kbps figures. constants.js now re-exports them from the Lantern module, which I could not fetch. They equal 150ms x 3.75 and the simulated throughputs x 0.9, so I kept them, labelled.
- PRF-42: the fixed-position containing-block effect comes from the CSS will-change spec, which I did not fetch; MDN confirms only the stacking-context half.
- PRF-56: preventDefault in webglcontextlost to allow restoration. The MDN event page does not mention it (it is in the Khronos WebGL spec, not fetched).
- PRF-59: "browsers cap contexts at about 16". No primary source found.
- PRF-76: speculation-rules syntax and document.prerendering confirmed in Chrome docs; the meaning of "moderate" was not on the fetched page. Support outside Chromium not checked.
- PRF-23: the claim that CLS misses cross-origin iframes and in-place growth. Only the transform part is confirmed.
- PRF-83: 13 MB decoded size is arithmetic (1718 x 2048 x 4 bytes); no source fetched.
- PRF-29 (AVIF/WebP, 2x cap, quality 80 to 85), PRF-35 "decodes on the GPU", PRF-88 (SVG compositing), PRF-74 (:has cost), PRF-43 (inherited variable cost): no primary source fetched.
- All WebGL, Three.js, shader, chart and scroll-video rules (PRF-57 to 65, 73, 84 to 87) and native rules PRF-82, PRF-89: practitioner technique, no standard exists.
- web.dev/articles/third-party-facades failed to load; PRF-80 cites the Lighthouse facade page, which notes the audit was removed in Lighthouse 13.

## (c) Weakest rules

- PRF-13 (never fake progress or delay a result): opinion, contradicted by labour-illusion findings.
- PRF-18 (spin loaders quickly): two sources, no evidence.
- PRF-17 (writes under 500ms): one source, arbitrary number.
- PRF-06 (weight budgets): numbers are one practitioner's tiers; only 14 KB and TTFB 0.8s trace to web.dev.
- PRF-09 (400ms delay, 500ms minimum): practice; NN/g only supports "no looped animation under 1s".
- PRF-53 (virtualise above 50 rows): sources range from 50 to 1,000; web.dev gives no number.
- PRF-64 (SVG below 1,000 points) and PRF-59 (four WebGL contexts): single-voice thresholds.
- PRF-41 (blur under 20px, level must): consensus number with no measurement behind it; "must" is generous.
- PRF-05, PRF-43 (level must, basis practice): sound, but rest on one to three practitioner sources.
