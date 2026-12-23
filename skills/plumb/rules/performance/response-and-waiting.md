# Performance: Response and waiting
Perceived speed comes from fast acknowledgement, honest progress and content that stays on screen.

- **PRF-07** `must` `research` Acknowledge every input within 100ms with a pressed state, a local result or a progress sign.
  values: 100ms. Apply :active or the pressed style on pointerdown, independent of when the request completes.
  why: Past 100ms users stop feeling that they caused the change, and with no sign at all they may repeat the input.
  check: Record at 60fps and count frames between input and first visual change: 6 frames or fewer.
- **PRF-08** `should` `practice` Deliver the result of an action within 400ms, or update the interface optimistically and reconcile later.
  values: 0 to 100ms feels instant; over 1s needs progress; past 10s attention leaves the task, so show percent-done, or a status line where the amount of work is unknown (PRF-10), and a way to cancel. The limit covers waiting, and deliberate motion is separate.
  why: Research puts the limit for an unbroken train of thought at 1 second; 400ms is a tighter target that two practitioners set.
  check: Throttle the API to 1s: toggles, likes and list edits still update at once and roll back on error.
  unless: Destructive or irreversible actions wait for server confirmation.
- **PRF-09** `should` `practice` Show a spinner or skeleton only after about 300ms of waiting, then keep it visible for at least 300ms.
  values: Delay 300ms (NN/g: no looped indicator under 1s); minimum display 300 to 500ms; switch to determinate progress or a status line after about 3s, and always by 10s.
  why: An indicator that flashes for a few frames reads as a glitch and makes a fast action feel slower.
  check: Throttle the request to 200ms: no indicator appears. Throttle to 450ms: an indicator that appears stays for at least 300ms.
  unless: First page load, where a layout-matched skeleton shows immediately.
- **PRF-10** `should` `research` Choose the loading treatment by what is known: layout, duration, or neither.
  values: Known layout: content-shaped skeleton. Known duration: determinate progress. Short unknown: small inline indicator. Long unknown: indeterminate indicator, a status line and a way to cancel or leave.
  why: A spinner shows only that the system is working, while a matched placeholder shows what is coming and real progress shows how long.
  check: For each async region, name which case applies and confirm the matching treatment is used.
- **PRF-11** `should` `practice` Use a skeleton only when it matches the real content's count, size and position.
  why: A skeleton that differs from the result causes the layout shift it was meant to prevent.
  check: Overlay a screenshot of the skeleton on the loaded state: block edges align within a few pixels.
  unless: Use a small inline indicator when the layout is unknown.
- **PRF-12** `should` `practice` Keep existing content visible and usable during a refresh, and mark it when it may be out of date.
  values: Show a subtle refreshing sign next to the stale content; keep scroll position.
  why: Replacing a full list with a spinner throws away information the user was reading.
  check: Trigger a refetch on a populated view: rows stay on screen and scrollTop does not change.
- **PRF-13** `should` `opinion` Never fake progress or delay a finished result to stage an animation.
  values: AI status: the activity indicator and its label follow the phase the agent reports, such as searching, solving or composing, and change only when that activity changes; when the phase is unknown, show a generic working state rather than a more interesting guess; never rotate status labels on a timer (Meng To thinking-orbs)
  why: Invented waiting spends user time and destroys trust in every later progress sign.
  check: grep for setTimeout or sleep calls around success handlers and for progress bars driven by a timer. For AI status, grep for label lists cycled by setInterval, and confirm each label change follows a phase event from the agent.
- **PRF-14** `should` `consensus` Paint the page shell at once and stream slow data into reserved regions.
  values: Server-render the shell and critical content; put each slow region behind its own boundary with a sized placeholder (React: Suspense).
  why: Users can orient and start reading while the slowest query is still running.
  check: Throttle one slow endpoint to 3s: header, navigation and unaffected regions render in the first paint.
