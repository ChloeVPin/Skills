# Motion: Authored moments, scroll and loops
Marketing and first-run surfaces may spend more on motion, within a fixed budget and with content that survives without it.

- **MOT-65** `must` `consensus` Make every page complete and readable in its first frame with no script or animation running.
  values: Hide to-be-revealed content only under a class that script sets (html.js [data-reveal]). After a safety timeout, show it anyway. The pre-hide rule must be synchronous CSS scoped to the script class and to prefers-reduced-motion: no-preference, so content never shows and then replays.
  why: Content hidden until a script reveals it stays hidden when the script fails, loads late or never fires.
  check: Load with JavaScript disabled and with animations disabled; scroll the full page and screenshot. No text or media at opacity 0.
- **MOT-66** `should` `consensus` Give a marketing page one authored motion moment, two on a long page, and leave the rest still.
  values: 1 moment; 2 at 8 or more sections; never 3. Layers allowed: hero entrance once on load, the authored moment, hover and press feedback. At most one pointer-following effect per page; no replaced cursor and no magnetic button. Scroll reveals and idle loops never count as the moment.
  why: One rehearsed sequence is remembered; many scattered effects blur into noise and slow reading.
  check: Count distinct non-hover animations on the page; scroll end to end and note everything that moves unprompted.
- **MOT-67** `should` `consensus` Do not apply a fade-up or reveal-on-scroll to every section, card or row.
  values: If one reveal is justified: play once, trigger at 20-30% visible, 8-16px offset, 300-600ms ease-out, handle elements already in view at init. Observer form: add the class once, then unobserve; rootMargin about -12% bottom. Scripted trigger: element top at 82-84% of viewport height.
  why: A blanket scroll fade delays content the user scrolled to read, and is the most recognisable sign of templated work.
  check: Grep whileInView, data-aos, animate-fade-in, reveal classes, IntersectionObserver class toggles and animation-timeline: view(); count the elements they touch.
- **MOT-68** `consider` `consensus` Stage a first-load hero entrance as 3-5 semantic chunks, 80-100ms apart, done in about 1.1s.
  values: Chunk: opacity 0, translateY(12px), filter blur(4px) to rest over 300-600ms ease-out; delays 0, 100, 200ms. Media never hidden: scale 1.05 to 1 at most. First load only. At most four staggered chunks; total 400-800ms including stagger is the common band.
  why: Chunks that follow the reading order introduce the page; per-element animation of one big block does not.
  check: Reload: the sequence runs once, finishes within ~1.1s, and does not replay on client-side navigation back to the page.
  unless: Product and task surfaces (MOT-09).
- **MOT-69** `must` `research` Keep native scrolling: never hijack the wheel, and derive scroll-linked state from scroll position alone.
  values: Progress comes from a CSS scroll() or view() timeline, or from a ViewTimeline's currentTime in canvas and WebGL scenes; where that is missing, read the section's position once per frame while it is on screen (VIS-26). Never animate from a scroll listener (PRF-48). No preventDefault on wheel. At most one smooth-scroll engine, and at most 1-2 pinned sections per page. Stage: position: sticky inside a tall track. One scroll-linked pattern per page, on structural elements only. No scroll story on docs, dashboards, forms or readers. Where a scene damps its render progress for weight, Meng To's scroll-worlds recipe takes the navigation highlight, progress rail, chapter labels and control availability from the exact scroll position, and uses the damped value only for the camera and other visuals.
  why: Scripted scroll breaks keyboard scrolling, anchors, restoration and every user's learned sense of speed.
  check: Grep wheel listeners with preventDefault and accumulated delta counters; test Space, Page Down, Home, anchor links and back-navigation restoration.
- **MOT-70** `should` `practice` Cap parallax displacement at 5% of the element's size and never apply it to body text.
  values: <= 5%. Image gets extra height (115%) inside an overflow: hidden frame so no edge shows.
  why: Layers moving at different speeds cause discomfort and make text hard to track.
  check: Scroll slowly past each parallax layer and measure offset against layer height; confirm no text node is inside a parallax layer.
- **MOT-71** `must` `consensus` Stop looping and continuous animations when off screen, when the tab is hidden and on unmount.
  values: IntersectionObserver to pause; visibilitychange to pause; kill or revert on teardown. Never let two systems animate the same property of one element.
  why: A loop nobody can see still costs battery and main-thread time, and leaked timelines pile up across navigations.
  check: Scroll the loop out of view and check the performance panel for continuing frames; navigate away and back, then count running animations with document.getAnimations(), which does not list requestAnimationFrame loops: check those in the performance panel.
