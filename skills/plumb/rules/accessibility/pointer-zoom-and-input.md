# Accessibility: Pointer, zoom and input
Targets must be large enough to hit, and layouts must survive zoom, text scaling and constrained input.

- **A11-48** `must` `std` Make every pointer target at least 24 by 24 CSS px, or keep a 24px clear circle around smaller ones.
  values: WCAG 2.5.8 (AA). Spacing exception: a 24px circle centred on each undersized target must not overlap another target or its circle, so 20px targets need a 4px gap.
  why: Small adjacent targets cause wrong activations for users with tremor or limited dexterity.
  check: Measure the hit area of each a, button and input with elementFromPoint (INT-15): width and height >= 24, or the spacing test passes.
  unless: Links inside a sentence, controls whose size the browser sets, a control with an equivalent 24px alternative on the same page, or an essential presentation.
- **A11-49** `should` `std` On touch layouts give controls a 44 by 44px hit area, extending small visuals with padding or a pseudo-element.
  values: WCAG 2.5.5 (AAA) 44x44 CSS px; Apple 44pt; Android and Material 48dp, about 9mm, with 8dp between targets. button { position: relative } button::after { content: ""; position: absolute; inset: -12px } turns 24px into 48px. Hit areas must not overlap; keep 8px between neighbours. Apple default and minimum by platform: iOS, iPadOS and watchOS 44pt and 28pt; macOS 28pt and 20pt; tvOS 66pt and 56pt; visionOS 60pt and 28pt. Apple spacing: about 12pt around bezelled controls, 24pt around bezel-less ones.
  why: Apple sets 44pt and Android 48dp, about 9mm, as the comfortable touch size, and compact visuals can keep a larger hit area.
  check: At 390px width, measure each control's hit box including pseudo-elements; confirm no two boxes intersect.
  unless: Dense desktop tools used with a mouse may keep 32px controls, never below 24px.
- **A11-50** `must` `std` Give every drag, swipe, pinch or path gesture a single-tap alternative and a keyboard alternative.
  values: WCAG 2.5.7 (AA, dragging), 2.5.1 (A, pointer gestures). Sortable rows get move up and move down buttons; kanban cards get a move-to menu; sliders accept arrow keys; carousels get previous and next buttons. Slide-to-confirm gets a real button, swipe-to-dismiss a visible close control, pinch a zoom action, before and after sliders arrow buttons and keyboard steps, 3D viewers named rotate and zoom buttons. Avoid custom multi-finger gestures.
  why: Some people cannot drag precisely, and head pointers, eye-gaze systems and other adapted devices can make dragging error-prone.
  check: For each drag handler, find the button or menu that produces the same result and operate it by click and by keyboard.
  unless: The gesture itself is essential, such as drawing a signature.
- **A11-51** `must` `std` Never disable zoom: omit user-scalable=no and maximum-scale from the viewport meta tag.
  values: WCAG 1.4.4 (AA). <meta name="viewport" content="width=device-width, initial-scale=1">. Stop iOS input zoom by setting inputs to 16px text. Remove the double-tap delay with touch-action: manipulation on tappable elements.
  why: Blocking zoom can stop people with low vision from reading the page.
  check: grep -E 'user-scalable=(no|0)|maximum-scale' returns nothing.
- **A11-52** `must` `std` Make the page reflow at 320 CSS px wide and at 400% zoom with no horizontal scroll and no clipped text.
  values: WCAG 1.4.10 (AA): no two-dimensional scrolling at a width of 320 CSS px, or at a height of 256 CSS px for horizontally scrolling content. 1.4.4 (AA): text resizes to 200%. Fluid widths, height: auto, unitless line-height, min-width: 0 on flex children. Tables, maps and code may scroll inside their own container.
  why: Zoom users see a narrow viewport, and two-direction scrolling makes every line a chore.
  check: Set the viewport to 320px, then desktop zoom to 200% and 400%: document.documentElement.scrollWidth <= clientWidth, measured as in LAY-41, and nothing overlaps or truncates.
