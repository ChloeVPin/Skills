# Color: Gamut and gradients
Keep colours inside what the screen can show, and blend them in a perceptual space.

- **COL-46** `must` `std` Reduce chroma, holding lightness and hue, when a colour falls outside the target gamut.
  values: oklch(0.7 0.35 150) to oklch(0.7 0.19 150); sRGB max C at L 0.5: purple about 0.29, red-orange 0.20, cyan 0.09. CSS Color 4 gamut mapping does the same: constant lightness and hue, reduced chroma in OKLCH.
  why: Browsers clip out-of-gamut colours, which can shift the hue and flatten neighbouring steps into one rendered colour.
  check: Test each token with a library inGamut('srgb') call.
- **COL-47** `should` `practice` Declare the sRGB colour first and the wide-gamut version inside a color-gamut media query.
  values: .accent{color:oklch(0.7 0.19 150)} @media (color-gamut:p3){.accent{color:oklch(0.7 0.26 150)}}; check P3 gradients and near-identical P3 colours on an sRGB display. color-gamut is Baseline since February 2023.
  why: sRGB screens then show a chosen colour, and P3 screens get the richer one.
  check: Every P3-only value has an sRGB declaration before it.
- **COL-48** `consider` `practice` Add a hex fallback for oklch() only when the supported browser list predates it.
  values: @supports (color: oklch(0 0 0)) { ... } oklch() ships in Chrome 111, Firefox 113 and Safari 15.4.
  why: On a current baseline the fallback is dead code.
  check: grep stylesheets for hex fallbacks sitting beside oklch() values. Compare the project's declared browser list against oklch() support (Chrome 111, Firefox 113, Safari 15.4): if every target supports it, remove the fallback as dead code; if any target predates it, keep it.
- **COL-49** `should` `practice` Interpolate gradients in OKLab, and switch to OKLCH or add a middle stop if the centre turns grey.
  values: linear-gradient(in oklab, #3b82f6, #ec4899); in oklch shorter hue. Gradients between hex, rgb() or hsl() stops still interpolate in sRGB unless a space is named. Interpolation spaces in gradients: Chrome 111, Safari 16.2, Firefox 127.
  why: sRGB midpoints darken and mute; OKLab keeps brightness even; OKLCH stays vivid but can pass through unexpected hues.
  check: Grep gradients for a missing 'in oklab' or 'in oklch', unless a stop resolves to something other than hex, rgb() or hsl().
- **COL-50** `consider` `practice` Reduce banding on large subtle gradients by widening the stop contrast, shrinking the area or adding fine noise.
  values: fade to transparent with about six stops along an ease-out curve
  why: 8-bit displays show visible steps across big low-contrast gradients.
  check: View the gradient full screen on an 8-bit display.
- **COL-51** `should` `opinion` Avoid purple-to-blue or violet-to-cyan gradients and neon cyan on near-black unless the brand owns those hues.
  values: also spent: yellow-cream ground (HSL hue 22-62, saturated) with a terracotta or clay accent; near-black with one neon accent; a hue picked by category cliche. Warm ground HSL saturation under about 15%
  why: These are palette signatures of generated interfaces.
  check: Grep gradients for OKLCH hues between 270 and 330 paired with blue, cyan or pink; grep #7c3aed, #8b5cf6, #06b6d4.
  unless: The brand's confirmed colours are in that range. A third-party logo keeps its own colours.
- **COL-91** `consider` `std` Test the palette on sRGB and P3 displays and in bright and dim surroundings.
  values: macOS: switch the display profile between Display P3 and sRGB in System Settings; check True Tone devices
  why: Apple HIG notes colours look darker and muted in bright light, brighter in the dark, and can clip on sRGB screens.
  check: Show the key screens on an sRGB display and a P3 display (or switch the display profile), in bright and dim ambient light. Record whether colours clip, look darker or muted, or shift; anything that only reads correctly in one condition is a failure.
