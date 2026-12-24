# Color: OKLCH and ramps
Author colour in a perceptual space and generate ramps by rule.

- **COL-35** `should` `consensus` Write new colour systems in oklch().
  values: oklch(L C H / alpha): L 0-1 or 0-100%; C from 0, about 0.4 in practice (100% equals 0.4); H 0-360, where red sits near 29, not 0. Support: Chrome 111, Firefox 113, Safari 15.4; Baseline since May 2023.
  why: Lightness is perceptually even and hue holds steady across lightness, so ramps and contrast fixes behave predictably.
  check: grep new and changed colour declarations for hsl(), hwb() or bare hex: a new colour system must be written in oklch(). Files predating the rule are exempt; record the exemption.
  unless: An existing project with another notation.
- **COL-36** `should` `practice` Keep the project's existing colour notation; convert formats only as a dedicated migration.
  values: when migrating, change colour values only; leave currentColor, transparent, inherit, gradient interpolation keywords and third-party configs that expect hex
  why: One consistent notation beats a hex codebase with scattered oklch() values.
  check: Grep for mixed notations in one token file.
- **COL-37** `should` `practice` Format oklch() with up to 3 decimals, no trailing zeros, and a slash before alpha.
  values: oklch(0.623 0.188 259.815); oklch(0.8 0.05 200 / 0.5); omit alpha when it is 1
  why: Consistent formatting keeps diffs clean, and comma-separated alpha is invalid in the modern syntax.
  check: Grep oklch\([^)]*, for commas.
- **COL-38** `should` `practice` Generate ramps with a colour library interpolating in OKLCH or OKLab, never by eye.
  values: culori, colorjs.io, chroma.js; interpolate([...], 'oklab')
  why: Perceptual interpolation avoids muddy sRGB midpoints and makes every step measurable.
  check: The ramp is reproducible from a script in the repo.
- **COL-39** `should` `practice` Hold hue constant across a ramp, with at most 10 degrees of spread.
  values: the hues of all steps span at most 10 degrees around the hue circle: 356 to 4 is 8, not 352
  why: A wandering hue reads as two colours blended and will not sit cleanly against neutrals.
  check: Convert each step to OKLCH and compute the hue span around the circle, across 0/360.
  unless: A deliberate hue shift, such as yellows that warm toward orange as they darken.
- **COL-40** `should` `practice` Let chroma peak in the middle of a ramp and fall toward both ends.
  values: step.C = (chroma% / 100) * maxChroma(step.L, hue)
  why: Full chroma at the extremes is out of gamut or garish: the lightest step glows and the darkest looks like ink.
  check: Plot C per step; the curve is a single hump.
- **COL-41** `should` `practice` Across hues, use the same share of each hue's maximum chroma at matched lightness.
  values: 80% of sRGB max at L 0.623: blue (hue 260) 0.163, green (hue 145) 0.157, red (hue 29) 0.204
  why: Hues differ in peak vividness, so equal chroma numbers make yellow and cyan look weak beside red and blue.
  check: Compare C / maxC per hue at each step; values match.
- **COL-42** `should` `practice` Stop ramps short of pure white and pure black.
  values: clamp L to 0.05-0.95; minL = max(0.05, baseL - 0.4); maxL = min(0.95, baseL + 0.4)
  why: At the extremes chroma is zero, so the ramp loses its identity exactly where backgrounds live.
  check: Check L of the first and last step.
- **COL-43** `should` `practice` Space the light end of a ramp more finely than the middle.
  values: steps 50-200: 0.04-0.05 L apart; middle steps: 0.07-0.10; merge neighbours under 0.03 apart
  why: Backgrounds, hovers and subtle borders all need pale steps, and even spacing supplies too few.
  check: Diff L between adjacent steps.
- **COL-44** `should` `practice` Map each ramp step to a role, and generate only the steps a role consumes.
  values: Tailwind (light mode; the order inverts in dark)/Radix: page bg 50/1; component bg 100/3; hover 200/4; subtle border 200/6; border 300/7; solid 600/9; solid hover 700/10; muted text 700/11; strong text 900/12
  why: A ramp is a list of jobs, and steps picked by eye get used inconsistently.
  check: Every step has at least one semantic token pointing at it.
- **COL-45** `should` `consensus` Resolve color-mix() and relative-colour values to computed colours before checking contrast.
  values: color-mix(in oklab, var(--accent) 15%, white); oklch(from var(--x) calc(l - 0.1) c h); hover fill: color-mix(in oklch, var(--accent), var(--text) 10%), mixing toward the text colour, never toward black color-mix() is in Chrome 111, Firefox 113, Safari 16.2. CSS Color 5 now lets the colour space be left out and defaults to oklab, but that came in 2025, after those versions shipped requiring it, so always write the space. Relative colour syntax: Chrome 119 (oklch from 122), Firefox 128, Safari 18. Channel keywords resolve to numbers, so write calc(l - 0.1), never calc(l - 10%).
  why: Derived values pass or fail depending on their inputs, and chained derivations hide the result.
  check: Read getComputedStyle for each derived token in each theme and measure it.
- **COL-84** `must` `std` Re-derive hue angles when moving a colour from hsl() to oklch(); never reuse the HSL number.
  values: Convert with a library or oklch.com, then read the hue
  why: The two hue scales differ: 0 degrees is red in hsl() and a magenta in oklch(), where red sits near 29 degrees.
  check: grep oklch() values whose hue equals the old hsl() hue of the same token.
- **COL-85** `must` `std` In relative colour calc(), adjust channels with plain numbers, never percentages.
  values: oklch(from var(--x) calc(l + 0.1) c h); lightness 0-1, chroma 0-0.4, hue 0-360. Guard with @supports (color: oklch(from white l c h)).
  why: Channel keywords such as l, c and h resolve to numbers, so adding a percentage makes the declaration invalid.
  check: grep "from " colour functions for % inside calc().
