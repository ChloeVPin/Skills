# Motion: Press and hover feedback
The smallest, most frequent motion in an interface, where exact magnitudes matter most.

- **MOT-41** `should` `consensus` Scale pressable elements to 0.97 on :active over 100-160ms ease-out, and never below 0.95.
  values: .button:active { transform: scale(0.97) } transition: transform 150ms ease-out. Accepted range 0.96-0.98. Large or full-width controls: 0.98-0.99. By control: checkbox, radio and small icon buttons 0.95; buttons and switches 0.97; menu items and tabs 0.98; large cards 0.985; ghost and link buttons none.
  why: A small instant squeeze confirms the press registered; a deep one looks like a toy.
  check: Grep :active, active: and whileTap; flag scale values below 0.95 or above 1, and interactive elements with no pressed state at all.
- **MOT-42** `should` `practice` Exclude disabled controls from the press scale.
  values: .button:not(:disabled):not([aria-disabled="true"]):active { transform: scale(0.97) }
  why: A disabled button that reacts to a press signals that something happened when nothing did.
  check: Press a disabled button; computed transform stays none.
- **MOT-43** `should` `research` Start press feedback on pointer down, before the result of the action appears.
  values: Press state visible within about 80ms of pointer down. NN/g: 0.1s is the limit for a response to feel instantaneous.
  why: Feedback tied to the input itself makes the interface feel connected to the hand, even when the result takes time.
  check: Record a click at 0.1x; the pressed state shows on the pointerdown frame, the result follows.
- **MOT-44** `must` `consensus` Keep a hovered element's own box still and apply any hover transform to a child inside it.
  values: .card:hover .card-surface { transform: translateY(-2px) }
  why: Moving the hit area shifts it from under the pointer, which causes flicker and missed clicks.
  check: Rest the pointer on the element's edge; the hover state must not flicker on and off. Neighbours must not move.
- **MOT-45** `should` `consensus` Keep hover movement tiny: lift linked cards 2px, zoom media at most 1.03 inside a clipped frame.
  values: Card lift: translateY(-2px), 180ms in, 120ms out, links only. Media: scale(1.02-1.03) with overflow: hidden on the frame, 600ms in, 400ms out. Button: 1px. No tilt. Unlinked cards and photographs that lead nowhere: no hover movement.
  why: Hover is a hint that something is clickable; large movement turns a hint into a distraction.
  check: Grep :hover transforms; flag translate above 2px, scale above 1.03, rotate, and hover lift on elements that are not links or buttons.
