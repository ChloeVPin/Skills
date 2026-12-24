# Verification log: performance

Checked 2026-12-07 against web.dev, MDN, Chrome for Developers, Lighthouse source, Nielsen Norman Group, Laws of UX and Apple. 89 rules annotated, 10 added (PRF-90 to PRF-99).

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
- PRF-29 (AVIF/WebP, 2x cap, quality 80 to 85), PRF-35 "decodes on the GPU", a rule on SVG compositing (removed on 2026-12-23), PRF-74 (:has cost), PRF-43 (inherited variable cost): no primary source fetched.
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

## Second pass, 8 December 2026

35 `std` rules whose own text names no standard were read sentence by sentence against their references: 13 supported, 22 partly supported, none unsupported. The `must` rules only partly supported are PRF-01, PRF-02, PRF-37, PRF-45, PRF-71. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **PRF-48**: Safari never made wheel listeners passive by default. Canvas and WebGL scenes gain an exception that reads a ViewTimeline once per frame.
- **PRF-52**: a 30fps cap and the 1/30s resume clamp together slowed animation on some screens; the clamped steps are now summed.
- **PRF-53**, **PRF-93**: Lighthouse 13 retired the DOM-size audit, and the insight that replaced it sets no limit on the node count.
- **PRF-81**: Apple's two launch targets, first frame and interactive, are stated separately.
- **PRF-97**: Lighthouse 13's document request insight checks the main document only, from 1,400 bytes, with no percentage.

### Level and basis

- PRF-02, PRF-37: `must` `std` to `should` `practice`, because the reference behind each is not a standard.
- PRF-27, PRF-28, PRF-31, PRF-32, PRF-35, PRF-80, PRF-93, PRF-97, PRF-98, PRF-99: `std` to `practice`, because the reference behind each is not a standard.

### Detail added

The level and basis did not change unless listed above.

- Meng To: PRF-13, PRF-57, PRF-60, PRF-62, PRF-72, PRF-86.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| PRF-01 | LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile | web.dev/articles/vitals: "LCP should occur within 2.5 seconds ... INP of 200 milliseconds or less ... CLS of 0.1. or less ... 75th percentile"; "INP became a stable Core Web Vital metric in 2024" (FID successor) |
| PRF-02 | throttled-test figures trace to Lighthouse config | GoogleChrome/lighthouse docs/throttling.md + core/config/constants.js (raw, both 200 OK); the first pass's 412x823 / 562.5ms corrections stand |
| PRF-39 | interpolate-size experimental, limited availability | MDN "Limited availability"; BCD Chrome 129, Firefox false, Safari preview |
| PRF-81 | first frame within ~400ms of cold launch; no launch-screen logos unless fixed on first screen | WWDC 2019 session 423 transcript: "rendering our first frame within 400 milliseconds"; Apple HIG Launching: "don't include logos or other branding elements unless they're a fixed part of your app's first screen" |
| PRF-09 | indicator thresholds | NN/g Response Times confirms the 1 s and 10 s limits; the 400ms delay and 500ms minimum are `practice` values, not claimed from NN/g |

## Fact check, 22 December 2026

- **PRF-38**: references added.
- **PRF-53, PRF-93**: Lighthouse 13 reports the element count but sets no limit on it.
- **PRF-72**: four demos fail this way, not three.

## Second check, 22 December 2026

- **PRF-57**: the check failed touch devices that the rule allows.
- **PRF-81**: Apple's talk speaks of iOS, so the rule now does too.

References added: PRF-38, PRF-48, PRF-53, PRF-93, PRF-97.

## Two-checker pass, 23 December 2026

- **PRF-07**: no source ties repeated input to 100ms. It follows from showing no sign at all.
- **PRF-20**: content the user asked for may push the page.
- **PRF-41**: the limits on backdrop-filter and grain had no source.
- **PRF-45**: "never read layout every frame" contradicts the cited page, which reads at the start of a frame.
- **PRF-70**: a CSS background that is preloaded in the HTML is found early, so the ban became a condition.
- **PRF-71**: a fade can remove the element from LCP or delay it. The check now reads the ancestors too, at first paint. "Content photographs" had no source.

References added: PRF-07, PRF-56.

## Third check, 23 December 2026

- **PRF-56**: a software renderer still created a context with the flag set, so "to refuse software rendering" was cut.

References added: PRF-20.

## Second round, 23 December 2026

