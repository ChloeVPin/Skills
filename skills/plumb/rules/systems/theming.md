# Design systems: Theming
A theme is a remapping of semantic tokens, applied before paint and checked in every mode.

- **SYS-18** `must` `consensus` Implement themes by redefining semantic custom properties, with no theme-specific code inside components.
  values: :root { --color-bg-page: ... } [data-theme="dark"] { --color-bg-page: ... }; alternative with one declaration per token: --surface: light-dark(#fff, #0a0a0a), with color-scheme set by the theme attribute; light-dark() needs color-scheme: light dark and is Baseline since May 2024
  why: Switching a theme should never require editing a component.
  check: Grep components for theme conditionals and dark: variants on palette colours; expect none.
- **SYS-19** `should` `consensus` Follow the system colour scheme by default and let an explicit choice override it in both directions.
  values: @media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { ... } } [data-theme="dark"] { ... }; switcher options: System, Light, Dark, with System the default and stored as the absence of the attribute
  why: Users expect the page to match their system, and some need to force the other mode.
  check: Set the OS to dark, then force light with the attribute; every token must resolve to its light value.
  unless: A visible switcher is optional on document-like pages; the override hook is still required.
- **SYS-20** `should` `consensus` Apply the stored theme before first paint.
  values: A small inline script in the head that sets data-theme from storage, or a library that does so; the script is inline, with no defer, async or type="module", and sits before any stylesheet
  why: Setting the theme after hydration flashes the wrong colours on every load.
  check: Reload with a stored dark preference on a throttled connection; no light frame may show.
- **SYS-21** `should` `consensus` Set color-scheme on the root and a theme-color meta tag for each scheme.
  values: <meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0a0a0a">; html { color-scheme: light dark }; theme-color matches the top of the page, never the brand colour; keep an edge-touching sticky header opaque
  why: Native controls, scrollbars and browser chrome follow these, so one value leaves a mismatched bar in the other mode.
  check: In dark mode inspect a native select, the scrollbar and the mobile status bar; all must be dark.
  unless: theme-color is not Baseline; browsers that ignore it lose nothing.
- **SYS-22** `must` `consensus` Define every semantic token in every theme, and test that with an automated check.
  values: Test: same key set per theme; status tokens alias the right scale; foreground and background pairs meet the contrast floor
  why: A token missing from one theme takes the base theme's value, or none at all, and can produce unreadable pairs.
  check: Run the token test; also confirm some selector or script actually applies the dark values.
- **SYS-23** `must` `std` Hold every theme and style to one accessibility floor: 4.5:1 text contrast, keyboard operation, visible focus, reduced motion.
  values: WCAG 2.2 AA: 4.5:1 body text, 3:1 large text (18pt, or 14pt bold) and whatever visual detail is needed to identify a control or its state; disabled controls are exempt; honouring reduced motion is our floor and goes beyond AA
  why: A visual direction never exempts a product from the baseline that makes it usable.
  check: Run contrast checks on rendered pairs in each theme and Tab through one screen per theme.
- **SYS-24** `should` `practice` Gate newer platform features so the page completes its core task without them.
  values: @supports (anchor-name: --a) { ... }; ship widely available features plainly, new ones behind @supports
  why: Enhancement should add fidelity, and a missing feature must never remove access.
  check: Disable the feature or test in the oldest supported browser; the main flow must still work.
- **SYS-80** `should` `practice` Disable transitions for one frame while the theme switches.
  values: add *,*::before,*::after{transition:none!important}; switch the theme; read getComputedStyle(document.body).opacity; remove the rule in requestAnimationFrame
  why: Otherwise each element fades at its own duration and the switch looks like a slow, uneven wipe.
  check: Record a theme switch and step through frames. All colours change in the same frame.
- **SYS-81** `should` `std` Write theme selectors so a dark component still resolves dark inside a light page.
  values: order the dark rule after the light one at equal specificity, or key on the component's own theme attribute; with light-dark() tokens set color-scheme: dark on the component
  why: A light rule keyed on :not([data-theme="dark"]) keeps matching the descendants of a nested dark region.
  check: Nest a data-theme="dark" block in a light page and the reverse. Tokens in each resolve to the nearest attribute.
- **SYS-119** `should` `std` Add a color-scheme meta tag in the head before any stylesheet.
  values: <meta name="color-scheme" content="light dark">
  why: It tells the browser the supported schemes before CSS loads, which helps prevent a flash of the wrong canvas colour.
  check: View source: the meta tag precedes every link and style element.
- **SYS-120** `should` `research` Model brand theme and colour mode as separate axes that combine.
  values: Axes: theme (brand), mode (light, dark, high contrast); Atlassian also treats density and reduced motion as themes
  why: Brand variation and light or dark are independent decisions, and merging them multiplies token sets.
  check: List the token file's variation axes; no value set is named for a brand and a mode at once.
