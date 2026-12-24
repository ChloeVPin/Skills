# Interaction: Targets and touch
Size and space targets for fingers, and stop the browser fighting touch input.

- **INT-15** `must` `std` Give every target a hit area of at least 24x24 CSS px, extending small visuals with padding or pseudo-elements.
  values: Web minimum 24x24 CSS px (WCAG 2.5.8, Level AA); on touch aim for 44x44 CSS px (A11-49, a should), which is WCAG 2.5.5 (Level AAA), not an AA requirement; Apple HIG 44x44pt (visionOS 60x60pt); Android 48x48dp, about 9mm; .icon-btn { position: relative } .icon-btn::before { content: ""; position: absolute; inset: -12px }; aim for 40x40 on dense desktop; inset -4px turns a 16px glyph into 24px, -12px into 40px, -14px into 44px; React Native: hitSlop={12}
  why: Small targets cause missed taps, and extending the hit area keeps the visual design unchanged.
  check: Measure each control's hit area with elementFromPoint, because getBoundingClientRect leaves out pseudo-elements; flag anything under 24px. Under 44px inside @media (pointer: coarse), report A11-49 instead.
  unless: Exempt under WCAG 2.5.8: links inside a sentence of body text, native controls the browser sizes, a target whose function another control of full size on the page offers, and a target whose size or place is essential, such as a map pin.
- **INT-16** `must` `std` Keep extended hit areas from overlapping, and leave at least 8px between adjacent touch targets.
  values: 8px / 8dp gap between targets; shrink the pseudo-element inset until neighbours just clear; for pointer input Apple pads each hit region by about 12pt beyond a bezelled control and about 24pt beyond the visible edges of a borderless one, which is padding around one control and not the gap between two (visible gaps are LAY-12's); WCAG 2.5.8 spacing exception: a target under 24px passes when a 24px circle centred on it touches no other target or circle, e.g. 20px buttons 4px apart
  why: Overlapping or touching targets send taps to the wrong control.
  check: Outline every hit area including pseudo-elements with a debug style and look for intersections.
  unless: Items in a continuous list or menu, which should touch with no gap at all. Buttons in a toolbar or button bar used with a pointer, whose hit regions should meet edge to edge without overlapping so the hover highlight never drops out between them; touch layouts keep the 8px gap.
- **INT-17** `should` `consensus` Leave no dead space inside a list, menu or label-control pair: pad items instead of spacing them, and wrap checkboxes in labels.
  values: Padding on each item, zero gap or margin between items; <label><input type="checkbox"> Text</label>; make the whole form or list row tappable; optionally route a click in a small gap to the highlighted item
  why: A pointer that lands between rows, or between a checkbox and its text, does nothing and makes users guess.
  check: Sweep the pointer slowly down a menu; the highlight never drops out. Click a checkbox label text and confirm it toggles.
- **INT-18** `must` `consensus` Set input, textarea and select text to at least 16px on touch devices, and never disable page zoom.
  values: input, textarea, select { font-size: 16px }, or the same inside @media (pointer: coarse); WCAG 1.4.4 (AA) requires text to resize to 200%, which a zoom lock blocks
  why: iOS Safari zooms the page when a smaller field takes focus and does not zoom back out.
  check: Read the computed font-size of every form control at a mobile viewport; grep the viewport meta tag for maximum-scale below 2, user-scalable=no or user-scalable=0.
- **INT-19** `should` `consensus` Apply touch-action: manipulation to buttons, links and other tappable elements.
  values: a, button, [role="button"], input, label, select, summary { touch-action: manipulation }; manipulation equals pan-x pan-y pinch-zoom: it removes double-tap zoom and keeps pinch zoom; it does not apply to inline elements, such as a link inside a sentence
  why: It tells the browser the element never needs double-tap zoom, which removes the tap delay.
  check: Inspect the computed touch-action and display of buttons and links; touch-action has no effect on one that computes to display: inline, so leave out links inside a sentence.
- **INT-20** `should` `consensus` Replace the mobile tap highlight with your own :active style on every tappable element.
  values: html { -webkit-tap-highlight-color: transparent } plus an :active style; Safari on iOS applies :active only while a touchstart listener exists, for example on body
  why: The default translucent flash looks unstyled and competes with designed press feedback.
  check: Grep for -webkit-tap-highlight-color; if it is transparent, confirm every tappable component has an :active rule and the page has a touchstart listener.
  unless: Keep the default highlight if you ship no :active styles.
- **INT-21** `should` `consensus` Set overscroll-behavior: contain on modals, drawers, menus and other inner scroll containers.
  values: .sheet-content { overflow-y: auto; overscroll-behavior: contain }; never lock scroll with a touchmove preventDefault; if legacy iOS code must, let through multi-touch, drags in inputs and range sliders, and the overlay's own scrollers; contain stops scroll chaining but keeps the bounce; none removes both
  why: Without it, reaching the end of the inner list scrolls the page behind or triggers pull-to-refresh.
  check: Scroll to the end of an open drawer and keep scrolling; the page behind must stay still. Grep for touchmove handlers that call preventDefault.
- **INT-22** `should` `consensus` Do not autofocus an input on touch devices; autofocus only on desktop views that have one primary input.
  values: Call el.focus() only when matchMedia("(pointer: fine)").matches
  why: On a phone, autofocus can open the keyboard and shift the layout before the user has read anything.
  check: Grep for autofocus and autoFocus; load each hit in a touch emulator and confirm no field takes focus on arrival.
  unless: A search or command view the user opened by tapping a search control.
- **INT-23** `must` `std` Never block or repurpose system gestures, and give each custom gesture one meaning across the whole product.
  values: Reserved: iOS left-edge back swipe, Android system back, pull-down for notifications, right-click context menu; right-click opens a context menu, so never bind another action to it; a custom context menu also opens from Shift+F10 and the Menu key, and every item has a visible second path (INT-05, INT-25); iOS also reserves three-finger swipe for undo and redo and shake for undo; Android predictive Back must always work
  why: System gestures win conflicts, and a swipe that archives in one view and deletes in another causes destructive mistakes.
  check: On a device, swipe from the left edge on every screen and confirm it goes back; list each custom gesture and its meaning per view. Right-click an item that has a custom context menu, then focus it and press Shift+F10: the same menu opens both times.
- **INT-24** `consider` `practice` Disable text selection and the long-press callout on controls only, never on body content.
  values: button, [role="button"] { user-select: none; -webkit-user-select: none; -webkit-touch-callout: none }
  why: A long press should not select a button label, but users must still copy addresses, errors and order numbers.
  check: Grep for user-select: none on body, html or content containers.
- **INT-116** `should` `std` Accept touch, mouse, keyboard and pen at any moment, and never lock the interface to the input detected first.
  values: Handle pointer events and key events together; never hide keyboard or mouse paths because (pointer: coarse) matched; WCAG 2.5.6 (AAA)
  why: People on touch laptops and tablets with keyboards switch input mid-task, and (pointer: coarse) reports only the primary pointer.
  check: On a touch laptop, start a task by touch and finish it with keyboard and trackpad; every step works.
  unless: A restriction that is essential, required for security or required to respect user settings.
