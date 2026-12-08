# Color

Color covers palette structure, ramps, contrast, themes and gradients. The canon treats colour as a scarce signal: neutrals build the interface, one accent marks action, and every pair is measured.

Principles:
- Colour carries meaning, so each colour gets one job and stays rare.
- Contrast is measured on the rendered pair in every theme and state, never assumed.
- Ramps come from rules in a perceptual space, with constant hue and gamut-clamped chroma.
- Dark mode is a separately tuned palette.
- Tokens name roles, and components use tokens only.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/color/roles-and-restraint.md` | Roles and restraint: Decide what each colour means before choosing any value. | 23 | 8 |
| `rules/color/neutrals-and-text.md` | Neutrals and text: Greys do most of the work, so keep them consistent and readable. | 5 | 1 |
| `rules/color/contrast.md` | Contrast: Measure every pair where it actually renders. | 20 | 9 |
| `rules/color/oklch-and-ramps.md` | OKLCH and ramps: Author colour in a perceptual space and generate ramps by rule. | 13 | 2 |
| `rules/color/gamut-and-gradients.md` | Gamut and gradients: Keep colours inside what the screen can show, and blend them in a perceptual space. | 7 | 1 |
| `rules/color/dark-mode-and-theming.md` | Dark mode and theming: Dark is a second palette with its own tuning. | 16 | 3 |
| `rules/color/data-and-locale.md` | Data and locale: Chart colour has its own rules, and meaning changes by market. | 7 | 1 |

Quick tells:
- Purple-to-blue gradient or neon cyan on near-black
- More than one filled accent button in a view
- Grey (chroma 0) text on a coloured panel
- White label on a 500-step or yellow fill
- color: #000 or #fff for body text; #000 as the dark page background
- Raw hex values or opacity-modified text tokens inside components
- Tokens defined under both prefers-color-scheme and .dark
- Status shown by a coloured dot with no icon or label
- Gradient headline whose pale end fails contrast against the ground
- Framework default palette values such as indigo-500 or slate-900 used as brand tokens
