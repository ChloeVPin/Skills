# Performance: Rendering and animation cost
Keep per-frame work on the compositor and off the main thread.

- **PRF-37** `should` `practice` Animate transform and opacity by default, and require a stated reason for any other animated property.
  values: Compositor: transform (translate, scale, rotate), opacity. Paint: color, background, box-shadow, border-radius. Layout: width, height, padding, margin, top, left. Allowed with a reason: clip-path, small filter values, a measured height. React Native follows the same split: animate transform and opacity, such as scaleY with transformOrigin top for a collapsing panel.
  why: Only these two properties skip layout and paint, so they stay smooth while the main thread is busy.
  check: grep transition and @keyframes for width, height, top, left, margin, padding; each hit needs a justification or a swap. Record the animation in the Performance panel: no Layout or Paint events repeat per frame.
- **PRF-38** `must` `consensus` Name the exact properties in every transition; never use transition: all.
  values: transition: transform 150ms ease-out, background-color 150ms ease-out. Tailwind: transition-[scale,background-color] or transition-transform, never transition-all.
  why: transition: all animates layout and paint properties by accident and hides which change is intended.
  check: grep -E 'transition(-property)?:\s*all|transition-all' returns nothing.
- **PRF-39** `should` `std` Swap layout animation for cheap equivalents: scale for size, translate for position, clip-path for reveals.
  values: width/height to scale(); top/left/margin to translate(); width reveal to clip-path: inset(0 100% 0 0) to inset(0); show/hide with opacity, then visibility: hidden at the end. Reorder, resize and re-parent with FLIP: measure first and last rects, apply the inverse transform, animate it to none. Expand to content height with grid-template-rows: 0fr to 1fr, or interpolate-size: allow-keywords as an enhancement only; it is experimental and not Baseline. Collapse a scrolling header by translating and fading its content inside a fixed-height clipped box.
  why: The swap gives the same visual result without recalculating layout on every frame.
  check: The performance trace shows no Layout events repeating during the animation.
- **PRF-40** `should` `consensus` Animate a shadow by fading a pseudo-element that carries the target shadow.
  values: .card::after { content: ""; position: absolute; inset: 0; border-radius: inherit; box-shadow: var(--shadow-lg); opacity: 0; transition: opacity 200ms } .card:hover::after { opacity: 1 }
  why: Changing box-shadow repaints every frame, while fading a pre-painted layer is compositor work.
  check: grep transition lists for box-shadow.
  unless: A single small element changing shadow on hover costs little; measure before swapping.
