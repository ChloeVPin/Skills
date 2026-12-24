# Design systems: Token structure
Tokens are the contract between design and code, so their layers, names and source must be unambiguous.

- **SYS-01** `must` `consensus` Split tokens into primitives and semantic tokens, and let components read semantic tokens only.
  values: --blue-600: #2563eb; --color-accent-solid: var(--blue-600); optional third layer for documented exceptions: --button-danger-bg; mode axes a semantic token may vary on: appearance, contrast, density, brand; start with zero component tokens; primitives are never the default choice
  why: The semantic layer is the one place a theme, rebrand or contrast fix can repoint values without touching components.
  check: Grep component files for primitive names (var(--blue-600), bg-blue-600); zero hits expected.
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
- **SYS-04** `should` `consensus` Follow one naming grammar and one word per concept across all tokens and props.
  values: --color-{bg|text|border}-{variant}-{state}; pick one of danger, destructive or error; kebab-case CSS, PascalCase components, camelCase props; category, role, variant, then state; design variables slash-separated: color/bg/primary, spacing/md
  why: After seeing one token a reader should be able to guess the next, and synonyms get copied at random.
  check: rg -n -e danger -e destructive -e error over UI directories; more than one form for the same intent fails.
- **SYS-05** `should` `practice` In a new system, name the brand colour accent and keep primary for rank within a group.
  values: --color-accent-solid, --color-accent-text; --color-text-primary
  why: With both --color-primary and --color-text-primary in play, every use of primary becomes ambiguous.
  check: Grep token names for primary and confirm it means one thing.
  unless: A codebase that already uses primary for the brand colour consistently; keep it and avoid primary as a rank word.
- **SYS-06** `must` `consensus` Choose a token by its documented role, never because its value happens to match.
  values: Caption text takes the secondary text token even if the border token has the same grey
  why: Two tokens can share a value today and split apart at the next theme or rebrand.
  check: Review each token reference against the token's usage note; a border token on text fails.
- **SYS-07** `must` `consensus` When no token fits a role, report the gap and propose a token; never borrow another role's token.
  values: Gap note: role needed, nearest existing token, proposed name and value
  why: A borrowed token breaks at the next theme change, and a token added in silence fragments the system.
  check: Check that every token added in a change is listed in the change description with its reason.
- **SYS-08** `should` `consensus` Define the full role inventory before building components.
  values: Surfaces: page, surface, raised, sunken, overlay. Text: primary, secondary, disabled, inverse, on-accent. Borders: subtle, default, strong, focus. Accent: subtle, border, solid, solid-hover, text. Status: success, warning, error, info.
  why: A palette that grows on demand takes the shape of whichever screen was built first.
  check: Compare the token file against this list; each missing role is a gap to decide.
- **SYS-09** `should` `practice` Pair every fill token with a foreground token, and use solid colours under text.
  values: card / card-foreground; accent-solid / on-accent; destructive / on-destructive
  why: A paired foreground gives each surface a tested text colour, and alpha fills cannot be contrast-checked against a fixed value.
  check: For each surface token find its foreground partner and compute contrast in every theme; 4.5:1 minimum for body text.
- **SYS-10** `should` `consensus` Tokenise every visual category: colour, spacing, type, radius, border, shadow, motion, z-index and breakpoints.
  values: Radius sm/md/lg/full; shadow sm/md/lg; z-index 0, 10, 20, 40, 100, 1000; durations 50, 150, 250, 400, 600ms; max-widths for reading, wide and page
  why: Any category left without tokens fills up with hard-coded values.
  check: Grep components for raw border-radius, box-shadow, z-index, font-size and transition values.
  unless: Do not tokenise 0, 100%, auto, currentColor, one-off layout values, content-driven values, third-party internals, logo art or arithmetic between tokens.
- **SYS-11** `should` `consensus` Keep one motion scale, and merge near-identical easing curves and durations into it.
  values: A few named easings and a short duration ramp; reuse the existing tokens before adding any; name presets by job, each with duration, easing, properties and a reduced-motion form: instant (press), micro (hover), enter, exit, overlay, sheet, collapse, loader, follow (drag)
  why: Several almost-matching curves give the product an inconsistent feel and signal that nobody chose.
  check: rg -n 'cubic-bezier|transition|duration' and list distinct values; near-duplicates collapse to one token.
- **SYS-12** `must` `consensus` Keep exactly one token source and generate every other format from it.
  values: One of: a tokens CSS file, or a Design Tokens format JSON file ($value, $type; .tokens or .tokens.json; format version 2025.10); export design variables with aliases kept
  why: Two hand-edited sources drift, and the stale one is often the easier to find.
  check: Search the repository for a second definition of any token; generated files carry a header naming their source.
- **SYS-13** `should` `practice` Allow an off-system value only with a comment on the same or previous line that states the reason.
  values: A fixed marker the team can grep, such as /* ds-exception: reason */; a value that recurs signals a missing scale step
  why: A silent literal becomes a precedent that the next author or agent copies.
  check: Search added lines for arbitrary values, hex, inline styles and !important; each needs the marker and a reason of real length.
