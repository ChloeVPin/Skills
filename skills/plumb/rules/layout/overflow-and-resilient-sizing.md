# Layout: Overflow and resilient sizing
Real content is longer, shorter and stranger than the mock-up, so sizes come from content and constraints.

- **LAY-37** `must` `std` Set min-width: 0 on flex and grid children that hold text.
  values: min-width: 0 on the flex child; grid-template-columns: minmax(0, 1fr) in grids
  why: These children default to a minimum of their content width, so long text overflows where it should wrap or truncate.
  check: Put a 200-character unbroken string in each text slot and check that the flex or grid child stays inside its container.
- **LAY-38** `must` `consensus` Set flex-shrink: 0 on avatars, icons, badges and trailing actions in flex rows.
  values: flex-shrink: 0 (or flex: none); white-space: nowrap on badges
  why: Fixed-size items otherwise squash into ovals or wrap when a sibling grows.
  check: Render the row with a very long title and check avatars stay square and badges stay on one line.
- **LAY-39** `must` `std` Size text containers with padding, min-width and min-height, never fixed width or height.
  values: min-width: 120px; min-height: 40px; padding-inline: 16px
  why: Translated strings run 30% to 200% longer and zoomed text grows taller, so fixed boxes clip.
  check: Grep for width and height in px on buttons, tabs, chips and labels; test at 200% text zoom.
  unless: Icon-only controls with a fixed square size.
- **LAY-40** `must` `consensus` Decide per text slot how overflow behaves: wrap first, truncate only where the full text stays reachable.
  values: overflow-wrap: anywhere for identifiers; text-overflow: ellipsis with overflow: hidden and white-space: nowrap; -webkit-line-clamp: 2 with display: -webkit-box, -webkit-box-orient: vertical and overflow: hidden; a +N control for long tag rows; truncate filenames in the middle; never truncate numbers
  why: Unhandled long strings break the layout, and silent truncation hides meaning.
  check: Feed each slot a long name, a long URL and 20 tags; nothing may overflow and nothing may become unreachable.
- **LAY-41** `must` `std` Allow no horizontal page scroll at any supported width, and never mask it with overflow-x: hidden on body.
  values: img, video { max-width: 100%; height: auto }; wide tables in their own overflow-x: auto wrapper; pre { white-space: pre; overflow-x: auto }
  why: Sideways scroll is a layout failure users hit at once, and hiding it clips content instead of fixing the cause.
  check: At 320, 375, 768, 1024 and 1440px assert document.documentElement.scrollWidth <= clientWidth, with any overflow rule on html and body switched off first, because hidden on both makes that test pass.
  unless: A wrapper around off-screen entrance animations may use overflow-x: clip (LAY-80).
- **LAY-42** `should` `std` Use width: 100% for full-width elements, never 100vw.
  values: width: 100%; or inset-inline: 0 for fixed bars
  why: 100vw includes the scrollbar width, so the element is wider than the page whenever a classic scrollbar shows.
  check: Grep for 100vw; test with scrollbars set to always visible. Test with a classic 15px scrollbar drawn.
- **LAY-43** `must` `consensus` Render menus, popovers, tooltips and dialogs where no ancestor can clip them: in the top layer or in a portal.
  values: <dialog> opened with showModal(), the popover attribute, or a portal outside the clipping ancestor; clamp to the viewport and flip sides when space runs out; when an overlay does not fit: flip, then shift along the edge, then cap its height and scroll inside; keep 8px from trigger and viewport edges; CSS anchor positioning (position-area, position-try-fallbacks) inside @supports
  why: An absolutely positioned menu inside an overflow: hidden or scrolling ancestor gets cut off.
  check: Open each overlay with its trigger near every viewport edge and inside a scrolling container.
- **LAY-44** `should` `consensus` Test every component with one item, many items, the longest value and each optional field missing.
  values: 1 item, 50 items, a 60-character name, no avatar, no description; omit the line for a missing field
  why: Layouts built on average sample data break at the extremes real data contains.
  check: Render a fixture for each case and check for overflow, voids and orphaned separators or dashes.
- **LAY-45** `should` `consensus` Lay out with native CSS: gap, grid, aspect-ratio, sticky and intrinsic sizing, with no script measurement.
  values: gap for spacing; place-items: center; grid-area: 1 / 1 to stack; inset: 0; position: sticky
  why: Script-measured layout thrashes and breaks before hydration, and margin or position hacks fail when content changes.
  check: Grep for getBoundingClientRect and offsetWidth used to set sizes, and padding-top percentage hacks.
  unless: Measurements that CSS cannot express, such as anchoring to a moving canvas object.
- **LAY-46** `should` `consensus` Show part of the next item in a horizontal scroller and pad both ends equally.
  values: padding-inline: 24px; scroll-padding-inline: 24px; scroll-snap-type: x mandatory; item width set so the next one shows 16 to 32px; five or more items; reachable by touch and keyboard scrolling
  why: A row that ends exactly at the container edge looks complete, so people can miss that it scrolls.
  check: At 375px check that part of the next card is visible and the first and last cards rest on the page margin.
- **LAY-47** `should` `consensus` Give collapsed content a labelled control that says how much is hidden.
  values: 'Show 12 more results'; '+8' on a tag overflow that opens the full list
  why: A bare 'More' gives no reason to open it and no sense of what is behind it.
  check: Check each disclosure label includes a count or a noun, and that it is a real button reachable by keyboard.
