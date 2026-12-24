# Verification log: color

Checked 78 rules against WCAG 2.2 Understanding documents (1.4.1, 1.4.3, 1.4.6, 1.4.11), the APCA documentation, W3C CSS Color Module Level 4, MDN (pages and browser-compat-data), Apple HIG Color and Dark Mode, Android Developers (Material Design 3 in Compose), Evil Martians' OKLCH article and oklch.com. Contrast ratios and gamut limits quoted in the rules were recomputed with the WCAG 2 luminance formula and the CSS Color 4 OKLab matrices. Result: 91 rules (78 kept, 13 added). Basis at the time: practice 34, standard 30, consensus 23, opinion 4.

APCA status, stated once: APCA is not part of WCAG 2.x. Its own README calls the code beta, says full backward compatibility with WCAG 2 is not possible, and describes it as developed for WCAG 3, which is not yet a standard. COL-27 and new rule COL-82 say so, and no rule accepts an APCA value as a pass.

## (a) Corrections

| Rule | Was | Now | Source |
|---|---|---|---|
| COL-46 | Example maps oklch(0.7 0.35 150) to oklch(0.7 0.22 150) as in sRGB | 0.19. sRGB ends near C 0.193 at L 0.7, hue 150; 0.22 is still out of gamut. Basis standard: CSS Color 4 gamut mapping reduces chroma at constant lightness and hue | Computed; https://www.w3.org/TR/css-color-4/ |
| COL-47 | sRGB value oklch(0.7 0.2 150), P3 value oklch(0.7 0.3 150) | 0.19 and 0.26. sRGB ends near 0.193 and Display P3 near 0.269, so both old values were outside their gamut | Computed; https://developer.mozilla.org/en-US/docs/Web/CSS/@media/color-gamut |
| COL-41 | "80% of max at L 0.623: blue 0.141, green 0.157, red 0.202" | blue (hue 260) 0.163, green (hue 145) 0.157, red (hue 29) 0.204. 0.141 belongs to hue 250 | Computed with CSS Color 4 matrices |
| COL-39 | Level must (hue spread at most 10 degrees) | Level should, basis opinion, with an exception for deliberate hue shifts. One source, no standard | No primary source exists |
| COL-22 | "#999 on white is 2.8:1"; exemptions "disabled controls and pure decoration" | 2.85:1; logotypes added to exemptions; ratios never rounded; hover and focus text in scope; large text stated in pt and px | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| COL-23 | Read as if every input boundary needs 3:1; "#e5e5e5 on white is 1.3:1"; "rings on floating surfaces are exempt" | Boundary needs 3:1 only when it identifies the control; 1.26:1; exemptions limited to dividers, disabled controls and unmodified browser defaults; state indicators named | https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html |
| COL-35 | "L 0-1, C 0 to about 0.4, H 0-360" | Adds percent forms (100% chroma equals 0.4), the hue offset from HSL (red near 29) and support versions | https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch |
| COL-60 | Unless: native apps follow the system "with no in-app override" | Reworded to HIG's text: avoid an app-specific appearance setting; a media app may be dark only | https://developer.apple.com/design/human-interface-guidelines/dark-mode |

Clarifications added without changing the position:

- COL-27: APCA status; contrast-color() returns only black or white, Baseline 2026 (Chrome 147, Firefox 146, Safari 26).
- COL-29: white on #EA580C is 3.56:1, so the "darken until it passes" example in the conflict note still fails for normal text.
- COL-45: color-mix() defaults to oklab (Chrome 111, Firefox 113, Safari 16.2); relative colour syntax Chrome 119, Firefox 128, Safari 18; calc() on channels takes numbers.
- COL-48, COL-49, COL-58, COL-76, COL-77: support versions added. Legacy-syntax gradient stops still interpolate in sRGB unless a space is named.
- COL-53: Apple base and elevated sets; Material 3 tonal elevation.
- COL-69: chart parts are exempt from 1.4.11 when labels carry the same information.
- COL-70: basis standard; Apple HIG uses the Stocks green and red locale example.
- COL-76: the Apple system blue values (0,136,255 to 30,110,244 in light with increased contrast) match the HIG table; 7:1 is WCAG 1.4.6 AAA.