- **SYS-14** `must` `consensus` Document only tokens that exist in the implementation, and add no empty or invented roles.
  values: a project with no implementation gets a seed file that commits the direction and marks unresolved values as to be resolved, with no components section
  why: A documented token that does not exist gets used and fails without warning.
  check: Diff the token names in the design document against the token source; every documented name must exist there.
- **SYS-15** `should` `consensus` Define control sizes as one fixed set that ties height, padding, font size and icon size together.
  values: Touch or mixed input: 32, 40, 48px with a 44px hit area (A11-49). Pointer-only dense tools: 28, 32, 40px. Example default: 40px high, 16px padding, 14px text.
  why: Shared heights let buttons, inputs and selects sit in one row and align.
  check: Place a button, input and select of the same size in a row; computed heights must be equal.
- **SYS-16** `must` `consensus` Treat an unintended difference between elements of the same type as a bug.
  values: Per product: one radius scale, one primary and secondary button pair, one card recipe, one link style, one hairline
  why: Readers take any deviation within a set as a difference in kind.
  check: List distinct computed radius, height and border values per component type across the app; more than the scale allows fails.
- **SYS-17** `must` `std` Write utility class names as complete strings, never assembled at runtime.
  values: A lookup map from variant to full class string
  why: The compiler only emits classes it can find whole, and assembled names are invisible to search and lint.
  check: rg -n '`[a-z]+-\$\{' and string concatenation ending in a hyphen inside class attributes.
  unless: Codebases that use no utility-class compiler.
- **SYS-70** `should` `practice` Before deleting tokens, compute the live set transitively, counting class use, var() references and references inside other live tokens.
  values: scan .ts, .tsx, .css and .mdx; iterate until the live set stops growing; report the honest reduction and never shrink the count by inlining tokens as arbitrary values
  why: A token used only inside another token's value looks dead when only component files are searched, and deleting it breaks the tokens that read it.
  check: After deletion, grep for var(--name) and the utility classes of each removed token, and build. Expect zero unresolved references.
- **SYS-71** `should` `practice` Merge two tokens only when their purpose matches and their values agree in every theme.
  values: tolerances: colour difference 2 (OKLab distance times 100), spacing, size and radius 2px, font size 1px, line-height 0.05, opacity 0.02, duration 30ms; none for border width, font weight, family or easing; never merge a token that is transparent in one mode, or an always-dark surface with a theme-flipping one
  why: Two greys that match in light mode can diverge in dark, and equal values with different jobs drift apart later.
  check: For each merged pair, print both values per theme and confirm every difference sits inside the tolerance.
- **SYS-72** `should` `practice` Give each role one token name that resolves per theme; never create -light and -dark pairs or per-element dark overrides.
  values: --color-bg-surface redefined under [data-theme="dark"]
  why: Paired names push the theme decision into every component, so each call site can get it wrong.
  check: Grep token names for -light or -dark suffixes and component files for dark: utilities. Expect none.
  unless: A surface that stays dark in both themes gets its own role name, such as inverse.
- **SYS-73** `should` `std` Lint the token file for raw values in the semantic layer, unresolved or cyclic aliases, duplicates and missing modes.
  values: every deprecated token names its replacement; confirm the token bound in the design file is the one the code consumes
  why: A broken alias fails silently as an invalid custom property, and the fallback colour ships unnoticed.
  check: Resolve every alias to a literal in CI and fail on a cycle, a dangling reference or a missing mode.
- **SYS-74** `should` `practice` Offer density as named steps in which height, text, icon, padding and gap change together, set per region.
  values: default 36px: text 13, icon 16, padding 12, gap 8; compact 28px: text 12, icon 14, padding 10, gap 4; set through context or a data attribute on the region; controls and list rows share one height
  why: Shrinking one dimension alone leaves cramped text in tall rows or loose icons in tight ones.
  check: Toggle density on a region and confirm control height, font size, icon size and gap all change to the paired values.
- **SYS-75** `should` `practice` Identify the project's token home from its files before writing styles, and never treat framework defaults as the team's tokens.
  values: @theme block: Tailwind v4 with tokens in CSS; tailwind.config theme: v3, or v4 that loads it with @config; else :root custom properties, CSS Modules, Sass variables or a CSS-in-JS theme object. When several coexist, state which one new code uses. A :root block counts only if something reads it. Decide the icon library from imports, not the dependency list.
  why: Code written against the wrong styling system adds a second source of values.
  check: Name the token file and one component that reads it before the first edit.
- **SYS-76** `should` `practice` Apply token renames from a rename map through one script over stylesheets and code together.
  values: rows: old name, then new name or DELETE; rerun from a clean tree; before choosing a target name, check no other token category already uses it
  why: A hand rename misses call sites, and a map can be reviewed and rerun.
  check: Run the script twice. The second run produces no diff, and grep finds no old name.
