# Layout: Spacing scale and rhythm
Spacing is the first grouping tool, so every value comes from one scale and every gap states a relationship.

- **LAY-01** `must` `consensus` Take every margin, padding and gap from one spacing scale built on a 4px base.
  values: 4, 8, 12, 16, 24, 32, 48, 64, 96px, stored as tokens (--space-1 to --space-9)
  why: Off-scale values such as 13px or 17px add up to visible inconsistency and make spacing choices impossible to repeat.
  check: Grep margin, padding, gap and inset declarations for px values outside the scale; grep utility classes for arbitrary values such as p-[13px].
  unless: Optical corrections of 1 to 2px (see LAY-23) and hairline borders.
- **LAY-02** `must` `research` Make the gap between groups at least twice the gap inside a group.
  values: 8px inside a group, 16 to 24px between groups, 32 to 48px between sections
  why: Readers judge relatedness by the ratio of distances, so equal gaps hide the structure.
  check: In the rendered page, measure the gap inside a group and the gap to the next group; the ratio must be 2 or more.
- **LAY-03** `must` `research` Give every heading more space above it than below it.
  values: Example: margin-top 48px, margin-bottom 16px; the space above is at least twice the space below; heading to its lead line 16 to 24px
  why: A heading with equal space on both sides floats between sections and attaches to neither.
  check: Compare computed margin-top and margin-bottom of each h2 to h4, including the gap contributed by the parent. Fail a heading whose space above is under 0.75 times the space below.
  unless: The first heading in a container, which needs no top margin.
- **LAY-04** `must` `research` Place each label closer to its own field than to the previous field.
  values: label to input 4 to 8px; input to hint 2 to 4px; field to next field 16 to 24px
  why: With equal gaps a reader cannot tell which field a label describes.
  check: Measure label-to-input and input-to-next-label distances in a rendered form; the second must be at least double the first.
- **LAY-05** `should` `consensus` Vary section spacing by how closely the sections relate, using two or three steps of the scale.
  values: Example: 32px between related blocks, 64px between sections, 96px before a change of subject. Marketing pages at 1440px: 96 to 176px, 64px where the background changes
  why: One padding value on every section gives all content the same weight and reads as a template.
  check: List the vertical padding of every top-level section; flag the page if all values are identical.
  unless: Lists of true peers, which keep identical spacing (LAY-06).
- **LAY-06** `must` `consensus` Give repeated items identical size, padding, gap and internal order.
  values: Cards: media, title, description, action. Fields: label, input, hint, error.
  why: Any variation between peers is read as a difference in meaning or as a mistake.
  check: Compare computed padding and gap across all instances of one card or row component; all must match.
- **LAY-07** `should` `consensus` Group with space first, a background tint second and a divider line last.
  values: Divider, when needed: 1px at low contrast, never combined with a gap above 24px
  why: Space groups content at no visual cost, while each line or box adds weight the reader must parse.
  check: Count border and hr elements between siblings; for each, test whether a larger gap alone keeps the grouping clear.
  unless: Dense tables and lists where extra space would cost too many rows.
- **LAY-08** `must` `consensus` Keep text at least 12px from the edge of any card, panel, row or window.
  values: 12px minimum, under 8px is a defect; card padding 16 to 24px; list row padding 12px, 8px when dense
  why: Words that touch a boundary look clipped and are harder to read.
  check: Inspect computed padding of every bordered or filled container that holds text; fail anything under 8px.
- **LAY-09** `should` `practice` Use the same padding on all four sides of a container.
  values: Measure to the visible edge of the content, such as an avatar or button, instead of to its text
  why: Unequal insets with no cause read as a miss, most often a cramped bottom edge under a comfortable top.
  check: Compare the four computed padding values; any difference needs a stated reason.
  unless: Buttons and inputs, where horizontal padding is larger than vertical by design.
- **LAY-10** `should` `consensus` Choose density from the task and record it as fixed padding values for the whole product.
  values: Dense tool: panel padding 12 to 16px, row padding 8px. Reading or marketing: card padding 24px, section spacing 64 to 96px.; Data-dense dashboard: gap 8px, card padding 12px, table rows 36px
  why: Tools scanned all day need many rows in view, reading pages need air, and drifting between the two looks undecided.
  check: Check that the same component uses the same padding token on every screen of the same kind.
- **LAY-11** `consider` `practice` Build density modes by moving every spacing value one step along the scale.
  values: Compact: each token one step down. Comfortable: default. Spacious: one step up.
  why: Shifting the whole scale keeps proportions intact, where per-component overrides drift apart.
  check: Toggle the density attribute and confirm every spacing token changes, with no hard-coded values left behind.
  unless: Products with a single density.
- **LAY-12** `should` `consensus` Space bordered controls 12px apart and borderless icon controls 24px apart, glyph to glyph.
  values: 12px between bordered or filled controls; 24px between visible glyphs of borderless ones; one extra step before a destructive action
  why: Nothing marks where a borderless target ends, so distance is the only boundary and prevents wrong taps.
  check: Measure the gap between adjacent buttons and between adjacent icon glyphs in toolbars.
  unless: Segmented controls and joined button groups, which share borders by design.
- **LAY-13** `should` `practice` Separate text from its neighbours with a fixed gap instead of leftover space.
  values: gap: 8px to 12px on the row, in addition to any space-between
  why: Space produced by justify-content: space-between shrinks to zero as soon as the text grows.
  check: Find flex rows using space-between with no gap; render them with a long string and check that elements never touch.
- **LAY-70** `should` `practice` Give a container at least as much padding as the gap between its children on the same axis.
  values: padding >= gap; e.g. padding: 16px with gap: 12px
  why: Children spaced wider than the edge inset look like separate items escaping the box.
  check: Compare padding-block with row-gap and padding-inline with column-gap on each container.
  unless: Tables and full-bleed lists.
- **LAY-71** `should` `practice` Step spacing up the scale at each nesting level, working outward from the tightest group.
  values: 4, 8, 12, 16, 24, 32, 48px from innermost to outermost; each level about 1.4x its child; outermost capped at 48 to 64px
  why: A different value per level shows the hierarchy, while one gap at every depth flattens it.
  check: List the gap or padding at each depth along one path from page to text; values must increase outward.
- **LAY-72** `should` `research` Space siblings with gap on the parent and use padding only for the inside of a container.
  values: display: flex; gap: 12px; padding: 16px; no margins on the children
  why: Spacing owned by the parent stays correct when children are added, removed or reused elsewhere.
  check: Grep component styles for margin-top, margin-bottom and margin-inline on child elements.
  unless: Prose flow, where headings and paragraphs carry their own margins (LAY-03).
