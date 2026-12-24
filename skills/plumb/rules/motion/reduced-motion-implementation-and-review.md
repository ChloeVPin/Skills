# Motion: Reduced motion, implementation and review
The mechanics that keep motion accessible, cheap to run and verified in motion instead of in stills.

- **MOT-73** `must` `std` Under prefers-reduced-motion, remove translate, scale, rotate and parallax, and keep opacity and colour transitions.
  values: @media (prefers-reduced-motion: reduce) { .popover { transition: opacity 150ms ease-out; transform: none } }. Keep essential progress indicators. Also zero all delays and staggers; drags keep 1:1 tracking without momentum; ::view-transition-group(*) { animation: none } keeps only the crossfade. Fade length 120-180ms. Use transform: none, not scale(1).
  why: People who ask for less motion still need state feedback; movement is the trigger, fades are safe.
  check: Enable Reduce Motion in the OS or devtools rendering panel; open every overlay. Nothing changes position or size, and state changes still fade.
- **MOT-74** `must` `consensus` Under reduced motion, show authored sequences, scroll-scrubbed timelines and demos as a designed final frame.
  values: Bypass smooth scrolling and scrubbed timelines. Demos: the payoff frame, never a mid-change frame. Marquee: static wrapped list. Pinned narrative: stacked document, class applied before paint, return before any animation code runs. Meng To's scroll-worlds recipe treats a scroll-driven 3D camera this way: it holds the authored pose of the chapter in view and changes pose at chapter boundaries, snapping to the nearest camera waypoint with stagger and blur removed. Clear inline animation styles (GSAP clearProps). No carousel auto-advance. Give each moment the same still on phones under 640px.
  why: A shortened animation is still motion; the user asked for the result without the journey.
  check: With Reduce Motion on, load each marketing page: hero, pinned sections and demos render their end state and nothing auto-plays.
- **MOT-75** `should` `practice` Handle reduced motion in one place, through tokens or a shared media query.
  values: @media (prefers-reduced-motion: reduce) { :root { --travel: 0px; --scale-from: 1 } }, or wrap all movement in @media (prefers-reduced-motion: no-preference).
  why: Per-component handling is forgotten on the next component, leaving the preference half honoured.
  check: Grep prefers-reduced-motion: it should appear in the token layer or a shared utility, and every transform animation should resolve through it.
- **MOT-76** `must` `consensus` Never write transition: all; list the exact properties.
  values: transition: transform 200ms var(--ease-out), opacity 150ms var(--ease-out)
  why: all animates properties you did not intend, including layout ones, and silently picks up future changes.
  check: Grep transition: all, transition-property: all, and bare Tailwind transition or transition-all classes. Include inline styles, CSS-in-JS and Tailwind arbitrary values such as duration-[300ms] in the grep.
- **MOT-77** `should` `std` Animate transform and opacity by default, and move layout with FLIP or view transitions.
  values: Prefer the individual translate, scale and rotate properties. filter, clip-path and box-shadow only on small areas and after measuring. Fill a connector or progress track with scaleX or a translated fill, never width. Paint properties (background, color) only on small elements.
  why: Transform and opacity run on the compositor; width, height, top, left, margin and padding force layout every frame.
  check: Grep transitions and keyframes for width, height, top, left, right, bottom, margin and padding; profile and look for Layout in each frame.
  unless: Measured accordion height (MOT-35).
- **MOT-78** `should` `consensus` Use the cheapest tool that fits: CSS transition, then @starting-style, then keyframes, then the Web Animations API, then a library.
  values: Transition: hover, press, toggles. @starting-style: mount. Keyframes: fixed one-shot sequences. WAAPI: programmatic control. Library: springs, gestures, layout and exit orchestration. Shared-element continuity: View Transitions API. Match the animation library the component already imports before adding another.
  why: A dependency for something CSS already does costs bundle size and adds a second animation system to keep in sync.
  check: For each motion-library import, confirm it uses springs, gestures, layout or exit orchestration.
- **MOT-79** `should` `practice` Disable all transitions for the frame in which the theme switches.
  values: Inject *, *::before, *::after { transition: none !important }, force a style flush, remove after two animation frames.
  why: Otherwise every element fades its colours at once on its own duration, which looks like a slow flicker.
  check: Toggle the theme at 0.1x; all colours change on one frame.