Numbers confirmed by computation: oklch(65% 0 0) gives 6.49:1 with black and 3.23:1 with white; neutral crossover at L 0.56 to 0.57; #ededed on #0a0a0a 16.91:1; #2563eb on #0a0a0a 3.83:1; white on #f97316 2.80:1; white on #3b82f6 3.68:1; sRGB max chroma at L 0.5 about 0.29 (hue 285), 0.20 (hue 30) and 0.09 (hue 195).

## (b) Not verified

- m3.material.io requires JavaScript; Material facts come from Android Developers. Roles outline, error and surface-container names in COL-73 were not on the fetched page.
- oklch.com is an interactive tool with no stated facts; cited only as the practitioner reference.
- COL-27: the "Lc 58" APCA reading for white on #f97316 and the "luminance under 0.1 or over 0.3" bounds for contrast-color() were not recomputed.
- COL-07, COL-08: "hues within 15 degrees read as one colour" has no primary source.
- COL-04 (60/30/10 split), COL-17 (neutral chroma 0.005 to 0.02), COL-42 to COL-44 (ramp spacing and step mapping), COL-53 (+7, +9, +12 percent steps), COL-71 (overlay alphas): practitioner numbers with no standard. Material state-layer opacities were not fetched for comparison.
- COL-65 (sequential, diverging, categorical schemes): standard in cartography, but no source was fetched; left as practice.
- COL-50 (banding), COL-61, COL-62: no primary source checked.
- WCAG 2.4.13 Focus Appearance (AAA: 2px perimeter, 3:1 between states) was read but left to the accessibility canon.

## (c) Weakest rules

- COL-21, COL-51, COL-74, COL-39: taste; marked opinion.
- COL-38, COL-19, COL-09, COL-63: level must on one or two voices, with no standard behind them.
- COL-04: the 60/30/10 split is folklore with wide disagreement in the conflict note.
- COL-20 ("never #000000") and COL-54 (near-black base): Apple's own dark base is black; house style.
- COL-56: Apple brightens system colours in dark appearance; "less saturated" is a practitioner habit.
- COL-34 and COL-30: lightness-gap shortcuts; only the measured ratio counts.
- COL-18: level must for tinting secondary text toward the surface hue; a contrast pass (COL-22) is the real requirement.

## Second pass, 8 December 2026

21 `std` rules whose own text names no standard were read sentence by sentence against their references: 16 supported, 5 partly supported, none unsupported. The `must` rules only partly supported are COL-06, COL-72. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **COL-87**: ink drawn over a PDF or photo keeps fixed colours (Apple HIG, Apple Pencil and Scribble).
- **COL-77**: `accent-color` has full support only from Safari 26.2, so it is not Baseline (MDN browser-compat-data).
- **COL-45**: the oklab default of `color-mix()` is a 2025 change to CSS Color 5, not part of the first versions that shipped.

### Checks added

COL-15, COL-16, COL-34, COL-35, COL-48, COL-57, COL-65, COL-66, COL-70, COL-79, COL-88, COL-89, COL-90, COL-91.

### Detail added

The level and basis did not change unless listed above.

