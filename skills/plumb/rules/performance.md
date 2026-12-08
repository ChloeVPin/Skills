# Performance

Rules for real and perceived speed: how fast the interface responds, how stable it stays while loading, and how much each frame costs. The canon measures first and treats perceived speed as equal to raw speed.

Principles:
- Measure on slow devices and networks before and after every change.
- Acknowledge input at once, even when the result takes longer.
- Content arrives at its final size and position.
- Per-frame work stays on the compositor and off the main thread.
- Work that nobody can see does not run.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/performance/measure-first.md` | Measure first: Find the real bottleneck under realistic conditions before changing any code. | 12 | 2 |
| `rules/performance/response-and-waiting.md` | Response and waiting: Perceived speed comes from fast acknowledgement, honest progress and content that stays on screen. | 17 | 1 |
| `rules/performance/layout-stability.md` | Layout stability: Content must arrive at its final size and position, so nothing moves under the user's eyes or finger. | 10 | 2 |
| `rules/performance/loading-assets.md` | Loading assets: Send fewer bytes, in the right order, to the device that asked. | 17 | 2 |
| `rules/performance/rendering-and-animation-cost.md` | Rendering and animation cost: Keep per-frame work on the compositor and off the main thread. | 28 | 6 |
| `rules/performance/heavy-effects-and-large-data.md` | Heavy effects and large data: Canvas, WebGL, video and big datasets need explicit limits and a fallback. | 15 | 1 |

Quick tells:
- transition: all, or transition-all in class lists
- width, height, top, left or margin inside transition or @keyframes
- img without width and height, or loading="lazy" on the hero image
- A state setter inside pointermove, scroll or requestAnimationFrame
- will-change on many elements, or will-change: all
- A spinner that flashes for a few frames, or one centred in an empty page
- Animated GIFs, and script tags in head with no defer or async
- Content that jumps when fonts, images or banners arrive on a throttled load
- A hero that is a CSS background image, or that starts at opacity 0
- A requestAnimationFrame loop with no exit, or a window scroll listener driving animation
