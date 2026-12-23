# Motion: Springs, gestures and interruption
Motion the user drives directly must follow the hand, keep its velocity and change course at any moment.

- **MOT-46** `must` `std` Never block input while an animation runs; every user-triggered animation must accept a new input mid-flight.
  why: Users act faster than animations finish, and a UI that ignores them during a transition feels broken.
  check: Click open then close within 100ms; press Escape mid-entrance; grab a closing sheet. Each input takes effect immediately.
- **MOT-47** `must` `consensus` On interruption, start the new animation from the element's current on-screen value and, with a spring, its velocity.
  values: CSS transitions retarget from the current value but restart their easing curve, so velocity is not carried over; springs retarget and keep velocity, except Motion springs set with duration. With WAAPI or manual tweens, read the computed transform first and stop running animations before starting the next. A drag that starts mid-animation cancels the running animation and starts from the on-screen position.
  why: Restarting from the logical start or end state produces a visible jump.
  check: Reverse a toggle, accordion and drawer at the midpoint at 0.1x; position must be continuous across the reversal frame. Trigger twice within 100ms: no jump and no queued replay.
- **MOT-48** `must` `std` Set final state in code directly, and never rely on an animation-end event for correctness.
  values: If unmount must wait for an exit, back it with a one-shot timer of exit duration + 100ms. transitionend never fires when the transition is cancelled, the property is removed, or display becomes none. Meng To's fire-paper-loader resolves each wait on requestAnimationFrame at once while document.hidden is true, because a background tab runs no animation frames and the page build would stall behind them: the same hazard as an end event that never fires.
  why: End events do not fire when an animation is interrupted, skipped by reduced motion or throttled in a background tab.
  check: Grep animationend, transitionend and onAnimationComplete; no state update, focus move or unmount may depend on them alone. Test with animations disabled.
- **MOT-49** `should` `consensus` Use springs where the user supplies velocity or the object has weight; use duration curves for system state, colour and opacity.
  values: Spring: drag release, swipe, sheet settle, slider thumb, morphing shape. Easing: toast arriving, banner, toggle, hover, colour. None: high-frequency. Linear: progress. A discrete choice (which item) takes a tween; a continuous input (where the pointer is) takes a spring. Keep a spring as a real spring primitive; never flatten it to a guessed bezier.
  why: A spring can inherit velocity and retarget smoothly, which a fixed curve cannot; on a colour change that ability is wasted.
  check: Grep spring transitions on opacity, color and background-color; grep fixed-duration tweens in drag-end handlers.
- **MOT-50** `should` `consensus` Default springs to zero bounce; allow bounce 0.1-0.3 only after a drag release or on a rare celebratory moment.
  values: { type: "spring", duration: 0.3-0.5, bounce: 0 }. In Motion a spring set with duration ignores velocity; after a gesture or an interruption use visualDuration or the physics form. Physics form: stiffness 300-500, damping 25-30, mass 1. Apple form: damping ratio 1.0, response 0.3-0.4. After a flick: bounce 0.2 or damping ratio 0.8. A spring that feels odd: raise damping first. Overshoot scales inversely with area: pages and panels at most 1-2%, badges and checkmarks 10-20%. Routine curves keep cubic-bezier y values within 0-1. Dismissal off screen: critically damped with overshoot clamped.
  why: Overshoot implies the user threw the object; on a menu that merely opened it looks childish and delays settling.
  check: Grep bounce values above 0, damping below 20 with stiffness above 300, and overshoot beziers (any y value above 1 or below 0, e.g. cubic-bezier(0.68,-0.55,0.27,1.55), back.out, elastic).
  unless: Material 3 Expressive products, whose expressive scheme overshoots by design; follow its spring tokens there.
- **MOT-51** `must` `consensus` Keep a dragged element locked to the pointer with a fixed grab offset and no transition until release.
  values: During drag: transition: none; position = pointer - grabOffset. Lifted state: scale 1.03, deeper shadow, applied on press. Smooth only decorative pointer-follow values; functional values such as drag position are never smoothed.
  why: Any smoothing or lag during the drag breaks the sense that the user is holding the object.
  check: Drag fast in small circles at 0.25x; the same point of the element stays under the pointer on every frame.
  unless: Past a boundary, where MOT-54 adds resistance, and across the axis a drag locks (INT-26).
- **MOT-52** `must` `consensus` Pass the pointer's release velocity into the settling spring.
  values: animate(el, { x: 0 }, { type: "spring", velocity: releaseVelocity }). APIs that want relative velocity: v / (target - current).
  why: Without the handoff the element stops for a frame at release and then starts again at a different speed.
  check: Flick an element and step frames across release; speed must be continuous.
- **MOT-53** `should` `consensus` Choose the snap target from the flick's projected resting point, and dismiss on velocity or distance.
  values: project(v) = (v / 1000) * d / (1 - d), d = 0.998 (0.99 for snappier); target = nearest snap point to current + project(v). Dismiss if release velocity toward the edge > 500 px/s, or the sheet is released past half its travel (Material's Android BottomSheetBehavior, which counts device pixels). Check the library's velocity unit (px/s or px/ms). Project each axis separately.
  why: A fast short flick expresses clear intent that a distance-only threshold ignores.
  check: Flick a sheet quickly over a short distance: it dismisses. Drag slowly past halfway and release: it dismisses. Drag slightly and release: it returns.
- **MOT-54** `consider` `practice` Resist drags past a boundary with rubber-banding and clamp overshoot at hard edges.
  values: Elasticity 0.2-0.55 past the limit. Dismiss spring into a screen edge: overshoot clamped. Scroll-mapped values: clamp the interpolation to its output range. rubberband(overshoot, dimension, c = 0.55) = (overshoot * dimension * c) / (dimension + c * |overshoot|).
  why: A hard stop feels like a bug, while progressive resistance tells the user they have reached the limit.
  check: Drag a sheet upward past its open position; it follows at reduced rate and springs back.
- **MOT-55** `consider` `practice` Derive backdrop opacity and background scale from drag progress as a single value.
  values: overlayOpacity = map(y, [0, sheetHeight], [1, 0])
  why: Linked values on separate timers drift out of sync with the finger.
  check: Drag a sheet halfway and hold; the backdrop sits at half opacity and stays there.