- **A11-53** `must` `std` Size text and text-dependent spacing in rem or em, and follow the system text size on native platforms.
  values: WCAG 1.4.4 (AA) requires text to resize to 200% without loss; browser zoom can meet it, and em or rem units are a sufficient technique, not a requirement. rem and em follow the user's default font size; px and viewport units do not. Web: rem for font-size, em or rem for padding around text. iOS: Dynamic Type text styles. Android: sp. Let containers grow; never animate to a hard-coded height. Apple asks for enlargement of at least 200% (140% on watchOS). On iOS text responds mid-session, icons and control sizes scale with @ScaledMetric or UIFontMetrics, and horizontal stacks turn vertical at accessibility sizes.
  why: Users who raise their default font size get no benefit from px-locked text.
  check: Set the browser default font size to 32px: text doubles, containers grow with it, nothing clips.
- **A11-54** `must` `std` Let password managers and paste work in sign-in fields, and offer a path with no memory or puzzle test.
  values: WCAG 3.3.8 (AA). Object-recognition and personal-content tests pass at AA and fail 3.3.9 (AAA). autocomplete="username", "current-password", "one-time-code"; no paste blocking; passkey, magic link or OAuth as an alternative.
  why: Transcribing codes and solving puzzles blocks users with cognitive or motor disabilities.
  check: grep for onpaste handlers and autocomplete="off" on credential fields; confirm a manager can fill the form.
- **A11-55** `must` `std` Never ask for the same information twice in one process; prefill it or offer it for selection.
  values: WCAG 3.3.7 (A). Example: a "Same as shipping address" checkbox.
  why: Re-entry is error-prone and costly for users with memory or motor impairments.
  check: Walk each multi-step flow and list every field whose value was already given.
  unless: Re-entry is essential, is required for security, or the earlier value is no longer valid.
- **A11-56** `must` `std` Place help links, contact details and chat in the same order relative to other content on every page.
  values: WCAG 3.2.6 (A). Applies when a help mechanism repeats across pages: human contact details, a contact mechanism, self-help or an automated contact. The criterion does not require offering help. Order means serialized order; keep the visual position consistent as well.
  why: People who need help most are the least able to hunt for it when it moves.
  check: Compare the DOM position of help mechanisms across three page templates.
- **A11-77** `must` `std` Keep text readable when users override line height, paragraph, letter and word spacing.
  values: WCAG 1.4.12 (AA): line-height 1.5, paragraph spacing 2x font size, letter-spacing 0.12em, word-spacing 0.16em. Use min-height and padding, never a fixed height, on text containers.
  why: People with dyslexia or low vision apply their own spacing, and fixed-height boxes clip it.
  check: Inject * { line-height: 1.5 !important; letter-spacing: 0.12em !important; word-spacing: 0.16em !important } p { margin-bottom: 2em !important }: no text clips or overlaps.
- **A11-106** `must` `std` Support both portrait and landscape; never lock the display orientation.
  values: WCAG 1.3.4 (AA).
  why: A device fixed to a wheelchair or stand cannot be rotated to suit the app.
  check: grep for screen.orientation.lock and an orientation key in the web manifest or app config; rotate the device on each screen.
  unless: A single orientation is essential, as for a piano keyboard or a cheque capture.
- **A11-107** `must` `std` Trigger actions on pointer up or click, never on pointer down, so a slip can be cancelled.
  values: WCAG 2.5.2 (A). Use the click event. If the down-event must act, let the up-event reverse it.
  why: People with tremor or low vision touch the wrong target, and sliding off before release is their undo.
  check: grep pointerdown, mousedown and touchstart handlers that run an action instead of starting a press state.
  unless: Completing the action on the down-event is essential. Starting a drag. Opening a menu or select, which is our reading: W3C has not settled it.
- **A11-108** `must` `std` Give every shake, tilt or device-motion feature an on-screen control and a setting that disables the motion response.
  values: WCAG 2.5.4 (A). Shake to undo also has an Undo button; tilt to scroll also has ordinary scrolling.
  why: A mounted device cannot be shaken, and tremor triggers motion features by accident.
  check: grep devicemotion and deviceorientation listeners; each feature has a button equivalent and an off switch.
  unless: The motion is essential, or is used through an accessibility-supported interface.
- **A11-109** `must` `std` Set the matching autocomplete token on every field that collects the user's own personal data.
  values: WCAG 1.3.5 (AA). autocomplete="name", "email", "tel", "street-address", "postal-code", "cc-number", "bday".
  why: Browsers and assistive tools fill or label the field from the token, which spares typing and recall.
  check: Query inputs for name, email, phone, address and card data; each carries the matching autocomplete value.
  unless: The field collects data about someone other than the user.