- Apple HIG: COL-73.
- Meng To: COL-32, COL-83.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| COL-22 | 4.5:1 / 3:1 AA; #999 on white = 2.85:1 | WCAG 2.2 1.4.3; computed 2.849:1 |
| COL-23 | 3:1 non-text AA; #e5e5e5 on white = 1.26:1 | WCAG 2.2 1.4.11; computed 1.260:1 |
| COL-27 | oklch(65% 0 0): black 6.49:1, white 3.23:1; crossover near L 0.56; APCA Lc 58 vs WCAG 2.8:1 on #f97316; contrast-color() Baseline 2026 (Chrome 147, Firefox 146, Safari 26); MDN's #2277d3 black-text warning | computed: 6.4925 / 3.2345 / crossover Y=0.1791 → OKLCH L 0.5637 / 2.8031:1; official apca-w3.js from apcacontrast.com gives -58.41 (magnitude 58; minus = light-on-dark convention); MDN banner "Since April 2026"; MDN page carries the #2277d3 sentence verbatim |
| COL-28 | white on #3b82f6 = 3.68:1 | computed 3.678:1 |
| COL-35 | oklch() Chrome 111, Firefox 113, Safari 15.4; Baseline since May 2023 | MDN oklch banner "available across browsers since May 2023" + BCD |
| COL-48 | @supports (color: oklch(0 0 0)) is a well-formed declaration-syntax query | MDN @supports grammar; exact example inferred-valid, not quoted from MDN |
| COL-79 | AAA 7:1 / 4.5:1 with the same exemptions as 1.4.3 | WCAG 2.2 1.4.6 |
| COL-88 | documented system-colour values fluctuate between releases; use the API for the named purpose | Apple HIG Color: "Avoid hard-coding system color values in your app ... may fluctuate from release to release"; "Avoid redefining the semantic meanings of dynamic system colors" |
| COL-89 | Liquid Glass: tint one primary action's background, symbols/labels monochrome; monochrome bars over colourful content | Apple HIG Color: "apply color to the background rather than to symbols or text ... Refrain from adding color to the background of multiple controls"; "prefer a monochromatic appearance for toolbars and tab bars" |
| COL-90 | five key colours, each a 13-tone palette; container/on-role pairing | developer.android.com Material Design 3 in Compose: "tonal palette of 13 tones, which are used by Material 3 components"; key colours and role pairings present on the same page |
| COL-91 | colours darker/muted in bright light, brighter in dim light; P3 gradients can clip on sRGB; test both profiles | Apple HIG Color: "In bright surroundings, colors look darker and more muted. In dark environments, colors appear bright and saturated."; "Gradients that use P3 colors can also sometimes appear clipped on sRGB displays." |

### Notes

- COL-27's Lc 58 is a magnitude. The official APCA code gives -58.41 for white on #f97316, where the sign marks light text on a dark ground.

## Fact check, 22 December 2026

- **COL-87**: the exception for markup is on Apple's Apple Pencil and Scribble page, now cited.

## Second check, 22 December 2026

- **COL-35**: the check asked for a chroma that lies near the top of the range, so it was removed.

References added: COL-45, COL-76, COL-77.

## Two-checker pass, 23 December 2026

- **COL-05**: the check allowed one filled button per card while the rule allows one per view. Apple allows up to two in native apps, which is now the exception.
- **COL-07**: the 15 degree limit is one person's working value, so it left this `consensus` rule.
- **COL-18**: "usually fails contrast" had no source, and the check failed white ink, which the values allow.
- **COL-25**: "themes fail most often in hover, disabled and selected states" and "must stay visible" had no source.
- **COL-28**: "(Radix 9)" was cut. White on that step measures 3.26:1 for blue, 3.91:1 for red and 3.16:1 for green.
- **COL-46**: clipping can flatten steps, and does not always.

References added: COL-68, COL-72.

## Third check, 23 December 2026

## Second round, 23 December 2026

- **COL-02**: 80 to 90 percent is one person's estimate.
- **COL-04**: 3% had no vetted source.
- **COL-10**: one voice for the four roles, so the basis is `practice`.
- **COL-13**: SUR-23 asks for translucent borders, so borders left the rule.
- **COL-17**: no vetted page ties warm greys to services or cool greys to software.
- **COL-20**: placeholders need 4.5:1, so they cannot take the lightest grey.
- **COL-51**: "most recognised" ranks what nobody ranked, as in PRO-19.
- **COL-54**: lighter steps work above pure black too.
- **COL-55**: no study backs eye strain, and alpha text breaks COL-13.
- **COL-56**: 3.8:1 fails for text and passes for icons and fills.
- **COL-64**: dimming a dark logo makes it vanish more. Apple darkens only images with a white background.
- **COL-69**: WCAG counts gridlines that are needed to read a value, so pale ones are not always enough.

