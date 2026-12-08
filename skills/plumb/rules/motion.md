# Motion

Motion governs how interface elements appear, leave, respond and travel. The canon treats animation as a cost that must buy feedback, continuity or orientation, and gives exact durations, curves and distances for the cases where it does.

Principles:
- Every animation has a stated job; if removing it loses no information, it goes.
- The more often an element is used, the less it moves, down to zero for keyboard and high-frequency actions.
- Motion answers input on the first frame: fast, decelerating, short in distance, and quicker to leave than to arrive.
- The user can interrupt, reverse or ignore any animation, and the interface keeps working if motion never runs.
- Durations, curves and distances come from a small token set, so the same kind of thing always moves the same way.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/motion/deciding-what-moves.md` | Deciding what moves: Most motion decisions are made before any value is chosen: whether this element should animate at all. | 10 | 3 |
| `rules/motion/duration-and-easing.md` | Duration and easing: A small fixed set of durations and curves, chosen by what the element does and how large it is. | 13 | 3 |
| `rules/motion/entering-and-leaving.md` | Entering and leaving: How surfaces appear, disappear and change size, with one recipe per surface type. | 31 | 7 |
| `rules/motion/press-and-hover-feedback.md` | Press and hover feedback: The smallest, most frequent motion in an interface, where exact magnitudes matter most. | 5 | 1 |
| `rules/motion/springs-gestures-and-interruption.md` | Springs, gestures and interruption: Motion the user drives directly must follow the hand, keep its velocity and change course at any moment. | 10 | 5 |
| `rules/motion/component-recipes.md` | Component recipes: Exact timings for common components, each consistent with the general rules above. | 13 | 0 |
| `rules/motion/choreography.md` | Choreography: When several elements move together, timing sets the reading order and must never delay use. | 9 | 3 |
| `rules/motion/authored-moments-scroll-and-loops.md` | Authored moments, scroll and loops: Marketing and first-run surfaces may spend more on motion, within a fixed budget and with content that survives without it. | 21 | 7 |
| `rules/motion/reduced-motion-implementation-and-review.md` | Reduced motion, implementation and review: The mechanics that keep motion accessible, cheap to run and verified in motion instead of in stills. | 22 | 5 |

Quick tells:
- transition: all, or Tailwind transition-all, anywhere in the codebase
- scale(0) or scale below 0.9 as an entrance start state
- ease-in or linear on a menu, modal or button; overshoot curves such as cubic-bezier(0.68,-0.55,0.27,1.55)
- UI durations above 300ms on dropdowns, tooltips or buttons; identical enter and exit durations
- Fade-up on every section (whileInView, data-aos, reveal classes) or content at opacity 0 until script runs
- Popovers scaling from transform-origin: center instead of their trigger
- Infinite pulse, shimmer, glow or marquee on elements that are not loading or live
- No prefers-reduced-motion handling, or a blanket transition: none that also removes feedback
- max-height transitions for accordions; entrances that replay on every re-render or route change
- ScrollTrigger with both scrub and toggleActions, markers: true, or tweens never reverted on unmount
