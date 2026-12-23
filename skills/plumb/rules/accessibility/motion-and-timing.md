# Accessibility: Motion and timing
Movement must be optional, stoppable and never the only way content appears.

- **A11-57** `must` `std` Give every animation a reduced-motion variant that removes movement and keeps short opacity and colour changes.
  values: WCAG 2.3.3 is Level AAA: motion animation triggered by interaction can be disabled. Colour and opacity changes are not motion animation. .panel { transition: opacity 150ms ease-out } @media (prefers-reduced-motion: no-preference) { .panel { transition-property: opacity, translate, scale } }
  why: Large movement can trigger vestibular symptoms, while a fade still tells the user that something changed.
  check: Emulate prefers-reduced-motion: reduce and open every overlay, menu and page: nothing slides, scales or parallaxes, and state changes stay visible. Judge by travel distance: the same 300px slide played in 100ms still fails.
  unless: The motion is essential to the function or the information, or it directly tracks the user's gesture.
- **A11-58** `must` `std` Under reduced motion, stop parallax, autoplay, smooth scroll and looping decoration; keep spinners, progress and press feedback.
  values: Slides and scales become cross-fades of about 150ms; staggered groups appear together with no delays; carousels start paused; skeleton shimmer stops; drags keep 1:1 tracking and drop momentum and bounce. Remove outright: parallax, large-area slides, zoom of large elements, 3D spin, marquees, scroll hijacking and pinned scroll scenes. Looping Lottie files show a static frame or a play control. Travelling or pulsing borders become a static border with a soft ring. A scroll story becomes a stacked document of finished scenes that the user reads by ordinary scrolling; scroll position scrubs nothing (MOT-74).
  why: The preference targets movement across the screen, and small in-place feedback remains useful.
  check: With reduced motion on, scroll the full page and trigger each gesture: no element travels unless the finger moves it.
- **A11-59** `should` `practice` Under reduced motion or with scripts disabled, show the finished state with nothing left hidden.
  values: Start from visible markup and let script add the pre-animation state. Animated demos show a complete, meaningful still. Loops freeze on a frame chosen to read alone, and one-shot scenes show their final frame. Canvas and shader pieces draw one representative still and redraw only when inputs change. Use the same still when a module fails to load.
  why: Content that waits on an entrance animation stays invisible when the animation never runs.
  check: Disable JavaScript and reload, then emulate reduced motion: all text and images are visible at rest.
- **A11-60** `must` `consensus` Guard script-driven animation and view transitions separately, because a reduced-motion rule on * does not reach them.
  values: matchMedia('(prefers-reduced-motion: reduce)').matches; @media (prefers-reduced-motion: reduce) { ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation-duration: 0s !important } } GSAP: gsap.matchMedia().add({ motionOK: "(prefers-reduced-motion: no-preference)", reduceMotion: "(prefers-reduced-motion: reduce)" }, ctx => …).
  why: Script animations and view transitions keep moving unless each has its own guard.
  check: grep each animation library for a global reduced-motion setting or a branch at each call site, and each startViewTransition for a branch or a ::view-transition rule in a reduced-motion query.
- **A11-61** `must` `std` Give content that moves, blinks or scrolls for over 5 seconds, and anything that auto-updates, a visible pause control.
  values: WCAG 2.2.2 (A). The 5-second threshold covers moving, blinking and scrolling content that starts automatically beside other content; auto-updating content has no 5-second allowance. The control may pause, stop or hide. A real button near the content. Auto-rotating carousels also pause on hover and focus. The control is required whatever prefers-reduced-motion says. Carousels also need previous and next buttons.
  why: Persistent motion distracts some people, and for some, blinking content can make the rest of the page difficult or impossible to use.
  check: Find every carousel, ticker, looping video and live feed: each has a pause button reachable by keyboard.
  unless: A loading indicator shown while no other interaction is possible, which stops when the load ends.
- **A11-62** `should` `research` Avoid full-viewport moving backgrounds, slow oscillation between 0.2 and 0.4 Hz and abrupt brightness jumps.
  values: Visually induced motion sickness peaked at 0.2 to 0.4 Hz in Diels and Howarth (2013), one cycle every 2.5 to 5 seconds. Ease light and dark theme switches; make large objects semi-transparent while they move.
  why: These patterns provoke dizziness and nausea even in users who have not set a motion preference.
  check: Record the page and look for motion covering most of the viewport or loops lasting several seconds.
- **A11-76** `must` `std` Never let content flash more than three times in any one second.
  values: WCAG 2.3.1 (A). Applies to video, GIFs, strobing transitions and error blink effects.
  why: Rapid flashing can trigger seizures.
  check: Step through each animation and video frame by frame and count flashes per second; one flash is a pair of opposing light-dark changes.
- **A11-85** `must` `std` Let users turn off or extend every time limit, and never auto-dismiss content that holds an action.
  values: WCAG 2.2.1 (A): let users turn the limit off, adjust it to at least 10 times the default, or extend it at least 10 times after a warning that leaves 20 seconds to respond. Session expiry warns first and offers more time. One-time-code entry has no short timeout. Toasts with an action stay until dismissed. Sensitive fields offer a show and hide toggle.
  why: People using switch access, screen readers or magnifiers need several times longer to read and respond.
  check: List every setTimeout that hides UI or ends a session: each has a pause, extend or persist path. For controls that fade during playback, move the pointer, tap, and press Tab in turn: each brings them back.
  unless: The limit is essential, as in a live auction, or is longer than 20 hours. Controls that fade or minimise while content plays or is read, such as video playback controls or a minimised toolbar, when pointer movement, a tap, a key press or keyboard focus brings them back and they stay while hovered or focused. Controls stay visible where they are essential for navigation or a task.
- **A11-91** `should` `practice` Respond to accessibility preference changes while the page or app is open, without a reload.
  values: matchMedia("(prefers-reduced-motion: reduce)").addEventListener("change", handler). CSS media queries update on their own; script values read once at startup do not.
  why: People switch reduced motion, contrast and text size mid-session, often because something just made them ill.
  check: Toggle reduced motion in the OS with the page open: running script animations stop without a refresh.