- **PRF-41** `must` `consensus` Keep animated blur under 20px, and confine blur and backdrop-filter to small, bounded regions.
  values: blur() < 20px when animated; 2 to 5px to soften a crossfade. Prefer a plain translucent scrim behind modals; cut blur layers on low-end devices. Aim for 8px or less on one-shot animated blur. Put backdrop-filter only on fixed or sticky elements, never stack one backdrop-filter over another, and keep grain or noise on a single fixed layer with pointer-events: none.
  why: Blur cost grows with radius and area, and large animated blurs drop frames on phones.
  check: grep for blur( values of 20px or more inside transitions and keyframes, and for backdrop-filter on full-viewport elements.
- **PRF-42** `should` `std` Add will-change only after measuring dropped frames, only on the moving element, and remove it at rest.
  values: will-change: transform, opacity or filter; never all. Naming a property that creates a stacking context or a fixed-position containing block, such as transform, creates it up front. Same caution for transform: translateZ(0). Set it just before the animation starts and reset to auto when idle. Confirm promotion in the Layers panel; never assume it.
  why: Each promoted layer costs GPU memory, and blanket promotion slows the page it was meant to speed up.
  check: grep will-change: every hit names a compositor property, sits on one animating element, and has a recorded reason.
- **PRF-43** `should` `practice` Write per-frame transforms on the moving element itself, never through a CSS variable set on a parent.
  values: el.style.transform = `translateY(${y}px)` If a variable must animate, register it with @property and inherits: false so descendants skip style recalculation.
  why: A variable changed on a parent recalculates style for every descendant on every frame.
  check: grep for style.setProperty('--' inside pointermove, scroll or requestAnimationFrame handlers on container elements.
- **PRF-44** `must` `consensus` Keep per-frame values out of framework state: write styles through a ref or an animation value.
  values: ref.current.style.transform = …, or a motion value (y.set(next)). Commit to state once, on release. Pointer and scroll handlers only record the target; one requestAnimationFrame callback writes the transform, at most once per frame. In React, move ticking state such as timers into a small child so heavy siblings do not re-render.
  why: A state update per pointer move re-renders the component tree up to 120 times a second.
  check: grep for state setters inside pointermove, scroll, wheel and requestAnimationFrame callbacks.
- **PRF-45** `must` `std` Batch all layout reads before all style writes, and never read layout every frame.
  values: Reads that force layout when styles changed earlier in the same frame: offsetHeight, offsetWidth, getBoundingClientRect(), scrollTop, getComputedStyle(). Read first, then write in requestAnimationFrame; observe size with ResizeObserver.
  why: A read after a write forces a synchronous layout, and doing it in a loop multiplies the cost.
  check: The performance trace shows no "Forced reflow" warnings; grep for layout reads inside loops that also set styles.
- **PRF-46** `should` `std` Keep per-frame work under 16.7ms, and design interactive motion for the 8.3ms budget of 120Hz screens.
  values: 60Hz: 16.7ms per frame, of which the page gets about 10ms after browser overhead. 120Hz: 8.3ms. Drive script animation with requestAnimationFrame. Native cold launch: about 400ms to the first interactive frame. While anything moves, no animation frame may exceed 50ms.
  why: Work that overruns the frame budget shows as stutter, most visibly during drags and scrolls.
  check: In a trace of the animation, no frame exceeds 16.7ms and no long task overlaps it.
- **PRF-47** `should` `std` Run animations that play during navigation, data fetching or hydration in CSS or the Web Animations API.
  values: CSS transitions and keyframes, or element.animate(), on transform and opacity. In animation libraries, layout animation, per-frame callbacks and drag inertia always run on the main thread.
  why: Script-driven animation freezes when the main thread is busy, which is exactly when these play.
  check: Add a 200ms blocking loop during the animation: it keeps moving.
- **PRF-48** `should` `std` Register touch and wheel listeners as passive, and use native scrolling with IntersectionObserver for scroll effects.
  values: addEventListener('touchstart', fn, { passive: true }); passive is already the default for touchstart and touchmove on window, document and body, and for wheel there only in Chrome and Firefox, not Safari (MDN browser-compat-data), so set it on element listeners and on every wheel listener. scroll-driven effects through IntersectionObserver or CSS scroll timelines. Block gestures with touch-action, which keeps listeners passive. Run post-scroll work on scrollend. Link motion to scroll with animation-timeline: view() or scroll() (Baseline newly available, October 2026; keep a static fallback); never animate from a scroll listener or polled scrollY.
  why: A blocking listener makes the browser wait for script before every scroll frame.
  check: grep for wheel, touchstart and touchmove listeners without passive: true, and for handlers that set scroll position on wheel.
  unless: Canvas and WebGL scenes, which cannot take a CSS scroll timeline: read a ViewTimeline's currentTime once per animation frame (clamped), or the section's position once per frame only while an IntersectionObserver reports it on screen (VIS-26).
- **PRF-49** `should` `practice` Debounce search requests by about 300ms and throttle scroll and resize handlers to about 100ms.
  values: Search debounce 300ms; scroll throttle 100ms; resize-observer callbacks 100ms. Show cached or local matches at once while the request waits.
  why: Firing work on every keystroke or scroll event queues more than the main thread can finish.
  check: Type quickly and count network requests: one per pause, not one per key.
- **PRF-50** `should` `std` Break tasks longer than 50ms into chunks, and move heavy computation to a Web Worker.
  values: INP <= 200ms. Yield between chunks with scheduler.yield() or setTimeout; run non-critical work in requestIdleCallback; parse, sort and encode large data in a worker. Fall back to setTimeout(0) where scheduler.yield is missing (Safari, as of December 2026). Keep long jobs such as syntax highlighting away from a running transition.
  why: A long task blocks input handling, which is what INP measures.
  check: The trace of a typical interaction shows no long task above 50ms between input and next paint.
- **PRF-51** `should` `practice` Mark expensive renders triggered by typing or filtering as non-urgent so input stays responsive.
  values: React: startTransition and useDeferredValue; elsewhere, update the input synchronously and schedule the heavy render after it. Keep per-keystroke work in controlled inputs small. Dim stale results, for example opacity 0.7, while the deferred render catches up.
  why: The keystroke must paint first, and the filtered list can follow a frame or two later.
  check: With 4x CPU throttle, type into a filter over a large list: characters appear without lag.
- **PRF-52** `should` `consensus` Pause looping animations, videos and render loops when they are off-screen or the tab is hidden.
  values: IntersectionObserver toggling animation-play-state: paused (include ::before and ::after); cancelAnimationFrame when hidden and restart on return; visibilitychange for hidden tabs; clamp each frame's delta so a resumed loop does not jump: dt = Math.min(dt, 1/30), where dt is the time between consecutive animation frames. Cap ambient loops at 30fps by adding each clamped dt to a running sum; once the sum reaches 1/30s less about 1ms, advance by the sum, draw and reset it to zero. Never gate at exactly 1/30s and then clamp the gated interval: a 75Hz screen passes every third frame (40ms), which a 1/30s clamp cuts to 33.3ms, so motion runs about 17% slow (about 4% at 144Hz), and at 60Hz a frame that arrives a fraction early skips to 50ms. Use an observer threshold near 0.2 and keep elapsed time across the pause. Three.js: renderer.setAnimationLoop(null) on visibilitychange.
  why: Invisible animation burns battery and competes with visible work for the frame budget.
  check: Scroll the effect out of view and count running animations with document.getAnimations(); CPU use falls to idle.
- **PRF-53** `should` `consensus` Virtualise lists and tables above about 50 rows so only visible rows are in the DOM.
  values: > 50 rows. Lighthouse's former DOM-size audit warned above about 800 body nodes and failed above about 1,400; since Lighthouse 13 the Optimize DOM size insight reports the element count but sets no limit on it, and flags slow layout or style work instead. A windowing library renders the visible range plus a small overscan. React Native and native lists always use the recycling component: FlatList or FlashList, LazyColumn, List.
  why: Thousands of nodes slow style, layout and memory even when they are scrolled out of view.
  check: Scroll a 1,000-row list and count rendered row elements: it stays near the visible count.
  unless: Rows are simple and content-visibility is enough.
- **PRF-54** `should` `std` Apply content-visibility: auto with an intrinsic size to long off-screen sections, and contain independent regions.
  values: content-visibility: auto; contain-intrinsic-size: auto 600px; contain: layout paint on self-contained widgets. Apply it to below-the-fold sections and long-list items only, for example contain-intrinsic-size: auto 80px per row.
  why: The browser skips layout and paint for skipped content at almost no code cost.
  check: Rendering time in the trace drops on first load; the scrollbar does not jump while scrolling, which confirms the intrinsic size.
- **PRF-55** `must` `consensus` On teardown, remove listeners, clear timers, cancel animation frames, disconnect observers and abort pending requests.
  values: AbortController for fetch and listeners; clearInterval; cancelAnimationFrame; observer.disconnect(); remove listeners with the same function reference.
  why: Leftover callbacks keep running after their view is gone, which leaks memory and slows every later page.
  check: Navigate between two routes ten times, wait 10 to 30s, then compare heap size and listener counts with the first visit.
- **PRF-66** `should` `practice` Give every requestAnimationFrame loop a stop condition, and restart it only when something changes.
  values: Stop when |current - target| < 0.0005 or every effect envelope is below 0.001. Mostly static 3D scenes render on demand (react-three-fiber: frameloop="demand" plus invalidate()). Skip the write when the value did not change.
  why: A loop that runs after motion has settled burns battery and main-thread time for nothing.
  check: Leave the page idle for 5s and record a trace: no animation frame callbacks fire.
- **PRF-67** `should` `practice` Use one animation system per component and load one copy of each animation library per page.
  values: Never mix CSS transitions, a layout-animation library and manual style writes on the same element. A library provided as a global is not also imported from npm.
  why: Two systems that both measure and mutate layout fight each other and double the per-frame work.
  check: grep each component for more than one of: transition on the animated property, a library animate call, direct style writes. Count library copies in the bundle.
- **PRF-74** `consider` `practice` Avoid :has() selectors keyed on state that toggles during interaction, especially on page-level wrappers.
  values: Read the state in script and set a data attribute on the element that changes. Measure with long-animation-frame forcedStyleAndLayoutDuration.
  why: Each toggle forces style recalculation across the whole subtree the selector can match.
  check: grep for :has([data-state, :has(:checked and group-has- on layout wrappers; profile style recalculation on toggle.
- **PRF-75** `consider` `practice` Never set inherited properties on the root for the length of a gesture; cover the page with a fixed layer.
  values: A position: fixed; inset: 0 overlay carries cursor: grabbing and captures pointer events during the drag.
  why: Changing cursor or user-select on body restyles every element at drag start and drag end.
  check: grep for document.body.style.cursor, userSelect and pointerEvents writes inside gesture handlers.
- **PRF-79** `consider` `practice` Add memoisation only where a profile shows repeated work, and pair memoised rows with stable props.
  values: React: memo on list rows plus useCallback handlers and stable keys, never the index when order changes. Apply one optimisation at a time and re-record. Profile target: components rendering longer than about 16ms.
  why: A memo wrapper with a fresh callback or object prop re-renders anyway and adds comparison cost.
  check: The profiler flamegraph before and after shows the memoised component skipped.
- **PRF-82** `should` `practice` In declarative native UI, keep sorting, filtering and formatting out of view bodies and give list items stable identifiers.
  values: SwiftUI: precompute in the model; ForEach uses a domain id, never \.self on reorderable values. Compose: key lazy items by id, and read animation and scroll state in the layout or draw phase. Triage order: observation fan-out, identity, body work, image decoding, layout.
  why: A view body reruns on every state change, and unstable identity forces rows to be rebuilt.
  check: Profile a scroll and a single state change with Instruments or the Layout Inspector: untouched rows do not recompose.
- **PRF-88** `consider` `practice` Animate a wrapper element around an SVG instead of the svg element itself.
  values: <span class="spin"><svg …></svg></span>
  why: Some browsers do not composite transforms on svg elements, so the animation repaints each frame.
  check: grep for animation or transition classes directly on svg elements.
- **PRF-89** `should` `practice` On mobile frameworks, run animations and gestures on the UI thread.
  values: React Native: Reanimated worklets and gesture-handler; fire threshold effects from a UI-thread reaction only when the boolean flips; memoise gesture objects. Flutter: RepaintBoundary around animated subtrees.
  why: An animation driven from the JavaScript thread stalls whenever that thread is busy.
  check: Block the JavaScript thread for 500ms during a gesture: the animation keeps tracking the finger.
- **PRF-93** `should` `practice` Keep the DOM small: stay under about 800 nodes in body, and treat 1,400 as the failure line.
  values: 800 and 1,400 body nodes are this canon's own lines, carried over from Lighthouse's DOM-size audit, which Lighthouse 13 retired; Chrome's replacement Optimize DOM size insight reports the element count but sets no limit on it, and flags layout or style work over 40ms that touches more than 100 layout objects or 300 elements. Remove wrapper elements, render hidden panels on demand, and window long lists.
  why: Every node adds style, layout and memory cost on load and again after each interaction.
  check: document.body.querySelectorAll('*').length on the heaviest route.
  unless: A document page whose length is the content; apply content-visibility to its sections instead.
