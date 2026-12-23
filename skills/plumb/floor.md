# The floor

The two `must` rules from each topic that the most independent vetted practitioners agree on. They apply to all UI work, before any topic file is loaded.

- **TYP-17** `must` `research` Set line-height unitless and by role: tight for display, moderate for headings, open for body.
  values: Display 1.0-1.1; headings 1.1-1.3; body 1.5 (range 1.4-1.6); long-form up to 1.75 UI labels 1.2-1.4.
  why: The best leading shrinks as type grows, and unitless values scale with font size.
  check: grep line-height values in px; divide computed line-height by font-size for each role.
- **TYP-16** `must` `research` Cap prose at 45 to 75 characters per line, aiming for about 65.
  values: max-width: 45ch to 55ch on the text container; 55ch can run a few characters past 75. UI body 45-65 characters; captions 40-60; phones 35-60. Quick test: a full line holds two to three lowercase alphabets. Safe container: max-width: min(55ch, 90vw). A lead paragraph takes about 40ch.
  why: Long lines make the eye lose its place on the return sweep, and very short lines chop the rhythm.
  check: Count characters in a full rendered line of real copy at each breakpoint; recount when the face or size changes.
  unless: Tables and code blocks may run wider.
- **COL-01** `must` `consensus` Define the palette as named roles: surfaces, text levels, borders, action, selection, focus, status and data.
  values: --bg, --surface, --border, --text, --text-muted, --accent, --danger, --warning, --success, --info; before building, confirm distinct greys exist for background, subtle surface, border, muted text and strong text
  why: A set of swatches gives no rule for where each colour goes, so usage drifts.
  check: Token names describe a job (text-muted), never a look (gray-500), at the level components consume.
- **COL-07** `must` `consensus` Assign each colour one meaning, apply it wherever that meaning occurs, and never decorate with status colours.
  values: red error, amber warning, green success, blue info
  why: Reuse blurs the meaning and decoration cheapens it.
  check: Search for danger, success and warning tokens outside status components.
- **LAY-01** `must` `consensus` Take every margin, padding and gap from one spacing scale built on a 4px base.
  values: 4, 8, 12, 16, 24, 32, 48, 64, 96px, stored as tokens (--space-1 to --space-9)
  why: Off-scale values such as 13px or 17px add up to visible inconsistency and make spacing choices impossible to repeat.
  check: Grep margin, padding, gap and inset declarations for px values outside the scale; grep utility classes for arbitrary values such as p-[13px].
  unless: Optical corrections of 1 to 2px (see LAY-23) and hairline borders.
- **LAY-58** `must` `consensus` Recompose each pattern for narrow widths instead of scaling the wide layout down.
  values: Sidebar to icon rail to drawer; modal to full-screen sheet; popover content to a sheet at compact widths (Apple HIG, iOS and iPadOS: reserve popovers for wide views); card grid 4, 3, 2, 1 columns; tabs to a scrolling row; secondary content folded; content dialogs become bottom sheets below 600px while alerts stay centred; below 768px remove rotations and negative-margin overlaps; phone to tablet: list and detail side by side
  why: A shrunk desktop layout passes overflow checks while its text and targets become too small to use.
  check: At 375px check body text is 16px or more and targets 24px or more, 44px where A11-49 applies; grep for transform: scale on layout wrappers.
- **SUR-43** `must` `consensus` Take every icon from one set, at one stroke weight and corner style per product.
  values: base grid 24x24; sizes from tokens; native apps: SF Symbols on iOS and Material Symbols on Android
  why: Sets differ in grid, stroke and corners, so mixed or hand-drawn glyphs look assembled from parts.
  check: Grep icon imports; expect one library.
- **SUR-30** `must` `consensus` Set a nested shape's outer radius to its inner radius plus the gap between them.
  values: outer = inner + padding + border width; e.g. inner 12 + padding 8 = outer 20; border-radius: calc(var(--inner-radius) + var(--padding)); written from the outside in: border-radius: max(var(--card-radius) - 8px, 2px)
  why: Equal radii on parent and child pinch the inner corner and make the gap uneven.
  check: For each nested pair, compute outer - inner; it equals padding plus border width.
  unless: Gaps over about 24px or uneven padding (SUR-31), and inner radii held at their floor.
- **MOT-01** `must` `research` State the job of each animation from a fixed list before building it, and delete any animation that has no job.
  values: Valid jobs: acknowledge an input, show a state change, keep spatial continuity, direct attention to one thing, explain (onboarding, marketing). Decoration qualifies only on rare moments. Motion never carries information alone: the end state must also read from static appearance.
  why: Motion without a job costs the user time on every viewing.
  check: List every transition, animation and motion-library call in the diff; each needs a one-line purpose.