- **SYS-77** `must` `std` When the system is scoped under a class, mount portals for overlays inside that scope.
  values: a container element inside the scoped root, passed to the overlay library's portal provider
  why: A dialog portalled to the body sits outside the scope and loses every token.
  check: Open a dialog, menu and tooltip and inspect their computed custom properties. Each resolves the system tokens.
  unless: Systems whose tokens are defined on :root.
- **SYS-78** `must` `std` Give every inline SVG instance unique ids for its gradients, clip paths, masks and filters.
  values: a per-instance prefix, for example from useId()
  why: Duplicate ids make later copies reference the first definition, so they break when it is hidden.
  check: Render the same icon twice and group document.querySelectorAll("[id]") by id. Expect no duplicates.
- **SYS-79** `should` `practice` Give each concept exactly one icon, keep stroke and size values in variables, and build all icon outputs with one command.
  values: a concepts table with search tags; exported SVGs plus a manifest are the contract; components, sprite and catalogue come from one build; one component per distinct artwork, with no name prop that switches artwork
  why: Two icons for one concept, or hand-tuned strokes, make the set read as several sets.
  check: Search the manifest for duplicate concepts and the SVG sources for stroke-width values that differ from the variable.
- **SYS-110** `should` `std` Write interchange token files in the Design Tokens format 2025.10, with $value on every token and $type set or inherited.
  values: { "color": { "$type": "color", "brand": { "$value": ... } } }; file .tokens or .tokens.json; media type application/design-tokens+json; status: Community Group final report, first stable version October 2025, not a W3C Standard
  why: The format is the vendor-neutral contract tools read, and a tool must never guess a type from the value.
  check: Parse the file; every object with $value resolves to a $type from itself, a parent group or its alias target.
- **SYS-111** `must` `std` Keep $, braces and full stops out of token and group names in token files.
  values: No name starts with $; no name contains {, } or .; names are case-sensitive, so avoid names that differ only by case
  why: The format reserves a leading $ for its own properties and uses braces and dots in alias paths.
  check: Lint keys against /^\$|[{}.]/; expect zero matches outside spec properties.
- **SYS-112** `must` `std` Express aliases as {group.token} references, and fail the build on a circular or unresolved reference.
  values: "$value": "{color.blue.600}"; chained aliases are allowed; JSON Pointer $ref addresses a single property; tools must support both forms
  why: The format defines circular references as errors, and a reference keeps the link that a copied value loses.
  check: Resolve every reference in CI; exit non-zero on a cycle or a missing target.
- **SYS-113** `should` `std` Write dimension and duration token values as an object with a number and a unit.
  values: dimension: { "value": 16, "unit": "px" }, units px or rem, unit required even for 0; duration: units ms or s; cubicBezier: four numbers with x values in 0 to 1; fontWeight: 1 to 1000 or a named alias
  why: The format defines both as objects, so a unit string such as "16px" does not validate.
  check: Validate each dimension and duration $value for a numeric value and an allowed unit.
- **SYS-114** `should` `std` Mark retired tokens with $deprecated and keep tool-specific data under $extensions.
  values: "$deprecated": "Use color.text.secondary" (true, false or a reason string); $extensions keys in reverse-domain form, such as com.example.tool
  why: Both are defined properties, so any conforming tool can warn on a deprecated token and must preserve extension data.
  check: Grep the token file for deprecation notes held in $description or in comments; expect none.
- **SYS-115** `should` `practice` Use a component token only inside the component it is named for.
  values: A tooltip's max-width token styles the tooltip only; shared needs get a semantic token
  why: Carbon and Spectrum both scope component tokens to one component, so reuse elsewhere breaks when that component changes.
  check: Grep each component token name; every hit sits in its own component's files.
- **SYS-116** `consider` `std` Register a custom property with @property when it needs a type, a guaranteed initial value or interpolation.
  values: @property --progress { syntax: "<percentage>"; inherits: false; initial-value: 0% }; syntax and inherits are required; initial-value is required unless syntax is "*" and must be computationally independent (10px is valid, 3em is not); Baseline since July 2024
  why: A registered property has a declared syntax, and its initial value applies when an assigned value is invalid.
  check: Remove a descriptor in dev tools: the whole rule is ignored, so test that the fallback styling still reads.
- **SYS-117** `should` `std` Give var() a fallback wherever the token may be undefined, because an invalid substitution does not fall back to the earlier declaration.
  values: color: var(--color-text-primary, CanvasText); custom properties inherit and their names are case-sensitive
  why: A declaration that is invalid at computed-value time resolves to the inherited or initial value, so the previous rule is lost.
  check: Set a colour token to 16px in dev tools; the text turns to the inherited or initial colour, not the earlier rule's.
- **SYS-118** `consider` `std` Ship system styles inside named cascade layers and declare the layer order once.
  values: @layer reset, tokens, components, utilities; !important reverses the order, so avoid it inside layers; Baseline since March 2022
  why: Later layers beat earlier ones regardless of specificity, and unlayered product styles beat every layer, so overrides need no specificity fights.
  check: Search the system stylesheet for one @layer order statement and for rules outside any layer; expect none outside.