- **PRF-15** `consider` `opinion` Start independent requests in parallel and await them together.
  values: const [user, posts] = await Promise.all([getUser(), getPosts()])
  why: Sequential awaits add each request's latency together for no reason.
  check: In the network waterfall, independent requests start at the same time; grep for consecutive await lines with no dependency.
- **PRF-16** `consider` `practice` Prefetch a route or heavy component on signs of intent, and never for every link in view.
  values: Pointer: hover, focus or pointerdown; optionally cursor proximity of about 100px or trajectory with a 20px margin. Touch: touchstart or entering the viewport. Apply where navigation latency is noticeable.
  why: Intent signals buy 100 to 200ms of head start without downloading pages nobody opens.
  check: Hover a link with the network panel open: its data request starts before the click.
- **PRF-17** `should` `practice` Budget create, update and delete requests to finish in under 500ms.
  values: < 500ms for POST, PATCH and DELETE at the 75th percentile.
  why: Slow writes make every form and toggle feel unreliable, whatever the page load speed.
  check: Read server timing for mutation endpoints; flag any above 500ms.
- **PRF-18** `consider` `practice` Spin loading indicators quickly.
  values: About one rotation per 0.6 to 0.8s is a common fast setting.
  why: A faster spinner makes an identical wait feel shorter.
  check: Inspect the spinner's animation-duration.
- **PRF-68** `should` `std` In an interaction handler, apply the visible change first, yield to the browser, then run the heavy work.
  values: button.classList.add("loading"); requestAnimationFrame(() => setTimeout(heavyWork, 0)). Send analytics after the heavy work, or in requestIdleCallback where it exists.
  why: INP is measured to the next paint, so work queued ahead of that paint counts as delay.
  check: In a trace of the click, the first paint after input precedes the long task.
- **PRF-76** `consider` `std` Prerender likely next pages with speculation rules at moderate eagerness, scoped to safe URLs.
  values: <script type="speculationrules">{"prerender":[{"where":{"href_matches":"/*"},"eagerness":"moderate"}]}</script>. Exclude logout, cart and other state-changing URLs. Hold analytics and ads until prerenderingchange when document.prerendering is true.
  why: A prerendered page activates near instantly, while eager rules on a large site waste bytes and server load.
  check: DevTools Application > Speculative loads lists the rules; measure hit rate, bytes and server load before widening.
- **PRF-81** `should` `std` On iOS, draw the first frame about 400ms after a cold launch, behind a matching placeholder, and be interactive when the launch animation ends.
  values: About 400ms from icon tap to the first frame (Apple's WWDC 2019 target). Do only the minimum before the first frame. The launch screen matches the first real screen and carries no text, and no logo unless the logo is a fixed part of that first screen. Restore prior state, including scroll position.
  why: People abandon an app that shows nothing useful within a couple of seconds.
  check: Measure a release build on the oldest supported device with the network off.
- **PRF-94** `should` `research` For any wait of 10 seconds or more, show percent-done progress and a clear way to cancel.
  values: Under 1s: no indicator needed; INT-51 allows one from 300ms. 2 to 10s: a looped indicator. 10s or more: percent-done, or step counts such as 3 of 12 files, plus cancel.
  why: Ten seconds is the limit of attention on one task, and people leave unless they know how long remains.
  check: Throttle the slowest operation past 10s and confirm that a determinate indicator and a cancel control appear.
  unless: The amount of work is unknown: show an indeterminate indicator, a status line and a way to cancel (PRF-10).
- **PRF-95** `should` `std` Fetch data before calling startViewTransition, and keep its callback to the DOM change alone.
  values: await data first; then document.startViewTransition(() => updateDOM(data)). Feature-detect and call the update directly when the API is missing. Cap any wait inside the callback, such as fonts, at about 100ms.
  why: The page is frozen from the snapshot until the callback's promise settles, so any wait inside it blocks input.
  check: Search for startViewTransition callbacks containing fetch or long awaits.
