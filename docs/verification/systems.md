# Systems: verification log

124 rules (109 checked, 15 added). Basis: standard 26, research 2, consensus 40, practice 49, opinion 7.
Sources fetched this session: Design Tokens Format Module (designtokens.org editor's draft, latest published 2025.10) and the W3C Design Tokens Community Group page; Material Web theming (m3.material.io needs JavaScript and returned no content); Adobe Spectrum design tokens; IBM Carbon colour tokens and themes; Atlassian design tokens; USWDS design tokens and component lifecycle; GOV.UK contribution criteria, Button, GOV.UK Frontend versioning; Figma help (variables overview, manage variables, component properties, Dev Mode) and Code Connect docs; MDN (light-dark(), @property, @layer, custom properties, color-scheme, theme-color, @supports, id, ElementInternals, web manifest); WCAG 2.2 Understanding 1.4.3 and 1.4.11; semver.org; Tailwind class detection; React state structure; Nathan Curtis, Naming Tokens; Brad Frost, Atomic Design ch. 2; DESIGN.md spec and README (google-labs-code, alpha); agents.md; ogp.me; Google structured data guidelines.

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
| SYS-82, 83, 102, 103, 109 | should | consider, basis opinion (credible_voices = 0, no primary source) | backing_systems.json |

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
