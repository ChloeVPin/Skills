# Motion: Choreography
When several elements move together, timing sets the reading order and must never delay use.

- **MOT-56** `should` `consensus` Stagger grouped entrances 30-50ms per item and finish the whole group within about 300ms.
  values: Step 30-50ms (default 40ms). Items past the 5th share the 5th item's delay. Group total <= ~300ms in product UI, <= 500ms elsewhere. Item motion: opacity 0 + translateY(8px), 150ms ease-out in product UI, 300ms elsewhere. Few large items: 80ms step. 30ms step with the cap at the fifth item lets a 150ms fade finish by 270ms.
  why: Short offsets read as one ordered gesture; long ones make the user wait for the last item.
  check: Grep stagger and delay multipliers (delay: i * x, staggerChildren, animation-delay); compute step and last-item delay.
  unless: First-load hero sequences of 3-5 chunks may use 80-100ms steps (MOT-68).
- **MOT-57** `must` `consensus` Never stagger menus, dropdown items, command palettes, tab content or virtualized rows.
  why: These lists open constantly, and a cascade delays the item the user is already reaching for.
  check: Grep stagger settings and per-item delays inside menu, listbox, combobox, tab panel and virtual-list components.
- **MOT-58** `must` `consensus` Animate either a container's entrance or its children's stagger, never both.
  why: Two layers of entrance compound the delay and split attention between the box and its contents.
  check: Find containers with an entrance whose children also have entrance delays.
- **MOT-59** `should` `consensus` Assign each element a role of lead, support or static; let one lead move furthest and longest.
  values: On marketing and first-run sequences: lead y 12px, 500ms, first; support y 6px, 400ms; decoration opacity only, 300ms. Static: none. At most 1-2 prominently moving elements per view. Followers repeat the lead with 40-80ms lag and smaller amplitude.
  why: When everything moves equally nothing stands out, and the eye has no path to follow.
  check: Pause mid-sequence; one element should be clearly ahead or larger in motion than the rest.
- **MOT-60** `should` `consensus` Order a sequence by importance and reading direction, or outward from the point the user touched.
  values: Content: top to bottom, start to end. User-triggered: acted-on object first, surroundings second, system settle last. Items that read as one unit share a beat. Spread from the touched item: delay = |i - active| * step, step 30-60ms.
  why: Motion order becomes reading order, so it should match what the user needs to see first.
  check: Watch at 0.25x; the first thing to move is the primary element or the one nearest the interaction.
- **MOT-61** `should` `consensus` Overlap related movements by default, and wait for one to finish only when showing both at once looks broken.
  values: Start step two ~100ms before step one ends (0.6s draw, second starts at 0.5s). Strict out-then-in: halve each phase (150ms + 150ms) so the total stays in budget.
  why: Strict sequences double the wait, while a slight overlap still shows order.
  check: Sum sequential phases; a wait-style swap must total <= 300ms.
- **MOT-62** `should` `consensus` Exit a group all at once with a short simple fade; never reverse-stagger on close.
  values: Whole group: opacity to 0, 150ms, together. Staggered text that rose 12px exits as one in-place fade of 200ms.
  why: Entrances can build, but an exit cascade keeps the user waiting on something they already dismissed.
  check: Close a staggered panel at 0.25x; all children fade on the same frames.
- **MOT-63** `must` `consensus` Keep every visible element clickable and the primary action reachable while group motion plays.
  values: No pointer-events: none during entrances. Page exit animation <= 250ms and never awaited before navigation.
  why: A sequence that locks the page turns decoration into a forced wait.
  check: Click the primary button during the first 200ms of the entrance; it must respond.
- **MOT-64** `consider` `consensus` Define a multi-step sequence on one timeline with explicit start times instead of scattered delays.
  values: clips: { title: { at: 0, duration: 0.6 }, card: { at: 0.12, duration: 0.8 } }; one clock for all steps. GSAP: one timeline with position parameters ("<", ">", "<0.2", labels) and shared defaults, never chained delays.
  why: Delays spread across files cannot be tuned, scrubbed or interrupted as a unit.
  check: All timing numbers for a sequence live in one object or timeline.
