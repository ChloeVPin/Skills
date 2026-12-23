# Motion: Deciding what moves
Most motion decisions are made before any value is chosen: whether this element should animate at all.

- **MOT-01** `must` `research` State the job of each animation from a fixed list before building it, and delete any animation that has no job.
  values: Valid jobs: acknowledge an input, show a state change, keep spatial continuity, direct attention to one thing, explain (onboarding, marketing). Decoration qualifies only on rare moments. Motion never carries information alone: the end state must also read from static appearance.
  why: Motion without a job costs the user time on every viewing and teaches them to ignore movement.
  check: List every transition, animation and motion-library call in the diff; each needs a one-line purpose. Then hide each one in turn: if no information is lost, remove it.
- **MOT-02** `must` `consensus` Set the amount of motion by how often the user triggers the element, and give actions used 100+ times a day none.
  values: 100+/day (shortcuts, command palette, typing, list navigation): none. Tens/day (hover, row state): colour or opacity only, <= 150ms. Occasional (modal, drawer, toast): standard recipes. Rare or first-run (onboarding, success): expressive motion allowed. Bands: above 100/day none; 10-100/day functional motion only; under 10/day may add one expressive touch. A constantly seen animation is removed, never just shortened.
  why: An animation that pleases once becomes a delay on the hundredth repeat.
  check: For each animated element estimate daily triggers per user and compare with the tier table. Skip animations the platform supplies on standard components, but count any motion the product adds to them or swaps in for them.
  unless: The animation is one the platform supplies on a standard, unmodified component (back or tab transition, keyboard, scroll). Keep it as shipped and add nothing to it.
- **MOT-03** `must` `consensus` Show the result of a keyboard shortcut or keyboard navigation step on the next frame with no transition.
  values: Focus rings: static :focus-visible style, transition: none.
  why: Keyboard actions repeat fast, and any transition makes the interface lag behind the key press.
  check: Trigger each surface by its shortcut and step arrow keys through menus while recording; the final state must appear on the first frame after keydown.
- **MOT-04** `should` `consensus` Open context menus and other menus used many times a day instantly, and animate only their close.
  values: Open: no transition. Close: opacity to 0 and scale to 0.95-0.99 over 150ms ease-out.
  why: The user wants the menu content at once, while a short fade on close confirms the dismissal without delaying anything.
  check: Record a right-click at 0.25x: the menu is fully opaque on its first frame.
  unless: Menus opened occasionally, such as an account menu; use the popover recipe in MOT-27.
- **MOT-05** `should` `consensus` Switch tabs, segmented controls and sidebar destinations instantly; only the active indicator may slide.
  values: Panel content: no entrance. Indicator: transform only, 240-250ms ease-in-out. Selected-state fill: ~150ms fade.
  why: Lateral navigation has no spatial story to tell and happens too often to carry a content transition.
  check: Click through tabs while recording; panel content must not fade, slide or blur.
  unless: Hierarchical moves (list to detail, wizard steps) may use the directional transition in MOT-36.
- **MOT-06** `should` `consensus` Limit hover feedback on rows, list items and repeated cards to a colour, background or opacity change.
  values: background-color or border-color, 100-150ms ease-out. One hover signal per element, on the container. No hover state on non-interactive elements.
  why: Scale, lift and shadow growth replayed across a list while the pointer travels read as noise.
  check: Grep :hover rules and hover: utilities on repeated elements for transform, scale, translate or box-shadow.
- **MOT-07** `should` `consensus` Animate numbers, charts and table rows only when a value changes after a user action or a live update.
  values: No count-up on page load. No chart redraw from zero on refresh. Updates less than ~100ms apart: set the value with no animation. No overshoot easing or pointer-tracking tilt on data. On data change tween existing marks to the new value (about 280ms); never rebuild from zero. Count-up: real figures only, at most one per page, final value present in the markup.
  why: Motion on data should mean the data changed; replaying it on mount or refresh sends a false signal.
  check: Reload the page and trigger a background refresh; figures and charts must render in their final state.
- **MOT-08** `should` `consensus` Remove decorative infinite loops; loop only for loading, for live changing data, or inside one deliberate demo.
  values: Idle attention cue, if one is justified: first run after ~2.5s, repeat delay ~6s, paused during interaction. At most one loop per screen. Animated border or glow: only while hovered or focused. Hard limits if loops are allowed at all: one small loop of 4s or less, or one declared ambient loop of 8s or slower; a caret blinks at most 5 times; loaders avoid slow sway near 0.2Hz.
  why: Perpetual movement in peripheral vision competes with reading and with the controls the user is aiming at.
  check: Grep for animation-iteration-count: infinite, the infinite keyword, repeat: Infinity and repeat: -1; each hit must be a loader, a live-data indicator or the single demo loop.
- **MOT-09** `should` `consensus` On task and reading surfaces, render the page complete on load with no entrance sequence, loader animation or intro gate.
  values: Cached or restored views render with no fade and no skeleton. If an app screen gets any load motion, limit it to a 40-60ms-step opacity stagger.
  why: People open product screens to act, and load choreography makes them wait for content that already exists.
  check: Hard-reload each product route while recording; all content is at final position and opacity on first paint.
  unless: Marketing and first-run surfaces may run the single authored entrance described in MOT-68.
- **MOT-10** `should` `consensus` When two versions communicate the same thing, ship the shorter and smaller one; when unsure, ship no animation.
  values: To calm an animation: cut travel to 10-20px or less, remove bounce, shorten duration. Fix order for a motion problem: delete it, shorten or shrink it, fix its curve or origin, make it interruptible, move it to transform and opacity.
  why: Restraint is cheap to reverse, while excess motion is noticed on every use.
  check: Play the animation at half its duration and half its distance; if it still reads, keep the reduced version.
