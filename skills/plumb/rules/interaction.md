# Interaction

How controls respond to pointer, touch, keyboard and time: states, forms, gestures, feedback, overlays and sound. The canon favours honest, immediate, in-place feedback that works the same for every input method.

Principles:
- Every action gets an immediate, visible answer at the place the user is looking.
- Keyboard, touch, mouse and assistive technology are one contract; a feature that works for only one of them is broken.
- The interface never lies about state: disabled means disabled, saved means the server said so.
- User input is never lost, blocked or silently rewritten.
- Feedback must not move the page or interrupt more than the event deserves.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/interaction/states-and-affordance.md` | States and affordance: Every control must show what it is, what state it is in, and that it heard the user. | 20 | 14 |
| `rules/interaction/targets-and-touch.md` | Targets and touch: Size and space targets for fingers, and stop the browser fighting touch input. | 11 | 4 |
| `rules/interaction/gestures-and-drag.md` | Gestures and drag: Custom gestures must track the finger exactly, end honestly, and always have a button equivalent. | 17 | 5 |
| `rules/interaction/forms.md` | Forms: Help people enter data once, in their own format, and never lose it. | 28 | 9 |
| `rules/interaction/feedback-loading-empty-and-error.md` | Feedback, loading, empty and error: Tell the truth about what is happening, where the user is looking, without moving the page. | 24 | 10 |
| `rules/interaction/keyboard-menus-and-overlays.md` | Keyboard, menus and overlays: Floating surfaces and shortcuts must behave the same for keyboard, pointer and touch. | 22 | 7 |
| `rules/interaction/sound.md` | Sound: Sound is optional, rare and always backed by a visible change. | 7 | 5 |

Quick tells:
- :hover rules outside @media (hover: hover), so styles stick after a tap
- outline: none with no :focus-visible replacement
- Inputs with a placeholder and no label, or font-size under 16px on mobile
- Submit button disabled until the form is valid, or a paste handler calling preventDefault
- "Are you sure?" dialogs on reversible actions, or a destructive button as the Enter default
- Spinners that flash for a few frames, or a layout jump when content replaces a skeleton
- Icon buttons with a hit area under 24px, or row actions that appear only on hover
- pointerdown drag handlers with no pointercancel cleanup and no touch-action
- Save, delete or send wired to pointerdown or mousedown, or a form button with no type attribute
- body { position: fixed } scroll locks, z-index: 9999 portals, or "No results" flashing before data loads