- **LAY-80** `should` `std` Clip decorative overflow with overflow: clip, never overflow: hidden.
  values: overflow-x: clip on the wrapper of off-screen entrance animations; keep position: fixed elements outside transformed sections
  why: hidden creates a scroll container, which breaks position: sticky inside it and can still be scrolled by script or focus.
  check: Grep for overflow: hidden and overflow-x: hidden on section and page wrappers.
  unless: Boxes that must scroll.
- **LAY-81** `consider` `opinion` Wrap the minimum of an auto-fit grid track in min(100%, x).
  values: grid-template-columns: repeat(auto-fit, minmax(min(100%, 250px), 1fr))
  why: A bare pixel minimum overflows any container narrower than that minimum.
  check: Grep for minmax( followed by a px or rem value inside repeat(auto-fit or auto-fill.
- **LAY-82** `should` `practice` Keep button labels and navigation links on one line at every width from 320 to 1920px.
  values: Fix in this order: shorten the label, set white-space: nowrap, collapse the row into a menu
  why: A two-line button or nav link breaks the row height and reads as a layout bug.
  check: Sweep 320 to 1920px and compare each button's height with its single-line height.
  unless: Translated labels that cannot be shortened, and labels at enlarged text sizes, which wrap rather than clip (LAY-40, LAY-108).
- **LAY-83** `consider` `opinion` Never let a box scroll by only a few pixels.
  values: Give the content room, or set overflow: clip
  why: A 1 to 2px overflow draws a scrollbar and captures wheel input for nothing.
  check: Flag elements with overflow auto or scroll where scrollHeight minus clientHeight is between 1 and 4px.
- **LAY-84** `should` `research` Use one vertical scroll container per screen.
  values: The page or the main pane scrolls
  why: Nested scrollers trap wheel and touch gestures and hide how much content exists.
  check: Count elements with overflow-y auto or scroll that are ancestors of one another.
  unless: Independent panes, such as a list beside a detail view, and blocks that scroll sideways.
- **LAY-85** `should` `practice` Keep a tall table's header sticky and opaque, and pin the row-naming column when the table scrolls sideways.
  values: table { isolation: isolate } thead th { position: sticky; top: 0; z-index: 1; background: var(--surface) } th[scope=row] { position: sticky; inset-inline-start: 0; background: var(--surface) } thead th:first-child { inset-inline-start: 0; z-index: 2 }; a table in an overflow-x: auto box needs a height limit on that same box, or its header will not stick
  why: Without the header and the naming column in view, a cell's value loses its meaning.
  check: Scroll the table down and sideways; header and first column stay visible with no rows showing through.
- **LAY-86** `consider` `std` Set a minimum and maximum size on every resizable pane and adapt the layout across that range.
  values: min-width and max-width (or min and max block size) on the pane; minimums large enough that the divider stays visible and easy to drag (Apple HIG, macOS split views)
  why: An unbounded pane can be dragged until its content or its neighbour collapses, and a pane that gets too small can make its divider seem to disappear.
  check: Drag each pane to both limits and confirm nothing clips or overlaps and the divider stays visible and draggable.
- **LAY-100** `must` `std` Keep all content readable when users raise line, paragraph, letter and word spacing to the WCAG text-spacing values.
  values: line-height 1.5; paragraph spacing 2em; letter-spacing 0.12em; word-spacing 0.16em, all applied at once (WCAG 2.2 SC 1.4.12, AA)
  why: People with low vision or dyslexia override spacing, and fixed-height boxes then clip or overlap their text.
  check: Apply the four values with a user stylesheet or bookmarklet and look for clipped, overlapping or hidden text.
- **LAY-102** `must` `std` Let text scale to 200% with no clipped, truncated or overlapping content.
  values: WCAG 2.2 SC 1.4.4 (AA); sizes in rem or em; no text sized only in viewport units (failure F94); form controls scale with their text
  why: Low-vision users enlarge text without assistive technology, and content that breaks at that size is lost to them.
  check: Set browser zoom to 200% and, separately, the default font size to 32px; check for clipping (failure F69).
  unless: Captions and images of text.
- **LAY-105** `must` `std` Give every sticky element an inset and keep overflow hidden, auto and scroll off the ancestors between it and its scroller.
  values: position: sticky; top: 0; ancestors use overflow: visible or clip (LAY-80)
  why: A sticky element pins to its nearest ancestor with a scrolling mechanism, and without an inset it behaves as relative.
  check: Scroll the page; if the element does not pin, walk up its ancestors looking for overflow other than visible or clip.
- **LAY-125** `should` `std` Never set overflow: hidden on html or body of a page whose content can outgrow the screen, except while a modal is open.
  values: The browser applies the root's overflow to the viewport, so hidden there removes scrolling by touch, wheel and scroll bar (CSS Overflow). Zoom and short phones are where content outgrows the screen (WCAG 1.4.4, 1.4.10; A11-52). Full-screen hero: min-height: 100svh (LAY-61), with the page carrying on below. Modal lock: INT-107. Decorative overflow: clip it on a wrapper (LAY-80).
  why: A locked root cuts off everything past the first screen, and short phones and zoomed windows are where that content ends up.
  check: Grep html and body rules for overflow: hidden outside a modal-open selector; at 390x664 and at 200% zoom, scroll by touch or wheel to every control and every line of copy.
  unless: An app shell that fills the viewport and scrolls its own regions (LAY-61).
