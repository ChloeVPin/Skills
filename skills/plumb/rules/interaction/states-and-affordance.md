# Interaction: States and affordance
Every control must show what it is, what state it is in, and that it heard the user.

- **INT-01** `must` `consensus` Give every interactive component default, hover, focus-visible, active and disabled states, plus loading and error states when it triggers async work.
  values: default, :hover, :focus-visible, :active, :disabled / [aria-disabled], [aria-busy], [aria-invalid]
  why: Missing states are the most common gap in shipped UI and leave users without a signal of what the control is doing.
  check: For each component, grep its styles for :hover, :focus-visible, :active and disabled selectors; render each state in a story or test page.
  unless: Static, non-interactive elements.
- **INT-02** `consider` `opinion` Resolve overlapping states in one fixed order: disabled, then loading, then active, then focus, then hover, then default.
  values: disabled > loading > active > focus > hover > default; e.g. .btn:hover:not(:disabled):not([aria-busy="true"]); invalid ranks just below disabled and loading
  why: A fixed order stops contradictions such as a hover style on a disabled or busy control.
  check: Hover and press a disabled and a loading control; neither may change appearance.
- **INT-03** `must` `consensus` Wrap hover styles and hover-triggered motion in a media query for hover-capable fine pointers.
  values: @media (hover: hover) and (pointer: fine) { .card:hover { ... } }; Tailwind v3: future.hoverOnlyWhenSupported: true (v4 gates hover by default). Meng To's practice: its pointer-following scripts (six, among them reveal-ink-on-hover, light-threejs-backgrounds and pollen-pointer-trail) also return early from pointermove when event.pointerType is "touch". The reason is ours: hover and pointer media queries describe only the primary pointer, so on a laptop with a touch screen the query passes and a finger would drive the effect; with the filter, mouse and pen keep it and a finger only scrolls.
  why: A tap on a touch screen fires hover and leaves the style stuck until the next tap elsewhere.
  check: Grep for :hover outside an @media (hover: hover) block; in a touch emulator, tap a control and confirm no hover style remains.
- **INT-04** `must` `consensus` Detect input capability with hover and pointer media queries, never with user-agent strings or viewport width.
  values: (hover: hover), (hover: none), (pointer: fine), (pointer: coarse); e.g. @media (pointer: coarse) { .btn { min-height: 48px } }; these queries describe the primary pointer only, so keep every other input working (WCAG 2.5.6, AAA)
  why: Touch laptops and tablets with keyboards break any guess based on screen size.
  check: Grep for navigator.userAgent, ontouchstart checks, and isTouchDevice or isMobile helpers that drive interaction behaviour.
- **INT-05** `must` `std` Keep every essential action and piece of information reachable without hover.
  values: Persistent overflow button per row; hover may add emphasis or previews only; the same holds for right-click menus: every context-menu action needs a visible second path; WCAG 2.1.1 (A) requires every function to work from the keyboard, which a hover-only control cannot
  why: Touch and keyboard users cannot hover, so hover-revealed controls do not exist for them.
  check: Emulate a touch device and tab with a keyboard; every action and caption must still be reachable.
- **INT-06** `must` `research` Show press feedback on pointer-down, within 100ms, on every pressable element.
  values: .btn:active { transform: scale(0.97) } with transition: transform 100-160ms ease-out; scale range 0.95-0.98; alternative for wide buttons: shrink the surface 1px per side, press 80ms, release 180ms
  why: Feedback that waits for release reads as lag even when the action itself is instant.
  check: Grep pressable components for an :active style; press and hold a button and confirm it changes before release.
  unless: Under prefers-reduced-motion use a colour or opacity change in place of scale.
- **INT-07** `must` `consensus` Express hover and press with colour, opacity, shadow or transform only, so no state changes the element size or moves its neighbours.
  values: Allowed: background-color, color, opacity, box-shadow, transform. Avoid on :hover/:active: width, height, padding, margin, border-width, font-weight; keep border-width constant and reserve a transparent outline at rest: .input { border: 1px solid; outline: 2px solid transparent }
  why: A state that changes layout bounds makes the target jitter under the pointer and causes mis-clicks.
  check: Grep :hover and :active rules for size, padding, margin, border-width or font-weight changes; hover a control and watch siblings for movement.
- **INT-08** `should` `consensus` On hover, shift a filled control one step within its own colour ramp, never to grey.
  values: One ramp step or about 10% darker; neutral surfaces move one step up the neutral ramp; bencium gives 10-15% darker
  why: A grey swap on hover reads as disabled, and a full restyle distracts from the action.
  check: Compare the hover background with the rest background; hue stays the same and lightness changes by one step.
- **INT-09** `must` `consensus` Make a disabled control look disabled and actually block activation, using the disabled or aria-disabled attribute plus a visual change beyond colour.
  values: opacity 0.38-0.55; cursor: not-allowed; disabled or aria-disabled="true" with a guarded handler; readonly for values that stay focusable and copyable; no required or error styling on a disabled control; inactive controls are exempt from the WCAG 1.4.11 contrast minimum, so the disabled look may be faint
  why: A greyed control that still fires, or a live control that looks dead, teaches users to distrust the interface.
  check: Click every dimmed control and confirm no handler runs; grep for opacity-based disabled classes without the attribute.
  unless: Say why the control is disabled in adjacent text when the reason is not obvious; prefer an enabled control that explains what is missing.
