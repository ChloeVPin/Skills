# Surfaces: verification log

98 rules (83 checked, 15 added). Basis at the time: standard 22, research 0, consensus 32, practice 43, opinion 1.
Sources fetched in this pass: WCAG 2.2 Understanding 1.4.11 and 1.1.1; W3C CSS Backgrounds and Borders 3 (sections 4 and 6); MDN (forced-colors, mask-image, backdrop-filter, outline, light-dark(), vector-effect, isolation, ::backdrop, CSS scrollbars styling); Apple HIG (Materials, Icons, Tab bars); Google Fonts Material Symbols guide; Android Developers Material 3 in Compose; Microsoft Fluent 2 Elevation; Lucide icon design guide; web.dev (maskable icons, CLS); caniuse (SVG favicons).

## (a) Corrections

| Rule | Old | New | Source |
|---|---|---|---|
| SUR-28 | why: "Safari still needs the prefix" | unprefixed mask-image is Baseline since December 2023; the -webkit- copy only serves older browsers | https://developer.mozilla.org/en-US/docs/Web/CSS/mask-image |
| SUR-22 | why: "Control boundaries need 3:1 non-text contrast"; values: "3:1 for input and ghost-button borders" | 3:1 is required only where the border is the cue that identifies the control (AA); disabled controls exempt; 2.999:1 fails | https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html |
| SUR-66 | no support data | Safari reads SVG favicons from version 26; keep a PNG or ICO fallback | https://caniuse.com/link-icon-svg |
| SUR-36 | no support data | backdrop-filter Baseline since September 2024; prefixed copy for older Safari; HIG placement of glass noted | https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter |
| SUR-83 | no safe zone | maskable safe zone: circle of radius 40% of width; separate "any" and "maskable" files | https://web.dev/articles/maskable-icon |
| SUR-69 | faint thumb at 8 to 12% ink, unchallenged | note: MDN asks for thumb and track contrast and a touch-sized hit area; new SUR-97 states it. The thumb's values were removed on 22 December 2026 | https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scrollbars_styling |
| SUR-17 | conflict resolved for rings and lighter fills only | note: Material 3 uses tonal overlays in dark themes (supports the rule); Fluent 2 keeps shadows at higher opacity (supports the other side) | https://developer.android.com/jetpack/compose/themes/material3 , https://fluent2.microsoft.design/elevation |
| SUR-50 | outline at rest, fill for selected, everywhere | note: Apple HIG prefers filled symbols in tab bars and draws selected states itself | https://developer.apple.com/design/human-interface-guidelines/tab-bars |
| SUR-18 | transparent border presented as the fix | note: MDN confirms box-shadow is forced to none and shows a system-colour border in a forced-colors query | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors |
| SUR-62 | level should | level consider, basis opinion (zero credible voices, no primary source) | count of vetted voices |

Confirmed as stated: inner radius equals outer radius minus border thickness, which SUR-30 extends to padding (CSS Backgrounds 3); shadows take no layout space and do not extend scrollable overflow (SUR-67, SUR-25); two-layer key plus ambient shadows (SUR-11, Fluent 2); icon weight matched to adjacent text (SUR-47, HIG); one consistent icon size, detail and stroke weight (SUR-43, HIG); optical centring fixed in the asset with padding (SUR-52, HIG); standard glyphs for close, delete, search, done, share and More (SUR-78, HIG table); artwork at about 80% of the canvas (SUR-74, HIG); culturally neutral imagery (SUR-57, HIG); Lucide's 24px canvas, 2px stroke, round caps and joins, 2px gaps and pixel-grid alignment (SUR-53, SUR-73, SUR-75, SUR-76); non-scaling-stroke (SUR-48); outlines take no layout space and follow border-radius (SUR-58); ::backdrop only under showModal() (SUR-10); light-dark() Baseline May 2024 (SUR-58).

## (b) Not verified, and why

