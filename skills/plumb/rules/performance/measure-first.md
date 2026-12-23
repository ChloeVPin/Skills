# Performance: Measure first
Find the real bottleneck under realistic conditions before changing any code.

- **PRF-01** `must` `std` Measure before and after every optimisation against the Core Web Vitals targets.
  values: Good: LCP <= 2.5s, INP <= 200ms, CLS <= 0.1. Poor: LCP > 4.0s, INP > 500ms, CLS > 0.25. Judge each at the 75th percentile of field data per route template, with sample count and date window; never pass on an average. Segment mobile and desktop. Supporting: TTFB good <= 0.8s, poor > 1.8s; FCP good <= 1.8s, poor > 3.0s. Lab runs: production build, cold cache, median of 3. After a change, reload and profile again; a passing build proves nothing about runtime.
  why: Unmeasured fixes often move work around without making the page faster for users.
  check: Record a trace under the same steps and throttle before and after; attach both medians to the change.
- **PRF-02** `should` `practice` Test on a throttled connection with cache disabled, at phone and desktop widths.
  values: Slow 4G, cache off, 390px and 1440px viewports, 4x CPU slowdown on the phone profile; take the median of 3 loads. Lighthouse mobile profile: simulated 150ms round trip, 1.6 Mbps down, 750 Kbps up, 4x CPU; the DevTools-applied equivalent is 562.5ms request latency, 1474.56 kbps down, 675 kbps up. Emulated screen 412 by 823 at 1.75 device pixel ratio. Production build.
  why: A warm cache on office fibre hides late fonts, late images and layout shift.
  check: DevTools network and CPU throttling set as listed; record the load at both widths and step through the frames.
- **PRF-03** `should` `consensus` Confirm animation and effect performance on a real mid-range phone.
  values: Remote-debug a mid-range Android device and an iPhone with Low Power Mode on.
  why: Desktop CPU throttling does not reproduce a phone GPU, thermal limits or Low Power Mode.
  check: A device recording shows no dropped frames during the heaviest animation.
- **PRF-04** `should` `practice` Classify a "feels slow" report before fixing: real cost, missing acknowledgement, an animation in the way, or over-blocking loading state.
  values: For jank, check in this order: animated property type, busy main thread, per-frame re-render, inherited CSS variable, blur above 20px, then will-change.
  why: Each cause has a different fix, and speeding up the network does nothing for a missing pressed state.
  check: The change description names one cause and the evidence for it.
- **PRF-05** `should` `practice` Fix any uncaught script error on load before judging anything else.
  why: An exception can stop hydration, lazy loading and animation setup, which distorts every other measurement.
  check: Load the page with the console open: zero uncaught errors and zero failed requests for critical assets.
- **PRF-06** `should` `practice` Set page weight budgets and fail the build when the upper tier is exceeded.
  values: Warn / fail: total transfer 1500 / 3000 KiB; images 1200 / 2400 KiB, largest image 350 / 700 KiB; JavaScript 450 / 900 KiB; CSS 120 / 250 KiB. Set Cache-Control on static assets. Stricter starting budget for content and commerce pages: JavaScript < 300 KB compressed, CSS < 100 KB, fonts < 100 KB, third-party < 200 KB, above-fold images < 500 KB, inlined critical CSS < 14 KB, TTFB < 800ms. Images other than the hero stay under 250 KB.
  why: Weight creeps one asset at a time unless a number stops it.
  check: Sum transferSize from performance.getEntriesByType('resource') per type, or run a bundle size check in CI.
- **PRF-69** `should` `std` Split a slow LCP into its four parts before fixing it.
  values: TTFB, resource load delay, resource load duration, element render delay. Load delay and render delay each stay under 10% of LCP; TTFB and load duration take about 40% each. These shares are guides relative to each other.
  why: Each part has a different fix, and compressing the image does nothing when discovery is late.
  check: Read the LCP breakdown in the DevTools Performance panel and name the largest part in the change note.
- **PRF-72** `should` `std` Keep pages eligible for the back/forward cache.
  values: Back and forward are about 1 in 10 desktop and 1 in 5 mobile navigations. No unload listeners (use pagehide), and no Cache-Control: no-store on pages that do not need it. Our addition: pagehide is not teardown. When its event.persisted is true the page may come back from the back/forward cache, so pause loops and keep GPU resources, then resume them in a pageshow handler whose event.persisted is true; dispose (PRF-61) only when persisted is false, or rebuild everything on pageshow. Meng To's three.js demos show the failure: four of them dispose their renderer on pagehide and have no pageshow handler.
  why: A cached page restores instantly on back and forward, which covers a large share of navigations.
  check: DevTools Application > Back/forward cache > Test; or read performance.getEntriesByType("navigation")[0].notRestoredReasons. Open a page with a canvas effect, go to another page and press Back: the effect runs again.
- **PRF-78** `should` `std` Split a slow interaction into input delay, processing time and presentation delay, and fix the largest.
  values: INP good <= 200ms, poor > 500ms at the 75th percentile. Input delay: break up long tasks and defer third parties. Processing: shrink the handler or use a worker. Presentation: smaller DOM and less layout invalidation. In Chrome and Edge 123+, long-animation-frame entries name the script and its forced layout time.
  why: Trimming a handler does nothing when the delay comes from a long task that ran before it.
  check: Open the interaction in the Performance panel and record the three durations.
- **PRF-90** `should` `std` Judge INP on field data from whole visits; a lab run only sees the interactions you script.
  values: Counted: clicks, taps and key presses. Not counted: hover, scroll and zoom. Reported value: the longest interaction, ignoring one outlier per 50 interactions, at the 75th percentile of page loads.
  why: INP reports the slowest interaction of a visit, which is rarely the one a scripted test clicks.
  check: Real-user monitoring reports INP per route with the interaction target attached.
- **PRF-91** `should` `std` In lab runs, track Total Blocking Time as the stand-in for INP and keep it under 200ms.
  values: TBT sums the part of each main-thread task beyond 50ms after First Contentful Paint. Target < 200ms on average mobile hardware. It never replaces field INP.
  why: INP needs real interactions, while blocking time shows the same main-thread congestion in a scripted load.
  check: Lighthouse report on the mobile profile shows Total Blocking Time below 200ms.
- **PRF-92** `should` `std` Measure CLS across the whole page life, including scrolling and in-page navigation; most lab runs stop at load.
  values: A session window groups shifts less than 1s apart, capped at 5s; CLS is the largest window's score. Shifts within 500ms of a tap, click or key press are excluded; scrolls and drags are not input.
  why: CLS takes the worst burst of shifts in the visit, and shifts can also happen after the initial load.
  check: Field CLS and lab CLS are compared per route; a large gap means post-load shifts.
