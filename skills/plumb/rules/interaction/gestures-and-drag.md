# Interaction: Gestures and drag
Custom gestures must track the finger exactly, end honestly, and always have a button equivalent.

- **INT-25** `must` `std` Provide a visible button or menu item for every action that a gesture can perform.
  values: Swipe to delete plus a Delete item in the row menu; drag to reorder plus Move up and Move down; a long-press menu also opens by right-click and by keyboard; WCAG 2.5.7 (AA) requires a single-pointer path with no dragging, so a keyboard path alone does not pass; WCAG 2.5.1 (A) requires the same for multipoint and path gestures
  why: Gestures are invisible, and many keyboard, switch and screen reader users cannot perform them.
  check: List every swipe, drag, pinch and long-press handler and find a control that does the same thing.
  unless: A gesture essential to the activity, such as entering a signature, which WCAG 2.5.1 and 2.5.7 exempt.
- **INT-26** `should` `consensus` Start a drag only after the pointer moves about 10px, then lock the axis and track from there.
  values: About 10px on touch; 3-5px for a mouse; long press 500ms; fine pointer recipe: start at 3px, lock the axis at 10px; cancel a long press if the finger moves
  why: A movement threshold separates taps and page scrolls from intended drags and picks the correct axis.
  check: Tap a draggable item with a slightly moving finger and confirm it registers as a tap; drag diagonally and confirm one axis wins.
- **INT-27** `must` `consensus` Call setPointerCapture when a drag starts, and ignore additional pointers until it ends.
  values: el.setPointerCapture(e.pointerId); if (dragging && e.pointerId !== activeId) return
  why: Capture keeps the drag alive when the pointer leaves the element, and a second finger otherwise makes the element jump.
  check: Grep drag handlers for setPointerCapture. With a mouse, drag past the element edge, and over an iframe if the page has one; by touch, add a second finger. The drag holds each time.
  unless: The drag listens for moves on the document and still holds in the check; ignore additional pointers there too. A two-finger gesture such as pinch uses the second pointer (INT-87).
- **INT-28** `must` `consensus` Declare touch-action on every custom drag surface for the axis the browser may still scroll.
  values: Horizontal slider or carousel: touch-action: pan-y pinch-zoom. Vertical sheet: pan-x pinch-zoom. Free pan or zoom canvas: none; chart scrubbing: pan-y pinch-zoom; a horizontally pannable surface also sets overscroll-behavior-x: none while active to stop history swipes; never put touch-action: none on nested scrollable content; MDN warns that touch-action: none can block browser zoom, so scope it to the drag surface only
  why: Without it the browser and the gesture both claim the touch, and the drag stutters or the page fails to scroll.
  check: On a touch device, drag the control along its axis to completion, then swipe across it along the page axis and confirm the page scrolls.
  unless: Prefer native scroll-snap for carousels, which needs no custom drag.
- **INT-29** `must` `consensus` While the pointer is down, move the element 1:1 with the pointer from its grab point, with no easing or spring.
  values: offset = e.clientY - rect.top at pointerdown; set transform directly per move; transition: none while dragging; on pick-up lift the item slightly: scale 1.02 and a deeper shadow, never 1.1 or a rotation
  why: Any smoothing during tracking makes the element trail the finger and breaks the sense of holding it.
  check: Record a slow drag and step frames; the grabbed point stays under the finger the whole time.
  unless: Past a boundary, where INT-31 adds resistance, and across the axis a drag locks (INT-26).