- Material Design 3 elevation levels, scrim opacity and the shape scale: m3.material.io needs JavaScript and never loaded. Only the Android Compose page was read; it names five shape sizes without default dp values. SUR-04, SUR-05, SUR-10 and SUR-32 carry no Material numbers as a result.
- SF Symbols guidance: not fetched separately; the HIG Icons and Tab bars pages cover weight matching and filled variants.
- Phosphor's grid: not fetched; Lucide alone stands as practitioner evidence for SUR-73 to SUR-76.
- SUR-45: unsized SVG at 300x150 is CSS replaced-element behaviour; no page stating it was fetched.
- SUR-83: the 180x180 apple-touch-icon size; the web.dev page failed to load and Apple's page was not fetched.
- SUR-72: Safari 26 toolbar tinting from fixed elements; only a practitioner post and WebKit bug titles appeared in search, no WebKit documentation.
- SUR-79 (icons on all menu items or none) and SUR-80 (chevron only for navigation): HIG Menus and Lists pages were not fetched.
- SUR-81: the HIG Dark Mode advice on darkening images, quoted in the rule's conflict, was not re-read.
- SUR-48: Lucide's absoluteStrokeWidth prop; not on the design guide page.
- All shadow, alpha and radius numbers (SUR-04, SUR-11, SUR-13, SUR-16, SUR-23, SUR-31, SUR-32): no standard sets them.

## (c) Weakest rules

- SUR-62 (same aspect ratio in a row): zero credible voices; now opinion and consider.
- SUR-12 and SUR-73: level must on one voice each; neither breaks usability if ignored. Candidates for should.
- SUR-37: level must on one voice; the legibility aim is sound, the hex values are one author's.
- SUR-69: the thumb's low contrast conflicts with MDN's advice (SUR-97). Its values were removed on 22 December 2026.
- SUR-26 and SUR-55: bans on side stripes and icon tiles are anti-template taste; real products use both.
- SUR-15, SUR-35, SUR-39, SUR-40: style preferences from one or two voices.
- SUR-72: tied to one Safari release's behaviour and likely to date quickly.
- SUR-31: the 24px cut-off and 6px floor split the sources five ways.
- SUR-50: contradicts Apple's tab bar guidance on its home platform.

## Second pass, 8 December 2026

15 `std` rules whose own text names no standard were read sentence by sentence against their references: 10 supported, 5 partly supported, none unsupported. The `must` rules only partly supported are SUR-43, SUR-60. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **SUR-28**: the `-webkit-` mask prefix is needed only for Chrome before 120 and Safari before 15.4.
- **SUR-72**: the check no longer depends on Safari 26 tinting its toolbars. The release notes do not mention it, but WebKit's source shows the sampling.

### Checks added

SUR-02, SUR-28, SUR-31, SUR-35, SUR-42, SUR-53, SUR-57, SUR-71.

### Detail added

The level and basis did not change unless listed above.

- Meng To: SUR-56.
- UI UX Pro Max: SUR-89.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| SUR-17 | dark themes replace depth shadows with a ring or lighter fill (M3 reference) | Android "Material Design 3 in Compose": "Material 3 represents elevation mainly using tonal color overlays"; "Elevation overlays in dark themes have also changed to tonal color overlays in Material 3." |
| SUR-28 | unprefixed mask-image Baseline since December 2023; keep the prefixed copy for older browsers | MDN mask-image: "Baseline Widely available" (December 2023 in web-features 3.49.0) |
| SUR-74 | artwork about 80% of canvas with 10% margin; glyphs resized by visual weight | Apple HIG Icons: the visual-weight sentence applies to interface icons generally; scope note: the 80%/10% margin sentence sits in the macOS document-icons section ("Define a margin that measures about 10% of the image canvas ... the image occupies about 80% of the image canvas"), not in the general interface-icon guidance. |
| SUR-53 | round line caps (Lucide-style sets) | rests on the first pass, which records Lucide's 24px canvas, 2px stroke and round caps; not fetched again |

### Notes

- SUR-74's 80% and 10% figures come from Apple's section on macOS document icons, not its general icon guidance.

## Fact check, 22 December 2026

- **SUR-02**: the check failed the transparent border SUR-18 asks for.
- **SUR-57**: religious and food symbols removed, since no source names them. Microsoft's Art page now backs the hand-gesture advice.
- **SUR-89**: Microsoft also puts in-app Acrylic on supporting panes.

Added: SUR-100, SUR-102, SUR-111.

## Second check, 22 December 2026

- **SUR-28**: Firefox has had the plain mask property since version 53, so the reason no longer says all older browsers need the prefix. The check no longer demands the eased stops.
- **SUR-56**: Simple Icons' SVG files do carry a name, so the claim that they do not was removed.
- **SUR-69**: the thumb's opacity values were removed, because they are too faint to see.

References added: SUR-57, SUR-72.

## Two-checker pass, 23 December 2026

