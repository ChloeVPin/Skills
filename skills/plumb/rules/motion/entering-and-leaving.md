# Motion: Entering and leaving
How surfaces appear, disappear and change size, with one recipe per surface type.

- **MOT-22** `must` `consensus` Never start an entrance from scale(0); start from scale 0.95-0.98 with opacity 0.
  values: Tooltip, dropdown, popover: from 0.95-0.97. Modal, panel: from 0.96-0.98, exit to 0.98-0.99. Icons are the exception (MOT-38).
  why: A large scale range makes the surface lunge at the user.
  check: Grep for scale(0), scale: 0, scale-0 and scale values below 0.9 in initial, from and @starting-style states.
- **MOT-23** `should` `consensus` Pair entrance opacity with a small scale or translate so the surface arrives from somewhere.
  values: scale from 0.95-0.98, or translate 8px toward the resting position, plus opacity 0 to 1.
  why: A bare fade gives no sense of origin; a few pixels of movement tells the eye where the surface came from.
  check: Inspect entrance start states: opacity 0 should come with a transform.
  unless: Frequently opened surfaces (opacity only, 150ms), solid objects such as windows that should slide in opaque, and reduced motion.
- **MOT-24** `must` `consensus` Set transform-origin on popovers, dropdowns, menus and tooltips to the trigger; keep modals centred.
  values: transform-origin: var(--transform-origin) (Base UI); var(--radix-popover-content-transform-origin) and siblings (Radix). Manual: top left for a dropdown under a left-aligned button. Modals: center. Derive origin and slide direction from the resolved side after collision flipping, not the requested side.
  why: Scaling from the centre makes an anchored popup appear to grow out of empty space instead of its trigger.
  check: Inspect computed transform-origin on each open popup; it must not be half the width and half the height (the computed value is in px). Force a flip to the opposite side and confirm the origin follows. Force the popup to flip at a viewport edge; origin and slide direction must flip with it.
- **MOT-25** `should` `consensus` Move elements only far enough to show direction: 4-16px for UI, the element's own size for edge sheets.
  values: Text swap 4px. Menus and tooltips 6-8px. Popovers and cards 8-16px. Section entrances 12-24px. Sheets, drawers and edge-attached toasts: translateY(100%) or translateX(100%), never a pixel guess. Treat any UI travel above about 40px as sluggish and pull it toward 8px.
  why: Long travel takes attention and time without adding information about where the element came from.
  check: Grep translate values in enter and exit states; flag pixel values above 24px and hardcoded pixel offsets on variable-height sheets.
- **MOT-26** `should` `consensus` Send an element out along the path it came in on, with equal or smaller travel and a shorter duration.
  values: Enter translateY(12px) + opacity over 200-300ms; exit translateY(6-12px) + opacity over 150ms. Toast that rose from the bottom exits downward, and swipe-down dismisses it.
  why: A matching exit confirms where the element went; a different exit path implies it went somewhere else.
  check: Compare enter and exit states: same properties, same axis and sign, exit magnitude <= enter magnitude.
  unless: A swipe dismissal, which exits in the swipe direction.
- **MOT-27** `should` `consensus` Animate popovers, dropdowns and tooltips with opacity plus a small scale from the trigger.
  values: Popover, dropdown: opacity 0 + scale(0.95) to 1, 150-200ms var(--ease-out); exit 120-150ms to scale(0.96-0.99). Tooltip: scale(0.97) + opacity, 125ms. Alternative with slide: 4-8px from the trigger side plus scaleY 0.96, 150ms in, 100ms out.
  why: A shared recipe makes every anchored popup behave the same and keeps each one inside the duration budget.
  check: Inspect each popup's transition list: opacity and transform (or scale) only, durations in range.
- **MOT-28** `should` `consensus` Animate a modal from the centre with opacity and slight scale, and fade the backdrop on the same timing.
  values: Dialog: scale(0.96) + opacity, 250ms var(--ease-out); exit 200ms. Backdrop: opacity, same duration. Optional 8px lift on the panel. Native dialog: @starting-style.
  why: A modal has no anchor, and a backdrop on a different clock makes the dim and the dialog read as separate events.
  check: Compare transition-duration on dialog and backdrop; inspect dialog start scale.
- **MOT-29** `should` `consensus` Slide edge-attached drawers and sheets by their full size on a long, strongly decelerating curve.
  values: transition: transform 450-500ms cubic-bezier(0.32, 0.72, 0, 1); closed state translateY(100%). Small floating drawer: 200ms cubic-bezier(0.165, 0.84, 0.44, 1). Toast: translateY(100%) + opacity, 400ms.
  why: A sheet covers real distance, so it earns a longer duration, and the iOS-style curve keeps the first frames fast.
  check: Inspect the sheet's transition and closed transform.
