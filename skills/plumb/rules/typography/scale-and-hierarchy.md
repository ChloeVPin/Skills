# Typography: Scale and hierarchy
Decide the text roles once, then make every element use one of them.

- **TYP-01** `must` `consensus` Define a type scale of named roles, each fixing size, line-height and weight, and use only those roles.
  values: Display 2.25rem/1.1/600; Title 1.5rem/1.2/600; Heading 1.125rem/1.3/600; Body 1rem/1.5/400; Caption 0.8125rem/1.4/400 A size that falls between two steps snaps to the step below and takes that step's line-height (19px becomes 18px).
  why: One decision per role keeps text consistent across screens and contributors.
  check: List every computed font-size on a screen; each must map to a role token. More than 6 distinct sizes is a defect. grep arbitrary sizes such as text-[19px] or font-size: 19px.
- **TYP-02** `should` `consensus` Generate sizes from one ratio and keep adjacent roles visibly apart.
  values: Ratio 1.2 for dense product UI, 1.25 by default, 1.333 for expressive pages. 16px base at 1.25: 16 / 20 / 25 / 31 / 39 / 49. At least one step between body and the main heading is 1.25x or more. Full 1.25 ladder in rem: 0.64, 0.8, 1, 1.25, 1.563, 1.953, 2.441, 3.052. If two sizes look nearly alike, make them the same size.
  why: Steps like 15, 16 and 17px cannot signal different jobs, so the hierarchy reads flat.
  check: Sort the computed font sizes and divide each by the one below; flag any ratio under 1.15 between two different roles.
- **TYP-03** `should` `practice` Give every element of the same kind the same type style, and never resize one peer to fit its text.
  why: A size difference between peers implies a difference in importance that does not exist.
  check: Compare the computed font shorthand across all card titles, all form labels and all table cells; each group must return one value.
- **TYP-04** `should` `consensus` Separate levels with weight and text color before reaching for a bigger size.
  values: At 14px: value 600 in primary color, label 500 in secondary, meta 400 in muted. Define four text colors: primary, secondary, tertiary, disabled. Use named text colors, never opacity steps on a text color. Secondary list text keeps the body size in a muted color.
  why: One size can hold three clear tiers, and weight adds presence without taking space.
  check: In a dense panel, count font sizes; three tiers should need at most two sizes. grep text color classes with an opacity suffix (for example text-muted-foreground/60).
- **TYP-05** `should` `consensus` Use at most two font weights per view in product UI, three on a page with display type.
  values: 400 with 500 or 600; 700 only at 32px and above
  why: Each extra weight dilutes the contrast that makes emphasis visible.
  check: Collect computed font-weight across the view and count the distinct values.
- **TYP-06** `should` `consensus` Mark emphasis inside a role with one weight step, and set text beside icons at medium weight.
  values: 400 to 500; never a size change
  why: A size change breaks the scale, and medium weight balances an icon's stroke.
  check: List emphasis spans inside each role: emphasis differs by exactly one weight step (400 to 500 range) and no size change. Text beside icons computes to medium weight. Flag any emphasis that changes size.
- **TYP-07** `should` `opinion` Set UI headings at weight 500 to 600 and large display headings at 400 to 600.
  values: UI headings 500-600; display 400-600 with negative tracking; no 700 or heavier below 32px
  why: That range reads as a heading without shouting, and heavy weights at large sizes dominate the page.
  check: Read computed font-weight on h1 to h4; flag 700+ under 32px and 800+ anywhere.
- **TYP-08** `should` `practice` Map heading levels to descending scale steps and keep every heading at or above body size.
  why: A subordinate heading that outweighs its parent misreports the document structure.
  check: Computed size of h1 >= h2 >= h3 >= body in every template.
  unless: A deliberate small uppercase overline.
- **TYP-09** `should` `practice` Set a metric as a small muted label, a large figure and a small delta, with the unit on the figure's line.
  values: Label 12px/500/muted; value 28px/600/primary with tabular-nums (48-72px on a marketing tile); delta 12px/500; white-space: nowrap on value plus unit
  why: Label and value at one size and weight give the eye no entry point.
  check: Inspect each metric component's computed styles: label is a small muted string (about 12px/500), the value is large (about 28px/600, or 48-72px on a marketing tile) with tabular-nums, the unit sits on the value's line under white-space: nowrap, and the delta is small. Label and value at one size and weight is a failure.
