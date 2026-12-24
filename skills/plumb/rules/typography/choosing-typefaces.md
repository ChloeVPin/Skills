# Typography: Choosing typefaces
Pick few faces, give each a job, and match the choice to the kind of surface.

- **TYP-55** `should` `consensus` Use one type family, or two that clearly differ and have fixed jobs; never three.
  why: Size and weight carry hierarchy, so extra families add load time and noise.
  check: Count distinct font-family values in computed styles, excluding monospace used for code. No headline mixes two families, and labels or numbers add no third face.
  unless: A wordmark in the nav and footer may use its own face.
- **TYP-56** `should` `consensus` In product UI, use the product's existing face or the system font stack.
  values: font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif
  why: System and workhorse faces load instantly, carry tuned metrics and keep dense screens scannable.
  check: grep font-family declarations: every family must be the product's existing face or the system stack (system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif). A diff of a polish pass shows no family swap; a specified brand face is exempt.
  unless: A brand face is already specified; never swap the family during a polish pass.
- **TYP-57** `should` `opinion` On brand and marketing surfaces, choose the typeface for this project and justify any generator-default face.
  values: Needs a stated reason: Inter, Roboto, Open Sans, Lato, Montserrat, Poppins, Space Grotesk, Plus Jakarta Sans, DM Sans, Outfit, Playfair Display, Fraunces, Instrument Sans Further faces that need a stated reason: Instrument Serif, Source Sans, Nunito, Raleway, Work Sans, Merriweather, Lora. Method: shortlist two or three faces and set the real headline in each before choosing.
  why: Type carries most of a page's character, so a default face yields a default page.
  check: Read the font-family of h1; if it is on the list, the design notes must say why.
- **TYP-58** `should` `consensus` Use monospace only for literal values: code, commands, paths, IDs and keyboard shortcuts.
  values: Body text and headings never default to mono. Numbers take tabular figures in the text face.
  why: Monospace tells the reader a value is literal and can be copied; used everywhere it means nothing.
  check: List elements with a monospace family; each should hold code, a command, a path, an ID or a shortcut, or aligned numbers where the text face has no tabular figures (TYP-45).
  unless: Mono is the declared material of the whole design.
- **TYP-59** `should` `practice` Restrict display and script faces to large headlines, and set body text in a text face.
  values: Where a family ships Display and Text cuts, use Display at large sizes and Text at small ones Condensed all-caps faces, fat faces, scripts and pixel fonts: headlines only. No display face on labels, buttons or data.
  why: Display faces are drawn for large sizes and lose legibility at text sizes.
  check: List each font and the sizes and roles it renders at. Display cuts, scripts, condensed all-caps, fat and pixel faces appear only on large headlines; body text uses the text face. Where a family ships Display and Text cuts, Display is used at large sizes and Text at small ones. No display face on labels, buttons or data.
- **TYP-91** `consider` `practice` When matching type from a screenshot, measure cap height and compare candidate faces at that size.
  values: font-size is about cap height / 0.7 after dividing by the capture scale; line-height is the baseline-to-baseline distance
  why: Naming a font by resemblance is a guess; measured cap height, width and weight can be checked.
  check: Overlay the candidate render on the crop with the same words; stems and widths align.