- **MOT-30** `should` `consensus` Give occasional surfaces both an entrance and an exit, and keep the element in the DOM until its exit finishes.
  values: CSS: transition plus @starting-style and transition-behavior: allow-discrete. Firefox does not transition display (December 2026), so an element going to display: none disappears at once there. Libraries: a presence wrapper with an exit state on every child. After a fade-out also set visibility: hidden (GSAP: autoAlpha) so the element leaves the hit-test and accessibility tree. Cancel a pending close when the surface reopens.
  why: A surface that pops in or vanishes mid-fade breaks the link between the user's action and the result.
  check: Grep conditional renders of overlays ({open && <Panel/>}) with no exit handling; record a close at 0.1x and confirm the fade completes.
  unless: High-frequency surfaces (MOT-02), list add and delete in dense tools, and reduced motion: remove instantly.
- **MOT-31** `must` `consensus` Use CSS transitions or springs for any state the user can toggle again before the animation ends; reserve keyframes for one-shot sequences.
  values: Keyframes restart on re-trigger; transitions retarget. Gate any return keyframe behind a class added on first interaction so it cannot play on load.
  why: A transition retargets from its current value when the state flips, while a keyframe animation restarts from frame zero.
  check: Grep @keyframes used by toasts, toggles, drawers, menus and accordions; toggle each rapidly and watch for a jump to the start.
- **MOT-32** `must` `consensus` Put an entrance keyframe's hidden state in the from keyframe with fill-mode both, never in the base rule.
  values: @keyframes fade-in { from { opacity: 0 } } .item { animation: fade-in 300ms ease-out both; animation-delay: var(--delay, 0ms) }
  why: If the hidden state lives in the base rule, a failed animation leaves the element invisible.
  check: Grep base rules for opacity: 0 or visibility: hidden paired with animation; disable animations in devtools and confirm content shows.
- **MOT-33** `consider` `std` Use @starting-style for mount entrances and transition-behavior: allow-discrete for elements toggled from display: none.
  values: @starting-style { opacity: 0; transform: scale(0.96) } transition-property: opacity, transform, display, overlay; transition-behavior: allow-discrete. Fallback: set a data-mounted attribute after first paint. Nest @starting-style inside the open selector after its other declarations, or place it after that rule if top-level. Put allow-discrete on display and overlay inside the transition shorthand, or declare transition-behavior after the shorthand. Support: @starting-style is Baseline since August 2024; MDN lists transition-behavior as limited availability; overlay shipped in Chrome 117.
  why: Native entry styles remove the need for a mount effect or a library for simple enter and exit.
  check: Test in a browser without @starting-style support; the element must still appear, without the transition.
- **MOT-34** `should` `consensus` Take an exiting element out of layout flow at removal so its neighbours close the gap while it fades.
  values: Set position: absolute at the current offset before the exit, or AnimatePresence mode="popLayout". Inserted items: animate the newcomer and the space it opens together. Three roles in a list change: leaving items fade and shrink (scale 0.96, about 260ms), entering items fade in, staying items slide by FLIP.
  why: If neighbours wait for the exit to finish they jump afterwards, which reads as two unrelated events.
  check: Delete a middle list item at 0.25x; siblings must start moving on the same frame the item starts fading.
- **MOT-35** `should` `consensus` Animate height only for collapses and accordions, to a measured pixel height, within 200-270ms.
  values: Outer element animates to the measured height of an inner wrapper (ResizeObserver), overflow: hidden, 200ms ease-out with opacity. Fall back to auto while the measurement is 0. No height animation on per-keystroke changes. CSS-only options: :root { interpolate-size: allow-keywords } with block-size 0 to auto (experimental, limited availability: enhancement only), or grid-template-rows: 0fr to 1fr with padding on the inner wrapper. Never max-height. A wrapper around a nested collapse snaps (duration 0) when the child drives the change.
  why: Height forces layout on every frame, so it is tolerable only when short, rare and unavoidable.
  check: Grep transitions on height, max-height, width, top, left, margin and padding; each hit must be a collapse using a measured value or interpolate-size. Grep max-height transitions: each is a failure.
  unless: Position and size changes elsewhere: use transforms, FLIP or a view transition.