- **SUR-01**: one voice has the whole rule, so it is now `should` and `practice`.
- **SUR-04**: the page cited for "three or four" tokens shows six.
- **SUR-06**: the written order contradicted the numbers beside it. The numbers stay.
- **SUR-22**: WCAG 1.4.11 asks for 3:1 only where the edge identifies the control, and says nothing of dividers or table cells.
- **SUR-30**: the exception for large or uneven gaps (SUR-31) and for floored radii was missing.
- **SUR-32**: "three steps plus full" was cut, since the cited page lists five sizes.
- **SUR-43**: Apple allows a mix of custom and system icons, so the basis is now `consensus`. "Never a web icon set" was one voice.
- **SUR-44**: three voices ban emoji, one bans Unicode symbols and none bans HTML entities, so only emoji stay. SUR-43 still covers a text arrow used as an icon.
- **SUR-59**: "the most visible defect a page can have" had no source.
- **SUR-60**: object-fit and a load-failure fallback are in neither cited source, so the rule is now `should` and `practice`. alt exists on img only, so the rule says "a text alternative".

References added: SUR-44.

## Third check, 23 December 2026

- **SUR-31**: the floor for inner radii was 6px here and 2px in SUR-30. 2px has two vetted voices, so both now say 2px.
- **SUR-60**: cover crops diagrams and screenshots, so contain is named for pictures that must be seen whole.

## Second round, 23 December 2026

- **SUR-05**: "one level" clashed with the offsets in the values, and Material raises light surfaces by darkening them.
- **SUR-11**: SUR-17 asks for a single ring in dark themes, so the check covers light themes.
- **SUR-14**: a ring with no blur is a focus ring, so the check asks for a blur above 0.
- **SUR-47**: the source means rendered pixels, not a 24px grid, and the values now name it.
- **SUR-49**: only two practitioners give the ranges, so the basis is `practice`.
- **SUR-50**: Apple prefers filled symbols in tab bars.
- **SUR-74**: Apple's 80% is for macOS document icons.
- **SUR-78**: NN/g finds that few icons are understood without a label, so the reason now follows Apple.
- **SUR-87**: visionOS windows use another glass, so the rule names Liquid Glass. On tvOS, images and buttons take it in focus.
- **SUR-91**: "means nothing" was too absolute.

References added: SUR-17, SUR-47, SUR-74.

References removed: SUR-13.

## Second round, third check, 23 December 2026

- **SUR-87**: Apple puts alerts and popovers in the glass layer too, and the check failed them.

## Third round, 23 December 2026

- **SUR-12**: the check failed Fluent's own shadows and the dark ring of SUR-17.
- **SUR-24**: browsers round a 1.5px border down to 1px on a 1x screen.
- **SUR-37**: the example measures 2.38:1 over white without blur, so it failed the rule's own check. No vetted source gives 0.08 to 0.18.
- **SUR-45**: an svg without a size fills a div and collapses to nothing in a button.
- **SUR-70**: the same author gives two radii for the badge.
- **SUR-75**: a 1.5px stroke gives one sharp and one grey edge, which the check failed.
- **SUR-79**: Apple allows icons for all items or none, so the empty slot broke the rule.
- **SUR-81**: COL-64 allows slight darkening.
- **SUR-83**: Safari 26 supports SVG icons everywhere, the Home Screen included.

References added: SUR-24, SUR-45, SUR-67, SUR-79, SUR-83.

## Fourth round, 23 December 2026

- **SUR-03**: the limit of one raised region is for emphasis only, and a ring drawn as a shadow is an edge (SUR-16).
- **SUR-15**: the check flagged the inset highlight that SUR-17 recommends.
- **SUR-33**: the check failed a rounded card in a square section and a link in a docked sidebar.
- **SUR-34**: progress bars, radio buttons and switches are round by design, and the check failed them.
- **SUR-80**: the check failed accordions, and only Apple's pages back the promise of a chevron.

References added: SUR-03, SUR-80.

## Fifth round, 23 December 2026

- **SUR-02**: the check failed the translucent borders that Vercel recommends beside a shadow.
- **SUR-31**: each number has two voices, so the basis is `practice`.
- **SUR-53**: a path that sets neither value gets butt and miter, and the check passed it.
- **SUR-85**: W3C asks for the colours from the styles, not from the screen, and hover effects need no 3:1.
- **SUR-100**: on a divider without `position: relative` the drag area took the width of the page.

References added: SUR-53.

## Fifth round, confirmation, 23 December 2026

- **SUR-53**: "Round is the default" contradicted the sentence before it.

## Sixth round, 23 December 2026

- **SUR-71**: the eight radii are one person's recipe. In Chromium four layers hid the edge as well.
