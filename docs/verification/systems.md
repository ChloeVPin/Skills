# Systems: verification log

124 rules (109 checked, 15 added). Basis at the time: standard 26, research 2, consensus 40, practice 49, opinion 7.
Sources fetched in this pass: Design Tokens Format Module (designtokens.org editor's draft, latest published 2025.10) and the W3C Design Tokens Community Group page; Material Web theming (m3.material.io needs JavaScript and returned no content); Adobe Spectrum design tokens; IBM Carbon colour tokens and themes; Atlassian design tokens; USWDS design tokens and component lifecycle; GOV.UK contribution criteria, Button, GOV.UK Frontend versioning; Figma help (variables overview, manage variables, component properties, Dev Mode) and Code Connect docs; MDN (light-dark(), @property, @layer, custom properties, color-scheme, theme-color, @supports, id, ElementInternals, web manifest); WCAG 2.2 Understanding 1.4.3 and 1.4.11; semver.org; Tailwind class detection; React state structure; Nathan Curtis, Naming Tokens; Brad Frost, Atomic Design ch. 2; DESIGN.md spec and README (google-labs-code, alpha); agents.md; ogp.me; Google structured data guidelines.

Status of the token format, as verified: Design Tokens Specification 2025.10 is the first stable version (announced 28 October 2025), published as Community Group final reports (Format, Color, Resolver). It is not a W3C Standard and not on the Standards Track.

## (a) Corrections

| Rule | Old | New | Source |
|---|---|---|---|
| SYS-53 | Keys name, description, colors, typography, rounded, spacing, components; eight sections; "optional Themes section"; "never rename a heading" | Adds version, motion, omitted; ten sections incl. Motion and Voice & Content, "Elevation & Depth", "Do's and Don'ts"; headings may use the spec's aliases; Themes section removed (not in spec); format flagged alpha | https://raw.githubusercontent.com/google-labs-code/design.md/main/docs/spec.md |
| SYS-100 | "shadows, motion and focus rings go in prose"; token names match ^[a-zA-Z0-9][a-zA-Z0-9-]*$ | motion is its own token group; regex removed (spec gives none); flat/nested collision rule added; "primitives never reference each other" marked as our own rule | same |
| SYS-101 | "linter accepts hex sRGB and warns on OKLCH, HSL and P3"; targets "Tailwind v4 CSS, Tailwind v3 JSON or DTCG" | any CSS colour format accepted, hex recommended; exact formats css-tailwind, json-tailwind, dtcg; broken-ref is the only error-level rule | https://cdn.jsdelivr.net/gh/google-labs-code/design.md@main/README.md |
| SYS-107 | "one JSON-LD block per page where possible" | several items per page are fine, nested or linked by @id; JSON-LD is the recommended format | https://developers.google.com/search/docs/appearance/structured-data/sd-policies |
| SYS-84 | hidden native input only | hidden input or form-associated custom element (ElementInternals, Baseline March 2023) | https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals |
| SYS-21 | theme-color presented as dependable | noted as limited availability (not Baseline); color-scheme Baseline since Jan 2022 | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/theme-color |
| SYS-23 | "WCAG 2.2 AA" label read as covering reduced motion | large text defined (18pt / 14pt bold), disabled exempt, reduced motion marked as house floor beyond AA | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| SYS-12, SYS-18, SYS-81, SYS-108 | n/a | Values extended: format version and file extension; light-dark() needs color-scheme (Baseline May 2024); color-scheme: dark on a nested component; manifest crossorigin=use-credentials | MDN, designtokens.org |
| SYS-82, 83, 102, 103, 109 | should | consider, basis opinion (zero credible voices, no primary source) | count of vetted voices |

## (b) Not verified

- SYS-108: the iOS claims (ignores manifest background_color, orientation, theme_color, maskable icons) were not confirmed; MDN's compatibility table did not come through. Only the credentials point is sourced.
- SYS-106: Open Graph says "image URL" without requiring an absolute URL; the requirement comes from crawler behaviour and stays practice.
- SYS-94: Figma's help page does not document the Property=Value naming string; it confirms booleans and instance swap as ways to cut variants.
- Material Design 3 token tiers: m3.material.io could not be read; the three tiers were confirmed from material-web.dev only (reference, system, component; component tokens carry no "comp" prefix in CSS).
- Shopify Polaris token pages now redirect to shopify.dev and were not read; Carbon contribution page failed to load.
- SYS-15, SYS-20, SYS-40, SYS-41, SYS-71, SYS-74 numbers are practitioner values with no primary source.
- SYS-83 (value/defaultValue/onValueChange) and SYS-82 (data attributes) are common library conventions; no primary source was fetched, so they sit at opinion/consider.

## (c) Weakest rules

- SYS-05 (accent vs primary naming): one voice, pure naming taste.
- SYS-85 (is/has/show prefixes): one voice, house style; React and HTML use bare disabled.
- SYS-102, SYS-103, SYS-109: zero credible voices.
- SYS-71 and SYS-46 merge tolerances: precise numbers from one source.
- SYS-73: only the alias-cycle and deprecation parts are specified by the token format.
- SYS-88 is labelled standard on the strength of React's own documentation; it is framework guidance, not a web standard.
- SYS-53, SYS-100, SYS-101 depend on an alpha format that already changed once under the canon.

## Second pass, 8 December 2026

18 `std` rules whose own text names no standard were read sentence by sentence against their references: 7 supported, 11 partly supported, none unsupported. The `must` rules only partly supported are SYS-108, SYS-111, SYS-112, SYS-77, SYS-88. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **SYS-108**: iOS honours the manifest's `theme_color` from Safari 15 (MDN browser-compat-data). The rule said it was ignored.

### Level and basis

- SYS-88: `must` `std` to `should` `practice`, because the reference behind it is not a standard.
- SYS-115, SYS-121: `std` to `practice`, because the reference behind each is not a standard.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| SYS-43 | deprecate with replacement, migration path, dated removal | semver.org (200) + GOV.UK Frontend "staying up to date" (200); mild flag: semver is a de facto spec, not an RFC |
| SYS-105 | og:title, og:type, og:image, og:url required per page | ogp.me: "The four required properties for every page are: og:title, og:type, og:image, og:url" |
| SYS-121 | admit a new component only with evidence several teams need it | GOV.UK contribution criteria (200) + USWDS component lifecycle (200) |
| SYS-124 | og:image:alt on shareable pages | ogp.me: "If the page specifies an og:image it should specify og:image:alt." |
| SYS-21 | color-scheme Baseline since February 2022; theme-color limited | MDN color-scheme "Baseline Widely available" (3 February 2022 in web-features 3.49.0) |

### Notes

- SYS-73 and SYS-111 to SYS-114 keep `std` although the Design Tokens Format Module is a community group report, not a W3C Standard. Its text matches the rules.

## Fact check, 22 December 2026

- **SYS-10, SYS-12, SYS-73, SYS-110 to SYS-114**: the references pointed at a preview draft that says not to use it. They now point at the final report of 28 October 2025.

## Two-checker pass, 23 December 2026

- **SYS-03**: the check failed ordinals such as $layer-01. It still fails raw values.
- **SYS-13**: one author asks for the comment, so the rule is now `should` and `practice`. The line before is allowed too.
- **SYS-14**: a document may leave out primitives, so the two lists need not be equal.
- **SYS-23**: WCAG 1.4.11 covers what identifies a control or its state, not every boundary.
- **SYS-44**: an ignored file is not always a generated one.
- **SYS-67**: a stand-in contradicted "stop, never improvise".
- **SYS-78**: later copies break when the first is hidden. Removing the first does no harm to identical copies.
- **SYS-105**: a robots tag is optional, so the check no longer asks for one.
- **SYS-107**: hidden data can be true, and the cost is lost rich results. The check no longer fails ids, types and ISO dates.

References added: SYS-23, SYS-78, SYS-105.

## Third check, 23 December 2026

- **SYS-57**: the check now looks for every word the values list.

## Second round, 23 December 2026

- **SYS-42**: neither semver nor GOV.UK has the prefix or one line per component.
- **SYS-43**: the example and the check name a version, not a date.
- **SYS-84**: a hidden input is never validated, so required fields need another way.
- **SYS-123**: Figma has two more types, timing and easing.

References added: SYS-42, SYS-84.

## Second round, third check, 23 December 2026

- **SYS-42**: semver allows breaking changes before 1.0.0, and the check failed them.

## Third round, 23 December 2026

- **SYS-05**: Jakub Krehel says exactly this, so the basis is `practice`.
- **SYS-41**: "any diff" contradicted the tolerance in the values.
- **SYS-49**: with `--max-warnings=0` a rule at `warn` blocks from day one.
- **SYS-53**: the spec's heading is "Voice & Content Strategy".
- **SYS-61**: Claude Code now reads AGENTS.md without a CLAUDE.md.
- **SYS-64**: two voices, so the basis is `practice`. Snippets that are no component example may stay.
- **SYS-68**: SYS-53 and SYS-54 set another opening for the file.
- **SYS-75**: Tailwind v4 still loads a JavaScript config through `@config`.
- **SYS-76**: deleted and merged names cannot be reversed.
- **SYS-80**: the values did not say when the theme changes. Switched after the read, two transitions still ran.
- **SYS-85**: one vetted practitioner, so the basis is `practice`.
- **SYS-89**: error boundaries do not catch errors in event handlers, so the test must throw while rendering.
- **SYS-94**: a State=Default property has no prop to match.
- **SYS-100**: the format lets primitives reference each other, and exports leave components out.
- **SYS-101**: a valid file with a component failed the old check.
- **SYS-106**: ogp.me accepts http:// addresses, and "a blank card" had no source.
- **SYS-109**: only tailwind-merge keeps the last class, and shadcn's own Button failed the check.

References added: SYS-29, SYS-30, SYS-32, SYS-41, SYS-49, SYS-59, SYS-60, SYS-61, SYS-80, SYS-87, SYS-89, SYS-93, SYS-94, SYS-106.

## Fourth round, 23 December 2026

- **SYS-15**: 32px on touch needs the 44px hit area of A11-49, and the 18px icon had no source.
- **SYS-40**: the source asks for a note by a person, not a sign-off.
- **SYS-70**: Tailwind builds without a warning when a class loses its token, so the check has to look for the class.
- **SYS-71**: the tolerance had no scale. It is OKLab distance times 100.

## Owner's decision, 23 December 2026

- **SYS-71**: the limits for font size, line height, opacity and duration are gone. Only one unvetted source had them.

## Fifth round, 23 December 2026

- **SYS-17**: the old pattern found 2 of 7 faulty templates, the new one 5.
- **SYS-22**: a missing token can also have no value at all, and some pairs stay readable.
- **SYS-25**: the old pattern found one of four clickable elements.
- **SYS-27**: 95% and 10% come from one voice.
