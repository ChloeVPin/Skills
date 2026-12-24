# Motion: Component recipes
Exact timings for common components, each consistent with the general rules above.

- **MOT-94** `should` `practice` Delay only the first tooltip in a group; open its neighbours with no delay or animation, and close a tooltip at once when the pointer has left its trigger, the tooltip and any gap between them.
  values: First tooltip: the delay in INT-65, then 125-150ms from scale 0.97-0.98. Hide: 0-50ms. A shared tooltip may tween position and width to the next trigger over 160ms.
  why: Once the user is scanning a toolbar, each further delay or fade slows reading the labels.
  check: Hover across a toolbar while recording; the second and later tooltips are fully opaque on their first frame.
- **MOT-95** `should` `consensus` Place a sliding selection indicator with transitions suspended on first render, resize and font load; animate it only on selection change.
  values: transition: none, write transform and width, force reflow, restore. Move with translate; 250ms ease-in-out.
  why: An indicator that slides in from 0,0 on load or drifts on resize reads as a glitch.
  check: Reload and resize the window while recording; the indicator never travels. Select another tab; it slides once.
- **MOT-96** `consider` `consensus` Lift a toast a short distance from its docking edge, dismiss it faster, and move the rest of the stack with transforms.
  values: Enter: 12-16px rise, opacity, scale 0.96-0.97, 300-350ms. Exit: 250ms toward the same edge. Stack: 12px peek, scale down 0.06 and fade 0.4 per depth, evict at the fourth. Native: offset by the safe-area inset.
  why: A short rise shows where the toast lives without covering content, and transform-only stacking avoids reflow.
  check: Fire four toasts in a row at 0.25x; older toasts shift by transform only and the fourth evicts the first.
- **MOT-97** `consider` `practice` Signal an invalid field with a small decaying horizontal shake, and show the message without shifting the layout below.
  values: About 260ms total; offsets -6px, 5px, -3px, 0, each segment with its own easing. Message fades in 40ms later in reserved space. Shake class separate from the error class. Stop on first keystroke.
  why: A brief shake points at the field; a long one or a layout jump reads as punishment.
  check: Submit an empty required field twice; the shake replays both times and nothing below the field moves.
- **MOT-98** `consider` `practice` On check, fill the box first and then draw the tick after a short delay; on uncheck, fade out fast.
  values: Fill 150ms; tick stroke-dashoffset 180-200ms starting 40-50ms later; box may dip to scale 0.94-0.95; uncheck 120ms fade.
  why: Sequencing fill then stroke reads as one confirming gesture, and undoing should cost less attention than doing.
  check: Toggle at 0.1x: the tick starts drawing after the fill begins and the uncheck has no reverse draw.
- **MOT-99** `should` `practice` Draw a stroke on with a normalised pathLength and a stroke-dashoffset transition on an inline SVG path.
  values: <path pathLength="1">; stroke-dasharray: 1; stroke-dashoffset: 1 to 0. Without pathLength: Math.ceil(path.getTotalLength()) + 1. The path must be a stroke, not a filled outline. Progress ring: rotate -90deg and hide the round cap at 0%.
  why: Normalising removes per-path length measurement, and page CSS and scripts cannot reach a path inside an img-embedded SVG.
  check: Inspect the element: it is an inline path with a stroke, and either pathLength is set or the dash values match the measured length. At offset 1 no dot or cap is visible.
- **MOT-100** `should` `practice` Reveal streamed text by appending small chunks that fade in; never rewrite the whole message or fake a per-character typewriter.
  values: Chunk: a word or 3-8 characters; fade 180-350ms from opacity 0 with 1px blur or a 3px rise; about 60ms per word. Decide a code block container once; do not flip styles while its fence is incomplete.
  why: Chunks keep earlier text stable and selectable, while a typewriter throttles reading to the animation.
  check: Stream a long answer and inspect the DOM: existing text nodes are not replaced. Select earlier text mid-stream; the selection survives.
- **MOT-101** `should` `opinion` Show at most one looping thinking indicator per conversation, and stop it on the first streamed token.
  values: Three 5px dots, opacity 0.3 to 1 with 2px rise, 140ms phase offset, 1100ms cycle. Status line: shimmer while a state holds, swap states in 150ms inside a box sized to the longest label.
  why: Several loops compete for attention, and a loop that outlives the wait signals work that is not happening.
  check: Count infinite animations in the thread during generation: one. After the first token: zero.
- **MOT-102** `consider` `consensus` Crossfade a skeleton into loaded content in the same layout slot, and skip the skeleton when content is cached.
  values: Reveal 400ms ease-in-out with 2px blur on both layers. Skeleton pulse 1000ms to opacity 0.5.
  why: Sharing the slot prevents a layout jump, and a skeleton flashed over ready content adds delay.
  check: Throttle the network and record: nothing below the block moves when content lands. Revisit a cached view: no skeleton frame.
- **MOT-103** `should` `practice` In drag-to-reorder, shift passed rows by exactly one slot and change DOM order only when the drop settles.
  values: Lift: scale 1.02, 180ms. Shift: 220ms. Drop: 260ms. Clear inline transforms in the same frame as the DOM reorder. Rows need position: relative.
  why: Reordering the DOM mid-drag can break pointer tracking.
  check: Drag a row past three others and back at 0.25x; DOM order is unchanged until release and no row jumps on drop.
- **MOT-104** `should` `practice` Advance a carousel by sliding the old and new slides together in one direction, and never auto-advance under reduced motion.
  values: Both slides translate on the same curve and duration. Auto-advancing carousels stop on hover and when focus enters, and carry a stop button first in the tab order; hover or focus pausing alone does not meet WCAG 2.2.2. At the first or last item give a 10-15px bump and return.
  why: Fading the old slide out first leaves a blank frame, and auto-advance is motion the user did not request.
  check: Step frames mid-advance: both slides are visible and no frame is empty. Enable Reduce Motion: slides change only on input.
- **MOT-133** `should` `research` Show a busy indicator for waits over 1 second, and percent-done progress with a cancel control over 10 seconds.
  values: Under 0.1s: show the result only. 0.1-1s: no special feedback needed; INT-51 allows a loader from 300ms. 1-10s: busy state or spinner. Over 10s: progress bar with percent done and a way to interrupt.
  why: Nielsen's limits: 0.1s feels instantaneous, 1s keeps the flow of thought, 10s is the limit of attention.
  check: Throttle the network; time each wait and confirm the indicator type matches its band.
  unless: The amount of work is unknown: show an indeterminate indicator, a status line and a way to cancel (PRF-10).
- **MOT-134** `should` `std` Stop carousel auto-rotation when focus enters or the pointer hovers, and put a stop button first in its tab order.
  values: Rotation does not resume after focus unless the user restarts it. The button is a native button whose label names the next action, such as Stop slide rotation; no aria-pressed. While slides advance on their own, the element wrapping them has aria-live="off"; once rotation stops, set it to polite, so only changes the visitor causes are announced (APG carousel pattern, where this wrapper is optional and also carries aria-atomic="false"). We apply the same to a self-playing story or demo. Meng To's paper-cinder-transition shows the failure: it writes every automatic chapter change to a polite status region.
  why: The APG carousel pattern requires it so keyboard, pointer and assistive technology users can all halt the movement.
  check: Tab into the carousel: rotation stops and the first stop is the rotation button. Hover: rotation stops. With a screen reader on, let it rotate through three changes and hear nothing; press Next and hear the new slide once.
  unless: Carousels that never rotate on their own.
