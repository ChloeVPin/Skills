# Layout: Hierarchy and composition
A layout succeeds when the eye lands on the main thing first and can find the rest in order.

- **LAY-26** `must` `research` Give each view one focal element and one primary action, and make everything else visibly quieter.
  values: One filled button per view; other actions outlined, ghost or text
  why: A second main action reduces the impact of both and makes it harder to know what to do next.
  check: Count filled primary buttons and highlighted cards per view; more than one of either fails.
  unless: Native Apple apps, where Apple allows up to two prominent buttons per view.
- **LAY-27** `should` `practice` Blur a screenshot and confirm the primary element, the secondary element and the groups still stand out in order.
  values: filter: blur(8px) on the page root, or squint at arm's length
  why: Hierarchy that depends on reading the words is no visual hierarchy.
  check: Apply the blur and name the first three things you see; they must match the intended order.
- **LAY-28** `should` `std` Put the most important content at the top and leading edge, with metadata and actions trailing.
  values: Row order: identifier, key value, metadata, actions. Phone order: core content first, secondary content folded.
  why: Scanning starts at the top leading corner, so a key fact placed last is seen last or missed.
  check: Read each card and row in DOM order; the first text node should be the thing the user identifies it by.
- **LAY-29** `should` `consensus` Make the first viewport state the offer and show the primary action at every width.
  values: h1 on at most 3 lines; at most 2 buttons; buttons visible without scrolling at 375x667 and 1280x720; hero top padding at most 6rem on desktop; if something falls below the fold, shrink type or padding above it
  why: A visitor who sees only one screen should leave knowing what the product is and how to start.
  check: Load at 375x667 and 1280x720 and check the h1, the supporting line and the primary action are all in view. Repeat at 1280x800 and 1440x900.
- **LAY-30** `should` `consensus` Use a card only for an item that is acted on as a unit, and never nest cards.
  values: At most two levels of visible container on any path from page to text
  why: Boxes used for plain layout add borders and shadows with no meaning and flatten the hierarchy.
  check: Walk up from a text node and count ancestors with a border, shadow or fill; more than two fails.
- **LAY-31** `should` `consensus` Give unequal content unequal space, with the more important item larger.
  values: Primary and secondary columns such as 8+4; one tile spanning two columns or rows in a feature grid
  why: Equal cells claim equal importance, which misleads when one finding or feature clearly matters more.
  check: Check each equal-column layout: if the items are not peers, the split should not be 50/50.
  unless: Items that are true peers and must be compared.
- **LAY-32** `should` `consensus` Fix accidental voids: an orphaned last grid item, an underfilled split or one column far longer than its partner.
  values: Flag a section more than 35% empty; fail above 50%; in a split, leave at most a fifth of either column empty; make the widest row span about 10 of 12 columns
  why: Empty rectangles left by a template that did not fit look unfinished.
  check: Render grids with n, n+1 and 1 items; check the last row and compare column heights in splits.
  unless: Space that isolates the focal element is intended; leave it empty and add no filler. When a section looks empty, enlarge its main element or cut the section.
- **LAY-33** `should` `consensus` Shape each section from its content instead of repeating one label, heading and three-card block.
  values: No layout family in adjacent sections; at most two alternating image and text splits in a row; a page of 8 sections uses at least 4 families
  why: The same silhouette for unrelated content is the clearest structural sign of a generated page.
  check: Outline each section as a list of element types; identical outlines for three or more sections in a row fail.
  unless: Sections that hold true peers, such as a list of plans.
- **LAY-34** `should` `research` Place each control beside the thing it changes.
  values: Buttons 8 to 12px from the field or card content they act on; popovers and menus anchored to their trigger, without covering it or content people need while the popover is open (Apple HIG); a search field that filters one list sits directly above that list and may stay pinned to the top toolbar while the list scrolls (Apple HIG, iOS)
  why: Nearness implies relationship, so a distant control needs a label to explain what proximity would have shown.
  check: For each control, measure the distance to its target and check no unrelated element sits between them; open each popover and confirm its trigger is still visible.
- **LAY-35** `must` `std` Keep DOM order the same as visual reading order.
  values: Avoid order, flex-direction: row-reverse and grid placement that changes sequence for meaningful content
  why: Keyboard focus and screen readers follow the DOM, so reordering with CSS alone sends them on a different path.
  check: Tab through the page and compare focus order with visual order; grep for order: and -reverse.
- **LAY-36** `consider` `consensus` Use a bento grid only when items differ in importance, with one tile clearly larger.
  values: One hero tile spanning two columns or rows; shared radius, gap and padding on every tile; varied tile content; as many cells as content items, with spans that tile fully (3 items as 1+2, 5 as 2+3); four to six tiles; text in the same position on every tile
  why: Varied tile sizes claim varied weight, so equal content in a bento is decoration.
  check: Check the grid has exactly one largest tile and that all tiles share radius, padding and gap values.
- **LAY-79** `should` `practice` Keep desktop navigation on one line, 56 to 80px tall, with three to five links and one action.
  values: height 64 to 72px by default, 80px at most; about a tenth of the first screen; one row on phones
  why: A tall or wrapped bar takes the space the first screen needs for the offer.
  check: At 1024px wide, measure the header height and confirm no navigation item wraps.
  unless: App shells that navigate from a sidebar.
- **LAY-109** `should` `std` Keep the tab bar visible in every section, and never hide or disable one of its tabs.
  values: Empty section: keep the tab and explain why there is no content; only a modal view may cover the bar
  why: A bar that disappears or changes makes people lose track of which area they are in.
  check: Visit every section, including empty ones, and confirm the bar and all of its items stay in place.