- **MOT-36** `should` `consensus` Make hierarchical and step transitions directional: forward enters from the right, back enters from the left.
  values: Full pane: translateX(110% * direction) in, opposite out. Small container: 8px shift with crossfade. Deeper modal layers enter from below. Mirror both directions in RTL. Paginated content: about 14px offset times direction.
  why: Consistent direction builds a spatial model, so the user knows where the previous screen went.
  check: Step forward then back while recording; the two transitions must mirror each other.
  unless: Lateral moves between tabs or siblings: no slide (MOT-05).
- **MOT-37** `must` `std` Give each shared-element pair a unique name derived from its id, mounted on one element at a time.
  values: view-transition-name: card-${id}; layoutId={`card-${id}`}. Key animated list items by stable id, never by array index. Two rendered elements sharing a name reject ViewTransition.ready and the whole transition is skipped.
  why: Duplicate names make the browser or library pick the wrong pair, or skip the transition entirely.
  check: Grep for static view-transition-name or layoutId values inside loops; search the live DOM for duplicate names during a transition.
- **MOT-38** `should` `consensus` Crossfade icon swaps with scale from 0.25, opacity and 4px blur over 300ms with no bounce.
  values: scale 0.25 to 1; opacity 0 to 1; filter blur(4px) to blur(0); spring duration 0.3 bounce 0, or 300ms cubic-bezier(0.2, 0, 0, 1). Both icons stacked in one grid cell. Use on copy/copied, play/pause, like/liked, loading/success. Copy to check: revert after 1500ms.
  why: Small icons can take a large scale range, and the blur hides the moment where two glyphs overlap.
  check: Trigger the swap at 0.1x; both icons overlap in place with no layout shift.
  unless: Static navigation icons, tab icons and hover-revealed row actions: swap instantly.
- **MOT-39** `should` `consensus` Change a control's label or count in place on the same element, with reserved width.
  values: Label: crossfade with 4-6px shift and optional blur(2-3px), ~200ms; width held at the largest state or eased. Numbers: roll changed digits only, font-variant-numeric: tabular-nums. Text sharing a prefix or suffix: keep shared letters still and cross-blur only the differing part (150ms, 4px, blur 2px). Number shift distance in em (0.14em), not px.
  why: Swapping in a second element makes the control jump, and a shifting width moves the target from under the pointer.
  check: Toggle the state at 0.25x; the control's left edge and neighbours stay still unless the resize is animated.
- **MOT-40** `consider` `consensus` When a same-place crossfade shows two overlapping states, add a 2px blur during the transition.
  values: filter: blur(2px) at mid-transition, 200ms; crossfade both states at once with scale 0.96-0.98 on the incoming one. Keep any blur under 20px for Safari. No blur on a plain fade or a theme change.
  why: A slight blur merges the outgoing and incoming states into one morph and hides the double image.
  check: Step frames at the midpoint; no frame shows two sharp overlapping states.
