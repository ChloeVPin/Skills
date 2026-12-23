# Motion: Duration and easing
A small fixed set of durations and curves, chosen by what the element does and how large it is.

- **MOT-11** `must` `research` Finish every user-triggered UI transition within 300ms.
  values: Default band 150-250ms. Over budget: cut to 200-250ms on the same curve. Feedback on press, hover and toggle: 200ms or less. Click responses over about 400ms read as lag.
  why: Past 300ms the interface feels like it is waiting on itself instead of on the user.
  check: Grep durations: any value above 300ms (0.3s) on a product-UI element needs one of the listed exemptions.
  unless: Drawers and sheets that cross a large part of the screen (350-500ms), toasts (400ms), shared-element morphs (300-500ms), and marketing or first-run sequences.
- **MOT-12** `should` `consensus` Pick duration from a per-element table, and give larger surfaces and longer travel more time.
  values: Press: 100-160ms. Hover and colour: 100-150ms. Toggle, switch, chip: 150-200ms. Tooltip: 125-150ms. Dropdown, select, popover: 150-250ms. Modal: 200-300ms (250ms typical). Drawer or sheet: 350-500ms. Toast: 400ms. Tab indicator: 240-250ms. Hierarchical page change: 200-400ms. Variable distance: clamp(150ms, distance / 500 s, 270ms). Container resize: 2ms per pixel of height change, clamped 150-270ms. By size: under 100px about 150ms, 100-500px about 300ms. Route change 200-400ms.
  why: A tooltip and a full-height sheet cover different distances, so one duration makes one sluggish or the other abrupt.
  check: Compare each element's duration with its row in the table.
- **MOT-13** `should` `research` Make each exit take 60-80% of the matching enter duration.
  values: Modal 250ms in, 200ms out. Dropdown 200-250ms in, 150ms out. Menu 200ms open, 120ms close. Spring equivalent: double stiffness on exit (300 in, 600 out, damping 30). More pairs: panel 400ms in, 350ms out; toast 350ms in, 250ms out. Never delay a close or hover-out, and never put overshoot on a close.
  why: The user has already decided to leave, so a lingering exit only holds up the next action.
  check: For every enter/exit pair compute exit / enter; flag ratios of 1.0 or above.
  unless: Single reversible motions keep one duration both ways: tab pill, accordion, icon swap, page slide.
- **MOT-14** `should` `consensus` Time the two directions of an interaction separately: fast for the system's response, slow where the user is deliberating.
  values: Press down 85-90ms, release 150-220ms. Hover in 150ms, hover out 120ms. Hold-to-confirm fill 2s linear, release snap-back 200ms ease-out. Hold-to-confirm: fire only if the fill completes while still held; drive from pointer and key events and ignore key repeat.
  why: Symmetric timing makes either the response feel late or the deliberate phase feel rushed.
  check: Inspect paired states (:hover and base, :active and base); the duration lives on the state being entered, and the two differ.
- **MOT-15** `should` `consensus` Define 4-6 duration tokens and 3-4 easing tokens once, and use only those.
  values: Example: --dur-fast: 120ms; --dur-base: 200ms; --dur-slow: 300ms; --dur-sheet: 450ms; --ease-out; --ease-in-out; --ease-drawer. Same component kind = same duration and curve. Map a value to a token by what the motion does (modal close, tooltip appear), never by the nearest number. A deliberate off-token value lives in one named constant.
  why: One-off values drift apart, and elements of the same kind then move at visibly different speeds.
  check: Grep for cubic-bezier( and numeric ms or s values outside the token file; count distinct values across the codebase.
- **MOT-16** `must` `consensus` Choose easing by role: ease-out for entering and responding, ease-in-out for moving on screen, ease for colour, linear for constant motion.
  values: Enter, exit, press, open, close: ease-out. Reposition, resize, morph, tab indicator: ease-in-out. Hover colour and opacity: ease. Spinner, progress, marquee: linear.
  why: Ease-out moves most in its first frames, so the interface appears to react the instant the user acts.
  check: Grep timing functions; ease-in-out must not appear on elements arriving from off screen or from opacity 0.
- **MOT-17** `should` `consensus` Never put ease-in on an entrance or on anything answering input, and default exits to ease-out as well.
  values: Allowed exception: an exit of 150ms or less on an element leaving the screen, e.g. cubic-bezier(0.4, 0, 1, 1), or the old snapshot of a view transition.
  why: Ease-in starts slowly, so the first frames after a click show almost nothing and the UI feels unresponsive.
  check: Grep for ease-in (excluding ease-in-out), easeIn, power*.in and cubic-bezier curves whose first handle hugs the x axis; each hit must be a short exit.
- **MOT-18** `should` `consensus` Replace the built-in easing keywords with stronger custom curves stored as tokens.
  values: --ease-out: cubic-bezier(0.23, 1, 0.32, 1); --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1); --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1). Accepted alternative ease-out: cubic-bezier(0.16, 1, 0.3, 1). Also widely used as ease-out: cubic-bezier(0.22, 1, 0.36, 1).
  why: The CSS keywords are shallow curves; a steeper deceleration makes the same duration feel quicker and more decisive.
  check: Grep for bare ease-out, ease-in-out keywords on transform transitions; they should resolve to the tokens.
  unless: Hover colour changes, where the plain ease keyword is fine.