- **MOT-72** `consider` `consensus` Open a looping demo on a finished frame, hold the payoff about 2 seconds, and hide the reset.
  values: Loop 10-16s in 3-5 beats (card-sized loops 2.5-4s). Payoff hold ~2s; nothing still for more than 3s; next cycle starts within ~1s. Reset while hidden or by a visible cause such as undo. Poster frame: the payoff beat. Re-animate only the last step each cycle (under 0.8s). Review by watching 10-15s of uninterrupted repetition at real size and checking the wrap.
  why: A demo must read as a still for anyone who glances at it, and a visible rewind breaks the story.
  check: Pause at a random frame: it works as a screenshot. Watch the seam: no element plays backwards.
- **MOT-105** `must` `consensus` Write the finished layout as base CSS and gate scroll-driven animation behind @supports (animation-timeline: view()) and a no-preference motion query.
  values: @supports (animation-timeline: view()) { @media (prefers-reduced-motion: no-preference) and (min-width: 40rem) { ... } }. Reading progress: animation-timeline: scroll(root), animation-duration: 1ms as in MDN's examples, scaleY on a 2px rule. Support: MDN lists animation-timeline as Baseline newly available since October 2026, so older browsers still need the static base.
  why: Browsers without scroll timelines, and users who reduce motion, then get the complete static page by default.
  check: Open the page in a browser without animation-timeline support; every section is fully visible and in final position.
- **MOT-106** `must` `std` Declare animation-timeline and animation-range after the animation shorthand.
  values: animation: reveal linear both; animation-timeline: view(); animation-range: entry 0% cover 30%;
  why: The animation shorthand resets animation-timeline to auto, so an earlier declaration is silently discarded.
  check: Grep rules containing animation-timeline; no animation: shorthand may follow it in the same rule. Computed animation-timeline must not be auto.
  unless: The longhand sits in a rule with higher specificity than the shorthand.
- **MOT-107** `should` `practice` Drive steps inside a sticky pane from a named view-timeline on the tall parent, giving each step its own range slice.
  values: .chapter { min-height: 280vh; view-timeline: --chapter block } li:nth-child(1) { animation-timeline: --chapter; animation-range: contain 5% contain 30% } then 30-55% and 55-80%.
  why: A named timeline on the track gives every child one shared progress value with no script.
  check: Scroll through the pinned section slowly; each step is fully shown within its slice and the ranges do not overlap.