- **INT-30** `should` `practice` On release, commit a dismissal when either distance or velocity passes its threshold, then settle with a spring seeded by release velocity.
  values: Sheets: dismiss if release velocity toward the edge > 500 px/s, or the sheet is released past half its travel (Material's Android BottomSheetBehavior, which counts device pixels). Vaul at 0.4 px/ms or 25% of the drawer, Sonner toasts at 0.11 px/ms or 45px. Compute velocity from the last few pointer samples, over the last 100ms before release; check whether the library reports px/s or px/ms
  why: Distance-only thresholds ignore short fast flicks, and a fixed-duration ease makes every fling land the same way.
  check: Flick a sheet a short distance quickly and confirm it dismisses; drag slowly by less than half its travel, release, and confirm it returns.
- **INT-31** `consider` `consensus` Past a drag boundary, keep moving the element with growing resistance instead of stopping it dead.
  values: x = (overshoot * dimension * 0.55) / (dimension + 0.55 * abs(overshoot)); or an elastic factor near 0.2; same curve for pull-to-refresh and for pinch zoom released out of bounds
  why: A hard stop feels like a frozen interface, while resistance shows the limit and that input is still being read.
  check: Drag a sheet beyond its fully open position; it moves a little and returns on release.
  unless: Snap rows that must never rest between points can use near-zero elasticity (0.05).
- **INT-32** `must` `consensus` Clear drag and pressed state on pointercancel, lostpointercapture and window blur, and discard the pending activation unless pointerup came first.
  values: Listen for pointerup, pointercancel, lostpointercapture, blur; each resets state; also reset on visibilitychange; release listeners, observers, timers and frames on teardown
  why: Stuck drag state breaks the next gesture.
  check: Grep each pointerdown handler for matching pointercancel and lostpointercapture handlers; start a drag, switch apps, return, and drag again.
- **INT-33** `should` `consensus` Mark buttons, inputs and scrollers inside a draggable surface so pressing them does not start the drag.
  values: if (e.target.closest("button, a, input, textarea, select, [data-no-drag]")) return; one primary gesture per region
  why: Nested tap and drag handlers otherwise steal input from each other and trigger the wrong action.
  check: Press and move slightly on a button inside a draggable sheet; the button activates and the sheet stays still.
- **INT-34** `should` `std` Fire at most one haptic per meaningful event, and never as the only feedback.
  values: Selection tick for a value change; light impact for a snap or commit; notification success, warning or error for outcomes; route every haptic through one helper that checks hardware support and a user setting; skip haptics while camera or microphone is recording
  why: Haptics that play often become tiresome, and people can turn them off.
  check: Grep haptic calls; none fires on every frame of a scroll or move, and each has a visible change beside it.
- **INT-82** `should` `std` Mark a drop destination only while content is over it, show refusal on invalid targets, and return rejected items to their source.
  values: One highlighted target or insertion line at a time; cursor: not-allowed or no highlight on invalid targets; spring back on a failed drop; auto-scroll near container edges; clear the highlight on both leave and drop
  why: Live destination feedback tells people where the item will land before they let go.
  check: Drag an item across valid and invalid targets and release on each; watch for a stuck highlight after leaving.
- **INT-83** `should` `std` Show a translucent preview of the dragged content once the drag starts, with a count badge when several items move.
  values: Preview opacity 0.5-0.8; cursor: grab at rest, grabbing while dragging; Apple HIG: show the drag image after about 3 points of movement; the opacity range is ours
  why: A preview confirms what was picked up while leaving the destination visible underneath.
  check: Select three rows and drag; the preview shows a badge reading 3.
- **INT-84** `should` `std` After a drop, keep the moved content selected, offer Undo, and default to move within a container and copy across containers.
  values: Move inside one list or document, copy between them; a held modifier at drop time switches move to copy (Option on macOS); show a placeholder and progress for slow transfers; Apple HIG: a drag between apps always copies
  why: People need to see where the item went and to reverse a drop made by mistake.
  check: Move an item by dropping it, then press Cmd/Ctrl+Z; it returns to its source.
  unless: People expect the other result, and it is the one least likely to frustrate them or lose data.
- **INT-85** `should` `practice` Drag a sheet that has a scrolling body from its handle, or from the body only when scrolled to the top.
  values: Start body drag only when scrollTop === 0 and the movement is downward; otherwise let the content scroll
  why: Without this rule a downward scroll inside the sheet dismisses it, or the sheet can never be dragged.
  check: Scroll the sheet content down, then swipe down inside it; the content scrolls back and the sheet stays.
- **INT-86** `should` `std` Show one sheet at a time, and give a resizable sheet a grabber that responds to tap.
  values: Detents: about half, full, optional custom; tap on the grabber cycles sizes; do not rely on the grabber as the only way to resize
  why: Stacked sheets hide context, and a grabber shows that a sheet resizes.
  check: Open a sheet from inside a sheet; the first one closes or the content pushes within it.
- **INT-87** `should` `practice` On a zoomable canvas, zoom about the pointer or pinch centre, and zoom about the viewport centre for buttons and keys.
  values: translate = focus - (focus - oldTranslate) * newScale / oldScale; Ctrl/Meta+wheel and pinch zoom; Space+drag and middle-drag pan; provide a reset-view control; never arm Space-to-pan while a text field has focus; limit the scale to a minimum and a maximum that suit the content, e.g. never so far in that one character fills the screen (Apple HIG); these limits bind the canvas's own zoom, never page zoom (A11-51)
  why: A zoom that drifts away from the pointer makes people lose the thing they were looking at.
  check: Place the pointer over a landmark and zoom in and out; the landmark stays under the pointer. Zoom in and out past both ends; the scale stops at its limits.
- **INT-88** `should` `practice` After a drag or pan ends, swallow the click that follows so nothing under the pointer activates.
  values: If movement passed the drag threshold, call preventDefault and stopPropagation on the next click in a capture listener; also covers a dragged switch thumb
  why: The browser fires click after pointerup, so a drag that starts and ends on the same link or button triggers it by accident.
  check: Drag a canvas or carousel, pressing and releasing on the same link; no navigation occurs.