- **MOT-83** `should` `consensus` Play an entrance only the first time content appears; never replay it on re-render, state restore, cached views or route swaps.
  values: Presence wrappers: initial={false} at route and state-swap level. Chat history present at first render mounts with no entrance. Hero sequence: first entry only. A one-shot entrance that scrolls out of view before it ends jumps to its final state and frees its canvas; it neither pauses nor replays on return (Meng To's paint-ink-on-scroll).
  why: A replayed entrance tells the user something new arrived when nothing did.
  check: Navigate away and back, switch tabs and trigger a re-render while recording; content already seen must not fade or slide in again. Start an entrance, scroll past before it ends, then scroll back: it is finished and does not play again.
- **MOT-84** `should` `consensus` Reserve the View Transitions API for navigation-level changes, and use transitions or springs for anything the user can interrupt.
  values: @view-transition { navigation: auto } for cross-document moves. Toggles, drags, menus: CSS transitions. Support: same-document startViewTransition is Baseline since October 2025; cross-document @view-transition is Baseline newly available since 8 December 2026 (Chrome and Edge 126, Safari 18.2, Firefox 162), same-origin only.
  why: A view transition freezes the page into snapshots and cannot be retargeted mid-flight.
  check: Grep startViewTransition; each call site must be a route change or a one-shot layout change, never a toggle or drag handler.
- **MOT-85** `must` `consensus` Fetch data and decode images before starting a view transition or shared-element morph.
  values: await img.decode() and data, then startViewTransition. Prefetch the destination route. Chromium skips navigation transitions that take over 4s. Late content gets its own reveal.
  why: The new view is live, so late content pops in during or after the morph.
  check: Throttle the network to slow 3G and run the transition; the destination element must be present in the first new frame.
- **MOT-86** `should` `practice` Where the page must take clicks during a view transition, unname the root and set pointer-events: none on ::view-transition; after a transition to a new view, move focus to its content.
  values: :root { view-transition-name: none } ::view-transition { pointer-events: none }, which gives up the whole-page crossfade; elements with their own view-transition-name take no clicks until it ends; await transition.finished; then focus the new heading or region. Keep the transition short.
  why: The snapshot overlay otherwise swallows clicks for the whole duration and focus falls back to body when the focused node is removed.
  check: With the root unnamed, click an unnamed link during the transition; it must respond. Check document.activeElement afterwards.
- **MOT-87** `should` `practice` When only size or position changes, morph the frame and show the new content at once; crossfade only when content is replaced.
  values: ::view-transition-old(card) { display: none } ::view-transition-new(card) { animation: none }. Do not pair a shared-element morph with a fading page exit.
  why: Crossfading identical content produces a ghosted double image during the move.
  check: Step frames at the midpoint of a resize, filter or expand; no frame shows two copies of the same content.
- **MOT-88** `should` `practice` Choose view-transition variants with an attribute or transition type on the root, and give untyped back and forward navigation a default.
  values: html[data-vt="morph"]::view-transition-old(card) { display: none } html[data-vt="morph"]::view-transition-new(card) { animation: none }. Forward and back types set on the link or router call. Types (startViewTransition({ types }), :active-view-transition-type()): Chrome and Edge 125, Safari 18.2, Firefox 147, Baseline since 13 January 2026; the :active-view-transition selector alone is Safari 18 and Firefox 144; they are cleared when the transition ends and do not carry across documents.
  why: Pseudo-classes such as :not() cannot follow ::view-transition pseudo-elements, and browser history moves carry no type.
  check: Grep ::view-transition-*( selectors for trailing :not( or state pseudo-classes. Press the browser back button and confirm a sensible default plays.
- **MOT-89** `should` `practice` Keep morphs undistorted: animate position only where text would stretch.
  values: Motion: layout="position", or layout on direct children and borderRadius set in the style, animate or another animation prop. Add layout props only where layout changes.
  why: A morph scales the element or a snapshot of it, so corners and glyphs warp unless they are corrected.
  check: Pause a morph at 50% and compare corner radius and text proportions with the end states.
- **MOT-90** `consider` `opinion` When a container changes aspect ratio, never tween width and height or scale non-uniformly; use uniform scale plus an animated clip.
  values: transform: scale(0.96) to scale(1) with clip-path: inset(...) computed from the size difference.
  why: Non-uniform scaling stretches every glyph and image inside the container for the whole transition.
  check: Switch a desktop preview to a phone preview at 0.1x; text and images keep their proportions on every frame.
- **MOT-91** `should` `consensus` For FLIP moves, measure immediately before the change and clear inline transforms when the animation lands.
  values: Start: getBoundingClientRect() before the change, which includes a running transform. End: clear the transform, change the DOM, then read the rect again. Fly from the source element's rect to the destination's rect; hide the source as the flyer starts and swap to the real element in one update. Measure after document.fonts.ready.
  why: Stale measurements make elements start from the wrong place, and leftover transforms break the next layout.
  check: After a reorder completes, inspect the moved elements: style.transform is empty. Reorder twice quickly: no element starts from a wrong position.
- **MOT-92** `should` `practice` Keep a collapsing sidebar or panel's content at its open width and clip it, fading labels out before the width changes.
  values: Labels: white-space: nowrap; fade out before the collapse, fade in after the expand. Icons stay pinned in place while it moves; navigation icons do not stay behind without their labels (UXF-28).
  why: Text that rewraps on every frame of a width change is visible jank.
  check: Collapse the sidebar at 0.1x; no label wraps, truncates or squeezes on any frame.
- **MOT-93** `should` `practice` In a crossfade of opaque layers, keep the outgoing layer opaque under the incoming one, or fade both with opacities that sum to 1 and plus-lighter blending.
  values: Blending: isolation: isolate on the parent, mix-blend-mode: plus-lighter on both layers. Translucent layer of alpha a fading in by u over a fallback: fallback opacity = (1 - u) / (1 - u * a).
  why: Two half-transparent layers let the background through, which shows as a dip in brightness mid-fade.
  check: Crossfade two identical opaque layers over a contrasting background and sample pixels at 25%, 50% and 75%; none of the background shows.
- **MOT-130** `must` `std` Feature-detect document.startViewTransition and apply the DOM update directly when it is missing.
  values: if (!document.startViewTransition) { update(); return } document.startViewTransition(update). Detect types support separately before passing { update, types }.
  why: Same-document view transitions reached Baseline only in October 2025, so older browsers lack the method.
  check: Stub document.startViewTransition as undefined and repeat the action; the new state still appears.