- **MOT-80** `consider` `consensus` Apply SVG transforms to a wrapper with transform-box: fill-box and transform-origin: center.
  values: g.icon { transform-box: fill-box; transform-origin: center } A node positioned by a transform attribute gets an outer group for position and an inner group for animation.
  why: SVG elements default to the viewBox origin, so rotation and scale swing around the wrong point.
  check: Rotate the shape 180 degrees; its bounding box centre must not move.
- **MOT-81** `consider` `practice` Convert per-frame smoothing factors to time-based damping so motion matches at every refresh rate.
  values: k = 1 - Math.pow(1 - 0.055, dt * 60); x += (target - x) * k Equivalent: x += (target - x) * (1 - Math.exp(-dt / tau)), tau 0.1-0.3s, dt taken from frame timestamps and clamped to 1/30s. Under reduced motion, a pointer-driven reveal that is content and stays sets k to 1, so the value sits on its target with no trailing ease, as A11-58 keeps a drag 1:1 (Meng To's reveal-ink-on-hover); a decorative pointer trail is not loaded at all (PRF-57).
  why: A fixed per-frame lerp runs twice as fast on a 120Hz display as on a 60Hz one.
  check: Grep x += (target - x) * constant inside requestAnimationFrame loops; compare the result at 60Hz and 120Hz. With reduced motion on, move the pointer and stop: the effect stops on the same frame.
- **MOT-82** `should` `consensus` Review every animation in slow motion and frame by frame, including one interruption, before accepting it.
  values: Devtools animation speed 10-25%, or a screen recording stepped at 40-80ms intervals. Inspect press, midpoint, hand-off frame, exit and loop seam. Failure shapes to look for: entrance replaying on content already there; brightness dip in a crossfade; one layer outlasting the rest; shadow switching on or off at an end frame. To match a reference, read el.getAnimations({subtree: true}) timing and keyframes instead of estimating.
  why: Start and end stills hide the faults that matter: jumps at hand-off, double images, restarts and stretched text.
  check: Checklist: no frame with two copies of an element; no jump at hand-off; reversal continues from current value; text never stretches; origin points at the trigger.
- **MOT-118** `should` `practice` Scope library animations to their component, create them only after mount, and revert them on unmount.
  values: React: useGSAP(() => { ... }, { scope: ref }), contextSafe for later handlers. Others: gsap.context(fn, scope) in onMounted or onMount, ctx.revert() in cleanup. Never call the library during server render. Several tweens on one property: overwrite: "auto", and immediateRender: false on later from() tweens. Remove markers before production.
  why: Unscoped tweens outlive their elements, leak memory and animate stale nodes after navigation.
  check: Navigate between routes ten times and count active tweens and scroll triggers; the count returns to baseline. Grep markers: true.
- **MOT-119** `should` `practice` To replay a CSS animation, remove its class, force a reflow, then add the class back.
  values: el.classList.remove("shake"); void el.offsetWidth; el.classList.add("shake"). A separate closing class is removed after the close duration.
  why: Removing and re-adding a class in one frame is batched into no change, so the animation never restarts.
  check: Trigger the animation twice in a row; it must play both times.
- **MOT-120** `should` `practice` Never animate transform on an element that already uses transform for layout; put the animation on an inner element.
  values: Static wrapper carries the layout transform, such as translate(-50%, -50%), or centres an overlay with grid or flex (LAY-75); inner element carries the scale or rotate. Or use the individual translate, scale and rotate properties for both. An element with display: contents has no box: give animated groups a real box.
  why: An animated transform replaces the whole property, so the centring or positioning offset is lost mid-animation.
  check: Grep animated elements for layout transforms such as translate(-50%, -50%), or -translate-x-1/2 in Tailwind 3, on the same node. Play the animation: the element must not jump off centre.
- **MOT-121** `consider` `practice` Express a spring in CSS by sampling it into linear(), with the duration taken where displacement settles.
  values: settle threshold 0.5% of target; cubic-bezier fallback declared first. Apply duration caps to the visual duration, not the settle time. Gesture releases stay on JS springs because a CSS transition carries no velocity. linear() is Baseline since December 2023.
  why: A cubic-bezier turns at most twice, so it cannot keep oscillating like a spring, and a wrong duration clips the tail.
  check: Compare the CSS curve with the JS spring at 0.1x. Grep linear( and confirm a fallback transition precedes it.
- **MOT-122** `should` `practice` When deleting an animation, also delete its start state and everything that waited on it.
  values: Remove initial={{ opacity: 0 }}, opacity: 0 with fill-mode forwards, observer reveal classes, onAnimationEnd and transitionend handlers, and timers such as setTimeout(focusInput, 200).
  why: A leftover opacity: 0, end-event handler or timed focus call leaves content hidden or behaviour delayed with no animation.
  check: After removing an animation, grep the component for opacity: 0, animationend, transitionend and setTimeout; load with animations disabled and confirm the element is visible and focus is immediate.
- **MOT-123** `must` `std` Never let any content flash more than three times in any one-second period.
  values: General flash: a pair of opposing luminance changes of 10% or more where the darker state is below 0.80 relative luminance. Flashes covering under 25% of a 10-degree field (about 341 x 256px on a 1024 x 768 screen) are exempt. Blinking faster than 3 times a second counts as flashing.
  why: WCAG 2.3.1 sets this Level A limit because faster flashing can trigger seizures.
  check: Step through strobes, error blinks, hard colour cuts and video frame by frame; count pairs of opposing luminance changes in each second.
- **MOT-124** `must` `std` Give auto-updating content that starts by itself beside other content a control to pause, hide or slow its updates.
  values: Live tickers, feeds, rotating headlines, auto-refreshing counts and timers. The control pauses, stops, hides or sets update frequency.
  why: WCAG 2.2.2 requires this at Level A, with no five-second allowance for auto-updating content.
  check: List every region that changes without input; each has a reachable control that stops or slows it.
  unless: Updates essential to the activity.
- **MOT-125** `should` `std` Let users switch off motion triggered by their own interaction, unless that motion is essential.
  values: Sufficient techniques: the prefers-reduced-motion query in CSS (C39) or read from script (SCR40), or an in-product setting. Colour and opacity changes that do not alter perceived size, shape or position fall outside the definition.
  why: WCAG 2.3.3 asks for this at Level AAA and names parallax scrolling as a common non-essential case.
  check: With the preference on, scroll, click and hover through the page; nothing moves, scales or pans in response.
- **MOT-126** `should` `std` Read the reduced-motion preference in script with matchMedia and respond to its change event.
  values: const mq = window.matchMedia('(prefers-reduced-motion: reduce)'); mq.addEventListener('change', apply). Applies to the Web Animations API, canvas loops, animation libraries and smooth-scroll engines. The query string needs its parentheses.
  why: CSS follows a preference change automatically, but script-driven animations keep running until code stops them.
  check: Toggle Reduce Motion while the page is open; script-driven motion stops without a reload.
- **MOT-127** `should` `practice` Serve a still image and no autoplaying video to users who prefer reduced motion.
  values: <picture><source srcset="hero.avif" media="(prefers-reduced-motion: no-preference)"><img src="hero.png" alt=""></picture>. Video: start playback from script only when the query reports no-preference; keep controls visible.
  why: web.dev advises against autoplaying video and animated images for users who asked for less motion.
  check: Enable Reduce Motion and reload; no video, GIF or animated image plays without input.
- **MOT-128** `should` `std` Add will-change only to fix a measured problem, shortly before the change, and remove it afterwards.
  values: Set from script just ahead of the animation (pointerenter, before a drag); clear when it ends. No permanent stylesheet rule across many elements. will-change: opacity or transform creates the stacking context up front.
  why: MDN calls it a last resort; overuse makes the page slower, since the browser already optimises what it can.
  check: Grep will-change; each hit has a profiled reason and a matching removal, or sits on one element that is always about to change.
  unless: An element that really is always about to change, such as a slide deck's pages.
- **MOT-129** `should` `std` Animate position and size with transform so the change does not register as a layout shift.
  values: translate() in place of top, right, bottom and left; scale() in place of width and height. Shifts within 500ms of a tap, click or key press are excluded from CLS; scrolls and drags are not counted as input.
  why: Core Web Vitals counts moved layout boxes toward CLS, while transform animates without triggering layout shifts.
  check: Record a Performance trace during the animation; the Layout Shifts track stays empty.
  unless: Measured accordion height (MOT-35), which runs inside the 500ms input window.
