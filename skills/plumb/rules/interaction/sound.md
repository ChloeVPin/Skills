# Interaction: Sound
Sound is optional, rare and always backed by a visible change.

- **INT-70** `must` `consensus` Ship interface sound only behind a user setting, honour mute, and default the volume low.
  values: Sound setting with an off state; in-app volume default 0.3; gain never above 1.0; ambient audio needs a visible toggle, a volume ramp and a pause on visibilitychange
  why: Unexpected audio is intrusive, and many users want none at all.
  check: Find the sound setting, turn it off, and confirm every sound call checks it; grep for audio.volume = 1.
- **INT-71** `must` `std` Pair every sound with a visible state change.
  values: Call the sound in the same handler and tick as the state update; never signal by audio alone
  why: Users who are deaf, muted or in a quiet room must lose no information, and late sound feels disconnected.
  check: Mute the device and repeat each action; every outcome is still clear on screen.
- **INT-72** `must` `consensus` Play sound only for meaningful events, and never on hover, typing, scrolling or keyboard navigation.
  values: Allowed: confirmation of a significant action, errors and warnings, notifications. Keep error sounds soft
  why: A sound repeated dozens of times a minute becomes noise and is why users distrust web audio.
  check: Grep sound calls inside mouseenter, keydown, input and scroll handlers.
  unless: Games, where input sounds are part of play. On Apple platforms, a custom input view that replaces the system keyboard: it plays the system key click, never a custom sound, so it follows the user's keyboard-sound setting.
- **INT-73** `should` `practice` Match sound length to the action: 5-15ms for clicks and taps, longer only for outcomes that took time.
  values: Click: 5-15ms noise burst through a bandpass at 3000-6000Hz, Q 2-5; tonal confirmations sweep pitch, e.g. 400Hz to 600Hz over 40ms
  why: A long or grand sound on a trivial action feels absurd and delays the next one.
  check: Measure each sound asset or buffer duration; none attached to an instant action exceeds about 50ms.
- **INT-74** `should` `practice` Create one AudioContext, resume it inside a user gesture before playing, and release finished nodes.
  values: if (ctx.state === "suspended") await ctx.resume(); for HTMLAudioElement set currentTime = 0 before play()
  why: MDN recommends one reused context, and browsers can block audio until a gesture, so the first sound may otherwise be silent.
  check: Grep for new AudioContext( and confirm one call site; reload and trigger the first sound with a click.
- **INT-75** `must` `std` Anchor each gain envelope with setValueAtTime, then ramp exponentially to 0.001, never to zero.
  values: gain.gain.setValueAtTime(0.3, t); gain.gain.exponentialRampToValueAtTime(0.001, t + 0.05); the target value must be positive: a ramp to 0 throws
  why: An exponential ramp to zero is invalid and throws, and a ramp runs from the previous scheduled value, so the anchor sets where it starts.
  check: Grep exponentialRampToValueAtTime(0, and ramps with no setValueAtTime before them.
- **INT-115** `must` `std` Mute any autoplaying video, give it a visible pause control, and never play unprompted sound for more than three seconds.
  values: <video autoplay muted playsinline> plus a pause button; never assume autoplay succeeded: check the play() promise; WCAG 1.4.2 (A) permits longer automatic audio when a pause, stop or separate volume control exists
  why: Unexpected audio startles people and talks over screen readers; WCAG 1.4.2 requires a stop or volume control past three seconds.
  check: Grep for autoplay without muted; load each page with sound on and listen.
  unless: Playback the person started with a link or button whose label says so.