- **INT-10** `must` `std` Mark the selected or current item with at least two cues, such as fill plus weight, or an indicator bar plus colour.
  values: Background fill + text colour + 2px border or indicator; aria-current="page" or aria-selected="true"; a popup trigger keeps its pressed look and aria-expanded="true" while its menu is open; a list used for navigation keeps the selected row highlighted, while a list of options highlights the pressed row only briefly and then shows a checkmark on the chosen option; WCAG 1.4.1 (A) forbids colour as the only cue
  why: A colour-only difference fails for colour-blind users and is easily confused with hover or focus.
  check: View the navigation in greyscale and confirm the current item is still obvious; inspect for aria-current or aria-selected. In a list of options, confirm the chosen option shows a checkmark and exposes its state (INT-126).
  unless: A list of options, where a checkmark beside the chosen option is enough on its own, because it is a shape and not a colour.
- **INT-11** `must` `std` Keep a visible focus indicator on every focusable element, and replace any removed outline with a :focus-visible style.
  values: :focus-visible { outline: 2px solid var(--focus); outline-offset: 2px }; no transition on the outline; ring contrast at least 3:1 against its background; outline follows border-radius and must not be clipped by a parent overflow, nor by clip-path on the focusable element itself, which clips its own outline: clip a background child or pseudo-element instead, or draw the ring on an unclipped wrapper (Meng To); WCAG 2.4.7 (AA) requires the visible indicator and 1.4.11 (AA) the 3:1 contrast
  why: Keyboard users lose their place the moment focus becomes invisible.
  check: Grep for outline: none or outline: 0 without a paired :focus-visible rule; tab through the page on white and on coloured backgrounds. Grep for clip-path on buttons, links and inputs; each needs its ring drawn outside the clipped shape.
- **INT-12** `must` `consensus` Set pointer-events: none on decorative layers such as glows, sheens, gradients and custom cursors.
  values: pointer-events: none; aria-hidden="true"; decorative canvases never call preventDefault on pointer events
  why: A decorative layer above a control swallows its clicks, so the control looks live and does nothing.
  check: Call document.elementFromPoint at the centre of each control and confirm it returns the control or its child.
  unless: A scrim that must catch outside clicks to dismiss an overlay.
- **INT-13** `should` `consensus` Use exactly one filled primary button per view, and style every secondary action in one quieter style.
  values: One filled button; secondaries outline or text; at most two buttons side by side
  why: Several equal-weight buttons leave users unsure which one moves the task forward.
  check: Count filled buttons visible in each view at once; the count is one.
  unless: Repeated per-item actions in a list or grid, which share one style.
- **INT-14** `must` `consensus` Give destructive actions a danger colour and place them apart from the primary action.
  values: Danger colour token; at least 8px gap, or a separate group or menu section; Apple HIG: never give a destructive button the primary role; in context menus on iOS, iPadOS and visionOS Apple lists destructive items such as Delete or Remove last and marks them destructive, one way to form the separate section; GOV.UK: do not rely on red alone, and confirm before the destructive step
  why: Users must recognise risk before clicking, and distance prevents slips onto the wrong button.
  check: Find every delete, remove or reset control and confirm it uses the danger style and does not sit directly beside the primary button.
- **INT-76** `must` `std` Run actions that change data on click, never on pointerdown, mousedown or touchstart.
  values: onClick for commits; menus and selects may open on pointerdown; :active still shows the press at once; WCAG 2.5.2 (A): no part of the function runs on the down-event, or the up-event completes it and the user can abort or undo
  why: Acting on release lets people slide off a control to cancel and keeps keyboard and assistive activation working.
  check: Grep for onPointerDown, onMouseDown and onTouchStart handlers; none may save, delete, send or navigate.
  unless: Opening a menu or select, and starting a drag. On-screen keys that emulate a keyboard, which WCAG treats as essential.
- **INT-77** `must` `std` Never navigate, submit or open a window when a control merely receives focus or changes value.
  values: Pair a select with a Go button, or apply the change in place without leaving the view; WCAG 3.2.1 (A) covers focus; 3.2.2 (A) covers input and allows a change of context only when the user was told beforehand
  why: An unexpected change of context disorients keyboard and screen reader users, and fails WCAG 3.2.1 and 3.2.2.
  check: Grep change and focus handlers for router.push, location, submit and window.open.
  unless: Filters that update results in place.
- **INT-78** `must` `std` Render each control as one element: an anchor when it navigates, a button when it acts, and never one inside the other.
  values: Menu items and tabs that change the URL are links with aria-current. Clickable card: one stretched link overlay (::after, inset 0) below the card's own buttons in z-order; the HTML content model for button allows no interactive content inside it
  why: Nested interactive elements are invalid HTML and give keyboards and screen readers two conflicting targets.
  check: Query "a button, button a, a a"; expect zero matches. Check that middle-click opens navigating items in a new tab.
- **INT-79** `should` `practice` Ship no dead controls: every link and button has a real target or handler, or is visibly disabled.
  values: No href="#", no javascript:void(0), no invented routes; unwired forms get no success state
  why: A control that does nothing teaches people to distrust the rest of the interface.
  check: Grep for href="#" and empty click handlers; click every nav, button and footer link on the rendered page.
- **INT-80** `should` `practice` Set pointer-events: none on any layer that is hidden, entering below half opacity, or playing its exit animation.
  values: .overlay[data-state="closed"] { pointer-events: none }; gate pointer-events together with opacity on hover-revealed controls
  why: Invisible or departing layers that still take clicks block the controls beneath and cause accidental activations.
  check: Close a dialog and click where it was during the exit animation; the click reaches the page.
- **INT-81** `should` `consensus` Confirm a clipboard copy on the button itself, only after the write resolves, then revert after about two seconds.
  values: await navigator.clipboard.writeText(text); swap label or icon to "Copied" for 2000-2500ms; reserve the wider label width; fall back to selectable text on failure
  why: In-place confirmation is seen where the user is looking and stays honest when the clipboard is unavailable.
  check: Deny clipboard permission and click Copy; no "Copied" appears and the text can be selected by hand.
