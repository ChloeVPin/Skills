# Where the sources disagree

Each entry: the rule, then the positions and the one this pack uses, including corrections made against primary sources.

## Typography
- **TYP-02** Generate sizes from one ratio and keep adjacent roles visibly apart.
  pbakaus/impeccable wants 1.125 to 1.2 in product UI; Leonxlnx/taste-skill wants 1.3 or more on desktop; Dammyjay93, Owl-Listener and nextlevelbuilder center on 1.25. We default to 1.25 and tie the ratio to density, since every source agrees dense UI needs tighter steps. filipwojda/regards-skill skips the ladder on brand pages and uses two or three far-apart sizes (14, 18, 64, 144). We keep the ratio for product UI and cover the brand-page jump in TYP-70. Corrected against Apple HIG and Material Design 3: was level must. Neither platform ramp follows one ratio, so a single ratio is a strong default, not a requirement.
- **TYP-04** Separate levels with weight and text color before reaching for a bigger size.
  Leonxlnx/taste-skill carries headlines with size at weight 400 to 500; emilkowalski, Dammyjay93 and 0xdesign lead with weight. We lead with weight inside product UI, where space is scarce, and let size lead on display headlines (TYP-07).
- **TYP-05** Use at most two font weights per view in product UI, three on a page with display type.
  Owl-Listener and ibelick cap at two weights per screen; pbakaus allows two or three; nextlevelbuilder and an Owl-Listener token set list up to four (400 to 700). We cap at two per product view and treat the longer list as the palette to pick from. nutlope/hallmark allows three weights and wants them far apart (300 with 800, or 400 with 700), calling 400 with 500 too weak to read as a change; mickadesign uses 400, 550 and 700. We keep the two-weight cap and accept 400 with 600 as the default pair.
- **TYP-07** Set UI headings at weight 500 to 600 and large display headings at 400 to 600.
  nextlevelbuilder and 0xdesign set headings at 600 to 700; Leonxlnx/taste-skill bans 700 and 800; ibelick suggests 450; raunofreiberg gives 500 to 600. We take the 500 to 600 middle and allow lighter display weights, which three sources prefer. zeke/swiss-design-skill sets display and h1 at weight 300 and bans bold outright; filipwojda says a regular weight at a large size is normal. Both fit the 400 to 600 display range except the 300 cut, which TYP-31 allows at 28px and above.
- **TYP-10** Use fixed rem sizes inside product UI, and reserve clamp() for display headings on marketing pages.
  raunofreiberg, ibelick, MengTo and emilkowalski scale display type with clamp(); pbakaus/impeccable bans fluid type in app shells. Both hold: fluid for marketing display, fixed for dense UI. filipwojda/regards-skill and bencium also make body text fluid (clamp(16px, 2.5vw, 20px)). We keep body fixed in product UI and accept a fluid body step on brand pages if both bounds are set in rem.
- **TYP-70** On brand and landing pages, set the main headline at least 3.5 times the body size.
  Ratios differ: oil-oil 3.5 to 5; filipwojda measures a 4.3 median and wants 4 or more; ConardLi calls 4 to 6 normal; nextlevelbuilder uses about 5. We set 3.5 as the floor.
- **TYP-72** Put at least twice as much space above a heading as below it, and turn hyphenation off in headings.
  filipwojda asks for 2x; mickadesign uses 24px above and 8px below (3x) and 20px above lower headings; bencium only says more above than below. We set 2x as the floor. USWDS asks for at least 1.5 times as much space above a heading as below.
- **TYP-73** Limit heading width in ch on the heading element so lines break where intended.
  filipwojda/regards-skill gives about 14ch for display type; nutlope/hallmark gives 20ch for h1. We use the looser nutlope values as defaults.
- **TYP-13** Set reading text at 1rem (16px) or larger, in rem units.
  Leonxlnx, nextlevelbuilder, julianoczkowski and one Owl-Listener skill require 16px everywhere; ibelick, jakubkrehel and pbakaus accept 14px for dense UI; a second Owl-Listener skill allows 14px on mobile. We require 16px for prose and allow 14px only for UI chrome. mickadesign/fluid-functionalism sets product body at 13px/20px and bencium accepts 15px. We keep 16px for prose and 14px as the floor for UI chrome.
- **TYP-14** Set no text below 12px, and keep captions and metadata at 12 to 13px.
  pbakaus/impeccable and benjitaylor allow functional text at 11px; Leonxlnx/taste-skill sets the floor at 13px; jakubkrehel and nextlevelbuilder say 12. We use 12px, the value with the most support. Second round: nutlope/hallmark puts running text at 12px and functional text at 11px; mickadesign defines an 11px micro role; filipwojda keeps secondary text at 13px or more. Position unchanged. Corrected against Apple HIG and Material Design 3: was level must with "native apps 12pt". HIG allows 11pt on iOS and 10pt on macOS, and Material label small is 11sp, so 12px is a web default, not a standard. MengTo's demos set labels and metadata at 8 to 11px (the Kage scroll world's brand line at 8px, the fire-paper loader's label at 11px). Position unchanged at 12px. nutlope/hallmark's stated floor for functional text is 11px, but its dusk and bloom themes set chart labels at 9px and 10px on narrow screens. Position unchanged at 12px.
- **TYP-16** Cap prose at 45 to 75 characters per line, aiming for about 65.
  emilkowalski sets 65ch; jakubkrehel notes 1ch is wider than an average letter, so 65ch holds more than 65 characters, and prefers 45ch to 60ch; Leonxlnx caps at 62 characters; anthropics allows up to 80. We keep the 45 to 75 range most sources share and verify by counting. bencium/bencium-marketplace stretches the range to 90 characters and arla6ka/skills lets short text drop to 30ch; filipwojda warns past 88ch. We keep 45 to 75. Primary sources: Butterick and USWDS give 45 to 90 characters (USWDS aims at 66); Baymard gives 50 to 75; WCAG 1.4.8 (AAA) caps lines at 80 characters, 40 for CJK. Our range sits inside all of them. Corrected 2026-12-23: the values allowed 65ch. Measured in Chromium with ten faces, most lines at 65ch ran past 75 characters, 43 of 533 did at 55ch and 1 of 595 at 50ch, so the values stop at 50ch.
- **TYP-17** Set line-height unitless and by role: tight for display, moderate for headings, open for body.
  Body ranges differ slightly: 1.4-1.6 (julianoczkowski, 0xdesign, Owl-Listener), 1.5-1.75 (nextlevelbuilder), 1.5-1.8 (Leonxlnx). We default to 1.5, which sits inside every range. bencium/bencium-marketplace sets body at 1.2 to 1.45, from print practice; mickadesign and elayadesign pair each size with a whole-pixel line-height (13/20, 18/28) so rows land on control heights. We keep unitless 1.5 for prose and accept px pairs only inside role tokens of a fixed-size product scale. Primary sources: USWDS asks for at least 1.5 on long text and 1 to 1.35 on headings; Butterick gives 1.2 to 1.45; WCAG 1.4.8 (AAA) asks for 1.5 in paragraphs. WCAG 1.4.12 (AA) requires only that content survives a user override to 1.5. MengTo's effect demos set two-line display headings at 0.74 to 0.99 line-height (0.74 at 72 to 142px in ambient-section-particles). We keep 1.0 as the floor for display type that wraps and allow less only on a single line that cannot wrap (TYP-78). nutlope/hallmark sets leading under 1.0 in 32 of 34 theme stylesheets checked on 2026-12-08 (0.74 to 0.98), mostly on single-line figures and wordmarks, which we allow, but also on headings that wrap: wayfind sets h1 to h3 at 0.98 and vellum h1 and h2 at 0.92. We keep 1.0 as the floor for display type that wraps, and TYP-18's leading from three lines.
- **TYP-19** Increase line-height for longer lines, serif faces and light text on dark backgrounds.
  bencium/bencium-marketplace and nutlope/hallmark go the other way on dark surfaces: drop body weight about 50 units (400 to 350) because light text looks heavier. We decide by eye per face: lighten if strokes bloom, add a step if they thin out.
- **TYP-21** Align interface text to start, and justify only long-form columns with hyphenation on.
  MengTo and jakubkrehel say avoid justified text on screen; raphaelsalaja and pbakaus permit it when paired with hyphenation. We ban it in UI and allow it elsewhere only with hyphens: auto. WCAG 1.4.8 (AAA) asks that blocks of text are not justified, and USWDS says browsers do not yet justify well. Sites targeting AAA drop justification entirely.
- **TYP-75** Separate paragraphs with vertical space or a first-line indent, never both, and never with doubled br tags.
  USWDS prefers space over indents on screen: at least 1em between paragraphs, never more than 1.5em.
- **TYP-76** Keep timed on-screen text visible long enough to read twice at about 140 words per minute.
  Not verified against a captioning standard; treat the 140 words per minute figure as a house value.
- **TYP-77** Set minimum text size by medium: 24px on a 1920x1080 slide, 10pt in print, 16px on the web.
  Corrected against Butterick's Practical Typography: was 12pt minimum in print. Butterick sets print body at 10 to 12pt and web body at 15 to 25px.
- **TYP-24** Set letter-spacing in em by size: negative on large headings, zero on body, slightly positive on small text.
  ibelick/skills says leave tracking at the font default unless a design calls for a change. We keep size-based tracking as a role-token decision and ban one-off tweaks.
- **TYP-25** Never track tighter than -0.04em, and stop before any two glyphs touch.
  filipwojda/regards-skill and nextlevelbuilder allow -0.05em on very large display type, and a Leonxlnx brutalist recipe goes to -0.06em. We keep -0.04em as the floor and let the no-touching test decide above 96px. MengTo's demos track display headings at -0.045em to -0.09em (-0.07em on a 52 to 116px headline in the woodland page, -0.075em at 72 to 142px in ambient-section-particles, -0.09em on the editorial-portfolio-chapters wordmark). Position unchanged: -0.04em is the floor, and above 96px the no-touching test decides. Since 2026-12-23 the rule is a should: only two voices give this floor.
- **TYP-27** Track short uppercase labels at 0.05em to 0.08em.
  jakubkrehel, raphaelsalaja and Owl-Listener give 0.05em; ibelick uses 0.08em to 0.18em on mono section labels. We cap at 0.08em because MengTo and Leonxlnx flag extreme tracking as template chrome; MengTo's own demos do the opposite and track uppercase labels at 0.2 to 0.34em (fire-paper-loader, horizontal-scroll-scenes and the Kage scroll world, checked 2026-12-08). bencium/bencium-marketplace allows 0.05em to 0.12em on caps and small caps. Cap unchanged at 0.08em. Butterick gives 5 to 12 percent extra letterspacing for capitals, so values up to 0.12em are defensible.
- **TYP-28** Default labels, buttons and headings to sentence case, and use uppercase labels sparingly, never above every heading.
  Leonxlnx/taste-skill and benjitaylor ban tracked caps outright; jakubkrehel, raphaelsalaja and Owl-Listener only specify how to track them; MengTo objects to the repetition. We allow a few and ban the repeated eyebrow. nutlope/hallmark bans uppercase, small caps and tracking past 0.03em on any text of 15px or under; mickadesign bans uppercase and eyebrows in product UI. We still allow a few tracked caps labels.
- **TYP-31** Use weight 400 or heavier below 18px, and weights 100 to 300 only at 28px and above.
  Leonxlnx/taste-skill draws the line at 20px; jakubkrehel and raunofreiberg give 18px and 28px. We use the two-source values. raphaelsalaja/skill sets no text below weight 400 at any size, and Apple guidance avoids Ultralight, Thin and Light for custom faces; zeke/swiss-design-skill sets 72 to 96px display at 300. We keep light weights for 28px and above only.
- **TYP-78** Give any uppercase display heading that can wrap a line-height of at least 1.0.
  filipwojda/regards-skill sets display leading at 0.85 to 1.05 and about 0.9 for caps; a Leonxlnx brutalist recipe uses 0.85 to 0.95. We allow under 1.0 only on single lines that cannot wrap.
- **TYP-35** Place manual line breaks in headings only between phrases, and check them at every width.
  nextlevelbuilder/ui-ux-pro-max-skill wants no br in headings at all, only text-wrap: balance with a max-width; filipwojda and nutlope author breaks. We allow authored breaks on short display headlines only.
- **TYP-36** Choose wrap, truncate or clamp per field: wrap titles, truncate metadata first, and never truncate numbers, amounts or dates.
  ibelick clamps long titles; kemiljk and nextlevelbuilder wrap titles and cut metadata first. We wrap by default and clamp titles only where a fixed-height card or row demands it.
- **TYP-38** Give truncated text a way to be read in full.
  Corrected against WCAG 1.4.4 Understanding: was "title attribute, tooltip, expand control or a detail view". WCAG accepts truncation only when the full text is available on focus or activation.
- **TYP-43** Reserve the bold width of tabs and links that become bold when selected or hovered.
  raphaelsalaja/skill, arla6ka/skills and filipwojda/regards-skill say never change weight on hover, focus or selection and show state with color, fill or underline. We agree for hover; selected tabs may turn bold only with the width reserved.
- **TYP-85** Size a decorative full-width line in vw from its character count; never size readable text in vw alone.
  Corrected against WCAG failure F94: was "Size a line that must span the screen in vw". Limited to decorative lines.
- **TYP-45** Align numeric columns with tabular numerals in the interface face before switching to monospace.
  nextlevelbuilder/ui-ux-pro-max-skill sets dashboard data in a monospace from the same superfamily as the labels (Fira Code with Fira Sans). We keep tabular figures in the interface face. antfu/design sets every technical value (numbers, sizes, durations, versions, hashes, paths) in monospace with tabular figures, in devtools-style interfaces. We agree on hashes and paths, which are literal values (TYP-58). Numbers, sizes and durations keep tabular figures in the interface face, and version numbers stay proportional (TYP-44).
- **TYP-52** Create emphasis with weight or size, and avoid gradient-filled text on headings and metrics.
  pbakaus/impeccable bans gradient text; MengTo and Leonxlnx limit it; jakubkrehel and raunofreiberg only say how to build it safely. We avoid it by default and require live text plus a selection fix where a brand insists.
- **TYP-54** Trim text boxes to cap height and baseline to center labels in buttons and badges, as an enhancement.
  Corrected against MDN: was "Chromium 133+, Safari 18.2+". Firefox 154 added support and MDN lists the feature as Baseline 2026.
- **TYP-89** Set inline code at about 0.9em of the surrounding text.
  raphaelsalaja/skill gives 0.9em; arla6ka/skills gives 0.8 for a mono face about 26 percent wider. We default to 0.9em and tune to x-height.
- **TYP-55** Use one type family, or two that clearly differ and have fixed jobs; never three.
  jakubkrehel allows up to three fonts; anthropics, 0xdesign, Leonxlnx and nextlevelbuilder cap at two. We cap at two.
- **TYP-57** On brand and marketing surfaces, choose the typeface for this project and justify any generator-default face.
  Leonxlnx and julianoczkowski ban Inter and system fonts; emilkowalski and ibelick default to the system stack; nextlevelbuilder recommends pairings such as Playfair Display with Inter. We split by surface: system or workhorse faces for product UI, a deliberate choice for brand pages.
- **TYP-58** Use monospace only for literal values: code, commands, paths, IDs and keyboard shortcuts.
  One ibelick skill and two MengTo style recipes use mono as the voice of labels and metadata; benjitaylor, pbakaus and another MengTo rule call mono labels a costume. We restrict mono to literal values. Second round: nutlope, arla6ka, pbakaus and bencium restrict mono to code and copyable values; nextlevelbuilder and a Leonxlnx brutalist recipe use mono for data and metadata. Position unchanged.
- **TYP-60** Load every weight and style the design uses, and nothing else.
  nutlope/hallmark and arla6ka/skills set font-synthesis: none globally so missing cuts show up. We keep it global in testing and scoped in production, where a missing italic in user content should still render slanted.
- **TYP-61** Declare font-display on every @font-face: swap by default, optional where any layout shift is unacceptable.
  raphaelsalaja and Leonxlnx prescribe swap; emilkowalski offers optional for zero-shift pages. We default to swap with a matched fallback and name optional as the stricter choice.
- **TYP-64** Choose a variable font when using several weights or custom axes, and static files for one or two weights.
  Corrected against MDN font-weight: was "any weight from 100 to 900".
- **TYP-65** Set antialiased font smoothing once on the root element.
  bencium/bencium-marketplace switches -webkit-font-smoothing back to auto in dark mode to keep light text from thinning. We keep one root setting and fix thin dark-mode text with weight (TYP-19).
- **TYP-69** On native platforms use system text styles and keep font scaling on.
  Apple guidance and pbakaus/impeccable put the iOS floor at 11pt (Caption2); nextlevelbuilder says nothing critical under 12pt. We follow Apple. Corrected 2026-12-23: the values also said nothing critical goes under 12pt, which Apple's own table contradicts.
- **TYP-99** Never set font-size in viewport units alone; add a rem term so text still scales.
  nutlope/hallmark keeps a rem term in its type tokens, but 30 of 34 theme stylesheets checked on 2026-12-08 size display figures and headings with a vw-only middle term, such as clamp(4rem, 9vw, 9.5rem), which on a 1280px window grows about 1.1x at 200% zoom and 1.7x at 300%. We keep a rem term in the preferred value of all text, display included, so it doubles by 300%.

## Color
- **COL-02** Build the system from one neutral ramp, one accent ramp and only the status ramps the product renders.
  nextlevelbuilder allows 1-2 primaries plus 2-3 secondaries; jakubkrehel, benjitaylor and impeccable hold to one accent plus neutrals. We use one accent because five sources back single-accent discipline and extra hues can live in the data palette.
- **COL-04** In product UI keep the accent to about 10% of the screen or less.
  taste-skill caps the accent under 3% and chrome at 90-95% neutral; interface-design and impeccable use about 10%; impeccable also allows a 30-60% committed colour on persuasive pages. We use 10% as the product default and state the brand-page exception. In round two filipwojda/regards-skill and nutlope/hallmark cap a restrained accent under 5% of any viewport (hallmark fails a render past 8%); zeke/swiss-design-skill allows 10 to 15% and elithrar/dotfiles up to 15%. We keep 10% as the ceiling and treat 5% as the target for restrained product UI. Corrected 2026-12-23: no source gives the 60% and 30% beside the accent, so they were cut.
- **COL-13** Build text hierarchy from solid tier tokens, never from opacity on one token.
  zeke/swiss-design-skill and oil-oil/oil-ui build text hierarchy from opacity steps of one colour (100, 70, 40, 20%); ibelick/ui-skills and pbakaus/impeccable use solid tiers. We keep solid tiers for text because contrast is then fixed per surface, and allow alpha for hover and selected overlays (see COL-71). Corrected 2026-12-23: borders left the rule, since SUR-23 asks for a translucent colour there.
- **COL-71** Define hover, pressed and selected fills as low-alpha overlays of black on light themes and white on dark themes.
  Jakubantalik/transitions.dev, mickadesign/fluid-functionalism and raphaelsalaja/skill use alpha neutrals for state fills and borders; COL-13 keeps text tiers solid. We allow alpha for fills and dividers only, where no text contrast depends on the token itself. mickadesign/fluid-functionalism draws no hover fill over a selected item; Material 3 state layers add hover on top of selected. We define both fills and leave the overlap to each system.
- **COL-17** Use one neutral family with one temperature across every surface, border and text level.
  MengTo says always match greys to the accent hue; impeccable says tint only when it adds cohesion; jakubkrehel accepts pure grey as the default. We allow both and require one temperature, because consistency is the part every source agrees on.
- **COL-21** Limit a page to three background tokens: main ground, a slightly darker alternate of the same hue, one near-black.
  filipwojda/regards-skill offers sections each a full flat colour field of 3 to 6 saturated colours with hard edges; Leonxlnx/taste-skill and Leonxlnx/taste-skill-classics hold to three grounds and one theme per page. We keep three as the default and treat colour-field pages as the drenched strategy in COL-16.
- **COL-22** Hold normal text to 4.5:1 and large text to 3:1 against its background in every theme.
  Clarified against WCAG 1.4.3 Understanding: thresholds are not rounded, and hover and focus text is in scope. Was "#999 on white is 2.8:1".
- **COL-23** Give input boundaries, focus rings, icons that carry meaning and chart marks at least 3:1.
  Clarified against WCAG 1.4.11 Understanding: the boundary requirement applies when nothing else identifies the control, and chart parts are exempt when labels carry the same information.
- **COL-27** Choose dark or light text on a fill by measuring both options.
  oklch-skill uses a flat rule (background L above 0.6 takes dark text); better-colors says measure black and white and notes APCA can disagree with WCAG 2. We measure, because a threshold is only an estimate of the measurement.