- **MOT-16** `must` `consensus` Choose easing by role: ease-out for entering and responding, ease-in-out for moving on screen, ease for colour, linear for constant motion.
  values: Enter, exit, press, open, close: ease-out. Reposition, resize, morph, tab indicator: ease-in-out. Hover colour and opacity: ease. Spinner, progress, marquee: linear.
  why: Ease-out moves most in its first frames, so the interface appears to react the instant the user acts.
  check: Grep timing functions; ease-in-out must not appear on elements arriving from off screen or from opacity 0.
- **INT-15** `must` `std` Give every target a hit area of at least 24x24 CSS px, extending small visuals with padding or pseudo-elements.
  values: Web minimum 24x24 CSS px (WCAG 2.5.8, Level AA); on touch aim for 44x44 CSS px (A11-49, a should), which is WCAG 2.5.5 (Level AAA), not an AA requirement; Apple HIG 44x44pt (visionOS 60x60pt); Android 48x48dp, about 9mm; .icon-btn::before { content: ""; position: absolute; inset: -12px }; aim for 40x40 on dense desktop; inset -4px turns a 16px glyph into 24px, -12px into 40px, -14px into 44px; React Native: hitSlop={12}
  why: Small targets cause missed taps, and extending the hit area keeps the visual design unchanged.
  check: Measure getBoundingClientRect of each control including pseudo-elements; flag anything under 24px. Under 44px inside @media (pointer: coarse), report A11-49 instead.
  unless: Links inside a sentence of body text, and native controls the browser sizes, both exempt under WCAG 2.5.8.
- **INT-43** `must` `std` Show each error as text below its field, linked with aria-describedby and aria-invalid, and focus the first invalid field after failed submit.
  values: aria-invalid="true" aria-describedby="email-error"; reserve one line of height for the message; add a linked summary at the top when several fields fail; with three or more errors focus a summary whose links repeat the inline messages word for word, and prefix the page title with "Error: "; WCAG 3.3.1 (A) requires the field in error to be identified and described in text
  why: Users land where the fix is needed, and screen readers announce the problem together with the field.
  check: Submit an invalid form: focus moves to the first bad field, or to the summary with three or more errors; each bad field has aria-invalid; and the inline messages do not move the submit button.
- **A11-57** `must` `std` Give every animation a reduced-motion variant that removes movement and keeps short opacity and colour changes.
  values: WCAG 2.3.3 is Level AAA: motion animation triggered by interaction can be disabled. Colour and opacity changes are not motion animation. .panel { transition: opacity 150ms ease-out } @media (prefers-reduced-motion: no-preference) { .panel { transition-property: opacity, translate, scale } }
  why: Large movement can trigger vestibular symptoms, while a fade still tells the user that something changed.
  check: Emulate prefers-reduced-motion: reduce and open every overlay, menu and page: nothing slides, scales or parallaxes, and state changes stay visible. Judge by travel distance: the same 300px slide played in 100ms still fails.
  unless: The motion is essential to the function or the information, or it directly tracks the user's gesture.
- **A11-38** `must` `std` Give text at least 4.5:1 contrast against its background, and large text at least 3:1.
  values: WCAG 1.4.3 (AA): 4.5:1 and 3:1. 1.4.6 (AAA): 7:1 and 4.5:1. Muted, secondary, caption and footnote text are held to the same ratio. Never round a measured ratio up: 4.47:1 fails 4.5:1.
  why: People with low vision often have difficulty reading text that does not contrast with its background, and good contrast keeps text readable in sunlight and glare.
  check: Run an automated contrast audit, then measure the lightest grey text token against each surface it appears on.
  unless: Text in an inactive control, pure decoration, invisible text, text inside a picture with significant other visual content, or a logo.
- **PRF-38** `must` `consensus` Name the exact properties in every transition; never use transition: all.
  values: transition: transform 150ms ease-out, background-color 150ms ease-out. Tailwind: transition-[scale,background-color] or transition-transform, never transition-all.
  why: transition: all animates layout and paint properties by accident and hides which change is intended.
  check: grep -E 'transition(-property)?:\s*all|transition-all' returns nothing.
- **PRF-45** `must` `std` Batch all layout reads before all style writes.
  values: Reads that force layout when styles changed earlier in the same frame: offsetHeight, offsetWidth, getBoundingClientRect(), scrollTop, getComputedStyle(). Read first, then write in requestAnimationFrame; observe size with ResizeObserver.
  why: A read after a write forces a synchronous layout, and doing it in a loop multiplies the cost.
  check: The performance trace shows no "Forced reflow" warnings; grep for layout reads inside loops that also set styles.
- **WRI-01** `must` `std` Use one word for each object and action everywhere, from button to confirmation to toast.
  values: Keep a glossary: concept, its one label, the reason. Give each repeated fact (a price, an opening time) one value and one wording. Repeated buttons with the same function, such as three that open signup, best share one wording. In prose, repeat the right noun; never rotate agent, assistant and tool for one thing. WCAG 3.2.4 (AA): components with the same function are identified consistently across pages.
  why: Two words for one thing make users think there are two things.
  check: Search string files for synonym pairs (project/workspace, delete/remove, archive/move to storage); each concept returns one term.
