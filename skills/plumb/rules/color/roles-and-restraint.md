# Color: Roles and restraint
Decide what each colour means before choosing any value.

- **COL-01** `must` `consensus` Define the palette as named roles: surfaces, text levels, borders, action, selection, focus, status and data.
  values: --bg, --surface, --border, --text, --text-muted, --accent, --danger, --warning, --success, --info; before building, confirm distinct greys exist for background, subtle surface, border, muted text and strong text
  why: A set of swatches gives no rule for where each colour goes, so usage drifts.
  check: Token names describe a job (text-muted), never a look (gray-500), at the level components consume.
- **COL-02** `should` `consensus` Build the system from one neutral ramp, one accent ramp and only the status ramps the product renders.
  values: neutral 1 (at least as many steps as the accent), accent 1, status 0-4: danger, warning, success, info; when the brand supplies too few colours, derive the extras from the brand hues in OKLCH
  why: Every unused ramp is maintenance for zero pixels.
  check: Grep each ramp name; delete ramps with no consumer.
  unless: A second accent is justified when two things must be told apart at a glance.
- **COL-03** `should` `consensus` Use one accent colour per view and keep every secondary action neutral.
  why: Several accent colours compete, and the eye can no longer find the main action.
  check: Screenshot the view and count distinct saturated hues outside status and data; expect 1.
  unless: Charts, tags and status indicators.
- **COL-04** `should` `consensus` In product UI keep the accent to about 10% of the screen or less.
  why: An accent signals by being rare, so spreading it removes the signal.
  check: Squint at a screenshot: the accent appears only on the primary action, selection, focus, links and small state marks.
  unless: Marketing or brand surfaces may give one saturated colour a whole region (30-60%) as a deliberate strategy.
- **COL-05** `must` `consensus` Give the filled accent to at most one primary action per view, on the button background.
  why: Two filled actions cancel each other, and accent text on a neutral button reads as a link.
  check: Count buttons using the solid accent fill in each view or dialog; expect at most 1.
  unless: Native Apple apps, where Apple allows up to two prominent buttons per view.
- **COL-06** `must` `std` Keep the interactive colour off headings, decoration and anything that cannot be clicked.
  why: Users learn that the colour means clickable, and decoration in that colour sends false signals.
  check: List every element using the accent text or fill token; each must be a link, control, selection or focus state.
  unless: Selected states such as the active tab may carry the accent on icon and label.
- **COL-07** `must` `consensus` Assign each colour one meaning, apply it wherever that meaning occurs, and never decorate with status colours.
  values: red error, amber warning, green success, blue info
  why: Reuse blurs the meaning and decoration cheapens it.
  check: Search for danger, success and warning tokens outside status components.
- **COL-08** `should` `practice` Keep status roles in their own tokens and at least 15 degrees of hue away from the accent.
  values: hue distance >= 15 degrees in OKLCH; if the brand is red, style destructive actions as outlined with an icon
  why: A red brand next to a red danger state makes destruction look like the primary action.
  check: Compare the H channel of accent and each status solid.
- **COL-09** `should` `practice` Match the status role to the user's risk: destructive confirmations use danger, never warning.
  why: The wrong severity misreports how much is at stake.
  check: Review each confirm dialog: irreversible actions use danger tokens.
  unless: An Apple platform alert that confirms an action the person deliberately chose, such as Empty Trash; Apple leaves the destructive style off that button.
- **COL-10** `should` `practice` Give every status role four variants: tinted background, border, solid fill or icon, and text.
  values: --danger-bg, --danger-border, --danger-solid, --danger-text; tinted fill: color-mix(in srgb, var(--danger) 12-15%, var(--bg)), or a 50-step surface with 700-step text (800 for warning)
  why: One colour per status cannot produce a legible banner, outline and label at the same time.
  check: Each rendered status has all four tokens defined in both themes.
- **COL-11** `must` `std` Pair every colour signal with a second cue: icon, label, shape or pattern.
  why: Colour alone fails for colour-vision deficiencies, in print and across cultures.
  check: View the page in greyscale; every state and category must still be identifiable.
- **COL-12** `should` `consensus` Use only semantic colour tokens in component code.
  why: One-off hex values accumulate and escape theme changes.
  check: Grep component styles for '#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(|oklch\(' outside the token file.
- **COL-13** `should` `consensus` Build text hierarchy from solid tier tokens, never from opacity on one token.
  values: text: default, secondary, tertiary, quaternary
  why: Solid tiers are tuned per theme, while alpha makes contrast depend on whatever sits behind.
  check: Grep for opacity modifiers on text tokens (text-default/50, rgba text).
- **COL-14** `should` `practice` Give overlapping chips, cards and avatars opaque fills.
  why: Translucent layers change colour where they cross, which shows as a visible seam.
  check: Overlap two instances and inspect the intersection for a patch of another colour.
