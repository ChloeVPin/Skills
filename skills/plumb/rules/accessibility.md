# Accessibility

Rules that make an interface usable by keyboard, screen reader, voice, zoom and user display settings. The canon holds WCAG 2.2 AA as the floor and names the criterion wherever one applies.

Principles:
- Native HTML elements come first, and ARIA only fills the gaps they leave.
- Everything a pointer can do, a keyboard can do, with focus always visible.
- Every control and image has a name, and every visual state has a programmatic state.
- Colour, motion and sound never carry meaning alone.
- User settings for zoom, text size, contrast and motion are honoured and never overridden.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/accessibility/semantics-and-structure.md` | Semantics and structure: Correct elements, order and document metadata give assistive technology the same page that sighted users see. | 23 | 16 |
| `rules/accessibility/names-and-text-alternatives.md` | Names and text alternatives: Every control, image and data graphic needs words that a screen reader can speak. | 18 | 12 |
| `rules/accessibility/keyboard-and-focus.md` | Keyboard and focus: Everything a pointer can do must be reachable, visible and predictable from the keyboard. | 19 | 12 |
| `rules/accessibility/contrast-and-colour.md` | Contrast and colour: Text and controls must stay legible for low vision, colour blindness and user contrast settings. | 10 | 5 |
| `rules/accessibility/pointer-zoom-and-input.md` | Pointer, zoom and input: Targets must be large enough to hit, and layouts must survive zoom, text scaling and constrained input. | 14 | 13 |
| `rules/accessibility/motion-and-timing.md` | Motion and timing: Movement must be optional, stoppable and never the only way content appears. | 9 | 6 |
| `rules/accessibility/status-messages-and-errors.md` | Status messages and errors: Changes that happen away from focus must be announced, and errors must be tied to their fields. | 11 | 4 |
| `rules/accessibility/verification.md` | Verification: Automated tools catch a minority of problems, so every flow also needs a manual pass. | 7 | 0 |

Quick tells:
- div or span with a click handler, or role="button" on a non-button
- outline: none with no :focus-visible replacement
- Icon-only button with no aria-label or hidden text
- Input with a placeholder and no label
- user-scalable=no or maximum-scale=1 in the viewport meta tag
- Animations with no prefers-reduced-motion branch, or a global 0.01ms override
- Light grey text below 4.5:1, or status shown by colour only
- tabindex above 0, or headings that skip a level
- aria-label that includes the role or the state, such as "Close button" or "Dark mode, on"
- Fixed height on a text container, or an overflow region no key can scroll