- **WRI-43** `must` `std` Never invent proof: customers, logos, testimonials, ratings, awards, statistics, prices or capabilities.
  values: Real proof only: quotes verbatim with name and role, figures with their source, logos of customers who agreed. With no real testimonial, show none. US law since 2024: the FTC rule bans fake reviews and testimonials, AI-generated ones included, undisclosed insider reviews and bought fake followers.
  why: Fabricated proof is deception, and it destroys trust when noticed.
  check: Trace every number, quote and logo on the page to the brief or a cited source.
- **UXF-36** `must` `research` Give every screen and state a next step or a way out.
  why: A dead end forces users to guess, reload or leave.
  check: Walk each route and each empty, error and success state. Each must contain at least one link or button that moves forward or back.
- **UXF-29** `must` `research` Mark the current location in navigation on every screen.
  values: aria-current="page" on the link to the page itself, or aria-current="true" on the link to its section when the page has no link of its own, plus a visible active style that does not rely on colour alone
  why: Users need to know where they are before deciding where to go next.
  check: On each route that the main navigation lists or groups under a section, query [aria-current] in it and expect exactly one match, visibly distinct.
- **SYS-02** `must` `consensus` Write no colour literals and no raw palette steps in component code.
  values: Banned in components: #hex, rgb(), hsl(), oklch(), and framework palette classes such as text-gray-600 or bg-black
  why: Literals bypass the decision layer and do not survive a theme change, rebrand or contrast fix.
  check: rg -n '#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(|oklch\(' src/components; rg for palette utilities; both return nothing outside the token file.
  unless: Values that come from data, such as a chart series colour, with a marked reason (SYS-13).
- **SYS-03** `must` `consensus` Name semantic tokens by role, never by value or appearance.
  values: --color-text-secondary, --color-bg-surface, --text-metadata; avoid --gray-dark, --text-14, blue-button
  why: A role name tells the reader where the token may be used and stays true when its value changes.
  check: List semantic token names; flag any that contain a hue, a shade word or a raw value, such as the 14 in --text-14. An ordinal, as in $layer-01, is fine.
  unless: Primitive tokens, which are named by hue and step.
- **VIS-39** `must` `consensus` Start bar lengths at zero and put peer bars on one scale.
  values: Bars at most 24px thick with 2 to 4px gaps. Derive the value domain from the data plus every reference line, with headroom. Label any truncated axis on the chart, for example "axis starts at 94%".
  why: Length encodes the value, so a cropped axis exaggerates small differences.
  check: Inspect every bar chart: the bars start at 0 on the value axis.
  unless: A clearly marked range view answers the question better; then use dots or lines, not bars.
- **VIS-05** `must` `std` Build a visual concept from the page's working parts: real links, live text and a real button, never a painted poster.
  values: Keep generated background images free of lettering and set all copy in HTML over them. Draw technical overlays on an image in HTML and CSS, using only supplied values.
  why: A painted link or button cannot be clicked, and people who need another text size, colour or font cannot adjust text inside a picture.
  check: Disable images and canvas: navigation, headline, body copy and primary action must still be present and focusable.
  unless: Logotypes, and text inside a picture with significant other visual content such as a screenshot or diagram; WCAG 1.4.5 (AA) exempts both.
- **PRO-45** `must` `consensus` Give every finding a location, what is observed, the harm to the user, and one concrete fix.
  values: Location: file:line for code, or route + viewport + state + selector for a render. One table sorted by severity with columns Severity, Location, Before, After, Why. For a bug add reproduction steps and expected versus actual. Phrase the finding from what a user sees, on which surface and how often; file and fix size follow. Add a done-when condition to each fix.
  why: A finding without location or fix cannot be acted on and cannot be verified afterwards.
  check: Every row has a file:line or selector and a fix that names a value, token or element.
- **PRO-46** `must` `research` Rank findings on one severity scale defined by user impact, then by reach.
  values: P0 blocks a task or loses data. P1 causes significant difficulty or fails WCAG AA; fix before release. P2 is an annoyance with a workaround, or a repeated inconsistency. P3 is polish. Tie-break: if a user would contact support, rate it at least P1. A token or shared-component cause outranks the same symptom in one leaf. Maps to NN/g severity: P0 is 4 (catastrophe), P1 is 3 (major), P2 is 2 (minor), P3 is 1 (cosmetic); 0 means no problem. NN/g rates on frequency, impact and persistence.
  why: A shared scale lets findings from different domains be compared and decides what ships.
  check: Every finding carries exactly one of P0 to P3.