- **PRF-08**: an indicator from 400ms contradicted NN/g and PRF-94. The limit after 10s has the same exception as MOT-133.
- **PRF-10**: a spinner does say that the system is working.
- **PRF-26**: the rule and its check no longer count fonts. "Optional" may drop the web font for the whole page load.
- **PRF-29**: 400 KiB, 350 KiB, 2.2x and 0.75x came from one tier C repository. The old check read a density-corrected width and missed oversized files.
- **PRF-30**: the old range left out curly quotes, dashes and accented letters.
- **PRF-39**: grid rows and interpolate-size ran layout on every frame in a test, so they point to MOT-35.
- **PRF-40**: two voices, so the basis is `practice`. The recipe lacked position: relative and blocked clicks.
- **PRF-50**: Safari lacks requestIdleCallback too.
- **PRF-68**: scheduler.yield() throws in Safari. The new form works in every browser.
- **PRF-83**: 14 MB, at 4 bytes per pixel.
- **PRF-92**: only most lab runs stop at load.
- **PRF-94**: the same exception as MOT-133.

References added: PRF-03, PRF-10, PRF-14, PRF-29, PRF-33, PRF-77, PRF-92.

## Second round, third check, 23 December 2026

- **PRF-08**: no source calls 100 to 300ms fast.
- **PRF-09**: INT-51 says 300ms, and so do more voices. The values now name the limit of 1 second from Nielsen Norman Group.
- **PRF-39**: a scale stretches the content, so the result does not look the same.
- **PRF-50**: INP runs until the next frame is shown, so it measures more than input handling.

References added: PRF-09, PRF-26.

## Second round, confirmation, 23 December 2026

- **PRF-08**: the 1982 paper does not give 400ms, and Laws of UX credits it with that number. Two practitioners set it as a target, so the basis is `practice`.
- **PRF-94**: the same correction as MOT-133.

References added: PRF-08.

## Third round, 23 December 2026

- **PRF-06**: the warn and fail sizes and the 250 KB stand in one unverified repository. Addy Osmani's budget stays.
- **PRF-15**: Vercel has the rule, so the basis is `practice`.
- **PRF-16**: 100px is a line of sample code, prefetching on view broke the rule itself, and 100 to 200ms had no source.
- **PRF-17**: the source names no percentile.
- **PRF-21**: hiding content does change the metric.
- **PRF-22**: only a tap, click or key press leaves a shift out of CLS. A hover does not.
- **PRF-23**: the metric counts shifts inside iframes; only the script interface misses them.
- **PRF-36**: the old import path no longer exists in lucide-react.
- **PRF-49**: scroll events do not queue up, and 100ms for resize observers had no source.
- **PRF-58**: 1.5 megapixels had no vetted source.
- **PRF-59**: 16 contexts is the limit of Chromium and WebKit on the desktop; Firefox allows far more.
- **PRF-61**: the garbage collector does free GPU objects in the end; three.js does not do it for you.
- **PRF-66**: nobody gives 0.001 for effect envelopes.
- **PRF-73**: plain `RENDERER` hides the real GPU name.
- **PRF-74**: `forcedStyleAndLayoutDuration` stayed at zero during a 200ms restyle.
- **PRF-82**: a view body reruns only when state it reads changes.
- **PRF-84**: a new seek aborts the one before it; seeks do not stack.
- **PRF-87**: `recursive` is true by default, so the check missed the plain call.
- The rule on animating a wrapper around an svg was removed: in Chromium and WebKit the svg and its wrapper behaved alike.
- **PRF-89**: RepaintBoundary saves painting; it does not choose a thread.

References added: PRF-06, PRF-49, PRF-51, PRF-59, PRF-61, PRF-66, PRF-73, PRF-74, PRF-75, PRF-79, PRF-82, PRF-84, PRF-85, PRF-87, PRF-89.

## Third round, confirmation, 23 December 2026

- **PRF-06**: Addy Osmani's table has a total too, 1.5 MB. The third check had missed it.

## Fourth round, 23 December 2026

- **PRF-64**: 5,000 circles in one group count as a single child node, so the check passed them.
- **PRF-69**: a smaller image does help when it is found late. It does not while JavaScript still hides it.

## Fifth round, 23 December 2026

- **PRF-46**: almost empty animations have frame intervals over 16.7ms, so the check now measures the work. A 50ms frame is three times the rule's own limit.