- **COL-29** Keep the brand colour exact and move fills to a darker ramp step when white text fails on it.
  ui-ux-pro-max says darken the accent until its label passes (#F97316 to #EA580C); better-colors says never silently darken the brand, use another step for fills. We keep the brand exact because it preserves both identity and contrast. In round two Leonxlnx/taste-skill also darkens a client colour in steps until its label passes 4.5:1; elayadesign/ai-design-skills and unicef/design.md keep the brand colour and assign a darker shade or separate action role. That is three sources for keeping the brand exact. Checked: white on #EA580C measures 3.56:1, so that darkened orange still fails 4.5:1 for normal text.
- **COL-32** Place text over photos or gradients only on a calm region, solid box or scrim, and measure the worst spot.
  designer-skills requires an overlay, gradient or blur under any text on an image; taste-skill bans scrims and wants a naturally calm crop or a solid box. We accept either route and make the measured worst region the test.
- **COL-36** Keep the project's existing colour notation; convert formats only as a dedicated migration.
  oklch-skill treats any hex, rgb or hsl in new code as an error to convert; better-colors says match the project and never bulk-convert as a side effect. We match the project because a silent conversion creates a diff nobody asked to review.
- **COL-39** Hold hue constant across a ramp, with at most 10 degrees of spread.
  Level lowered from must: no standard asks for constant hue, and widely used ramps shift hue on purpose. One source backs the 10 degree limit.
- **COL-41** Across hues, use the same share of each hue's maximum chroma at matched lightness.
  Corrected by computing the sRGB boundary with the CSS Color 4 OKLab matrices: was "blue 0.141, green 0.157, red 0.202". 0.141 is the figure for hue 250.
- **COL-43** Space the light end of a ramp more finely than the middle.
  oklch-skill spreads lightness evenly from lightest to darkest; better-colors wants tighter spacing at the light end. We use the uneven spacing because most UI roles consume pale steps.
- **COL-45** Resolve color-mix() and relative-colour values to computed colours before checking contrast.
  kemiljk derives state colours with color-mix() and relative colour syntax; better-colors keeps derivations out of the token layer because design tools cannot inspect them. We allow derivation for states and require resolving before any contrast claim.
- **COL-46** Reduce chroma, holding lightness and hue, when a colour falls outside the target gamut.
  Corrected by computing the sRGB boundary: was "to oklch(0.7 0.22 150)". sRGB tops out near C 0.193 at L 0.7, hue 150; 0.22 is still outside sRGB.
- **COL-47** Declare the sRGB colour first and the wide-gamut version inside a color-gamut media query.
  Corrected by computing gamut boundaries: was sRGB C 0.2 and P3 C 0.3. At L 0.7, hue 150, sRGB ends near 0.193 and Display P3 near 0.269.
- **COL-51** Avoid purple-to-blue or violet-to-cyan gradients and neon cyan on near-black unless the brand owns those hues.
  taste-skill bans violet outright and rotates any OKLCH hue in 270-330 to 255 or 345; impeccable, MengTo and ui-ux-pro-max flag the gradient and the neon-on-dark combination. We flag the pattern, because a hue ban would break real violet brands.
- **COL-52** Build the dark palette on purpose: swap semantic roles, then tune and remeasure every pair.
  oklch-skill says reverse the mapping (50 becomes 950); five other sources say reversal is at most a starting point. We treat the swap as step one and require tuning.
- **COL-54** Use a near-black base with tonal steps between page, panel and raised surfaces.
  design-plugin lists #000000 as its dark background; MengTo, designer-skills and julianoczkowski use tinted near-black. We use near-black because three sources agree and tonal steps need headroom.
- **COL-60** Follow the system colour scheme by default, offer a manual toggle, and never switch theme on scroll.
  justinwetch/HIGAgentSkills says a native app should not add its own light/dark switch that overrides the system; Leonxlnx/taste-skill and Owl-Listener/designer-skills offer a toggle. We keep the toggle on the web, where no per-site system setting exists, and follow the system only in native apps.
- **COL-66** Use dedicated chart tokens: an ordered categorical set of at most eight hues, taken in order.
  flornkm/skills derives a categorical set by rotating hue 50 to 60 degrees per step from the brand colour while stepping lightness; nutlope/hallmark uses a fixed-order lightness ramp on the accent hue with steps of 12 to 15%. We use hue rotation for unordered categories and the single-hue ramp for ordered or tiered series, which matches COL-65.
- **COL-78** Print a series name in its series colour only when that colour reaches 4.5:1; otherwise use text colour beside a swatch.
  flornkm/skills allows a coloured series name when it passes 4.5:1; nutlope/hallmark keeps all chart text in ink with a swatch. We allow the coloured name only on a measured pass.
- **COL-69** Keep data marks at 3:1 and data labels at 4.5:1 against the plot background, with gridlines fainter than the data.
  WCAG 1.4.11 treats gridlines needed to read values as graphical objects that need 3:1. Corrected 2026-12-23: the rule asked for pale gridlines and did not say that they conform only when the values are also shown as text. Gridlines are now fainter than the data, and at 3:1 too when the values cannot be read without them.

## Layout
- **LAY-01** Take every margin, padding and gap from one spacing scale built on a 4px base.
  Dammyjay93, Owl-Listener and nextlevelbuilder accept a 4px or 8px base; 0xdesign uses an 8px grid; Owl-Listener's scale skips 12; ibelick adds 40. We use a 4px base with 12 included, because pbakaus shows an 8-only scale lacks the middle steps that dense controls need. zeke/swiss-design-skill and nolanperk also start from 8px, with nolanperk falling back to 4px where it fits better; the 4px base covers both. s0xDk/refactoring-ui-skill, restating the book Refactoring UI (not read here), builds its scale from a 16px base, requires adjacent steps to differ by at least about 25%, and rejects a linear multiples-of-4 scale. Our scale has a 4px base but is not linear: every adjacent pair is at least 33% apart, so it passes that test. Position unchanged.
- **LAY-05** Vary section spacing by how closely the sections relate, using two or three steps of the scale.
  MengTo (one of its skills) and Leonxlnx ask for one fixed section gap for grid rhythm; pbakaus, ibelick, Dammyjay93, kemiljk and another MengTo skill ask for varied spacing. We vary by relationship but limit the page to a few named steps, which keeps both rhythm and hierarchy. nutlope (120/144/176px) and filipwojda (120 to 220px desktop, 72 to 112px phone) set marketing section gaps well above our 64 to 96px. We keep the smaller steps as the product default and allow the larger range on marketing pages.
- **LAY-08** Keep text at least 8px from the edge of any card, panel, row or window.
  nutlope accepts max(8px, 0.5em) inline and max(4px, 0.3em) block inside small filled boxes; Leonxlnx/taste-skill and nutlope pad marketing cards 24 to 40px. We fail anything under 8px, which Benji Taylor, nutlope and pbakaus share, keep 12px for list rows and let marketing cards go larger. Corrected 2026-12-23: the rule asked for 12px while its check failed only under 8px.
- **LAY-71** Step spacing up the scale at each nesting level, working outward from the tightest group.
  nolanperk steps about 1.4x per nesting level; LAY-02 asks for 2x at a group break. Both hold: 1.4x is the smallest step between adjacent depths and 2x marks a break between groups.
- **LAY-16** Use one content wrapper for the header, every section and the footer.
  ibelick gives each region its own maximum (1200, 1100, 920, 760, 680px); Leonxlnx and nextlevelbuilder require one width. We use one outer wrapper and narrow only the text column inside it, which keeps edges fixed and still gives prose a measure. filipwojda rejects the reflex centred 1200px container and runs layouts to 1760 to 1920px with margins of clamp(1rem, 2.2vw, 2rem). We keep one capped wrapper as the default and treat edge-to-edge composition as a deliberate choice that still uses one set of margins.
- **LAY-17** Lay regions out on a shared column grid: 12 columns on desktop, 8 on tablet, 4 on phones.
  ibelick uses 6 columns on tablet; Owl-Listener uses 8. We use 12/8/4 because it matches the Material grid most teams already design against. Gutters range from 16 to 32px across sources; 24px desktop and 16px phone sit in the middle. Checked: the 12/8/4 column grid comes from Material Design 2. Material 3 and Android define window size classes by width (600, 840, 1200, 1600dp) and fix no column count; see LAY-104.
- **LAY-20** Cap running text at 75 characters per line.
  Checked: Every Layout cites 45 to 75 characters and caps at 60ch, GOV.UK keeps lines to 75 characters, and WCAG 1.4.8 (AAA) allows up to 80. Corrected 2026-12-23: no cited page gives a floor of 55 or sets tables and charts at full width, so both were cut.
- **LAY-22** Right-align numbers in tabular figures, start-align text, and give each header its column's alignment.
  Checked: GOV.UK Design System asks for right alignment when columns of numbers are compared. Corrected 2026-12-23: the rule said end-align. In a right-to-left page that lines numbers up on their left edge, so the units no longer match.
- **LAY-25** Pick one alignment model for a page, left or centred, and hold it in every section.
  Leonxlnx bans any centred block wider than half the wrapper; pbakaus and anthropics only ask that one model is chosen and held. We require consistency and recommend left alignment for long text, since centred short heroes are established practice.
- **LAY-78** Draw the hairlines of a cell grid with a 1px gap over a line-coloured parent.
  No credible voice or primary source backs this; kept as an optional technique.
- **LAY-29** Make the first viewport state the offer and show the primary action at every width.
  pbakaus and ibelick want the opening to demonstrate the product's mechanism or argument; Leonxlnx limits the hero to heading, sub-line, two buttons and one picture. Both agree the claim and action must be in view, so that is the rule; richness beyond it is a design choice. Leonxlnx/taste-skill-classics caps the headline at 2 lines and the subtext at 20 words; nutlope caps the h1 at 7 words. Corrected 2026-12-23: our own limit of 3 lines rested on one tier C voice and was cut, so the rule sets no number of lines.
- **LAY-33** Shape each section from its content instead of repeating one label, heading and three-card block.
  Leonxlnx/taste-skill-classics allows each layout family once per page; Leonxlnx/taste-skill allows twice; nutlope and filipwojda only ban repeats in adjacent sections. taste-skill also fixes splits to one side while nutlope lets them swap once. We ban adjacent repeats and require variety, without a fixed count per family.
- **LAY-39** Size text containers with padding, min-width and min-height, never fixed width or height.
  Corrected against W3C Internationalization (Text size in translation): was "Translations run 30 to 40% longer".
- **LAY-40** Decide per text slot how overflow behaves: wrap first, truncate only where the full text stays reachable.
  Leonxlnx forbids ellipsis entirely; 0xdesign, emilkowalski and nextlevelbuilder treat truncation as a normal tool; Owl-Listener calls it a last resort. We follow Owl-Listener: wrap by default, truncate secondary text only, and always expose the full value. nutlope uses overflow-wrap: break-word on display headings so they keep their min-content size; raphaelsalaja uses anywhere for emails and URLs. We use anywhere for identifiers and break-word for headings.
- **LAY-41** Allow no horizontal page scroll at any supported width, and never mask it with overflow-x: hidden on body.
  nutlope sets overflow-x: clip on html and body as a standing guard; Leonxlnx/taste-skill-classics clips the main wrapper when entrance animations start off-screen. We allow clip only around known decorative overflow, because a global guard hides real layout bugs. Checked: WCAG 1.4.10 Reflow (AA) exempts content that needs two dimensions, such as data tables, which is why wide tables scroll in their own wrapper.
- **LAY-42** Use width: 100% for full-width elements, never 100vw.
  wshobson breaks a child out of a centred column with width: 100vw and a negative margin; raphaelsalaja, nutlope, emilkowalski and jakubkrehel ban 100vw (nutlope's skill text does; 7 of its 50 Hallmark theme stylesheets still derive gutters, bleeds or column widths from 100vw, checked 2026-12-08). We ban it and use a full-width grid track instead (LAY-19).
- **LAY-43** Render menus, popovers, tooltips and dialogs where no ancestor can clip them: in the top layer or in a portal.
  Checked against web.dev: CSS anchor positioning became Baseline Newly available in January 2026 with Firefox 147; keep the @supports guard for older browsers. Corrected 2026-12-23: the values listed position: fixed and a bare dialog element. Both were clipped inside a transformed parent with overflow: hidden. A portal is not in the top layer either, but it leaves that parent, so it stays.
- **LAY-46** Show part of the next item in a horizontal scroller and pad both ends equally.
  Leonxlnx bans horizontal scroll rows on the ground that off-screen content is rarely seen; jakubkrehel, ibelick, pbakaus and MengTo allow them with a visible cue. We allow them for secondary, browsable content with the peek, and keep required content out of them. Corrected 2026-12-23: 16 to 32px is one practitioner's number, so it left the rule and stays in the values.
- **LAY-81** Wrap the minimum of an auto-fit grid track in min(100%, x).
  Lowered from should to consider: Sound CSS technique, but no credible voice or primary source backs it as a rule.
- **LAY-83** Never let a box scroll by only a few pixels.
  Lowered from should to consider: No credible voice or primary source backs this.
- **LAY-84** Use one vertical scroll container per screen.
  Supported by Baymard research against inline scroll areas; none of the credible skill authors state it.
- **LAY-52** Keep a sticky header at one height in every scroll state.
  Leonxlnx bans every scroll effect on headers, including blur and shrink; emilkowalski allows shrinking through transform. We hold only the layout height constant, which removes the shift without ruling out a visual change.
- **LAY-56** Add a breakpoint where the content stops fitting, and keep to about three.
  julianoczkowski (375/768/1280) and nextlevelbuilder (375/768/1024/1440) prescribe fixed sets; jakubkrehel, pbakaus, Owl-Listener and benjitaylor derive them from content. We derive from content and treat the common values as starting points to test. nutlope fixes two shared breakpoints, 60rem for layout and 40rem for type, and adds a third only where content breaks; this fits the content-first position.
- **LAY-60** On narrow screens, scroll dense lookup tables sideways in their own wrapper and stack comparison tables into cards.
  MengTo and pbakaus prefer stacked cards; nextlevelbuilder and ibelick accept horizontal scroll or hidden columns. We split by task: scroll for data lookup, cards for comparison.
- **LAY-61** Size app shells and overlays with 100dvh and in-flow full-height sections with 100svh; never use 100vh on mobile.
  kemiljk and nextlevelbuilder recommend dvh for all full-height mobile layouts; Leonxlnx requires svh so sections never resize; emilkowalski and jakubkrehel split by case. We split: dvh where the box must track the visible area, svh for sections in the scroll flow. Leonxlnx/taste-skill-classics, wshobson and ibelick/skills accept dvh for full-height sections; raphaelsalaja matches our split; nutlope's skill text does too, but over half of its 50 Hallmark theme stylesheets size the in-flow hero in dvh, so the hero resizes as the mobile address bar shows and hides (checked 2026-12-08). Position unchanged.
- **LAY-62** Pad fixed and edge-touching UI with safe-area insets, with viewport-fit=cover set.
  raphaelsalaja pads with max(base, inset); joe-bell adds the inset to a base with calc() and forbids branching on a positive inset. Both stay correct at an inset of 0; use calc() for bar heights and max() for padding. Checked: MDN documents env() insets and recommends them with viewport-fit=cover; the claim that insets stay zero without the opt-in rests on WebKit behaviour we did not fetch.
- **LAY-90** Lift bottom-pinned inputs above the on-screen keyboard using the visual viewport.
  raphaelsalaja sets interactive-widget=resizes-content and adds a visualViewport fallback; joe-bell says iOS ignores the meta value and relies on visualViewport alone. We ship both, since the meta value is harmless where ignored.
- **LAY-92** Above the wrapper's maximum width, centre the content and let only the gutters grow.
  filipwojda lets layouts run to 1760 to 1920px with tight margins; nutlope caps the container at 1360 to 1520px. We cap by default and treat a wider canvas as a deliberate composition.
- **LAY-93** At 400% zoom, reflow text with no sideways scroll.
  Checked against WCAG 2.2: SC 1.4.10 Reflow (AA) sets the 320 CSS px width, equal to 1280px at 400% zoom. Corrected 2026-12-23: the limits on bar height came from one practitioner and are no part of WCAG, so they were cut. WCAG only suggests that fixed bars turn static, or can be hidden, at small viewport sizes.
- **LAY-96** On native platforms use the system navigation containers and switch them by size class.
  Corrected against Apple HIG (Tab bars): was "tab bar for 2 to 5 top-level sections"; the HIG gives no lower bound and asks to avoid overflow into a More tab.
- **LAY-97** On foldables keep selection and scroll position across fold changes and keep content off the hinge.
  Checked against Android foldables guidance: it requires saved state and continuity across folding and content kept off the hinge; scroll position is our reading of that.
- **LAY-69** Test each layout with text 40% longer than the English before translations exist.
  Corrected against W3C Internationalization (Text size in translation): was "short labels can grow up to 4x" and "German and Finnish strings run 30 to 40% longer".
- **LAY-107** On Apple platforms, align a paragraph of three or more lines by its own language, and shorter text by the interface direction.
  Apple aligns blocks of three or more lines by their own language; W3C Internationalization puts dir="auto" on all user-written text, one-line chat messages included. Decided 2026-12-08: the web follows LAY-98, and this rule is scoped to Apple platforms.

## Surfaces
- **SUR-03** Keep resting surfaces flat and reserve shadows for things that float or lift on hover.
  jakubkrehel and interface-design replace card borders with a 1px shadow ring plus two faint depth layers; ibelick and taste-skill keep resting cards flat. We default to flat and treat the shadow ring as an edge treatment, since its depth layers are nearly invisible.
- **SUR-04** Define elevation as named shadow tokens and never hand-write box-shadow in a component.
  Scale values differ: userinterface-wiki uses 3 levels to 0 8px 24px at .12; design-plugin uses 4 levels to 0 20px 25px at .15; ibelick uses 7 levels at alpha .04-.07. Since 2026-12-23 the rule sets no number of levels, because Fluent 2 has six; the three in the values are an example.
- **SUR-09** Keep a card within one small tonal step of the page, and keep sidebars on the canvas colour.
  ibelick wants a white page with bordered cards and no grey canvas; taste-skill sets white cards on a faint off-white. We accept both because they agree on the point that matters: one small step, no heavy contrast.
- **SUR-10** Dim the page behind every modal with a scrim, and leave non-blocking panels unscrimmed.
  fflurpage uses a 20% black backdrop; raphaelsalaja gives 25 to 50%. We keep 40% as the starting value inside the wider range.
- **SUR-11** Build every shadow from at least two layers: a tight contact shadow and a wider ambient one.
  Checked: Microsoft Fluent 2 builds each shadow from a sharp key layer and a soft ambient layer.
- **SUR-16** Draw the edge of a shadowed surface as a translucent 1px ring in the same box-shadow declaration.
  Vercel and design-plugin say combine a border with a shadow; impeccable and MengTo say pick one. We use a translucent ring inside the shadow declaration, which gives the crisp edge the first group wants without the doubled line the second rejects.
- **SUR-17** In dark themes, replace depth shadows with one translucent white ring or a lighter fill.
  wshobson keeps the light-theme shadow geometry in dark themes and raises alpha to 0.3 to 0.5; jakubkrehel, nutlope, Jakubantalik and Dammyjay93 swap to rings, highlights or lighter fills (nutlope's skill text does; 5 of its 14 dark Hallmark themes still set heavy drop shadows beside an inset highlight, checked 2026-12-08). We swap, because a darker shadow barely shows on a dark ground. Checked: Material 3 shows elevation in dark themes mainly with tonal overlays, which supports the swap; Microsoft Fluent 2 keeps shadows in dark themes at higher opacity, as wshobson does.
- **SUR-18** Keep a 1px transparent border under any box-shadow ring.
  Checked against MDN: forced-colors mode forces box-shadow to none. MDN shows a system-colour border inside @media (forced-colors: active); the transparent border is the practitioner shortcut for the same result.
- **SUR-21** Transition box-shadow by name when a surface lifts on hover.
  raphaelsalaja fades a pseudo-element that carries the raised shadow so only opacity animates; jakubkrehel transitions box-shadow directly. We allow the direct transition on small controls and use the pseudo-element on large or numerous cards, where repaint cost shows.
- **SUR-22** Give an input or button edge at least 3:1 contrast where it is the only cue to the control.
  Corrected against WCAG 2.2 Understanding 1.4.11: was "Control boundaries need 3:1 non-text contrast". WCAG requires it only when the boundary is the cue that identifies the control; a button with readable text needs no 3:1 edge. Corrected again 2026-12-23: the rule still asked for 3:1 on every control edge and named dividers and table cells, which 1.4.11 does not cover.
- **SUR-28** Soften the edge where content scrolls under sticky chrome with a mask fade.
  raphaelsalaja fades over 24px; mickadesign over 48px and only through scroll-driven animation, with no static fallback. We use 24px and accept a static fade toward the scroll direction where scroll timelines are unsupported. Corrected against MDN (mask-image): was "Safari still needs the prefix". Unprefixed mask-image is Baseline since December 2023; the prefixed copy now only serves older browsers.
- **SUR-68** Show a sticky header's bottom hairline only after content has scrolled under it.
  raphaelsalaja gives sticky headers and footers a permanent 1px border; arla6ka shows it only once content scrolls under. We follow arla6ka and accept the permanent line where scroll state is unavailable.
- **SUR-69** Style custom scrollbars as a thin thumb that widens on hover, and skip them on touch devices.
  Checked against MDN (CSS scrollbars styling): it asks for enough contrast between thumb and track and a hit area large enough for touch. This rule asked for a thumb at 8 to 16% ink, which reaches only 1.20:1 to 1.45:1 on white, so those values were removed on 2026-12-22; see SUR-97.
- **SUR-70** Render keyboard shortcuts as kbd elements in one key-cap style across the product.
  mickadesign draws a filled chip in the sans font and rejects outlined caps; Leonxlnx/taste-skill-classics draws a bordered monospace key. We require one style per product and accept either.
- **SUR-30** Set a nested shape's outer radius to its inner radius plus the gap between them.
  Checked against CSS Backgrounds and Borders 3: the inner edge radius is the outer radius minus the border thickness, the same subtraction this rule extends to padding.
- **SUR-31** Skip concentric maths when the gap exceeds about 24px or padding is deliberately uneven, and floor inner radii at 2px.
  Floors differ: raphaelsalaja, elayadesign and nutlope stop at 2px, mickadesign at 0, Leonxlnx/taste-skill at 6px; elayadesign applies the maths up to a 32px gap. Since 2026-12-23 we use 2px everywhere: raphaelsalaja and nutlope back it, only one lower-tier source gives 6px, and SUR-30 already used 2px. We keep the 24px cut-off.
- **SUR-32** Define a radius scale mapped to component types.
  Scales differ: ibelick 2/4/6/8/12; interface-design 4/6/8 or 8/12/16; taste-skill 8/12/20 by default; design-plugin 4/8/12. We give two three-step families because every source agrees on small controls, medium cards and large dialogs. filipwojda treats a single medium radius (12 to 16px) on everything as a tell and asks for square or fully round; that fits the tone choice in SUR-35, so the scale stays. Since 2026-12-23 the rule sets no number of steps; the three in the values are an example.
- **SUR-36** Use blur and glass only where layers truly overlap: chrome that content scrolls under, or a dismissed background.
  emilkowalski recommends translucent nav bars, toolbars and sheets; impeccable bans decorative glass and ui-ux-pro-max excludes blur from dense tools. We allow it for overlapping chrome only, which satisfies all three. Checked against Apple HIG (Materials): glass belongs to the control and navigation layer, used sparingly, and system materials replace hand-built effects.
- **SUR-49** Size inline icons at 1em to 1.25em of their text, on the set's native grid sizes.
  ibelick keeps product icons at 16px and sizes them to cap height; jakubkrehel allows 1em to 1.25em; ui-ux-pro-max defaults to 24. We use the relative range on grid sizes, which covers all three.
- **SUR-50** Use outline icons at rest and the filled variant for the selected state, never both styles side by side otherwise.
  benjitaylor says use filled icons at 14px and under because outlines go wiry; jakubkrehel and ibelick reserve fill for the active state. We keep fill for state and record the small-size exception. HIG uses filled icons throughout tab bars and outline icons in toolbars; this matches fill for selection on the web and is the convention on iOS. Checked against Apple HIG: tab bars prefer filled symbols and the system draws the selected state of standard components, so follow the platform on Apple systems.
- **SUR-52** Centre asymmetric icons optically, and fix the offset in the SVG itself.
  benjitaylor gives one sixth of the width; interface-design gives about 2px; ibelick says nudge by eye. We use the proportional value because it scales with icon size.
- **SUR-55** Avoid the rounded-square icon tile stacked above every feature heading.
  ibelick suggests a neutral tile around a 16px glyph for prominent contexts; impeccable and MengTo flag the tile-above-heading card as a tell. We allow a tile for a single prominent icon and reject it as a repeated card template.
- **SUR-74** Fit each glyph to a keyline by its shape, letting round shapes overshoot square ones by about 10%.
  Checked against Apple HIG (Icons): it keeps artwork to about 80% of the canvas with a 10% margin and resizes glyphs by visual weight. Corrected 2026-12-23: that 80% is for macOS document icons, so it left the values.
- **SUR-60** Give every media element an aspect ratio, object-fit, a text alternative and a load-failure fallback.
  emilkowalski falls back to initials when an avatar fails; MengTo rejects initials and illustrated heads where real customers or staff are implied. We keep initials as the error fallback for user accounts and require real photos for testimonials. Corrected 2026-12-23: alt exists on img only, so the rule asks for a text alternative. object-fit and a load-failure fallback are advice, so the rule is a should.
- **SUR-62** Give images in one row the same aspect ratio.
  Lowered from should to consider: no credible voice or primary source backs this.
- **SUR-65** Keep a tint over an image under about 0.9 alpha.
  filipwojda forbids tinting photographs with the brand colour at all; pbakaus only caps the alpha. We keep the cap and require one treatment across all images on a page.
- **SUR-66** Use an SVG favicon that adapts to the colour scheme.
  Checked against Can I use: SVG favicons work in Chrome 80, Firefox 41 and Safari 26 or later.
- **SUR-81** Never apply invert or brightness filters to raster images for dark mode.
  HIG suggests slightly darkening white-background images in dark mode; nutlope forbids any filter on raster images. We ban invert and brightness filters and allow a separate darker asset.
- **SUR-43** Take every icon from one set, at one stroke weight and corner style per product.
  Apple asks for consistent weight, size, detail and perspective, and explicitly allows custom icons beside SF Symbols. Requiring every icon from one set is our stricter reading. Since 2026-12-23 its basis is consensus, on four practitioners, and no longer standard.
- **SUR-57** Avoid hand gestures and region-specific objects in icons for international products.
  Apple's Inclusion guidance warns against culture-specific imagery but names no categories, and Apple's own standard Like and Dislike icons are thumbs up and down. The hand-gesture advice is Microsoft's: its style guide says not to use hand signs. Corrected 2026-12-22: religious and food symbols were removed, because no source names them.

## Motion
- **MOT-01** State the job of each animation from a fixed list before building it, and delete any animation that has no job.
  Sources list four to six valid purposes and differ on whether polish counts (MengTo, kemiljk and pbakaus allow it; Owl-Listener and one kemiljk rule do not). We allow decoration only in the rare tier defined in MOT-02.
- **MOT-03** Show the result of a keyboard shortcut or keyboard navigation step on the next frame with no transition.
  emilkowalski, kemiljk and raphaelsalaja say no animation at all; 0xdesign allows up to 50ms. We use zero because 50ms adds nothing a user can read and still smears rapid key repeats. oil-oil gives a command palette a 200ms open from scale 0.96; raphaelsalaja and PrototyperAI say keyboard-opened surfaces show instantly. We keep zero for anything opened by a shortcut.
- **MOT-05** Switch tabs, segmented controls and sidebar destinations instantly; only the active indicator may slide.
  emilkowalski, ibelick and vercel-labs say no content animation on tab or route changes. benjitaylor allows a 200ms body crossfade with an 8px rise, kemiljk gives 200-350ms for route transitions and 0xdesign 300-400ms. We keep lateral switches instant. Corrected 2026-12-23: MOT-12 allowed 200 to 400ms for a hierarchical page change, which broke the 300ms limit of MOT-11, so that line was cut. raphaelsalaja also allows a 150ms opacity-only route fade each way. We still keep sibling switches instant.
- **MOT-07** Animate numbers, charts and table rows only when a value changes after a user action or a live update.
  flornkm, oil-oil and rossark0 allow a one-shot chart draw-on at first view (lines sweep left to right, bars grow from the baseline, about 500ms, labels only fade). raphaelsalaja renders charts at their values. We keep product charts still and allow the draw-on once on authored pages. MengTo's editorial-portfolio-chapters article counts every metric in a pinned index up to its value as the reader scrolls, landing on the exact figure after any interruption. We allow at most one count-up per page, with the final value in the markup, because motion on a number should mean the number changed.
- **MOT-08** Remove decorative infinite loops; loop only for loading, for live changing data, or inside one deliberate demo.
  MengTo gives a recipe for seamless marquees while pbakaus, Leonxlnx and a second MengTo rule advise against them. We advise against; if a marquee is required, keep must-read content out of it and render a static wrapped list under reduced motion. rossark0 gives a tappable illustration a 1.5-3% idle squash pulse. We allow it only as the single justified attention cue, paused during interaction. The 0.2Hz limit comes from Apple's HIG, where it is visionOS comfort guidance that we apply to loaders on every platform; the 5-second limit for unattended movement comes from WCAG 2.2.2.
- **MOT-11** Finish every user-triggered UI transition within 300ms.
  emilkowalski, raphaelsalaja, kemiljk and Dammyjay93 cap UI at 300ms; raunofreiberg says about 200ms for interactions; Owl-Listener allows up to 400ms. We use 300ms as the hard cap with 150-250ms as the default band, which satisfies the strict sources for everything except large surfaces. elayadesign wants 300ms for hover colour and 500ms for layout moves, never under 200ms. Eleven sources cap product UI at 300ms, so we keep the cap and treat the longer values as editorial pages only. Checked against Nielsen Norman Group and Material: NN/g gives 100-400ms for most UI and says 500ms or more drags; Material 1 gives 150-200ms on desktop. The 300ms cap is stricter than both and is a practitioner cap, not a standard. Since 2026-12-23 its basis is consensus.
- **MOT-12** Pick duration from a per-element table, and give larger surfaces and longer travel more time.
  Tables broadly agree but differ at the edges. MengTo runs popovers and toasts at 220-320ms and hover at 120-200ms; Owl-Listener puts toggles at 50ms and tooltips at 100ms; 0xdesign keeps modals and drawers at 200-300ms while emilkowalski and jakubkrehel run drawers at 350-500ms. We follow the emilkowalski table because Dammyjay93, kemiljk and raphaelsalaja land within it, and it splits modals from drawers by travel distance. NN/g puts simple feedback such as a checkbox or toggle at about 100ms and modals at 200-300ms; Material 3 scales duration with area and distance. Our table sits inside those ranges. diip3sh/feel rejects duration tables altogether: every motion comes from mass, stiffness, damping and forces, and its audit script fails any fixed duration or cubic-bezier. We keep the table for system-state changes, where there is no velocity to inherit, and use springs where the user supplies velocity (MOT-49). Position unchanged. Corrected 2026-12-23: the line that set a duration by pixel size had no source and was cut.
- **MOT-13** Make each exit take 60-80% of the matching enter duration.
  All sources agree exits are shorter but give different ratios: emilkowalski 80% (250 to 200ms), 0xdesign 70-80%, nextlevelbuilder 60-70%, jakubkrehel and Leonxlnx 60% (250 to 150ms, 200 to 120ms). We accept the whole 60-80% band: 80% for large surfaces, 60% for small popups. Jakubantalik keeps reversible motions symmetric (250ms both ways) and mickadesign steps exits down one fixed tier. We accept symmetry only for the reversible cases listed under unless. NN/g gives the same direction: a popup takes 300ms to appear and 200-250ms to leave. Material 1 gives 225ms entering and 195ms leaving. Since 2026-12-23 the basis is `consensus`: research gives the direction, and the 60-80% band comes from practitioners.
- **MOT-16** Choose easing by role: ease-out for entering and responding, ease-in-out for moving on screen, ease for colour, linear for constant motion.
  Material 3 assigns accelerating curves to elements leaving the screen; this rule uses ease-out for exits. See MOT-17 and MOT-132.
- **MOT-17** Never put ease-in on an entrance or on anything answering input, and default exits to ease-out as well.
  This is the sharpest split in the topic. emilkowalski, kemiljk, Dammyjay93, jakubkrehel and one ibelick rule ban ease-in and use ease-out for exits. raphaelsalaja, Owl-Listener, nextlevelbuilder, MengTo and ibelick's own recipes use ease-in for exits; vercel-labs calls it a deliberate exception. We default to ease-out because a dismissal is user input and must respond on the first frame; ease-in survives only on exits short enough (<= 150ms) that the slow start cannot be seen. Second-round sources split the same way: filipwojda and kemiljk avoid ease-in; nutlope, wshobson, bencium, PrototyperAI, oil-oil, mickadesign and rossark0 put an accelerating curve on exits. Position unchanged. Primary sources: Material 1 and Material 3 specify accelerating (ease-in) curves for elements leaving the screen. NN/g says ease-in exits are sometimes used but can feel unresponsive. The entrance half is supported by both; the ease-out exit default is practitioner preference.
- **MOT-18** Replace the built-in easing keywords with stronger custom curves stored as tokens.
  The preferred ease-out differs: cubic-bezier(0.23, 1, 0.32, 1) (emilkowalski, kemiljk, Dammyjay93, 0xdesign), cubic-bezier(0.16, 1, 0.3, 1) (ibelick, pbakaus, MengTo), cubic-bezier(.2,.8,.2,1) (Leonxlnx) and the Material-style cubic-bezier(0.2, 0, 0, 1) (Owl-Listener, jakubkrehel). All are strong decelerations. We standardise on the first as the most cited; a project that already uses the second keeps it. Use one, never a mix. Jakubantalik, oil-oil, filipwojda, elayadesign and Leonxlnx standardise on cubic-bezier(0.22, 1, 0.36, 1), a slightly softer ease-out. We keep (0.23, 1, 0.32, 1) as the token and accept either. nutlope/hallmark sets ease-in-out to cubic-bezier(0.65, 0, 0.35, 1) in all 50 themes, a gentler curve. We keep cubic-bezier(0.77, 0, 0.175, 1) as the token; a project that already uses the other keeps it.
- **MOT-132** When building for Material Design 3, use its emphasized easing set for most transitions and the standard set for small utility ones: decelerate to enter, accelerate to exit.
  Material accelerates exits; MOT-17 defaults exits to ease-out. Follow Material inside Material products.
- **MOT-22** Never start an entrance from scale(0); start from scale 0.95-0.98 with opacity 0.
  Start scale varies: emilkowalski 0.9-0.97 (0.95 typical), Dammyjay93, kemiljk, ibelick and 0xdesign 0.95, jakubkrehel 0.96-0.97 for small popups and 0.98-0.99 for modals, MengTo 0.98, raunofreiberg about 0.8 for dialogs. We use 0.95-0.98 scaled inversely to surface size, following jakubkrehel's reasoning that a large surface moves more pixels per unit of scale. PrototyperAI enters centred dialogs from scale 1.02 and allows a floor of 0.85 for small elements. Jakubantalik treats anything below about 0.9 as a zoom. We keep 0.95-0.98 from below.
- **MOT-24** Set transform-origin on popovers, dropdowns, menus and tooltips to the trigger; keep modals centred.
  nextlevelbuilder suggests modals also animate from their trigger. emilkowalski, vercel-labs, kemiljk, Dammyjay93 and 0xdesign keep modals centred because a modal is not anchored to anything. We keep modals centred.
- **MOT-25** Move elements only far enough to show direction: 4-16px for UI, the element's own size for edge sheets.
  jakubkrehel allows 8-32px for most elements, 0xdesign 8-16px, Leonxlnx 6px for menus and 12px for entrances, MengTo 12-24px. We use 4-16px inside product UI and keep 12-24px for page-level entrances.
- **MOT-26** Send an element out along the path it came in on, with equal or smaller travel and a shorter duration.
  raphaelsalaja wants the exit to be the exact reverse of the enter. jakubkrehel and ibelick want exits visibly smaller (a 6px shift against a 12px entrance). We require the same path and allow reduced distance, which satisfies both.
- **MOT-29** Slide edge-attached drawers and sheets by their full size on a long, strongly decelerating curve.
  emilkowalski runs sheets at 500ms on cubic-bezier(0.32, 0.72, 0, 1); jakubkrehel uses 350ms ease-out or a 0.45s bounce-free spring; 0xdesign groups drawers with modals at 200-300ms. We accept 350-500ms and prefer the emilkowalski curve, since it matches the platform sheet users already know.
- **MOT-30** Give occasional surfaces both an entrance and an exit, and keep the element in the DOM until its exit finishes.
  benjitaylor and nextlevelbuilder want every change to carry a transition. raunofreiberg and jakubkrehel say to skip motion on list mutations and whenever an exit adds no information. We require transitions on occasional surfaces only and let the frequency rule decide the rest.
- **MOT-33** Use @starting-style for mount entrances and transition-behavior: allow-discrete for elements toggled from display: none.
  Corrected against MDN transition-behavior: was 'write allow-discrete as its own declaration'; the shorthand accepts it per property. Support status added.
- **MOT-34** Take an exiting element out of layout flow at removal so its neighbours close the gap while it fades.
  benjitaylor, moguzbulbul and mickadesign open the gap first and land the newcomer second. We move both together in product UI and allow gap-first only in explainers and banners.
- **MOT-35** Animate height only for collapses and accordions, to a measured pixel height, within 200-270ms.
  Leonxlnx forbids animating height, width, padding and margin outright; kemiljk says to use FLIP or view transitions instead. emilkowalski, jakubkrehel and raphaelsalaja allow measured height for collapses. We allow that single case because no transform can reflow the content below an accordion. Jakubantalik, oil-oil and nutlope prefer the grid-row or interpolate-size technique over measuring; mickadesign and raphaelsalaja measure in JS motion libraries. Both satisfy the rule; pick by whether a library already owns the element. Corrected against MDN interpolate-size: was presented as a general CSS option; it is experimental with limited availability.
- **MOT-38** Crossfade icon swaps with scale from 0.25, opacity and 4px blur over 300ms with no bounce.
  jakubkrehel and ibelick give scale 0.25 with blur 4px; 0xdesign gives scale 0.5 with blur 7px. We use the two-source values. mickadesign runs the swap as an 80ms tween to scale 0.6; oil-oil uses scale 0.85-0.88 over 120ms. Use those faster, shallower values on controls pressed many times a day.
- **MOT-84** Reserve the View Transitions API for navigation-level changes, and use transitions or springs for anything the user can interrupt.
  raphaelsalaja also uses view-transition-name: match-element for sibling reflow inside a page; ibelick limits the API to navigation. We allow in-page use only for one-shot changes nobody needs to cancel. Support status added from MDN and Chrome documentation.
- **MOT-87** When only size or position changes, morph the frame and show the new content at once; crossfade only when content is replaced.
  Level lowered from must: single-source technique, and nothing breaks when it is ignored.
- **MOT-90** When a container changes aspect ratio, never tween width and height or scale non-uniformly; use uniform scale plus an animated clip.
  Level lowered from must: no credible or primary source backs this technique; it is one author's preference.
- **MOT-41** Scale pressable elements to 0.97 on :active over 100-160ms ease-out, and never below 0.95.
  Press scale is 0.96 for jakubkrehel, ibelick and raunofreiberg; 0.97 for emilkowalski, Dammyjay93 and kemiljk; 0.98 for raphaelsalaja; 0.985 for Leonxlnx; one ibelick rule uses 0.99-0.995 on primary actions. All agree on a 0.95 floor. We take 0.97 as the midpoint and accept 0.96-0.98. A project that already uses one value everywhere keeps it. PrototyperAI scales a dragged slider thumb to 0.85 and oil-oil sets an absolute floor of 0.85. We keep 0.95 as the floor for anything pressed. Corrected 2026-12-23: the press values for checkboxes, radios, switches, menu items, tabs, cards and links had no vetted source and were cut.
- **MOT-45** Keep hover movement tiny: lift linked cards 2px, zoom media at most 1.03 inside a clipped frame.
  Leonxlnx fixes card lift at 2px and photo zoom at 1.02-1.03; MengTo allows a 2-6px lift but caps media at 1.02; nextlevelbuilder keeps subtle hovers under 2px. We use 2px and 1.03 as upper limits. Jakubantalik publishes a pointer-tracked 3D tilt recipe and bencium allows a 4px lift with scale 1.02. We keep no tilt and 2px in product UI. Settled 2026-12-22 against MOT-11: the media zoom was 600ms in and 400ms out, from practitioners only. MOT-11 is a must and caps hover feedback at 200ms, so those times were dropped. The pair that replaced them had no source either and was cut on the same day. MOT-11 and MOT-13 set the timing.
- **MOT-47** On interruption, start the new animation from the element's current on-screen value and, with a spring, its velocity.
  Corrected against CSS transition behaviour and Apple's spring guidance: was 'CSS transitions and springs retarget automatically'. Only springs carry velocity across an interruption. Corrected again 2026-12-23: the rule now asks for velocity only with a spring, since an interrupted CSS transition restarts its easing curve.
- **MOT-48** Set final state in code directly, and never rely on an animation-end event for correctness.
  oil-oil ends overlay exits on transitionend with a fallback timer. We accept the event only with that timer, because the event never fires when the transition is skipped.
- **MOT-49** Use springs where the user supplies velocity or the object has weight; use duration curves for system state, colour and opacity.
  raphaelsalaja requires springs for anything interruptible, including toggles. ibelick requires a short ease-out for toggles and toasts and rejects springs there. Both object to the same failure: restarts and wobble. We use springs only where velocity exists; CSS transitions already retarget for simple toggles. mickadesign uses springs for every enter; oil-oil warns that zero-velocity springs as a site-wide default feel soft and prefers an exponential ease-out at about 320ms. We side with oil-oil.
- **MOT-50** Default springs to zero bounce; allow bounce 0.1-0.3 only after a drag release or on a rare celebratory moment.
  ibelick, pbakaus, MengTo and Leonxlnx ban bounce in product UI. emilkowalski allows 0.1-0.3 after a drag. joshpuckett starts from bounce 0.2 and Owl-Listener ships an overshoot token, cubic-bezier(0.34, 1.56, 0.64, 1), for playful touches. We default to zero and tie bounce to user-applied force, the most specific condition offered. mickadesign gives dialogs and side panels bounce 0.12 and Jakubantalik uses overshoot curves for badge pops and hover-out. We allow overshoot only on small objects and never on a close. Apple's spring guidance matches: bounce 0 is the default and most versatile, about 0.3 suits the end of a gesture, above 0.4 is used with caution.
- **MOT-95** Place a sliding selection indicator with transitions suspended on first render, resize and font load; animate it only on selection change.
  nutlope resizes the indicator with scaleX to avoid layout; emilkowalski animates real width because scaleX distorts rounded ends. Use width for rounded pills and scaleX for plain underlines.
- **MOT-96** Lift a toast a short distance from its docking edge, dismiss it faster, and move the rest of the stack with transforms.
  MOT-29 keeps the full-height translateY(100%) toast at 400ms; Jakubantalik and oil-oil use a 12-16px rise. Use full travel for edge-attached toasts and the short rise for floating ones.
- **MOT-98** On check, fill the box first and then draw the tick after a short delay; on uncheck, fade out fast.
  No credible or primary source backs this; treated as opinion.
- **MOT-104** Advance a carousel by sliding the old and new slides together in one direction, and never auto-advance under reduced motion.
  Corrected against WAI-ARIA APG and WCAG 2.2.2: was 'pause on hover and focus' with no stop control.
- **MOT-56** Stagger grouped entrances 30-50ms per item and finish the whole group within about 300ms.
  Step size ranges widely: raphaelsalaja caps at 50ms, Owl-Listener, nextlevelbuilder and 0xdesign give 30-50ms, emilkowalski and Dammyjay93 30-80ms, benjitaylor 40-80ms, MengTo 40-90ms, jakubkrehel and ibelick 100ms for hero chunks. Total caps run from 300ms (emilkowalski) to 500ms or 700ms (Owl-Listener, which states both). We use 30-50ms and 300ms in product UI, the overlap of the stricter sources, and allow the larger values only for first-load heroes. bencium allows 50-150ms per item and nutlope a 500ms total. We keep the 300ms product total.
- **MOT-67** Do not apply a fade-up or reveal-on-scroll to every section, card or row.
  Leonxlnx bans scroll-triggered reveals outright and emilkowalski removes blanket fades even on marketing pages. MengTo and nextlevelbuilder publish reveal recipes (20-30% trigger, 300-600ms). We ban the blanket pattern and keep the recipe values for the one or two reveals a page may justify. oil-oil and filipwojda choose a different entrance per content type (cards settle, lines draw, images unmask from clip-path with scale 1.06-1.08). That is still a reveal on every section, so the cap applies; use their forms for the one or two reveals kept.
- **MOT-69** Keep native scrolling: never hijack the wheel, and derive scroll-linked state from scroll position alone.
  NN/g testing found scrolljacking disoriented most participants and concluded it causes more pain than benefit. MengTo's editorial-portfolio-chapters article holds scrolling briefly at each chapter so fast wheel input cannot skip it, keeping the hold short, cancelable and off on touch. We allow no holds: a hold works against the user's own input, and a resting plateau in the scroll length (MOT-113) gives the pause without capturing the wheel. Settled 2026-12-22 against PRF-48: this rule computed progress from scrollY, which PRF-48 forbids for animation. The research behind MOT-69 covers scrolljacking, not how progress is read, while PRF-48 cites the platform documentation, so progress now comes from a scroll timeline. Corrected 2026-12-22 by the fact check: where no timeline is available the position may be read once per frame, as VIS-26 allows; only scroll listeners stay banned.
- **MOT-70** Cap parallax displacement at 5% of the element's size and never apply it to body text.
  MengTo's documentary and editorial recipes cap parallax below 5%, while its cinematic recipes move layers 16-18% of the viewport; nextlevelbuilder allows 5-15%; Leonxlnx forbids moving text at a different speed from the page. We use the 5% cap, the value that respects vestibular comfort and keeps text fixed. nextlevelbuilder also suggests 3-5 graded layers and bencium 5-20px. We keep the 5% cap and switch parallax off on phones. The 5% figure is one practitioner's cap. WCAG 2.3.3 names parallax as non-essential motion users should be able to disable.
- **MOT-105** Write the finished layout as base CSS and gate scroll-driven animation behind @supports (animation-timeline: view()) and a no-preference motion query.
  Corrected against MDN animation-timeline: was 'animation-duration: 1ms for Firefox'; MDN shows the 1ms duration without tying it to Firefox, and now lists the feature as Baseline 2026.
- **MOT-108** Where scroll timelines are unsupported, fall back to a one-time IntersectionObserver reveal, never a scroll listener or polyfill.
  Scroll-driven animations became Baseline in October 2026 per MDN; the fallback now serves older browser versions.
- **MOT-115** Build a marquee by translating exactly half a duplicated track including half a gap, and pause it with animation-play-state.
  No credible or primary source backs this; treated as opinion.
- **MOT-117** Give anything that moves on its own for more than 5 seconds beside other content a visible pause control.
  Corrected against WCAG 2.2.2 Understanding: exemption was 'loaders and progress indicators that end when the work ends'; the criterion exempts essential motion and loaders shown alone.
- **MOT-73** Under prefers-reduced-motion, remove translate, scale, rotate and parallax, and keep opacity and colour transitions.
  Owl-Listener sets all duration tokens to 0-1ms at :root; emilkowalski says never to strip all transitions. Owl-Listener's second rule agrees that fades and essential progress stay. We remove movement and keep opacity and colour, handled centrally (MOT-75). wshobson also zeroes the duration tokens. Position unchanged. Standards status: prefers-reduced-motion is Baseline since January 2020. WCAG 2.3.3, which asks that interaction motion can be disabled, is Level AAA. Its definition of motion animation excludes colour and opacity changes, which supports keeping fades.
- **MOT-77** Animate transform and opacity by default, and move layout with FLIP or view transitions.
  web.dev measured a top/left animation dropping 50% of frames against 1% for the transform version.
- **MOT-79** Disable all transitions for the frame in which the theme switches.
  oil-oil takes the opposite route: colour transitions exist only during the switch, through a temporary class for about 200ms or one view transition. We keep the instant switch; if a theme fade is wanted, use that scoped class and never a permanent global rule.
- **MOT-119** To replay a CSS animation, remove its class, force a reflow, then add the class back.
  Level lowered from must: the reflow method is one of several working ways to restart an animation.
- **MOT-125** Let users switch off motion triggered by their own interaction, unless that motion is essential.
  Level AAA, so a recommendation and not an AA requirement. MOT-73 gives the implementation.
- **MOT-21** When an animation feels slow, shorten its duration before changing its curve.
  mickadesign/fluid-functionalism holds a select open 300ms and a date picker 200ms after a pick so the check is seen. We close at once (INT-124) and add no delay; the trigger shows the new value. mickadesign/fluid-functionalism arms a hover-peek sidebar after 150ms and closes it 250ms after the pointer leaves, on one shared timer. We keep about 80ms as the intent delay (MOT-94) and set no figure for peek panels.
- **MOT-02** Set the amount of motion by how often the user triggers the element, and give actions used 100+ times a day none.
  Appllama/appllama-skills (tier C) uses the same four frequency bands, but for actions met 100+ times a day in a native app (tab switch, keyboard, scroll, back) it says the platform default and nothing else, where we say none. Resolved: MOT-02's 'none' is about motion the product adds, and its `unless` now keeps animations the platform supplies on standard components. Apple's HIG Motion page supports this: system components include motion automatically, and its advice against motion on frequent interactions is about motion the app adds. Android's predictive back documentation agrees: its back-to-home, cross-task and cross-activity animations are system animations.
- **MOT-66** Give a marketing page one authored motion moment, and leave the rest still.
  MengTo's editorial-portfolio-chapters article ends a page with a custom cursor (a dot and a trailing ring) and a magnetic call to action, limited to fine pointers and switched off under reduced motion. We keep no replaced cursor and no magnetic button on marketing pages; its gating matches what we ask of any pointer-following effect. Corrected 2026-12-23: nobody backs a second moment on a long page, so it was cut.
- **MOT-114** Enable smooth scrolling only under a no-preference motion query and fine pointers, and set scroll-behavior: auto where script drives scroll position.
  MengTo's horizontal-scroll-scenes glides for 0.9 to 2.4s to a nearby scene and, on longer jumps, hides the trip under a veil and plays only the last 2.6s. We jump at once beyond one viewport, because the visitor asked to arrive; under reduced motion the recipe jumps too.
- **MOT-15** Define 4-6 duration tokens and 3-4 easing tokens once, and use only those.
  MengTo's Folvra stylesheet (neoclassical-ledger-ui, painted-product-showcase, scroll-scrubbed-object-handoff) hand-tunes eight ease-out curves and more than twenty durations and delays inline, with no tokens (checked 2026-12-08). We keep 3-4 easing and 4-6 duration tokens, so the same kind of motion shares one curve.

## Interaction
- **INT-01** Give every interactive component default, hover, focus-visible, active and disabled states, plus loading and error states when it triggers async work.
  Dammyjay93 and julianoczkowski list five states, pbakaus seven, 0xdesign and MengTo nine. We require five on every control and add loading, error, selected, success and empty only where the flow can reach them. nutlope lists eight states, adding success; it fits the same split.
- **INT-02** Resolve overlapping states in one fixed order: disabled, then loading, then active, then focus, then hover, then default.
  arla6ka orders disabled, invalid, focus, pressed, hover, selected, putting focus above pressed. We keep pressed above focus because a press is the newer event, and adopt its rank for invalid. No primary source defines a state precedence and no credible source backs this one, so it is offered as a house convention. Level lowered from should. MengTo ranks loading above selection, selection above focus and focus above hover when states share one accent. We leave selected out of the order: it persists and combines with focus and hover, and the focus ring always shows on a selected item.
- **INT-06** Show press feedback on pointer-down, within 100ms, on every pressable element.
  emilkowalski and 0xdesign prescribe scale(0.97); nextlevelbuilder says pressed states must leave layout bounds alone and shows scale(0.95). Transform does not affect layout, so both hold. We use 0.97 because two sources agree and it stays subtle on large buttons. fluid-functionalism rejects scale on full-width buttons, where 3% is many pixels, and collapses the surface by 1px per side. We keep scale as the default and accept the 1px collapse for buttons wider than about 300px.
- **INT-09** Make a disabled control look disabled and actually block activation, using the disabled or aria-disabled attribute plus a visual change beyond colour.
  ibelick adds pointer-events: none to disabled controls; MengTo and kemiljk want the reason explained. pointer-events: none blocks the explaining tooltip and the not-allowed cursor, so we block activation with the attribute and keep pointer events. raphaelsalaja/skill and arla6ka ban tooltips on disabled buttons because disabled elements fire no hover or focus events. We now prefer adjacent text and allow a tooltip only on aria-disabled controls that stay focusable. GOV.UK Design System advises avoiding disabled buttons where possible because they have poor contrast and confuse some users; the unless clause already prefers an enabled control.
- **INT-13** Use at most one filled primary button per view, and style every secondary action in one quieter style.
  Apple HIG allows one or two prominent buttons per view; arla6ka, unicef and the first-round sources allow one per group. We keep one, since a second filled button removes the hierarchy. GOV.UK Design System says to avoid more than one default button on a page. Apple HIG allows one or two prominent buttons per view. We keep one. Corrected 2026-12-23: exactly one became at most one, because a page may have no main action. The limit of two buttons side by side had no source and was cut the same day.
- **INT-14** Give destructive actions a danger colour and place them apart from the primary action.
  Apple HIG reserves red for destruction the person did not explicitly ask for, so a deliberate Empty Trash confirms in normal style; arla6ka prefers a red edge and text over a red fill. We keep a danger colour on every destructive control and accept outline or text styling.
- **INT-81** Confirm a clipboard copy on the button itself, only after the write resolves, then revert after about two seconds.
  fluid-functionalism resets after 2000ms; nutlope after about 2500ms. Either works; we give the range.
- **INT-15** Give every target a hit area of at least 24x24 CSS px, extending small visuals with padding or pseudo-elements.
  vercel, kemiljk and Owl-Listener set a 24px web floor with 44px on touch; userinterface-wiki says 32px; jakubkrehel says 40px on dense desktop; others say 44px everywhere. We use 24px as the hard floor because it is WCAG 2.5.8, 44px for coarse pointers, and recommend 32-40px on desktop where space allows. Second round: raphaelsalaja/skill and transitions.dev repeat the 24px floor with 40px desktop and 44px touch targets, and Apple HIG holds 44pt. The position stands. Corrected against WCAG 2.2: the 44px touch figure was listed beside WCAG 2.5.8 with no level. It comes from WCAG 2.5.5 (AAA) and Apple HIG; AA needs 24px. Settled 2026-12-22 against A11-49: 44px on touch was a must here and a should there. WCAG requires only 24px at AA and Apple's own minimum on iOS is 28pt, so 24px stays the must and 44px is the should in A11-49. LAY-58's check follows.
- **INT-21** Set overscroll-behavior: contain on modals, drawers, menus and other inner scroll containers.
  emilkowalski sets overscroll-behavior: none on html and body for app-like pages; vercel limits that to fine pointers because it removes pull-to-refresh and swipe navigation on phones. We require contain on inner scrollers only, and allow none on the root only inside @media (pointer: fine).
- **INT-22** Do not autofocus an input on touch devices; autofocus only on desktop views that have one primary input.
  Owl-Listener says to autofocus the search field when a search view opens; vercel and raunofreiberg ban autofocus on touch. Both hold if focus follows a user tap that asked for search, so we allow that case and ban autofocus on page load for touch.
- **INT-26** Start a drag only after the pointer moves about 10px, then lock the axis and track from there.
  jakubkrehel starts panning at 3px, 0xdesign uses 5px, emilkowalski about 10px, Owl-Listener 10-15px. We use 10px for touch because two sources converge there and fingers jitter more than mice, and accept 3-5px for fine pointers. Second round: raphaelsalaja/skill starts at 3px and locks the axis at 10px, Apple HIG shows the drag image after about 3pt, emilkowalski sets a 10px activation offset in native scroll views, and oil-oil fires long press at 380ms. All fit the split by pointer type; we keep 500ms as the long-press default.
- **INT-30** On release, commit a dismissal when either distance or velocity passes its threshold, then settle with a spring seeded by release velocity.
  oil-oil picks the resting point by projecting release velocity to a landing position and rejects a halfway test. Projection is distance plus velocity in one formula, so we keep the two thresholds as the simple form and accept projection for multi-detent sheets. Corrected: 0.11 px/ms was glossed as about 500 px/s. It equals 110 px/s; 500 px/s is a separate, stricter threshold from another source. Settled 2026-12-22 against MOT-53: this rule dismissed at 110 px/s, at 40-50% of travel or at 120px, on one or two practitioners. MOT-53 rests on three or more, so both rules took 500 px/s, 200px or 40% projected travel. Corrected 2026-12-22 by the fact check: 200px and 40% have no primary source, while 500 px/s and half the travel are both tests in Material's Android BottomSheetBehavior, which adds others unless told to skip them. Both rules now use those two. Vaul lets go at 0.4 px/ms or 25%, Sonner toasts at 0.11 px/ms or 45px.
- **INT-83** Show a translucent preview of the dragged content once the drag starts, with a count badge when several items move.
  raphaelsalaja/skill sets preview opacity at 0.8; nutlope uses a 0.5 ghost. We give the range and prefer 0.8 when the preview carries readable text.
- **INT-86** Show one sheet at a time, and give a resizable sheet a grabber that responds to tap.
  Apple HIG defines medium and large detents plus custom ones, one sheet at a time, and a grabber that cycles detents on tap. The cap of three heights was ours and was cut on 2026-12-23.
- **INT-35** Give every input a visible, programmatically linked label, and never use the placeholder as the label.
  WCAG 3.3.2 (A) requires labels or instructions but does not name placeholders. The ban on placeholder labels rests on Nielsen Norman Group and GOV.UK research. NN/g calls floating labels a compromise that still falls short.
- **INT-36** Stack each field as label, then format hint, then input, then error text, in a single column.
  Owl-Listener puts the format hint between label and field; nextlevelbuilder and 0xdesign put helper text below the field. We place the hint above the input so it is read before typing and stays visible above the mobile keyboard, and keep the line below for errors. GOV.UK Design System puts the error message above the input, between the hint and the field. We place it below, where Nielsen Norman Group also accepts it, and require only that it sits next to the field.
- **INT-37** Set type, inputmode, autocomplete, enterkeyhint and spellcheck to match what each field collects.
  nextlevelbuilder lists type="number" for numeric data; jakubkrehel reserves it for true quantities and uses type="text" with inputmode="numeric" for codes, PINs and card numbers. We follow jakubkrehel because number inputs add spinners, drop leading zeros and can change on scroll. Second round: raphaelsalaja/skill also limits type="number" to stepped counts. The position stands.
- **INT-39** Wrap fields in a form element with a real destination and a submit button so Enter submits.
  fluid-functionalism sends a chat message on Enter and adds a newline on Shift+Enter. We keep Cmd/Ctrl+Enter for form textareas and treat the chat composer as the stated exception.
- **INT-40** Validate a field when the user leaves it, then re-check on each keystroke only while that field shows an error.
  vercel, jakubkrehel and kemiljk validate on submit, with kemiljk adding on-change for fields already in error; 0xdesign, Owl-Listener, nextlevelbuilder and ibelick validate on blur. We combine them: blur for first feedback, submit as the backstop, live re-checking only after an error exists. Second round: raphaelsalaja/skill shows errors first on submit, nutlope on blur, and Apple HIG checks emails on blur but new usernames and passwords while typing. We keep blur first and allow live checks for availability and password rules. Baymard and Nielsen Norman Group testing supports this exact pattern. GOV.UK tells services to validate on submit, which stays an acceptable simpler option. mickadesign/fluid-functionalism lets the focus colour replace the error colour on an invalid field while it has focus. We keep the error styling and aria-invalid until the value passes.
- **INT-41** Keep the submit button enabled until a request is in flight, and show what to fix when it is pressed.
  Apple HIG keeps Continue inactive until required data is present (Entering data), and its Sheets illustrations show an inactive Done on unfinished steps. We keep submit enabled on the web because a dead button gives no reason, and accept the HIG pattern in native sheets.
- **INT-42** While a submission runs, ignore repeat activations, keep the label visible beside a spinner, and hold the button width.
  vercel, raunofreiberg, pbakaus and nextlevelbuilder set native disabled during the request; jakubkrehel uses aria-disabled with a handler guard because disabled on the focused button drops focus to body. 0xdesign swaps the label for a spinner; jakubkrehel keeps the label. We follow jakubkrehel on both for keyboard and screen reader users. Second round: raphaelsalaja/skill and arla6ka both use aria-disabled over disabled while pending. The position stands.
- **INT-43** Show each error as text next to its field, linked with aria-describedby and aria-invalid, and focus the first invalid field after failed submit.
  GOV.UK Design System shows an error summary for every failed submit, even with one error, and moves focus to it. We focus the first invalid field for one or two errors and the summary from three. Corrected 2026-12-23: the rule put the message below the field. GOV.UK puts it above the input and WCAG names no place, so the rule says next to it.
- **INT-44** Keep every entered value when a submission or request fails.
  Added the password exception from the GOV.UK passwords pattern.
- **INT-46** Accept input in any reasonable format, trim it, and normalise it yourself instead of blocking keystrokes.
  userinterface-wiki wants free-form entry even for dates ("jan 15 2024"); Owl-Listener bans free-text dates and asks for masks on phone and card fields. We accept free text wherever parsing is unambiguous and use structured date inputs because day and month order differs by locale. Second round: raphaelsalaja/skill lets date fields accept typing with any separator and shows the month by name, with a calendar only for dates within a year. That resolves the ambiguity by display, so typed dates are fine when echoed back as "11 Oct 2026".
- **INT-47** Mark required and optional fields both, in text or with an explained asterisk, and use one convention across the product.
  nextlevelbuilder and ibelick say to mark required fields; 0xdesign and Owl-Listener say to mark optional ones when most are required. We mark the minority, and always set the required attribute so assistive technology knows either way. Second round: raphaelsalaja/skill marks every required field with an aria-hidden asterisk and rejects a single "all fields required" note; arla6ka marks the rarer kind. We stay with the minority rule. Corrected against Baymard and Nielsen Norman Group: was "mark whichever is the minority". Baymard tests favour marking both; NN/g says always mark required fields and rejects optional-only marking and "all fields required" notes. GOV.UK marks optional only and bans asterisks, kept as the exception.
- **INT-90** Pick the choice control by option count: radios for up to four, a select for five to ten, a searchable combobox beyond.
  Corrected against Baymard: was radios for 2-3, select up to 15. Baymard advises against selects with fewer than 5 or more than 10 options. GOV.UK Design System treats select as a last resort and prefers radios.
- **INT-120** Preselect a radio option only when one safe, common default exists; otherwise leave the group empty and offer a neutral option.
  GOV.UK Design System says never preselect, because users miss the question or submit a wrong answer. Nielsen Norman Group says preselect one in most cases and accepts none where a default would presume. We split by risk.
- **INT-51** Show no loading indicator for the first 300ms, and once one is shown keep it visible for at least 300ms.
  emilkowalski and nextlevelbuilder set the threshold at 300ms; vercel gives 150-300ms delay plus a 300-500ms minimum; 0xdesign and one Owl-Listener file start subtle indicators at 100ms; another Owl-Listener file says nothing under 400ms. We use 300ms because three sources converge there and adopt the vercel minimum-visible time. Second round: raphaelsalaja/skill delays 200ms and holds 400ms, fluid-functionalism delays 160ms, MengTo skips anything under 150ms and holds 400-600ms. All sit inside the existing ranges. Nielsen Norman Group sets the outer bounds: no indicator under about 1 second, a looped indicator for 2 to 10 seconds, percent-done beyond 10. The 300ms figures are practitioner values inside those bounds.
- **INT-52** Use a skeleton that matches the final layout for loading regions, and reserve spinners for buttons and small inline waits.
  Nielsen Norman Group reserves skeletons for full-page loads under 10 seconds and suggests a spinner for a single module. Ten practitioner sources also use skeletons for regions; we follow them.
- **INT-57** Apply reversible actions immediately with an Undo, and reserve confirmation dialogs for irreversible ones.
  ibelick says to confirm before any deletion; kemiljk, Owl-Listener and nextlevelbuilder prefer Undo for anything reversible. We choose Undo for reversible actions because four sources agree and habitual confirm dialogs stop protecting anyone. Second round: Apple HIG also rules out alerts for common undoable actions even when destructive. The position stands. Settled 2026-12-22 against INT-59 and A11-85: this rule let an Undo toast leave after 5s, and nutlope gives a 5-10s undo window. Both other rules are musts, and A11-85 rests on WCAG 2.2.1, so a toast that holds Undo stays until dismissed.
- **INT-58** In a confirmation for an irreversible action, state exactly what will be lost and label the button with the action.
  emilkowalski offers a 2s hold-to-confirm in place of a dialog; jakubkrehel requires typing the name for the highest-stakes deletions. We use the dialog with typed confirmation for account-level deletion, and allow hold-to-confirm for lesser destructive actions when a keyboard path exists. Second round: oil-oil sets the hold at 450ms against emilkowalski's 2s. We suggest 450ms for minor destructive actions and 2s for major ones.
- **INT-59** Keep errors, and toasts that carry an action, visible until dismissed; auto-dismiss only plain confirmations, after at least 5 seconds.
  Owl-Listener and nextlevelbuilder set toast duration at 3-5 seconds; jakubkrehel sets a 5 second minimum and no timeout for errors or actions. We take 5s as the floor, which satisfies both and gives slower readers time. Second round: raphaelsalaja/skill and nutlope give 4-6s for routine toasts and the Sonner default is 4s. We keep the 5s floor, inside both ranges.
- **INT-98** Treat a timed-out payment, upload or destructive request as an unknown outcome, never as a failure.
  No credible practitioner source backs this rule. It is kept at must on the strength of the IETF Idempotency-Key draft and Stripe API guidance: after a timeout the client cannot know whether the server acted.
- **INT-104** When the user stops a streaming response, cancel the request at once, keep the partial text, and mark it as stopped.
  No credible source or primary standard backs this rule, so it is offered as a house convention. Level lowered from must.
- **INT-65** Delay the first tooltip, then open neighbouring tooltips at once with no animation while one is already showing.
  nutlope delays hover tooltips 800-1000ms; oil-oil uses about 260ms. We keep 300-500ms, where five sources sit, and accept longer delays on dense marketing pages.
- **INT-68** Make sliders fully keyboard operable.
  Corrected against WAI-ARIA APG: Shift+Arrow and the ten-step size were listed as if standard. APG requires arrows, Home and End, and makes Page Up and Page Down optional. Apple HIG (Panels, macOS) prefers sliders and steppers to typed input in floating panels because typing takes more steps. We agree the slider can lead. Corrected 2026-12-23: APG does not mention typed entry and WCAG does not require it, so it is optional here.
- **INT-106** Build blocking overlays on the native dialog element opened with showModal, and menus, tooltips and toasts on the popover attribute.
  Corrected against MDN: tooltips and toasts were grouped under popover="auto", which would close an open menu. They use hint and manual.
- **INT-107** Lock page scroll behind a modal with CSS overflow rules, never by setting position: fixed on body.
  joe-bell documents a touchmove preventDefault lock for iOS with exceptions; raphaelsalaja/skill bans it. We use the CSS lock and list the exceptions in INT-21 for legacy code.
- **INT-108** Allow outside-click dismissal only when closing loses nothing; otherwise close through buttons and Escape, with a confirmation.
  Corrected against the web-features data: the closedby attribute was given with no support caveat. Safari has supported it since 27.3, released on 14 December 2026.
- **INT-155** Show one popover at a time, never open a popover from inside another, and let nothing but an alert appear above a popover.
  Apple allows only an alert above a popover. We also allow a menu or tooltip that belongs to a control inside it, on the web.
- **INT-161** In a two-step pick such as a date range, commit only the finished pick; closing half-way keeps the previous value.
  mickadesign/fluid-functionalism keeps the picker open on the first Escape. We close it, to match A11-26.
- **INT-109** Order dialog buttons by the platform convention, keep that order everywhere, and never make a destructive button the default.
  Corrected against Apple HIG, Microsoft and Nielsen Norman Group: was "Cancel first, primary at the trailing edge" for every platform. That is the Apple order; Windows puts the primary button first. Checked again 2026-12-08: Apple HIG Alerts keeps a destructive action the person chose on purpose (its Empty Trash example) as the Return default, and only rules out making Cancel the default. So 'Return never destroys' is our position, stricter than Apple's.
- **INT-111** Limit tooltips to a short, non-interactive label that also opens on focus, stays open while hovered, and closes on Escape.
  The APG tooltip pattern is still marked work in progress; the binding requirements come from WCAG 1.4.13.
- **INT-112** Place initial focus on purpose when an overlay opens: a menu's first item or search field, a long dialog's heading.
  Corrected against WAI-ARIA APG: was "first enabled row". APG focuses the first item and keeps disabled items focusable.
- **INT-70** Ship interface sound only behind a user setting, honour mute, and default the volume low.
  pbakaus requires explicit opt-in before any sound; userinterface-wiki allows sound by default with an off toggle and low volume. We follow pbakaus for web pages, where audio is unexpected, and allow default-on only in games and media apps.
- **INT-115** Mute any autoplaying video, give it a visible pause control, and never play unprompted sound for more than three seconds.
  Corrected against WCAG 2.2: the why said WCAG sets a three-second limit. WCAG 1.4.2 allows longer audio with a control; the outright ban is our stricter rule.
- **INT-34** Fire at most one haptic per meaningful event, and never as the only feedback.
  Apple defines haptic impact strength by the weight of the colliding objects and asks that each pattern keep its documented meaning. Mapping medium impact to heavy or destructive actions was our convention, not Apple's. It was cut on 2026-12-23, and so was the demand that a haptic fires on the same frame as the visual change.
- **INT-89** Give every button inside a form an explicit type, with type="button" on any that does not submit.
  HTML allows several submit buttons in one form (formaction and formmethod exist for that). The values limited a form to one until 2026-12-23. HTML settles what Enter does: it uses the first submit button in tree order.
- **INT-64** Return focus to the trigger when a menu, popover or dialog closes.
  WAI-ARIA APG and MDN return focus to the trigger when an overlay closes from the keyboard. APG also allows a different target when the workflow makes one more logical. Corrected 2026-12-23: the values also returned it after an outside click. When that click lands on another control, focus now stays there, as HTML's own light dismiss does.
- **INT-54** Never let feedback or new content shift what the user is reading or about to click.
  mickadesign/fluid-functionalism filters a command list without re-ranking it, so rows never move under the pointer. We allow ranked results to reorder as the query changes, because the user's own typing causes the move.
- **INT-03** Wrap hover styles and hover-triggered motion in a media query for hover-capable fine pointers.
  nutlope/hallmark gates no hover style: its 50 theme stylesheets hold 432 :hover selectors and no hover media query, and five themes lift or tilt buttons on hover (checked 2026-12-08). We keep the gate, because a tap on a touch screen leaves the hover style stuck.

## Accessibility
- **A11-05** Use one h1 per page and descend heading levels one step at a time, choosing the level by structure.
  benjitaylor/skills bans heading elements inside embedded demos; the others require headings everywhere. We keep headings for page content and exempt embeds, since an embed must not alter its host outline. Corrected against W3C WAI Headings tutorial: was level must, citing WCAG 1.3.1 (A) and 2.4.6 (AA) as if they required one h1 and no skipped levels.
- **A11-06** Make a skip link the first focusable element whenever navigation or other chrome precedes the main content.
  userinterface-wiki and ui-ux-pro-max rate this as should; taste-skill and jakubkrehel rate it must. We use must because WCAG 2.4.1 is Level A. Corrected against Understanding SC 2.4.1 (A): was worded as if the criterion required a skip link; it requires a bypass mechanism. Corrected 2026-12-23: the claim that only a skip link serves sighted keyboard users was cut, since technique ARIA11 names a browser plugin that lets them use landmarks.
- **A11-15** Expose every visual state as a programmatic state: expanded, pressed, selected, current, sorted, invalid.
  Corrected against MDN aria-current: was only "page" or "step".
- **A11-74** Build accordions and show-more panels with details or hidden="until-found" so find-in-page can open them.
  Corrected against MDN hidden: was display: none only.
- **A11-24** Caption prerecorded video, provide transcripts for audio, always render controls, and never autoplay sound.
  Corrected against WCAG 2.2 SC 1.4.2 (A): added the 3-second threshold; the ban on autoplay sound is our stricter rule.
- **A11-29** Make each composite widget one Tab stop and move within it with arrow keys through roving tabindex or aria-activedescendant.
  jakubkrehel activates tabs on arrow focus when panels render instantly and on Enter when switching is expensive; MengTo's editorial-service-booking skill text asks for arrow-key movement plus Enter and Space selection, but its demo's tab list selects on arrow focus, with a panel that fills at once (checked 2026-12-08). We follow the conditional version, which matches the APG. Corrected 2026-12-23: the rule allowed roving tabindex only. The APG names aria-activedescendant as an equal strategy.
- **A11-31** Draw the focus ring as a solid outline at least 2px thick, offset 2px, shown instantly with no transition.
  raunofreiberg and ui-ux-pro-max draw the ring with box-shadow so it follows the radius; ibelick says never shadow alone. We use outline: it now follows radius and stays visible in forced colours. raphaelsalaja/skill and addyosmani/web-quality-skills also specify a 2px solid outline at 2px offset.
- **A11-32** Give the focus indicator at least 3:1 contrast against the colour beside it: the background for a ring outside the control, the fill for a ring inside it.
  Corrected against Understanding SC 1.4.11 (AA) and 2.4.13 (AAA): was "the browser default ring counts as 1px", which neither document says. Corrected 2026-12-23: the rule asked for 3:1 against every colour next to the ring. Understanding 1.4.11 says a ring outside the control need not contrast with the control as well.
- **A11-35** After client-side navigation, move focus to the new view's h1 or main element.
  jakubkrehel rates this must and targets the h1; ui-ux-pro-max rates it should and targets main. We use should, since no WCAG criterion names it, and accept either target.
- **A11-39** Treat text as large only from 24px regular or 18.66px bold.
  Owl-Listener says 18px regular or 14px bold; ibelick says 24px regular or 18px bold; ui-ux-pro-max says 24px or 18.66px bold. We use the last, which converts WCAG's point sizes correctly. Apple's inspector, per justinwetch/HIGAgentSkills, treats 18pt and up, or bold at any size, as 3:1 text. We keep the WCAG definition on the web, where bold alone earns no lower ratio. addyosmani/agent-skills agrees with 24px and about 18.67px bold. Corrected against Understanding SC 1.4.3 (AA): was "bold meaning weight 700 or more" stated as WCAG; the 700 reading is ours.
- **A11-40** Hold placeholder text to the same 4.5:1 ratio as body text.
  jakubkrehel's APCA guidance aims placeholder and disabled text at Lc 30, well under body text; impeccable requires 4.5:1 for placeholders. We use 4.5:1, since WCAG exempts only disabled text.
- **A11-44** Underline links inside body text, or give them 3:1 contrast against surrounding text plus a non-colour cue on hover and focus.
  Corrected against WCAG Technique G183 as now published: was worded as if the hover and focus cue were part of the technique.
- **A11-45** Test in forced-colours mode and keep system colours; never set forced-color-adjust: none on controls.
  Corrected against MDN forced-colors: was "backgrounds and box-shadows are dropped"; url() background images survive and background colours are replaced.
- **A11-47** Gate releases on WCAG 2 ratios and add APCA Lc values as a second reading on mid-tone and dark surfaces.
  Vercel's guidelines prefer APCA over WCAG 2; jakubkrehel reports WCAG 2 for conformance and adds APCA. We gate on WCAG 2 because WCAG 2.2 and the laws that cite it use its ratio. nutlope/hallmark accepts either 4.5:1 or APCA Lc 60 for body text, and 3:1 or Lc 45 for large text and control edges. We still require the WCAG 2 ratio.
- **A11-48** Make every pointer target at least 24 by 24 CSS px, or keep a 24px clear circle around smaller ones.
  ibelick, interface-design, design-plugin and taste-skill require 44px as a must; jakubkrehel, impeccable and ui-ux-pro-max set 24px as the floor. We use 24px as must, matching WCAG 2.2 AA, and 44px as the touch default. The round-two sources agree: addyosmani, wshobson and rams cite 24px as the AA floor and 44px as recommended.
- **A11-49** On touch layouts give controls a 44 by 44px hit area, extending small visuals with padding or a pseudo-element.
  interface-design accepts 40px as an absolute minimum and ibelick notes systems at 32 to 40px; the rest hold 44px. We keep 44px for touch. design-plugin and taste-skill add an 8px gap, which exceeds the WCAG spacing rule and is kept as the touch default. Corrected against Android Accessibility Help: was "a fingertip covers about 44px", which no primary source states.
- **A11-53** Size text and text-dependent spacing in rem or em, and follow the system text size on native platforms.
  Corrected against Understanding SC 1.4.4 (AA): was worded as if WCAG required rem or em; kept as must because px text ignores the browser font-size setting.
- **A11-55** Never ask for the same information twice in one process; prefill it or offer it for selection.
  ui-ux-pro-max rates this should. We use must because WCAG 2.2 sets it at Level A.
- **A11-56** Place help links, contact details and chat in the same order relative to other content on every page.
  ui-ux-pro-max rates this should. We use must because WCAG 2.2 sets it at Level A. Corrected against Understanding SC 3.2.6 (A): was "same relative position"; the criterion tests relative order.
- **A11-57** Give every animation a reduced-motion variant that removes movement and keeps short opacity and colour changes.
  userinterface-wiki and julianoczkowski allow disabling all animation and transitions; Emil Kowalski, jakubkrehel, kemiljk, impeccable and others keep fades and flag the global kill switch. We keep fades, since instant changes hide feedback. Corrected against Understanding SC 2.3.3 (AAA): the criterion is Level AAA, above the AA floor. Kept as must on the agreement of 12 sources and Apple HIG.
- **A11-61** Give content that moves, blinks or scrolls for over 5 seconds, and anything that auto-updates, a visible pause control.
  Corrected against Understanding SC 2.2.2 (A): was a 5-second threshold applied to auto-updating content, which has none. MengTo's self-playing demos (paper-cinder-transition, pointer-trail-emitter, project-scan-ui, html-demo's step window) stop at the first press or key and show no pause control; only html-demo's own page adds one. We keep the visible control and take the stop on input as well, because nothing tells a screen-reader or switch user that any key stops the motion.
- **A11-62** Avoid full-viewport moving backgrounds and slow oscillation between 0.2 and 0.4 Hz.
  Corrected against Diels and Howarth (2013): was "near 0.2 Hz, about one cycle per 5 seconds". Corrected again 2026-12-23: no source ties brightness jumps to dizziness, so they were cut.
- **A11-63** Choose the announcement by case: none when focus moves there, aria-describedby for field messages, status for updates, alert for urgent errors.
  ui-ux-pro-max announces form errors with an alert role; jakubkrehel reserves alert for urgent messages tied to no control and uses aria-describedby for fields. We use the latter to avoid interrupting speech on every validation. MengTo's editorial-service-booking prompt asks for a polite announcement when a treatment tab is selected, and its demo makes the tab panel a live region. We announce nothing extra when focus moves: the focused tab already speaks its name and selected state, and a live panel reads the whole panel after each arrow key.
- **A11-68** Review each flow twice: keyboard only, then with a screen reader checking every control's name, role and state.
  Corrected against WebAIM Screen Reader User Survey 10: was NVDA with Firefox as the minimum Windows pairing; NVDA and JAWS with Chrome are now more common. Updated 2026-12-23 to the shares in survey 11.
- **A11-69** Run automated accessibility checks on every page and state in CI, and treat a clean result as partial.
  Corrected against the GDS accessibility blog (2017): was "roughly 30 to 40 percent of issues".
- **A11-11** Mirror directional icons in RTL through one mechanism, and leave logos, checkmarks, clocks and media controls unflipped.
  Apple flips icons that show forward or backward motion, including the speaker icon and the volume slider. Apple does not say that media controls stay unflipped. Material Design 3 does: they always run left to right.
- **A11-64** Render live regions empty at page load and change only their text.
  MDN suggests deferring a repeated announcement to a later event-loop task (for example setTimeout) and warns that clear-then-inject timing can be unreliable. The next-animation-frame step is ours.
- **A11-25** When splitting text into spans for animation, keep one unsplit accessible copy of the text and hide the fragments.
  MengTo's scroll-scrubbed word reveal splits the text nodes inside links and emphasis and keeps the elements. We keep links and inline markup unsplit, because hidden fragments inside a link leave it without an accessible name. MengTo's own recipes differ on this. MengTo's editorial-portfolio-chapters article keeps a word-split paragraph readable with aria-label on the paragraph. We put the full sentence in a visually hidden copy beside the fragments, because a paragraph takes no accessible name and screen readers ignore or misread aria-label there.
- **A11-42** Measure contrast on the real surface, at the rendered size and weight, for every state and theme.
  MengTo's scroll-scrubbed word reveal lets unrevealed words sit at opacity 0.12 to 0.3 and checks only the final text. We hold the dim words to the text contrast floor, because scroll position can rest anywhere.
- **A11-86** Move focus only when a new context needs immediate action; never move it because content updated.
  mickadesign/fluid-functionalism moves focus to new content only when the user was driving by keyboard. We do not key focus moves on input modality: focus moves when a new context needs action or its element was removed (A11-80), for every user.

## Performance
- **PRF-01** Measure before and after every optimisation against the Core Web Vitals targets.
  impeccable holds LCP to 2.5s; taste-skill warns at 4.5s and fails at 8s for throttled lab loads. We use the Web Vitals targets for field data and treat the looser tiers as lab-only comparisons between pages. Checked against web.dev: Core Web Vitals thresholds confirmed; added the poor tiers for TTFB and FCP and the mobile and desktop split.
- **PRF-02** Test on a throttled connection with cache disabled, at phone and desktop widths.
  Corrected against Lighthouse config constants: was a 375 by 812 viewport; Lighthouse emulates 412 by 823. The 562.5ms figure is the DevTools-applied form of the 150ms simulated preset.
- **PRF-06** Set page weight budgets and fail the build when the upper tier is exceeded.
  taste-skill allows 450 KiB of JavaScript before warning; addyosmani/web-quality-skills starts at 300 KB compressed. We keep the warn and fail tiers as the gate and list the stricter set as the starting budget.
- **PRF-08** Deliver the result of an action within 400ms, or update the interface optimistically and reconcile later.
  userinterface-wiki sets 400ms as the response threshold; kemiljk, Owl-Listener and ui-ux-pro-max require 100ms. We use both: 100ms to acknowledge, 400ms to show the result. Corrected against Nielsen Norman Group: the why claimed flow breaks at 400ms; NN/g sets that limit at 1.0s. The 400ms target is the Doherty threshold.
- **PRF-09** Show a spinner or skeleton only after about 300ms of waiting, then keep it visible for at least 300ms.
  kemiljk delays indicators 300 to 500ms with a 500ms minimum; Owl-Listener shows none under 400ms; ui-ux-pro-max reserves skeletons for waits over 1s. Corrected 2026-12-23: we used 400ms and a 500ms minimum, which contradicted INT-51. We now use 300ms for both, as INT-51 does, because more sources share the delay. Nielsen Norman Group asks for an indicator on any wait over about 1s, a looped animation for 2 to 10s and percent-done from 10s; our 300ms delay shows it sooner.
- **PRF-13** Never fake progress or delay a finished result to stage an animation.
  Lowered from must: this is a house position. Laws of UX notes that a deliberate delay can raise perceived value, and some products stage short waits on purpose.
- **PRF-16** Prefetch a route or heavy component on signs of intent, and never for every link in view.
  design-plugin, ui-ux-pro-max and Vercel prefetch on hover, focus or mousedown; userinterface-wiki prefers cursor trajectory over hover. We default to hover and focus, which need no library, and allow trajectory as an upgrade.
- **PRF-81** On iOS, draw the first frame about 400ms after a cold launch, behind a matching placeholder, and be interactive when the launch animation ends.
  Checked against Apple: WWDC 2019 sets 400ms to the first frame and interactivity by the end of the launch animation, for iOS; launch screens do not apply on macOS, visionOS or watchOS; the HIG allows a logo on the launch screen only when it is fixed on the first screen.
- **PRF-29** Serve AVIF or WebP at no more than twice the displayed width.
  raphaelsalaja/skill caps images at 1.5 times drawn width times device pixel ratio, which reaches 4.5x on a 3x phone; impeccable and taste-skill cap at about 2x displayed width. We keep 2x, since detail beyond it is rarely visible. Corrected 2026-12-23: the cap of 400 KiB on the hero came from one tier C repository and was cut.
- **PRF-37** Animate transform and opacity by default, and require a stated reason for any other animated property.
  Emil Kowalski, interface-design, design-plugin, kemiljk and MengTo allow only transform and opacity; jakubkrehel adds filter, clip-path and measured height; impeccable warns that transform is not automatically fast. We default to the two and allow the rest with a reason and a measurement.
- **PRF-39** Swap layout animation for cheap equivalents: scale for size, translate for position, clip-path for reveals.
  Corrected against MDN: interpolate-size was listed as an equal option; MDN marks it experimental with limited availability.
- **PRF-40** Animate a shadow by fading a pseudo-element that carries the target shadow.
  Emil Kowalski animates filter: drop-shadow() and says to measure outside Chrome; userinterface-wiki fades a pseudo-element's opacity. We use the pseudo-element, which is compositor-only in every engine.
- **PRF-41** Keep animated blur under 20px, and confine blur and backdrop-filter to small, bounded regions.
  ibelick/skills caps animated blur at 8px; jakubkrehel and MengTo allow up to 20px. We fail at 20px and treat 8px as the target, because cost grows with radius times area.
- **PRF-42** Add will-change only after measuring dropped frames, only on the moving element, and remove it at rest.
  Owl-Listener suggests will-change wherever needed and benjitaylor keeps it on moving text through cleanup; Emil Kowalski, raunofreiberg, impeccable and design-plugin add it only after observed jank and remove it. We follow the measured, temporary use. Corrected against MDN will-change: was an unconditional claim that it creates a stacking context and containing block; the effect depends on the property named. MDN calls will-change a last resort.
- **PRF-46** Keep per-frame work under 16.7ms, and design interactive motion for the 8.3ms budget of 120Hz screens.
  Emil Kowalski designs against 8ms for 120Hz displays; impeccable and ui-ux-pro-max budget 16ms. We fail at 16.7ms and aim for 8.3ms, since most phones sold now refresh at 120Hz. Corrected against web.dev rendering performance: the full 16.7ms was treated as the page's budget; web.dev leaves the page about 10ms of it.
- **PRF-49** Debounce search requests by about 300ms and throttle scroll and resize handlers to about 100ms.
  Owl-Listener wants first suggestions within 300ms of typing; impeccable debounces search for 300ms, which spends that whole budget. We debounce the network call and show local or cached matches immediately. Apple HIG (Token fields, macOS) warns that suggestions appearing too quickly can distract while typing and suggests tuning the delay, with no value. We keep local or cached matches immediate, as the system default is, and debounce only the request.
- **PRF-52** Pause looping animations, videos and render loops when they are off-screen or the tab is hidden.
  taste-skill says an intersection observer may only mount an effect and must never start or stop visible motion; MengTo, impeccable, raunofreiberg and benjitaylor pause off-screen work with one. We pause, with a rootMargin so the toggle happens out of sight. MengTo's capped loops clamp the time step at 80ms (painted-product-showcase) and 100ms (light-threejs-backgrounds). We clamp each frame's delta at 1/30s and, under a 30fps cap, sum the clamped deltas, so a resumed loop moves by one frame and a capped loop still keeps real time.
- **PRF-53** Virtualise lists and tables above about 50 rows so only visible rows are in the DOM.
  raphaelsalaja/skill virtualises above about 1,000 rows and addyosmani above about 100; Vercel virtualises every React Native list. We keep 50 for rich web rows and allow content-visibility for simple rows up to the low thousands. web.dev recommends windowing large lists and gives no row count; the 50-row trigger is ours.
- **PRF-58** Cap canvas pixel ratio at 2, and at 1.5 for full-screen or shader-heavy scenes.
  taste-skill caps pixel ratio at 1.5; MengTo clamps between 1 and 2. We allow 2 for light scenes and 1.5 for full-screen or heavy shaders. wheresryan22/anatomy caps every shader canvas at 1.5; flornkm allows full density for cheap shaders; arla6ka matches our 2 and 1.5 split.
- **PRF-59** Limit a page to one hero effect and at most four live WebGL contexts.
  taste-skill allows four contexts and one effect per page; MengTo allows up to about 10 embedded scenes. We use four, which leaves headroom on phones. arla6ka/skills allows about six live contexts against a browser limit near 16. We keep four.
- **PRF-35** Use muted looping video in place of animated GIFs, with a still under reduced motion.
  web.dev's GIF-to-video article advises against a poster on GIF-style video. We keep the poster as the still shown under reduced motion.

## Writing
- **WRI-05** Write instructions in active voice, imperative mood, addressed to 'you'.
  hardikpandya/stop-slop and jalaalrd/anti-ai-slop-writing forbid the passive outright; ehmo/slopkit treats active voice as a default that yields to clarity, and stephenturner/skill-deslop keeps some passive in scientific prose. We keep active as the default, since a passive that hides no actor ('File uploaded') is fine in status text. On address, stop-slop wants 'you' everywhere; skill-deslop limits that to informal writing. Primary sources: Apple HIG says to avoid "we" altogether; GOV.UK and Digital.gov accept a passive that keeps the user as subject or where the actor is the law.
- **WRI-08** Use sentence case for all interface text and capitalize only proper nouns.
  vercel-labs and 0xdesign prescribe Title Case for headings and buttons; ibelick, Owl-Listener, anthropics, jakubkrehel and Leonxlnx prescribe sentence case; kemiljk defers to the platform. We use sentence case, the majority position, and yield to an existing product or platform convention. Second round: unicef/design.md uses sentence case; raphaelsalaja/skill defaults to Title Case, with a list of words to lowercase, where a project has no convention; Apple guidance (justinwetch/HIGAgentSkills) uses title-style capitals for menu items, column headings and alert fragments, and sentence case for full-sentence alert titles. Position unchanged: sentence case on the web, the platform convention on native. Corrected 2026-12-22: this rule's own list of words to lowercase was removed. It was narrower than Apple's and Microsoft's, which also lowercase from, into, onto, out, over, up and with.
- **WRI-113** Use simple contractions for a conversational voice, and write 'cannot' or 'do not' where a missed negative would mislead.
  Microsoft encourages contractions as friendly; GOV.UK avoids negative and complex ones. We allow simple positive contractions and spell out negatives in warnings and instructions.
- **WRI-12** Label a button with a verb that says what will happen, and add the object when the context does not make it obvious.
  vercel-labs lists 'Continue' as a bad label; jakubkrehel accepts 'Continue' or 'Next' to advance a multi-step flow. We allow it only for step navigation where the final button names the outcome. Second round backs the step exception: raphaelsalaja/skill and Apple guidance allow Next or Continue on earlier steps and require the final step to name its action. Corrected 2026-12-23: the rule asked every button for a verb plus its object. Apple asks for a verb and gives short titles such as View All and Reply, so the object is needed only where the context leaves it unclear, and the rule is a should.
- **WRI-13** Write link text that names its destination and makes sense when read alone.
  Leonxlnx/taste-skill bans 'Learn more' outright; jakubkrehel and ibelick accept it with an object. We allow it with an object, which satisfies the WCAG link-purpose criterion. WCAG 2.4.4 (A) accepts link text together with its sentence, list item or table cell; link text alone is 2.4.9 (AAA). We keep the stricter form because NN/g and GOV.UK both ask for it.
- **WRI-16** End labels that open a further step, and in-progress labels, with the ellipsis character.
  raphaelsalaja/skill drops the ellipsis from loading labels ('Loading') and keeps it for search placeholders and menu items needing input; Apple guidance uses it only for labels that open a further step; zeke/swiss-design-skill ends progress labels with it. We keep it on both, since the two uses never share a control. Apple HIG backs both uses: an ellipsis on a menu item or macOS push button that needs more input, and "Checking out…" on a button showing progress.
- **WRI-17** Use placeholders only for an example value in the accepted format, never for the label or instructions.
  vercel-labs ends placeholders with an ellipsis; jakubkrehel and Owl-Listener ask only for a realistic example. We require the example and add an ellipsis only when the example is cut short ('sk-0123…'). raphaelsalaja/skill allows 'Search…' as a placeholder and kemiljk/skills wants the searchable things named; both are labels in the placeholder slot, accepted for search only when the field also has an accessible name.
- **WRI-76** Write a tooltip as one verb-first phrase of at most 60 to 75 characters, in sentence case with no final period.
  Corrected against Apple HIG, Offering help: was "about 60 to 75 characters", which read as a target; the guideline gives it as a maximum.
- **WRI-22** Write every error as what happened, why if known and useful, and what to do next.
  vercel-labs rewrites 'Your deployment failed' as a generic 'Something went wrong, try again or contact support'; ten other sources ask for the specific failure. We name the failure.
- **WRI-24** Keep blame, 'Oops', exclamation marks and raw error codes out of error text.
  Owl-Listener asks system errors to take responsibility and apologize briefly; anthropics and jakubkrehel want no apology and no 'we'. We state a system fault plainly without 'sorry' and never blame the user. Second round: Apple guidance and raphaelsalaja/skill also drop 'we' and 'sorry' from errors. Position unchanged.
- **WRI-29** In a destructive confirmation, name action and object in the title, state what is lost, and repeat the action on the button.
  jakubkrehel and raphaelsalaja label the safe button 'Cancel'; pbakaus and nextlevelbuilder prefer 'Keep files'. We use 'Cancel', the platform norm, and switch to 'Keep …' when the action itself is a cancellation. Second round: Apple guidance (justinwetch/HIGAgentSkills) always labels the cancelling button 'Cancel'. This backs the choice above.
- **WRI-33** Name the real operation in loading text for waits long enough to notice, and never invent progress.
  Apple guidance (justinwetch/HIGAgentSkills) adds that a spinner right after a user action needs no label at all, and that vague words like 'loading' or 'authenticating' are worse than none. We agree: label only waits long enough to notice.
- **WRI-79** Show a missing value as 'None' or the specific absence, never as a lone dash.
  arla6ka/skills is the only source and many data tables use a dash for empty cells by convention. We prefer the word, and accept a dash in dense numeric tables if it has an accessible label. No credible source backs this rule and no standard covers it; it stays as an option.
- **WRI-38** Leave room for translation: about 30% more for long text, double or triple for short labels, and avoid abbreviating to fit.
  Corrected against W3C Internationalization, Text size in translation: was a flat 30%, which holds only for strings over 70 characters. Corrected 2026-12-23: W3C advises against abbreviating and does not ban it, so never became avoid.
- **WRI-39** Show currency as whole units or with the currency's full minor units, the same throughout one context.
  Corrected against MDN Intl.NumberFormat: was "either 0 or 2 decimals", which is wrong for currencies with 3 or 0 minor digits.
- **WRI-41** Take the first language guess from Accept-Language or navigator.languages, never from IP address, and let the user change it.
  Corrected against W3C Internationalization: was detection from the header alone; W3C calls the header unreliable without a user override.
- **WRI-44** Invent demo data freely for product mocks, and label it as sample data.
  pbakaus/impeccable wants illustrative values labeled; Leonxlnx/taste-skill wants no 'sample' tags on a shipped page and assumed facts marked in markup. We label demo data inside mocks, and on live pages omit unknown facts or mark them with data-assumed. elayadesign/ai-design-skills fills unknown facts on a real product page with visible tokens such as {{price}}; nutlope/hallmark uses a dashed inline slot and caps them at two per page; filipwojda lists sample details for the client to confirm. We accept any visible marker before launch and none after (WRI-56).
- **WRI-47** Without real contact details, use reserved example domains and invent nothing that could belong to someone.
  No credible repo backs this rule; it now rests on the IANA reservation, which covers the domain part only.
- **WRI-82** Set a testimonial as a real before-and-after in at most 40 words, attributed with full name and role.
  Leonxlnx/taste-skill-classics caps a quote at three lines; Leonxlnx/taste-skill at 40 words. We accept either measure. No credible source backs the 40-word limit; it is house style. Level lowered from should.
- **WRI-50** Make the h1 say what the product is and who or where it is for, in 2 to 8 words.
  Length limits differ: nutlope/hallmark seven words or fewer; Leonxlnx/taste-skill 2 to 9; MengTo/Skills one to three lines. We keep 2 to 8 words. filipwojda/regards-skill also rejects 'Name: descriptor' headlines, which Leonxlnx accepts as category plus buyer.
- **WRI-51** Write headings that name the thing or state the finding, never a genre title or a line that needs the body.
  ibelick wants full claim headings in reports; Leonxlnx wants 1 to 6 word noun headings with a claim line beneath on marketing pages. We use claims in reports and dashboards, and a name plus claim line on pages. nutlope/hallmark calls a category label such as 'Features' a failure and wants 'Three loaves a morning'; Leonxlnx/taste-skill-classics wants the functional label ('Testimonials') over a poetic one ('Field notes'). Both reject the vague middle. We use the plain name plus a claim line, and never a figurative label alone.
- **WRI-53** Hold page copy to a word budget per slot and cut anything beyond it.
  filipwojda/regards-skill caps the supporting line at about 22 words and nutlope/hallmark at 12; Leonxlnx/taste-skill asks for 15 to 30 with one mechanism. We keep 15 to 30 as the ceiling range and accept shorter.
- **WRI-54** Write form errors, confirmations and thank-you lines in the same voice as the page.
  No credible repo backs this rule. Apple HIG and Mailchimp ask for one voice with tone set by context, which WRI-06 already covers. Level lowered from should.
- **WRI-84** Treat title and description lengths as lint hints, about 60 and 160 characters, since search engines set no limit.
  Corrected against Google Search Central: was phrased as targets to aim at; Google says there is no limit on title or meta description length.
- **WRI-55** Fix generic copy by adding a fact or a decision, never by swapping in a synonym.
  No standard defines this tell. Level lowered from must: one credible voice.
- **WRI-57** Replace hype vocabulary with the specific verb, noun or number it stands in for.
  The tell lists split on enforcement: petergyang/no-ai-slop and jalaalrd/anti-ai-slop-writing ban the words outright; elithrar/dotfiles flags them and keeps the original where the plain word is worse; ehmo/slopkit judges clusters only; stephenturner/skill-deslop exempts domain terms in technical prose. We ban them in interface and marketing copy, where a plainer word always exists, and exempt literal and technical uses. No standard defines this tell. The research behind it is general: NN/g measured objective wording as 27% more usable than promotional wording. Level lowered from must.
- **WRI-58** Delete stock openers and frames that would fit any business, and start with the category and a fact.
  No standard defines this tell. Level lowered from must: two credible voices.
- **WRI-59** Cap manufactured contrasts and rebuttal fragments at two per page, and state the positive claim instead.
  All five tell lists (elithrar, hardikpandya, jalaalrd, petergyang, stephenturner) say replace every instance and keep at most the one contrast that carries the argument; pbakaus and Leonxlnx cap by count. We keep the cap of two per page and one per prose piece. No standard defines this tell.
- **WRI-60** Keep em dashes rare in body copy, and rewrite with a period, colon or parentheses.
  ibelick avoids em dashes entirely in generated copy; pbakaus flags only saturation; Leonxlnx warns that a ban breeds comma splices. We flag density and name the replacements. The tell lists disagree: hardikpandya/stop-slop and stephenturner/skill-deslop ban em dashes entirely; jalaalrd/anti-ai-slop-writing allows one per 500 words; petergyang/no-ai-slop allows none in short copy and one or two in a long draft; ehmo/slopkit allows them only if the author's own sample uses them; elithrar/dotfiles says vary and check the author's preference. We keep the density flag and adopt the 500-word budget for prose. No standard defines this tell. Density is a weak signal on its own.
- **WRI-61** Remove trailing '-ing' riders, self-answered questions, colon reveals and puffed verbs.
  No standard defines this tell.
- **WRI-62** Replace abstract container words with the concrete noun.
  No standard defines this tell.
- **WRI-63** Delete virtue words about the product or company, and show the quality with a fact.
  hardikpandya/stop-slop says cut every adverb; petergyang/no-ai-slop and elithrar/dotfiles cut only empty ones and keep an adverb that carries emphasis, uncertainty or the writer's spoken rhythm; stephenturner/skill-deslop softens the ban to heavy use. We cut the listed empty words and keep adverbs that change the meaning. No standard defines this tell. NN/g and GOV.UK back the general point: neutral wording is trusted more than self-praise.
- **WRI-64** Remove decorative invented specifics and neat round figures; keep only numbers the source gives, with units.
  elayadesign/ai-design-skills wants demo figures made irregular ('9,847 users') and Leonxlnx/taste-skill prefers odd human numbers; Leonxlnx/taste-skill-classics bans invented precise figures such as '4.1x faster'. Both hold: irregular values belong in labeled demo data (WRI-48), and a page about a real product carries only sourced numbers.
- **WRI-65** Replace the stock cast of placeholder names with names that fit the product's place and audience.
  No standard defines this tell. These are common real names; the list is one author's taste.
- **WRI-66** End paragraphs on information, and cut wry closers, footer sign-offs and puns.
  elithrar/dotfiles and petergyang/no-ai-slop protect one strong closing line as the writer's voice; hardikpandya/stop-slop and stephenturner/skill-deslop cut every kicker. We cut closers that restate, and keep one that adds a fact or a decision. No standard defines this tell.
- **WRI-67** Remove copy that narrates the page or how it was made.
  No standard defines this tell.
- **WRI-68** Let length follow the material: unequal cards and sections, and lists with as many items as exist.
  hardikpandya/stop-slop and stephenturner/skill-deslop prefer two items or one over three; jalaalrd/anti-ai-slop-writing says any count but three unless there are truly three; elithrar/dotfiles says keep whatever count is true. We follow the true count, and a real list of three stays. No standard defines this tell.
- **WRI-69** Drop exclamation marks, question headlines, hero greetings and invented capitalized concepts from page copy.
  No standard defines this tell. GOV.UK avoids question headings; the rest is house style.
- **WRI-70** Judge tells by clusters and repetition, and recheck after editing for the habit each fix breeds.
  No standard defines this tell. Every pattern in this section also occurs in careful human writing, so one hit proves nothing.
- **WRI-86** Cut openers that announce a point before making it, and state the point.
  No standard defines this tell. Level lowered from must.
- **WRI-87** Replace sentences that declare importance with the fact that makes the thing matter.
  No standard defines this tell. Level lowered from must.
- **WRI-88** Give actions a human actor; do not let abstractions emerge, shift or tell us things.
  No standard defines this tell. Plain-language guidance backs naming the actor.
- **WRI-90** Drop 'from X to Y' ranges that span no real scale, and coined labels such as 'the X paradox'.
  No standard defines this tell. One voice; taste.
- **WRI-91** State the point plainly; use no performed-wit metaphor, and no metaphor more than twice.
  No standard defines this tell. Taste.
- **WRI-92** End on the last concrete point: no 'In conclusion', no recap paragraph, no preview-then-recap at every level.
  No standard defines this tell.
- **WRI-93** Vary sentence and paragraph shape, and connect runs of three short declaratives into one sentence.
  hardikpandya/stop-slop and stephenturner/skill-deslop ban dramatic fragments; jalaalrd/anti-ai-slop-writing bans three short declaratives in a row yet also tells writers to fragment on purpose to sound human; elithrar/dotfiles and petergyang/no-ai-slop protect an earned fragment as voice. We flag runs of three and keep single earned beats. No standard defines this tell.
- **WRI-94** Cut empty hedges and both-sides wrap-ups, and keep qualifiers that carry scope, uncertainty or risk.
  hardikpandya/stop-slop says skip all softening and trust the reader; ehmo/slopkit and petergyang/no-ai-slop warn that generic concision deletes load-bearing caveats along with filler. We keep qualifiers that state a limit. No standard defines this tell. Level lowered from must.
- **WRI-95** Use the direct verb, lead with the subject, and cut scaffolding phrases.
  hardikpandya/stop-slop bans every sentence that starts with a Wh-word; stephenturner/skill-deslop limits the ban to use as a crutch; the other lists do not mention it. Corrected 2026-12-23: no guide we cite has a rule on such openers, so the rule no longer flags them.
- **WRI-97** Use no bold lead-in on every bullet, no bold scattered mid-sentence, no emoji in headings and no decorative arrows.
  No standard defines this tell.
- **WRI-98** Put no heading over a two-sentence section, and cap a run of bullets at about seven.
  raphaelsalaja/skill moves five or more items into a list and keeps up to four inline; the tell lists cap a bullet run at 5 to 7. Together: lists hold 5 to 7 items, shorter sets stay in the sentence.
- **WRI-99** When editing someone's draft, make the smallest edit that works, keep their voice, and say what changed.
  No standard defines this tell. Level lowered from must: editing practice, two credible voices.
- **WRI-100** Never add contractions, fragments, friction or personal asides only to make text seem human.
  jalaalrd/anti-ai-slop-writing prescribes contractions, deliberate rough sentences, time-and-place references and the less obvious word to avoid detection; ehmo/slopkit says detector evasion is not a goal and plain is not folksy. We side with slopkit: the goal is true, specific text. No credible voice count backs this rule; it is a position, not a finding. Level lowered from should.
- **WRI-101** When judging whether text reads as machine-written, name each pattern, quote the line and give the fix.
  hardikpandya/stop-slop and stephenturner/skill-deslop score five dimensions (directness, rhythm, trust, authenticity, density) out of 50 and revise under 35; petergyang/no-ai-slop says never score and return named findings; ehmo/slopkit uses pass or fail checks. We report named findings and allow a score only as a private revise trigger. No standard defines this tell. Level lowered from must.
- **WRI-45** Mark data as live only when a current source backs it, and never stage speed or output quality in a demo.
  MengTo's html-demo film prints run times that are its demo seconds multiplied by 18 ("Made 5 things in 2:14"). We show a duration only when it was measured, so a demo prints a real run's time or none.

## UX
- **UXF-02** Show at most one primary and two secondary actions; move the rest into an overflow menu.
  jakubkrehel/skills moves secondary actions to a menu once there are more than three; pbakaus/impeccable allows one or two. We use two because it matches the four-item working memory limit when the primary is counted. The link to working memory is an analogy: no research sets a count of visible actions, and visible buttons are recognised, not remembered.
- **UXF-04** Check hierarchy with a blur test: the primary action must be identifiable within five seconds.
  kemiljk/skills sets the bar at three seconds; pbakaus/impeccable and Owl-Listener/designer-skills use five. We use five because two sources agree and it matches the established five-second test. The five-second test proper is a recall test run with participants; the blur check is a solo proxy for it and proves less.
- **UXF-08** Match density to the task: denser for expert, repeated or comparative work, sparser for first-run and high-stakes decisions.
  Owl-Listener/designer-skills says to remove rarely needed information from every screen; kemiljk/skills says density must stay in expert and comparative work. We condition on the task because both hold for different users.
- **UXF-11** Keep the options compared at one decision point few, highlight a recommended one, and group or disclose the rest.
  raphaelsalaja/userinterface-wiki cites Miller's 7 plus or minus 2; pbakaus/impeccable and Owl-Listener/designer-skills cite Cowan's 4. We use 4 because it is the current research figure and two sources back it. Corrected against NN/g (Short-Term Memory and Web Usability) and Laws of UX: was a cap of four visible options, with '5 to 7 strained; 8 or more overloaded' presented as Cowan's finding. Cowan measured memory; visible choices rely on recognition, and NN/g calls menu caps a misreading.
- **UXF-13** Split any flat list of ten or more items into labelled groups of three to five.
  The group sizes are convention. Chunking helps scanning, but NN/g notes that long menus work when labels are clear, since menus rely on recognition.
- **UXF-19** Place the most important items first or last in a menu or list, never in the middle.
  The serial position effect describes recall of a sequence. For a visible menu it is a weak guide, and the position numbers are illustrative.
- **UXF-72** Pick controls by selection model: switch for instant on/off, checkboxes for multi-select, radios for two to five options, a select beyond.
  justinwetch/HIGAgentSkills allows five radios where UXF-11 caps weighed options at four. We accept five because a short exclusive set scans fast. UXF-11 no longer sets a fixed cap, so the two rules agree. Apple HIG (macOS) prefers a switch for settings to emphasise, such as one that governs a group, and checkboxes for ordinary settings. We keep choosing by behaviour: a switch applies at once (INT-48), a checkbox waits for submit.
- **UXF-25** Cap top-level destinations at five in a mobile bottom bar and seven in a desktop top bar.
  pbakaus/impeccable caps top-level navigation at 5; Leonxlnx/taste-skill says 4 to 6; 0xdesign/design-plugin says 5 to 7; Owl-Listener/designer-skills allows 4 to 7 on web. We use 5 on mobile, matching platform tab bars, and a hard ceiling of 7 on desktop with 5 as the target. Primary sources: Material allows 3 to 5 destinations in a navigation bar; Apple suggests five or fewer tabs. The desktop figure is convention: NN/g says capping menus at 7 for memory reasons misreads Miller.
- **UXF-26** Choose navigation by platform and count: bottom bar on mobile, top bar up to seven, sidebar for more or nested destinations.
  0xdesign/design-plugin picks by count alone (tabs 2 to 5, side nav 5 to 10, grouped beyond 10); Owl-Listener/designer-skills and nextlevelbuilder/ui-ux-pro-max-skill pick by platform and count. We combine them because count alone ignores screen size. justinwetch/HIGAgentSkills allows up to six tabs in a tab view and five to seven segments on wide layouts. We keep the tighter counts because they hold at phone widths. Apple HIG (Tab views, macOS) says to avoid more than six tabs in a tab view. We keep tabs for 2 to 5 parallel views because that count still fits at phone widths. Apple HIG (Segmented controls) allows about five segments on iPhone and five to seven in a wide interface. We keep 2 to 4 because segments stay readable and tappable at phone widths. Corrected 2026-12-23: no vetted source shows the sidebar from 1024px, so that width was cut.
- **UXF-28** Pair every navigation icon with a visible text label.
  mickadesign/fluid-functionalism rejects icon-only rails and prefers a sidebar that collapses fully and peeks on hover. Corrected 2026-12-23: we allowed a rail with tooltips. Nielsen Norman Group says not to rely on hover to show labels, so every navigation icon needs visible text.
- **UXF-31** Keep primary content within three levels of hierarchy and show breadcrumbs at three or more levels.
  Owl-Listener/designer-skills wants every item within about three clicks; kemiljk/skills says to measure effort, never clicks. We keep three as a limit on structural depth and drop click counting, since clear labels matter more than click totals.
- **UXF-38** Act at once with undo for reversible actions, and confirm only actions that cannot be undone or have serious consequences.
  0xdesign/design-plugin attaches confirmation to every destructive button; emilkowalski/skills, jakubkrehel/skills and vercel-labs/web-interface-guidelines prefer undo and reserve confirmation for irreversible actions. We follow the undo-first position because more sources back it and it keeps confirmations meaningful. justinwetch/HIGAgentSkills drops the alert even for destructive actions when they are common and undoable. This matches our position. Corrected 2026-12-23: actions on several items left the list, since an archive of many items can be undone.
- **UXF-41** End each flow on an explicit success state that names the next step, scaled to the effort involved.
  Owl-Listener/designer-skills wants a warm confirmation at the end of every flow; kemiljk/skills and pbakaus/impeccable say routine saves should only feel certain. We scale the response to effort so it still works on the hundredth use. justinwetch/HIGAgentSkills confirms success only for important actions. We keep a quiet inline confirmation for routine saves because silence reads as failure on slow networks. The peak-end rule comes from a 1993 study of pain; applying it to interface flows is an extrapolation.
- **UXF-49** Limit a product tour to five steps and three concepts, each anchored to a real interface element.
  pbakaus/impeccable allows 3 to 7 tour steps and 1 to 3 core concepts; Owl-Listener/designer-skills allows 3 to 5 concepts. We cap at 5 steps and 3 concepts, the overlap of both ranges.
- **UXF-51** Give every empty state a one-line explanation and, where possible, one primary action that fits it; on first use, the one that creates the first item.
  pbakaus/impeccable asks for five parts including a visual and contextual help; ibelick/ui-skills and 0xdesign/design-plugin ask for a message and one action. We require the short form and treat the visual and templates as optional. arla6ka/skills places the empty state at the top left of the body with no illustration, where the first row would be. We leave position open and require a heading, one sentence and, except in a cleared list, the action. Corrected 2026-12-23: the rule asked every empty state for the action that creates the first item, which fits first use only.
- **UXF-53** Remind users only about tasks they started, show at most two at once, and link each to the exact step.
  raphaelsalaja/userinterface-wiki suggests profile-completion percentages to pull users to finish; Owl-Listener/designer-skills restricts reminders to started tasks and kemiljk/skills rejects streaks and badges. We side with the restriction because invented incompleteness is pressure without user benefit.
- **UXF-94** Give accepting, refusing, deferring and revoking a choice comparable visibility and effort.
  No credible repo backs this rule; it rests on the FTC dark patterns report (hard-to-cancel flows, steered privacy choices) and GDPR Art. 7(3), which says withdrawing consent must be as easy as giving it.
- **UXF-97** Replace each deceptive pattern with its honest counterpart: neutral labels, real deadlines, accurate stock and sourced social proof.
  No credible repo backs this rule; it rests on the FTC dark patterns report (fake countdown timers, disguised ads, buried fees) and the FTC rule on fake reviews.
- **UXF-98** Offer cancellation and account deletion inside the product, in no more steps than sign-up, and state when it completes.
  The 'no more steps than sign-up' test is a practitioner yardstick; no platform rule states it.
- **UXF-101** Give each notification an honest urgency level, and reserve time-sensitive delivery for events now or within an hour.
  Corrected against Apple HIG, Managing notifications: was 'marketing never rises above passive'. HIG bars marketing from Time Sensitive only.
- **UXF-54** Build a landing page around one offer, one audience and one primary action, worded identically wherever it appears.
  Level lowered from must: conversion practice from one credible voice, with no standard behind it.
- **UXF-109** Answer the top buying objections in an FAQ of five to eight questions, with answers visible on load.
  elayadesign/ai-design-skills asks for 6 to 12 questions; Leonxlnx/taste-skill asks for 5 to 8 with answers open. We use 5 to 8 open because short visible answers get read. No credible voice backs this rule and the counts are taste. GOV.UK advises against FAQs altogether and answers the question where the need arises. Level lowered from should.
- **UXF-63** Run usability tests with about 5 participants per user group on 5 to 8 goal-worded tasks that name no on-screen label.
  Corrected against NN/g and MeasuringU: was '5 to 8 participants per segment' and 'SUS: 68 average, above 80 good'. 68 is the mean of about 500 studies, a 50th percentile and no percentage; 80.3 marks the top 10%.
- **UXF-64** Validate navigation labels with card sorts, tree tests and first-click tests before building the navigation.
  Corrected: removed 'first-click test: 20 to 50 participants, above 65% first-click success indicates good findability', which no primary source supports. Added NN/g's card-sort sample size.
- **UXF-67** Take what, how often and where from behavioural data, take why from qualitative research, and trust behaviour over stated preference.
  Corrected: the 9 of 10 against 4% example read as a research finding; it is now labelled as an illustration.
- **UXF-74** Keep tab bars fixed: never add, remove, reorder, hide or disable a tab, and explain unavailable content inside it.
  Apple reserves tab badges for critical information and allows an exclamation point. Since 2026-12-23 the rule follows Apple; until then it limited badges to unread counts.
- **UXF-93** Show real content first: no preloader, branding splash, entry gate or pop-up before the first screen.
  MengTo's editorial-portfolio-chapters article opens with a loader that locks scroll while fonts and hero media load, capped by a timeout and skipped on repeat visits, under reduced motion and on back/forward restores. We show real content first, because even a guarded loader delays every first visit; the article notes that the page it studied was trapped behind its own loader.

## Design systems
- **SYS-01** Split tokens into primitives and semantic tokens, and let components read semantic tokens only.
  noemuch, Owl-Listener and nextlevelbuilder describe three layers with component tokens; jakubkrehel, kemiljk and ibelick use two and warn that many component tokens mean missing semantic roles. We require two layers and allow component tokens only for documented divergences. mrstev3n/balise-skills and arla6ka/skills also describe three layers but add component tokens only where a component varies independently, starting from zero; elayadesign/ai-design-skills uses two. Our position stands. Material, Carbon and Spectrum each define a component tier; Spectrum tells consumers to prefer semantic tokens and use primitives only when no semantic token fits.
- **SYS-05** In a new system, name the brand colour accent and keep primary for rank within a group.
  jakubkrehel reserves primary for rank and calls the brand colour accent; nextlevelbuilder and julianoczkowski name the brand colour primary, as many component kits do. We apply the accent naming to new systems only, since renaming an established token set costs more than the ambiguity.
- **SYS-07** When no token fits a role, report the gap and propose a token; never borrow another role's token.
  jakubkrehel says add a new token whenever a role lacks one; ibelick says use an existing role at a different step; modeinspect says an agent must never invent a token to close a gap. We let the agent propose and the system owner decide, which keeps roles honest without silent growth.
- **SYS-15** Define control sizes as one fixed set that ties height, padding, font size and icon size together.
  raphaelsalaja and ibelick use 28/32/40px; nextlevelbuilder uses 32/40/48px; Dammyjay93 ties 32px to dense and 40px to warm products. We pick by input type, since 28px controls suit pointer-only tools and touch needs the larger set. mickadesign/fluid-functionalism uses two density steps at 36 and 28px, Jakubantalik/transitions.dev uses 36, 32 and 28px, and fflurpage/skills uses 40px for websites and 28px for software. We keep the two sets and treat 36px as a valid pointer-only default.
- **SYS-71** Merge two tokens only when their purpose matches and their values agree in every theme.
  millionco/skills allows about 5% difference in both modes; arla6ka/skills sets per-property tolerances with a colour difference of 2. We use the per-property table because it is stricter and checkable.
- **SYS-73** Lint the token file for raw values in the semantic layer, unresolved or cyclic aliases, duplicates and missing modes.
  The Design Tokens format makes circular references an error and defines $deprecated; the other lint targets are practice.
- **SYS-19** Follow the system colour scheme by default and let an explicit choice override it in both directions.
  wheresryan22/anatomy warns that :not([data-theme]) selectors break nested themes. We keep the selector at the root only and cover nesting in SYS-81.
- **SYS-21** Set color-scheme on the root and a theme-color meta tag for each scheme.
  Clarified against MDN: theme-color has limited availability, so treat it as an enhancement. color-scheme is Baseline since February 2022 (web-features: 3 February 2022).
- **SYS-23** Hold every theme and style to one accessibility floor: 4.5:1 text contrast, keyboard operation, visible focus, reduced motion.
  Clarified against WCAG 2.2: contrast, keyboard and visible focus are A or AA criteria; reduced motion for interaction animation is AAA (2.3.3), kept here as house floor.
- **SYS-29** Turn a visual override into a named variant once three call sites repeat it with the same intent.
  Dammyjay93 extracts on the second reuse; pbakaus and modeinspect wait for three; kemiljk warns that a count alone never justifies merging. We use three with shared intent, the stricter test backed by more sources. ibelick/skills also refuses a new primitive on repetition alone and asks for named consumers, which matches the shared-intent test.
- **SYS-32** Style state from the real state: native pseudo-classes first, then the primitive's own data attributes.
  raphaelsalaja, ibelick and noemuch style from data attributes; kemiljk says use native pseudo-classes before building a parallel attribute system. We order them: pseudo-class where the platform has the state, data attribute where only the primitive knows it.
- **SYS-34** Offer a closed set of button variants, each tied to one use.
  ibelick limits buttons to three variants and pbakaus suggests about three cover most needs; nextlevelbuilder lists six. We start from three plus destructive, which every product with deletion needs, and require a reason for more. elayadesign/ai-design-skills builds five button types: primary, secondary, tertiary, error and warning. We keep four because a warning button rarely has a distinct job.
- **SYS-82** Expose boolean state as attribute presence and enumerated state as a string value.
  Level lowered from should to consider: no credible or primary source backs it.
- **SYS-83** Give every stateful primitive value, defaultValue and onValueChange so it works controlled or uncontrolled.
  Level lowered from should to consider: no credible or primary source backs it.
- **SYS-84** Make each custom form control submit with its form through a hidden native input or a form-associated custom element.
  Reworded against MDN ElementInternals: was 'back each control with a hidden native input' only; the platform also offers form-associated custom elements.
- **SYS-109** Merge classes in the order base, variant, then the consumer's className last.
  Level lowered from should to consider: no credible or primary source backs it.
- **SYS-46** During cleanup, apply only exact token matches and list every other swap for review.
  arla6ka/skills sets per-property tolerances (colour difference 2, spacing 2px, font size 1px); millionco/skills allows about 5% in both modes. We keep the tighter values, detailed in SYS-71.
- **SYS-49** Enforce the system with a raw-value rule and a restricted-import rule, failing the build once the code is clean.
  modeinspect sets system rules to error; noemuch keeps the raw-element rule at warn because a hard ban produces a styled div with role=button. We use error for raw values and imports, and warn plus a logged gap for raw elements.
- **SYS-53** Structure DESIGN.md as token front matter followed by prose sections in a fixed order.
  emilkowalski organises the file by Surfaces, Color, Typography, Spacing, Motion, Interaction and Copy, each entry with a reason and a dated quote; ibelick and pbakaus use the front-matter format with eight sections. We take the two-source, lintable format and keep the per-rule reason from the other. Corrected against the DESIGN.md spec (alpha): was seven keys without version, motion or omitted, eight sections without Motion and Voice & Content, an optional Themes section the spec does not define, and 'never rename a heading' although the spec lists aliases.
- **SYS-57** Write each agent rule as a yes-or-no condition, a number, a pattern or an explicit list.
  noemuch bans 'consider' and similar words from agent rules; ibelick grades rules with RFC 2119 keywords, which include optional levels; emilkowalski wants always and never. We allow graded strength and ban only wording that leaves the condition itself open.
- **SYS-69** Define tokens before building, and write the design document from what was actually built.
  pbakaus writes the system document after the build so it describes reality; MengTo defines a compact system before any polish; Dammyjay93 saves decisions after each task. We split by artefact: tokens first, prose afterwards.
- **SYS-100** In DESIGN.md front matter, reference tokens from components with brace paths, and never let primitives reference each other.
  Corrected against the DESIGN.md spec (alpha): was 'motion goes in prose' and a token-name regex the spec does not give. The ban on primitives referencing each other is our own stricter rule; the spec does not state it.
- **SYS-101** Lint DESIGN.md and run one token export for the repository's target, and fail on any empty category.
  Corrected against the DESIGN.md README: was 'the linter accepts hex sRGB and warns on OKLCH, HSL and P3'; the current alpha accepts those formats.
- **SYS-102** Write each agent rule with a stable id, a level, the instruction, a because clause and a wrong and right code pair.
  Level lowered from should to consider: no credible or primary source backs it.
- **SYS-103** Document each component in one fixed order: description, examples, variants, states, props, usage, accessibility, tokens, related.
  Level lowered from should to consider: no credible or primary source backs it.
- **SYS-107** Add JSON-LD only for content the page renders, and never invent ratings, reviews, prices or organisation details.
  Corrected against Google's structured data guidelines: was 'one JSON-LD block per page where possible'. Note 2026-12-08: Google says a structured-data manual action removes rich-result eligibility and "doesn't affect how the page ranks", so the cost of invented data is lost rich results, not a ranking penalty.
- **SYS-120** Model brand theme and colour mode as separate axes that combine.
  nutlope/hallmark holds spacing, type sizes, durations, easing, z-index and breakpoints fixed across its 50 themes and varies colour, typefaces, radius, depth and tracking. Atlassian treats density as a theme. We do not prescribe which tokens a brand theme may change.

## Visual effects, imagery and 3D
- **VIS-01** Give every gradient, glow, blur, texture and glass layer a stated job, and delete any that has none.
  ibelick/ui-skills bans decorative gradients, glows, blobs, grain and glass outright; MengTo/Skills and pbakaus/impeccable build whole looks from them. We use the job test because it keeps the ban's effect on tools and still permits a specified art direction.
- **VIS-02** Reserve shaders, WebGL scenes, particles and looping backgrounds for technical subjects; give places, services and ordinary products photographs, flat colour and type.
  Leonxlnx/taste-skill bans canvas, gradients, masks, grain and blend modes on all non-technical pages; MengTo/Skills offers atmosphere recipes for any brief. We keep the heavy effects restricted by subject and let plain CSS gradients pass the job test in VIS-01.
- **VIS-05** Build a visual concept from the page's working parts: real links, live text and a real button, never a painted poster.
  WCAG 1.4.5 Images of Text is level AA and applies where the technology can achieve the presentation with real text.
- **VIS-08** Use media only as evidence of the product, place or people; remove stock photos, abstract shape filler and icon tiles.
  Leonxlnx/taste-skill permits library photographs in detail slots (hands, tools, materials) for at most one image in three and never as the hero; ibelick/ui-skills removes stock outright. We keep removal as the default because a detail shot still has to be evidence of this client.
- **VIS-09** Never assemble a pictorial scene, mascot or fake photograph from SVG or CSS primitives; use real artwork, a photo or abstract graphics.
  MengTo/Skills forbids model-drawn SVG illustration in its site-building skill and permits it in its illustration skills under a strict spec; pbakaus/impeccable and benjitaylor/skills forbid sketch scenes and drawn photos. We forbid pictorial scenes by default and allow spec-bound vector sets.
- **VIS-11** Keep one light direction, crop logic, colour grade and rendering style across every image and depicted object on a page.
  nutlope/hallmark declares one treatment per theme (natural, warm, muted, mono, duotone or tint) and applies it to every photograph; Leonxlnx/taste-skill forbids any filter on a photograph. We allow one uniform treatment because consistency is the goal, and keep product and evidence photographs natural.
- **VIS-19** Apply grain, dither and halftone only to backdrops and low-priority fills, never over text or controls.
  pbakaus/impeccable rejects turbulence-filter grain as cheap filler; MengTo/Skills uses dither and grain on backdrops; Leonxlnx/taste-skill bans both on non-technical pages. We allow it on backdrops for technical subjects only. nutlope/hallmark allows grain under body text at opacity 0.05 or less; Leonxlnx/taste-skill never lays grain over text, UI or photographs. We keep the stricter rule because text contrast is measured against a flat ground.
- **VIS-21** Pause every animated effect when it is offscreen or the tab is hidden, and show a static frame of decorative effects under reduced motion.
  Clarified against MDN: requestAnimationFrame pauses in background tabs in most browsers, so the visibility handler matters for timers, media and workers. Offscreen pausing still needs IntersectionObserver.
- **VIS-25** Measure DOM rectangles after layout and font load before feeding positions to a shader, connector or cutout registration.
  ibelick/skills sizes a canvas from clientWidth and clientHeight because bounding rectangles are scaled by ancestor transforms; MengTo/Skills measures with getBoundingClientRect. We use client size for the canvas itself and bounding rectangles for the on-screen positions of other elements. Corrected against MDN WebGL best practices: was client size times devicePixelRatio only, which gives moire at fractional ratios. MengTo's canvas demos set the drawing-buffer size inside the ResizeObserver callback and redraw in the same turn. We note the new size in the callback and apply it at the start of the next frame, so sizing and drawing happen in one place and a buffer is never cleared without a redraw.
- **VIS-50** Fade every shader term to exactly zero before it reaches a branch, a bounding shape or the canvas edge.
  Level lowered from must to consider: it rests on unverified sources only and no primary source states it.
- **VIS-51** Confine a shader to the hero or one framed visual, and place interface only over even, subject-free fields.
  Level lowered from must to consider: it rests on unverified sources only and no primary source states it. MengTo's ambient-section-particles keeps its particle field running behind the main copy and only quietens it there (about 0.3x speed and 0.4x opacity, under a wash in the page colour). We keep effects out from behind body text: a slowed field still moves under the words, and it is the wash, not the slowing, that holds the contrast.
- **VIS-49** Finish every custom shader and post-processing chain with tone mapping and output colour conversion, and resize camera, renderer and chain together.
  Clarified against three.js docs: FXAA follows OutputPass because it needs sRGB input. The SMAA position is from the practitioner source and was not confirmed.
- **VIS-32** Show dashboards, code windows and device mockups only when they depict real product behaviour consistent with the current UI.
  ibelick/ui-skills forbids fake product screenshots entirely; benjitaylor/skills builds simplified product illustrations as a method; MengTo/Skills allows mockups that show real behaviour. We allow a simplified redraw of a real screen and forbid invented ones.
- **VIS-60** In a product film join shots with hard cuts while the camera is moving, and change scale or angle at every cut.
  ibelick/skills holds shots 3 to 5s and never under 2.5s; StewdioAI/blank-page cuts every 1.2 to 2.5s with none over 3.5s. We give no fixed length: use the longer range for calm hero loops and the shorter for launch films.
- **VIS-39** Start bar lengths at zero and put peer bars on one scale.
  Owl-Listener/designer-skills requires a zero baseline on all bar charts; ibelick/ui-skills allows a clearly marked range view. We require zero for bars and move range views to position encodings. justinwetch/HIGAgentSkills notes that a zero lower bound can hide meaningful differences far from zero; flornkm/skills and nutlope/hallmark start bars at zero and let lines zoom. We keep zero for bars and send narrow-band comparisons to lines or dots with a labelled axis.
- **VIS-40** Label chart series directly, state units, period and comparator beside values, and chart only when it beats a table or sentence.
  nutlope/hallmark bans pie, donut and gauge for part-to-whole; flornkm/skills and nextlevelbuilder/ui-ux-pro-max-skill allow a donut of up to five or six slices with the total in the centre. We default to a stacked bar and allow a donut of at most three coloured slices plus grey Other.
- **VIS-12** Inspect every generated image for anatomy, stray lettering, logos, lighting and context, and never substitute it for real people.
  MengTo's relight-windblown-portraits recipe regenerates an approved photo with an image model told to preserve the person's features, expression and eye line, and isolates the original untouched only when it must stay exact. We keep the stricter line: a real person's approved photo is cropped or isolated, never regenerated, because a regenerated face is a generated image standing in for a real person.
- **VIS-65** Drive every animation loop with requestAnimationFrame and compute motion from its timestamp.
  MengTo's html-demo engine advances its clock on a 40ms timer, adding min(0.25, dt) each tick, and leaves hovers, panels and the pointer's glide to CSS transitions. We keep requestAnimationFrame: timers are throttled in background tabs and do not line up with frames, and a demo can still compute its view from the frame timestamp.

## Process
- **PRO-04** List the subject's own concepts, colours and objects before choosing a look, and draw the palette and signature from that list.
  Dammyjay93 asks for 5 concepts and 5 colours; pbakaus asks for 7 candidate worlds across 3 material families. We use the short list as the floor and the long one only for a new visual world. filipwojda asks for 8 to 12 facts that belong to this client and no competitor; that list fits inside the floor.
- **PRO-07** Commit to one memorable element and keep everything around it quiet.
  Dammyjay93 wants the signature visible in five named elements; anthropics, pbakaus and MengTo want one bold move. We use one move, applied consistently, because several moves compete.
- **PRO-10** Ask only questions whose answer would change the work, at most three per round, in one message.
  0xdesign and julianoczkowski run a full interview of ten or more topics; Leonxlnx allows 6 questions; pbakaus allows 2 to 3 per round. We use 2 to 3 because it has the most support and keeps work moving.
- **PRO-12** List each reference with the specific aspect borrowed from it, plus anti-references for what the result must avoid.
  Reference counts vary: raphaelsalaja wants a board of 20 or more from 3 sources; filipwojda keeps 5 to 8; INSANE0777 uses 2 to 5; addyosmani 2 to 3. We set no count and require the borrowed aspect per reference.
- **PRO-91** Plan the page as one claim per section, each with its proof, and delete any section that makes no claim.
  No audited credible source backs this rule and no primary source covers it; treat it as one view.
- **PRO-93** Verify facts about a named product, brand or event from its own sources before designing, and never recall brand colours from memory.
  Level lowered from must: two credible voices and no primary source.
- **PRO-97** Before adopting a visual style, check its accessibility risk, performance cost and fit with the product category.
  No audited credible source backs this rule and no primary source covers it; treat it as one view.
- **PRO-22** Delete eyebrow labels and 01/02/03 markers unless they carry real metadata or a real sequence.
  pbakaus and ibelick delete every eyebrow; anthropics allows one that carries information. We allow informative labels because dates, categories and statuses are content. Leonxlnx rations eyebrows to one per three sections; filipwojda finds tiny tracked caps on 16% of top-scored sites against 57% of weak ones. Corrected 2026-12-23: the rule used that ration as a check. It let empty labels pass and failed true dates, so it was cut.
- **PRO-29** Strip template chrome: middle-dot meta strings, arrows appended to every link, monospace micro-labels, tinted near-black as the only dark.
  filipwojda's gallery survey finds mono micro-labels (44% against 24%), index numbering (38% against 21%) and thin rules (61% against 52%) more common on top-scored sites than weak ones; Leonxlnx, nutlope and the earlier sources list them as tells. We flag them only when they carry no information.
- **PRO-34** Replace hard-coded colours, div click handlers and transition: all with tokens, native elements and named properties.
  Since 2026-12-23 the basis is consensus. WCAG covers only the keyboard, focus and zoom items; practitioners carry the token and transition items.
- **PRO-43** Capture each key view at phone, tablet and desktop widths, in every reachable state and theme.
  julianoczkowski and modeinspect use 375/768/1280; Leonxlnx uses 1440/1024/820/768/390 plus 320; nextlevelbuilder 320/375/414/768/1024/1440; MengTo 1600x900 and 390x844. We use 375/768/1280 plus 320: two sources agree and 320 is the WCAG reflow width. Round two adds more sets: raphaelsalaja 320/375/768/1024/1440/2560; addyosmani 320/768/1024/1440; INSANE0777 390/768/1024/1440/1728; nutlope eight widths from 320 to 1920; bencium 375/768/1280; oil-oil one primary viewport plus one other. Our set stands, and PRO-123 scales depth to risk.
- **PRO-44** Look at the whole screen first, then review in a fixed order with function ahead of polish.
  jakubkrehel orders accessibility, layout, writing, type, colour, polish, motion; kemiljk orders intent, semantics, feel, production trust; nextlevelbuilder puts performance third. All put function before polish; we use jakubkrehel's order as the most granular.
- **PRO-46** Rank findings on one severity scale defined by user impact, then by reach.
  pbakaus and MengTo use P0 to P3; kemiljk, julianoczkowski and Dammyjay93 use three levels; Owl-Listener cites 0 to 4; jakubkrehel and modeinspect use HIGH/MEDIUM/LOW. We use four levels because separating blockers from serious defects decides what ships. Round two splits the same way: raphaelsalaja HIGH/MEDIUM/LOW; addyosmani Critical/Serious/Moderate/Minor; kemiljk blocking, should-fix, note. Four levels stand. The 0 to 4 scale Owl-Listener cites is Nielsen Norman Group's; our four levels map onto its 1 to 4.
- **PRO-47** Rate a fixed list of symptoms as P1 or higher on sight and never drop them for a finding cap.
  Clarified against WCAG 2.2: the list mixed AA failures with one AAA criterion (2.3.3) and three judgement items without saying so. Corrected 2026-12-23: the placeholder-art item had no source, and a primary action within 3 seconds contradicted the five seconds of UXF-04. Two judgement items are left.
- **PRO-51** List every blocker, cap lower-severity findings at 15, and never pad a report to reach a count.
  MengTo reports 5 to 8 findings; jakubkrehel caps at 15 (5 in quick mode); benjitaylor aims for 5 to 8 per page; pbakaus forbids caps; kemiljk and modeinspect forbid quotas. We keep every blocker, cap the rest at 15 and state the number omitted. Round two: ibelick reports at most 3 findings; mickadesign 2 to 5; oil-oil 5 problems plus 5 improvements; nutlope 5 to 8. Our cap stands because blockers must never be dropped.
- **PRO-54** Close with one verdict scoped to what was inspected: block, needs changes, approve, or not assessable.
  jakubkrehel uses block, needs changes, approve; kemiljk uses passes, needs changes, not assessable; pbakaus uses recapture, rebuild, fix, ship. We merge the first two; not assessable covers pbakaus's invalid-evidence case. Corrected against Google's review standard (approve once the change clearly improves the system; minor items are marked Nit) and NN/g severity 1 (cosmetic, fix only if time allows): was "Needs changes on P2 or P3. Approve only when none remain."
- **PRO-57** Hand the finish review to a fresh context that sees the brief and captures and never the builder's reasoning.
  oil-oil gives a walkthrough reviewer only the page, viewport and credentials; nutlope also withholds intent; ibelick, shadcn and the earlier sources pass the brief or locked criteria. We pass the brief for a finish review, because fit to the brief is the question, and withhold it for a first-impression walkthrough.
- **PRO-58** Never clear a checker's finding by hiding, deleting or exempting its target; record a waiver with a reason.
  nutlope treats more than 3 waivers as a house style to document; Leonxlnx fails a build above 5 waivers. We use 3 as the point to move the pattern into the design doc and 5 as failure.
- **PRO-59** Give a numeric score only from a written rubric with anchors, and report ranked findings otherwise.
  MengTo's audit skill bans numeric taste scores while its scoring skill uses an anchored 1 to 10 rubric; pbakaus scores heuristics 0 to 4; kemiljk rejects numbers without an agreed rubric. We allow scores only with written anchors. Round two: ibelick judges each criterion PASS or FAIL and bans numeric scores; nutlope scores six axes 1 to 5 before building; ConardLi scores five axes 0 to 10; justinwetch scores met 2, partial 1, violated 0. Our position holds: a score needs written anchors.
- **PRO-60** Name the specific parts that work and must survive the fixes.
  MengTo says skip generic compliments; julianoczkowski, kemiljk and pbakaus end with strengths. We keep strengths that are specific and evidenced, and drop praise.
- **PRO-105** Trust an automated check only after watching it fail on a planted violation.
  No audited credible source backs this rule and no primary source covers it; treat it as one view.
- **PRO-107** End a conformance audit with every in-scope criterion in exactly one state, and report unexercised criteria as undetermined.
  Level lowered from must: one credible voice, and WCAG-EM does not define these six states. Clarified the Deque figure: 57% is by issue volume.
- **PRO-65** Explore with three variants that differ in structure on a named axis, never in colour alone.
  emilkowalski and jakubkrehel default to 3 with a maximum of 5; 0xdesign builds 5; kemiljk 3 to 6; nextlevelbuilder 2 to 3; pbakaus derives 7 and shows 3. We use 3: it is the commonest default and each variant can be fully built. Round two: raphaelsalaja defaults to 5, or 6 to 9 with 1 or 2 labelled wildcards; ConardLi, pbakaus and nutlope use 3. Three stands. Nielsen Norman Group's parallel-design guidance gives the same range: at least 3 alternatives, 5 at most.
- **PRO-66** Judge variants one at a time at full size inside the real page, switched by a URL parameter.
  emilkowalski and jakubkrehel review one at a time in context; 0xdesign and dialkit compare side by side. We use full-size switching because small tiles hide spacing and density, and allow a grid for a first cut.
- **PRO-67** When asked to explore, give each variant's best use and cost; when asked to build, make one decision and say why.
  emilkowalski says present variants without a favourite, yet give one motion decision and no menu; Dammyjay93 recommends and then asks. We split by request: exploration gets trade-offs, a build gets one decision.
- **PRO-68** Merge ideas from rejected variants only as a new, fully rendered variant, and compare it again before adopting it.
  0xdesign synthesises a hybrid from the parts the user liked; Owl-Listener and pbakaus forbid grafting. We allow a hybrid only as a new, fully rendered variant. Corrected against Nielsen Norman Group: in its parallel-design study a merged design scored 70% above the average original, the best single design 56%. Was "Do not graft parts of rejected variants onto the winner". Merging is now the expected route, still as a rendered variant.
- **PRO-73** Replay motion at a tenth of normal speed and step through frames before accepting it.
  emilkowalski and kemiljk slow motion 2 to 5 times; jakubkrehel uses 10% speed. We use 10%: it is the stricter setting and one line of script. wheresryan22 slows to 5% speed for contact sheets; 10% stays the default for live review.
- **PRO-74** Fix everything one look reveals before capturing again, and stop after three rounds that change nothing.
  pbakaus batches all fixes per capture; benjitaylor and kemiljk re-render after each fix. We batch and go singly only when fixes interact. Round limits vary: Leonxlnx 3, benjitaylor about 10, pbakaus 1 when unattended; we use 3. Round two converges on 3 rounds: ibelick, Leonxlnx, justinwetch, filipwojda and pbakaus.
- **PRO-76** When building from a design file, take values from the file, map them to tokens, and list undrawn states as missing.
  jakubkrehel builds only what the design draws and reports the rest; pbakaus treats a comp as direction with states left to the implementer. A handed-off design file is a spec; a generated comp is a direction.
- **PRO-113** When a build or dev server fails, diagnose the first error in the log and never edit tracked files to bypass it.
  Level lowered from must: one credible voice and no primary source.
- **PRO-117** Before writing animation code, write a motion inventory with one row per element, and make every shipped animation cite a row.
  No audited credible source backs this rule and no primary source covers it; treat it as one view.
- **PRO-80** Test every rendered value with realistic worst-case data, and every list at zero, one and its upper bound.
  Corrected against W3C Internationalization (IBM figures): was "Double labels under 11 characters; lengthen longer text by 40 to 60%", which understated growth for strings of 11 to 30 characters.
- **PRO-122** Verify state work by walking sequences, and test every consequential flow in both directions.
  No audited credible source backs this rule and no primary source covers it; treat it as one view.
- **PRO-123** Scale verification to risk: one before and after capture for a visual-only change, every width, theme and request body for data writes.
  oil-oil checks one primary viewport plus one other; raphaelsalaja and nutlope run six to eight widths on every change. We set the matrix by risk and keep PRO-43 as the review default. No audited credible source backs this rule and no primary source covers it; treat it as one view.
- **PRO-125** Treat mockups at fixed breakpoints as samples and specify the rule between them for every element.
  No audited credible source backs this rule and no primary source covers it; treat it as one view.
- **PRO-127** Migrate onto a design system in order: shared layout alone, one pilot surface by hand, an idempotent codemod, then fan out.
  No audited credible source backs this rule and no primary source covers it; treat it as one view.
- **PRO-24** Never ship invented numbers, testimonials, customer logos, awards, product screenshots or a made-up logo mark.
  MengTo's company-logos recipe names eleven real brands (NASA, SpaceX, Uber, Visa and others) as the logo row to build, and its demo sets five of them on an invented product. We show a logo row only for real customers or partners who agreed (UXF-107, WRI-43), so no brand list is ever a default.