- **TYP-10** `should` `consensus` Use fixed rem sizes inside product UI, and reserve clamp() for display headings on marketing pages.
  values: font-size: clamp(2rem, 5vw, 4rem); upper bound at most 6rem Derive the middle term from two anchors: slope = (max - min) / (maxViewport - minViewport); intercept = min - slope x minViewport. 16px at 320 to 24px at 1200 gives clamp(1rem, 0.818rem + 0.909vw, 1.5rem). A font-size in viewport units alone does not respond to zoom and fails WCAG 1.4.4 (failure F94); keep a rem term in the preferred value and test at 200% zoom. Set a display clamp's minimum from the heading's longest word: compare that word with the narrowest phone width, and make sure it fits on one line without overflowing or breaking inside the word (Meng To's neoclassical-ledger-ui). We test at 320px, A11-52's reflow width, less the page margins.
  why: Fluid sizes remove breakpoint jumps on hero text but make dense interfaces unpredictable.
  check: grep clamp( and vw inside font-size; no match should sit inside the app shell. No font-size above 6rem. Flag a bare vw font-size with no clamp bounds. At 320px wide, the longest word of each display heading sits on one line inside its container.
- **TYP-11** `should` `practice` Scale headings down on small screens and leave body text at its desktop size.
  values: Phone: h1 32-38px, h2 24-30px, h3 20-24px, body 16px Rule of thumb: phone headings 20 to 30 percent smaller than desktop.
  why: Desktop display sizes overflow a phone, while smaller body text becomes unreadable.
  check: At 390px width read computed sizes: body still 16px, h1 at most 38px, no horizontal scroll.
- **TYP-12** `should` `consensus` Reserve the largest display size for headlines of a few words, and set sentence-length headlines a step or two smaller.
  values: By rendered length: up to 20 characters takes the full display size; 21 to 50 a normal display size; 51 to 90 a smaller step; over 90 gets rewritten. About 32 characters (four to six words) fits two lines at every width. Characters per line is roughly line width / (font size x 0.5).
  why: A long headline at display size fills the viewport and strands words on their own lines.
  check: At 1440px the h1 wraps to at most three lines and the next element is still above the fold. A headline that wraps to four lines is a size error. Fix by cutting words first, widening the measure second, shrinking last.
- **TYP-70** `consider` `opinion` On brand and landing pages, set the main headline at least 3.5 times the body size.
  values: Headline 3.5x to 5x body (16px body gives 56-80px at desktop). Cap the page at five sizes: one very large, one text, one small, plus at most two more. Reference set at 1440: h1 84px, h2 52px, h3 25px, lead 21px, body 16px, label 14px.
  why: A large gap between headline and body reads as a deliberate decision, while near-equal sizes read as an unset default.
  check: At 1440px divide the computed h1 size by the body size; under 3.5 on a marketing page is a flag.
  unless: Product UI, dashboards and docs.
- **TYP-71** `consider` `opinion` On a marketing page, keep section headings at 40px or larger at a 1440px viewport.
  values: h2 at 40px or more at 1440; hero h1 about 1.5x the section heading; section heading about 2x the item title
  why: Small section headings under a large hero flatten the page into one undivided column.
  check: At 1440px read the computed font-size of every h2 below the hero; the median must be 40px or more.
  unless: Product UI and documentation.
- **TYP-72** `should` `practice` Put at least twice as much space above a heading as below it, and turn hyphenation off in headings.
  values: h2 { margin-top: 24px; margin-bottom: 8px; hyphens: none; break-after: avoid }. Use at most three heading levels inside one document.
  why: A heading belongs to the text that follows it, and a hyphenated heading looks broken.
  check: For each h2 and h3 compare the gap above with the gap below; above must be at least 2x.
- **TYP-73** `should` `practice` Limit heading width in ch on the heading element so lines break where intended.
  values: h1 { max-width: 20ch } h2 { max-width: 30ch } h3 { max-width: 40ch }; display type over 40px may go down to 14ch
  why: A heading that spans the full container breaks at random points and leaves one-word last lines.
  check: Computed max-width on h1 to h3 is set in ch; resize from 390px to 1440px and count the lines.
- **TYP-74** `consider` `opinion` Mark up a large intro sentence or pull quote as p or blockquote, below headline size, at about 25 words.
  values: At most 36px desktop, 32px tablet, 24px phone; up to 3 lines (4 on phone)
  why: A sentence set at headline scale fills the screen and pollutes the heading outline.
  check: No h1 to h3 element holds more than about 12 words.
