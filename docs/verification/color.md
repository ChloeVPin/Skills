# Verification log: color

Checked 78 rules against WCAG 2.2 Understanding documents (1.4.1, 1.4.3, 1.4.6, 1.4.11), the APCA documentation, W3C CSS Color Module Level 4, MDN (pages and browser-compat-data), Apple HIG Color and Dark Mode, Android Developers (Material Design 3 in Compose), Evil Martians' OKLCH article and oklch.com. Contrast ratios and gamut limits quoted in the rules were recomputed with the WCAG 2 luminance formula and the CSS Color 4 OKLab matrices. Result: 91 rules (78 kept, 13 added). Basis: practice 34, standard 30, consensus 23, opinion 4. The script that applies every change is scripts/verify_color.py; it rebuilds from canon_v2/color.json.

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