- **MOT-108** `should` `practice` Where scroll timelines are unsupported, fall back to a one-time IntersectionObserver reveal, never a scroll listener or polyfill.
  values: rootMargin "0px 0px -12% 0px" to "-20%"; threshold 0.1; add the class, then unobserve.
  why: An observer costs nothing per frame, while scroll listeners and polyfills run on the main thread during scrolling.
  check: Grep addEventListener("scroll" and scroll-timeline polyfills in reveal code; expect none. Confirm unobserve is called after the first hit.
- **MOT-109** `should` `practice` Decide for each scroll effect whether scroll position scrubs it or triggers it, and never mix both on one property.
  values: Scrubbed: progress = clamp((y - start) / (end - start), 0, 1). GSAP: scrub or toggleActions, never both; numeric scrub is catch-up seconds. One continuous narrative: one master timeline, not per-section triggers. For scrubbed text, end is at most about a quarter of the viewport height past start, so a title resting anywhere above the bottom quarter is fully revealed (Meng To's scroll-scrubbed-object-handoff starts at 97.5% of the viewport height and runs for the smaller of 25% of that height and 88% of the element's height, with a 106px floor). A11-42 still sets the contrast of words not yet revealed.
  why: Two clocks writing one property fight, which shows as jitter and snapping when the scroll direction reverses.
  check: Grep ScrollTrigger configs containing both scrub and toggleActions. Scroll up and down across the trigger point quickly; the value must not jump. Stop scrolling with the heading at mid-viewport: it is fully revealed.
- **MOT-110** `should` `practice` In a pinned section animate the children, never the pinned element itself, and keep the spacer the pin creates.
  values: GSAP: pin the wrapper, tween a child; pinSpacing stays true. Horizontal scroll: tween the inner track with ease "none" and pass it as containerAnimation to triggers inside; inner entrances play once and never reverse.
  why: Transforming the pinned node shifts the measurements the pin and every later trigger depend on.
  check: Inspect the pinned element during the scene: its own transform is only what the pin applies. Later sections start where expected.
- **MOT-111** `should` `practice` Attach a scroll trigger to the top-level timeline or tween, never to tweens nested inside a timeline.
  values: gsap.timeline({ scrollTrigger: { trigger, start, end, scrub: true } }).to(...).to(...)
  why: A nested tween is driven by its parent's playhead, so a second driver from scroll leaves both fighting for control.
  check: Grep scrollTrigger: inside .to(, .from( and .fromTo( calls chained on a timeline; each hit is a failure.
- **MOT-112** `must` `consensus` Recalculate scroll trigger positions after images, fonts or injected content change the layout, and create triggers in page order.
  values: ScrollTrigger.refresh() after load and document.fonts.ready; refreshPriority when creation order differs from page order. Hand-rolled: re-render on scroll, resize, pageshow, load and fonts.ready. Meng To's scroll-worlds reference does not re-measure on touch browsers when only the viewport height changes and width and orientation stay the same (the URL bar showing or hiding), and re-measures on a width change, an orientation change, inserted content and a font swap. Our condition: skip height-only resizes only where sections are sized in svh or fixed units (LAY-61), so a height-only change does not move them.
  why: Start and end offsets are measured once, so any later layout shift makes scenes fire early or late.
  check: Throttle the network so images load late, then scroll; each scene must start at its intended position. Restore the page from back-forward cache and check again.
- **MOT-113** `should` `practice` Give each scene of a scroll story a resting plateau, and make something move from the first pixel of every segment.
  values: Dwell about 1.15 screens per scene, about 0.85 screens of travel between scenes; first change begins at about 1% of the segment. Pinned hero: 100-200vh (80-120vh on phones); main layer scales or moves at least 15%. No scroll-snap. On coarse pointers and narrow screens, multi-step pinned sequences (word-by-word reading, counters, catalogues, sticky stacks) become ordinary stacked sections with at most a simple reveal per section, and only the short phone-sized pinned hero above stays (Meng To's editorial-portfolio-chapters article); under reduced motion MOT-74's stills apply instead. When the scroll viewport is under 450px tall, such as a phone in landscape, nothing pins and the scenes stack in their final, interactive states (Meng To's scroll-scrubbed-object-handoff gates its pinned scene on a 450px height; applying the gate to the phone hero as well is our choice).
  why: A plateau gives a natural stop without scroll-snap, and dead scroll makes the page feel stuck.
  check: Scroll one wheel notch at a time through the story; every notch produces a visible change or sits inside a plateau no longer than about one screen. On a phone, no section other than the hero is pinned. At 800x400, no section is pinned.
- **MOT-114** `should` `consensus` Enable smooth scrolling only under a no-preference motion query and fine pointers, and set scroll-behavior: auto where script drives scroll position.
  values: @media (prefers-reduced-motion: no-preference) { html { scroll-behavior: smooth } }. Jump instantly for distances beyond one viewport height. Library: lerp about 0.08, driven from the animation ticker, off under (pointer: coarse). A script-driven scroll stops on wheel, touchstart and any scrolling key (arrows, Page Up and Down, Home, End, Space), and the page stays where the user took over (Meng To's horizontal-scroll-scenes; INT-54 says the same for a chat glide).
  why: Smoothed scrolling can cause motion sickness and fights touch momentum, and two smoothing systems double the lag.
  check: Enable Reduce Motion and click an in-page anchor: the page jumps. Grep for scroll-behavior: smooth on pages that also load a smooth-scroll library. Start an anchor glide and wheel during it: the glide stops at once and does not resume.
- **MOT-115** `consider` `opinion` Build a marquee by translating exactly half a duplicated track including half a gap, and pause it with animation-play-state.
  values: translate: calc(-50% - var(--gap) / 2); linear; infinite. Pause on hover and focus-within on the track. Customer logos stay still; a marquee may carry plain words. Put inert on the duplicated half of the track, and on any visual clone such as a frozen copy used in a scroll hand-off, so its text is not read twice and its links take no focus. Meng To's editorial-portfolio-chapters article asks the same of a hand-off clone (mark it aria-hidden and take its controls out of the tab order); we do both with inert, because aria-hidden on focusable content breaks A11-13.
  why: Any other distance produces a visible jump at the seam, and removing the animation to pause resets its position.
  check: Watch the seam at 0.25x for a jump. Hover: the track stops in place and resumes from the same position. Tab through the marquee: each link is reached once.
  unless: MOT-08 advises against marquees; this applies only when one is required.
- **MOT-116** `should` `practice` Render a canvas or scripted loop as a pure function of time, with whole turns per cycle and seeded randomness.
  values: phase p in 0-1; angle = p * n * 2 * Math.PI with integer n; seeded generator, never Math.random(); render(t) sets every property from t alone.
  why: The same time then always gives the same pixels, so the loop closes exactly and can be scrubbed or paused.
  check: Render the frames at t = 0 and t = loop length and diff them; they must be identical. Grep the render path for Math.random.
- **MOT-117** `must` `std` Give anything that moves on its own for more than 5 seconds beside other content a visible pause control.
  values: Carousels and marquees also stop on hover and focus. The control is a real button, outside the moving track. Pausing only while hovered or focused does not count as the mechanism. Motion started by hover, focus or scrolling into view counts as starting automatically.
  why: WCAG 2.2.2 requires a way to pause, stop or hide it at Level A, so that it does not distract people using the page.
  check: Time each autonomous animation; anything over 5s needs a reachable pause button that stops it in place.
  unless: Motion essential to the activity, and a loader that is the only content on screen.