- **COL-15** `should` `consensus` Reserve extra hues for tags, charts and categories, and never add one as a one-off UI accent.
  values: a category hue goes in a label word, a chart line or the selected row, never as the fill of a section, card or header
  why: A screen that seems to need a new accent usually needs a different layout.
  check: List every hue in the UI with its role. Each extra hue (beyond the core roles) must appear only in a label word, a chart series or a selected row; a hit on a section, card or header fill is a failure. A screen needing a new accent gets a layout fix instead.
- **COL-16** `consider` `consensus` Write one sentence naming the colour strategy and the light or dark choice before picking values.
  values: strategies: restrained (neutrals + 1 accent), committed (one colour on 30-60%), full palette (3-4 roles), drenched; restrained means accent under about 5% of any viewport
  why: A stated strategy and use scene prevent the habit of scattered accents and dark-for-developers defaults.
  check: Open the design note or token README and confirm one sentence names the strategy (restrained, committed, full palette, drenched) and the light or dark choice. For 'restrained', measure accent coverage on a sample viewport: it stays under about 5%.
- **COL-71** `should` `consensus` Define hover, pressed and selected fills as low-alpha overlays of black on light themes and white on dark themes.
  values: light: hover rgb(0 0 0 / 0.04), selected 0.07, pressed 0.08; dark: hover rgb(255 255 255 / 0.06), selected 0.10; skeleton rgb(0 0 0 / 0.06)
  why: An overlay darkens or lightens whatever surface it sits on, so one token works on every ground and in both themes.
  check: Place a hoverable row on the page ground, a card and a popover; the hover step must be visible on all three in both themes.
  unless: The element overlaps other content; then use an opaque fill (see COL-14).
- **COL-72** `must` `std` Pair every fill token with an on-colour token, and set background and text colour together in the same rule.
  values: --accent with --on-accent; --danger-solid with --on-danger; each coloured section gets an assigned ink
  why: A fill set without its text colour inherits whatever ink the parent uses, which is how dark-on-dark and white-on-yellow labels ship.
  check: grep for rules that set background or background-color to a non-neutral token and lack a color declaration.
- **COL-73** `should` `std` On native platforms take colours from the system semantic roles before any raw value.
  values: iOS: label for primary text, secondaryLabel for subheadings and supplemental text, tertiaryLabel for text that describes an unavailable item or behaviour, quaternaryLabel for watermark text; systemBackground, secondarySystemBackground, separator, one tint colour on interactive elements only. macOS: labelColor, secondaryLabelColor, tertiaryLabelColor and quaternaryLabelColor in the same jobs. Android: Material roles primary, on-primary, surface, surface-variant, secondary-container, outline, error; Dynamic Color on Android 12+ with a static fallback scheme.
  why: System roles adapt to dark appearance, elevation, increased contrast and user dynamic colour without extra work.
  check: grep native UI code for hex literals and fixed RGB colours outside the brand asset definitions.
  unless: A brand colour is defined as a named asset with light, dark and increased-contrast variants.
- **COL-74** `consider` `opinion` Mix the palette for the project; never ship a framework default palette value as a brand token.
  values: flag as tokens: Tailwind indigo-500 #6366f1, violet-600 #7c3aed, slate-900 #0f172a
  why: Default indigo, violet and slate values mark a page as untouched.
  check: grep the token file for framework default values (hex in Tailwind v3, oklch() in v4) and for class names such as bg-indigo-500 used as the brand colour.
  unless: The project already uses those values as its established palette.
- **COL-88** `must` `std` On Apple platforms, apply system colours through the API and use each dynamic colour only for its named purpose.
  values: Color.blue, UIColor.label, UIColor.separator; never paste the documented RGB values
  why: Apple HIG warns that documented values change between releases and that repurposed semantic colours break when the appearance changes.
  check: grep the platform code for hex or RGB literals; compare each against the documented system-colour values it may equal. Zero matches, or each match recorded as a non-semantic brand value. Then toggle appearance (light/dark, Increase Contrast): every semantic colour follows the API and changes with no code edit.
- **COL-89** `should` `std` On Liquid Glass, tint the background of one primary action and leave other bar controls monochrome.
  values: Tint the background, not the symbol or label, for a primary action; over colourful content keep toolbars and tab bars monochrome
  why: Apple HIG reserves colour on glass for emphasis and shows a toolbar of all-tinted buttons as incorrect.
  check: Render the toolbar or tab bar on a Liquid Glass platform: exactly one primary action may carry a tinted background, applied to the background and never to the symbol or label. Over colourful content, screenshot the bar and confirm it stays monochrome.
- **COL-90** `must` `std` On Material, generate the scheme from key colours and tonal palettes, and pair each container only with its own on-role.
  values: Five key colours, each a 13-tone palette; primary with onPrimary, primaryContainer with onPrimaryContainer, surface with onSurface or onSurfaceVariant
  why: Material tone values are chosen so matched roles meet contrast; mixing roles across pairs produces failing combinations.
  check: Read the theme source: the scheme must come from a key-colour generator over tonal palettes, not hand-picked hex. List every on-role use and verify pairing: primary with onPrimary, primaryContainer with onPrimaryContainer, surface with onSurface or onSurfaceVariant; no cross-pair. Render each pairing and measure its contrast.