References added: COL-69.

## Second round, third check, 23 December 2026

- **COL-04**: no vetted source gives the 60% and 30%. The 10% is in the rule itself.
- **COL-55**: #E0E0E0 lies outside the lightness range that stood beside it.

## Third round, 23 December 2026

- **COL-09**: Apple leaves the destructive style off when the person chose that very action.
- **COL-14**: translucent layers get lighter, not darker, on a dark ground.
- **COL-26**: the example colours do not exist in sRGB, and some fixes have to lower chroma to stay in gamut.
- **COL-27**: 0.1 and 0.3 are the limits for 7:1, which the values did not say.
- **COL-30**: the lightness limits banned dark cards where white text reads 14.6:1. The check now measures the text.
- **COL-31**: a 700 step on a 50 step of the same hue passes 4.5:1 in all 26 Tailwind ramps.
- **COL-33**: WCAG asks that contrast is not lost against the colours beside it, and a black button cannot go higher.
- **COL-39**: subtracting hues breaks at 0/360. Jakub Krehel gives the 10 degrees, so the basis is `practice`.
- **COL-44**: the Tailwind order inverts in dark, the Radix order does not.
- **COL-51**: the hue range counts in HSL, the check missed purple to blue, and "weaken trust" had no source.
- **COL-61**: Vercel describes a bug that can occur, not one that always does.
- **COL-74**: Tailwind v4 ships OKLCH values, so a search for the hex codes misses them.
- **COL-75**: on a dark ground the weakest stop is the darkest one.

References added: COL-09, COL-30, COL-33, COL-39, COL-44, COL-61.

## Third round, confirmation, 23 December 2026

- **COL-51**: blue itself lies between 250 and 270, so the check failed a plain blue fade.

## Fourth round, 23 December 2026

- **COL-12**: "palette tokens" sent components to the layer that SYS-01 and SYS-02 forbid, and the search missed capitals, `rgba()` and `hsl()`.
- **COL-19**: the check failed captions, hints and navigation, which the rule wants muted.
- **COL-40**: with that formula a yellow ramp peaks at its lightest step, not in the middle.
- **COL-41**: at equal chroma cyan and yellow sit nearer their maximum than red, so the example ran backwards.
- **COL-42**: the 0.95 cap fails Tailwind's 50 steps and the source's own lightest step.
- **COL-49**: a gradient with an `oklch()`, `lab()` or `color()` stop already blends in OKLab, and the check flagged it.
- **COL-53**: Google's own pages disagree on whether Material still uses overlays for elevation.

Reference removed: Android's Material 3 page under COL-53.

## Fifth round, 23 December 2026

- **COL-66**: eight is the number of Atlassian's chart tokens, not a limit: its page asks for five or six colours at most. No third vetted voice was found, so the basis is `practice`.
- **COL-70**: green stands for a rise in Hong Kong, so "Chinese" and `zh` were too wide.
- **COL-89**: a bar without a primary action is fine, and Apple's own picture colours the selected tab.
- **COL-90**: Android calls generating the scheme easier, not required, and allows `onSurface` on `surfaceVariant`.

References added: COL-70.

## Fifth round, confirmation, 23 December 2026

- **COL-90**: Google puts `onSurface` on the container surfaces too, and the check called that a cross-pair. On `inverseSurface` it reaches only 1.3:1.

## Sixth round, 23 December 2026

- **COL-15**: no source gives the list of places for an extra hue, and the check failed a tinted tag, which the rule allows.
- **COL-16**: two vetted voices, so the basis is `practice`.
- **COL-88**: the check passed the separator colour on text, which Apple rules out.