- **MOT-19** `must` `consensus` Use linear easing only for things that represent time or constant motion.
  values: Allowed: progress bars, spinners, scrubbing, hold-to-confirm fills, scroll-linked values, marquees. A scroll-scrubbed tween itself is always linear (GSAP ease: "none"); any smoothing belongs to the scrub (0.8-1.4s catch-up), never to the tween.
  why: Linear movement on a triggered element looks mechanical because real objects speed up and slow down.
  check: Grep for linear in transition and animation declarations; each hit must be on the allowed list.
- **MOT-20** `should` `consensus` Give parts that move as one object the same duration and curve.
  values: Modal and backdrop; tooltip and arrow; drawer and its inner resize. Nested exits: child finishes within the parent's exit (parent 200ms, child 150ms).
  why: Parts on different timings separate visually and the surface reads as two objects.
  check: Compare transition values on a surface and its scrim, arrow and inner containers.
- **MOT-21** `consider` `practice` When an animation feels slow, shorten its duration before changing its curve.
  values: If motion feels late, shorten the duration; do not add delay. The only useful delay is about 80ms to filter accidental hover triggers.
  why: Duration dominates perceived speed, and an extreme curve on a long duration still drags through its tail.
  check: For each animation flagged as slow, check the diff: duration was shortened before any curve change. grep for animation-delay or transition-delay additions: zero new delays, except one hover debounce of about 80ms. Record the before and after durations.
- **MOT-131** `consider` `std` When building for Material Design 3, take durations from its 16-step token scale.
  values: Short 50, 100, 150, 200ms. Medium 250, 300, 350, 400ms. Long 450, 500, 550, 600ms. Extra long 700, 800, 900, 1000ms. The Android library's MaterialFade defaults to 150ms in and 75ms out; those are library defaults, not M3 token values (the token table sets short1 to 50ms and short2 to 100ms). Material now calls this duration system legacy: still used for transitions, no longer maintained; M3 Expressive components move with springs.
  why: Material defines duration as tokens and lengthens them as the animated area or distance grows.
  check: Grep durations in a Material codebase; each maps to a motionDuration token.
  unless: Products outside Material use the token set in MOT-15 and the cap in MOT-11.
- **MOT-132** `consider` `std` When building for Material Design 3, use its emphasized easing set for most transitions and the standard set for small utility ones: decelerate to enter, accelerate to exit.
  values: Emphasized decelerate cubic-bezier(0.05, 0.7, 0.1, 1). Emphasized accelerate cubic-bezier(0.3, 0, 0.8, 0.15). Emphasized for motion that begins and ends on screen is a two-segment path on Android with no single cubic-bezier, so on the web and iOS Material falls back to standard. Standard cubic-bezier(0.2, 0, 0, 1). Standard decelerate cubic-bezier(0, 0, 0, 1). Standard accelerate cubic-bezier(0.3, 0, 1, 1). Starting durations: emphasized 500ms, emphasized decelerate 400ms, emphasized accelerate 200ms, standard 300ms, standard decelerate 250ms, standard accelerate 200ms. An exit the user can bring back uses emphasized, not accelerate. Material now calls this easing and duration system legacy: still used for transitions, no longer maintained; M3 Expressive components move with springs.
  why: Material ties each curve to whether the element enters, leaves or stays, so one token set covers every transition.
  check: Grep cubic-bezier values in a Material codebase; each equals a token value. Full-screen and common transitions use the emphasized set; on the web and iOS, motion that begins and ends on screen uses standard.
  unless: Products outside Material follow MOT-16 to MOT-18.
