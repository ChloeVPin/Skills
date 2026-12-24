# Layout: Alignment and grid
Shared edges make a page look deliberate; a single wrapper and grid produce those edges.

- **LAY-14** `must` `consensus` Align every element to a shared edge, baseline or grid line.
  values: One leading edge per column; one indent step (16px) per nesting level; first baselines aligned across a split
  why: An element that lines up with nothing reads as a mistake even when it is mathematically centred.
  check: Draw vertical guides at each distinct left edge in a screenshot; a column should produce one or two guides.
  unless: A deliberate break that marks a new section or level, made with a full indent step; a short centred block (TYP-22), whose parts share a centre line instead.
- **LAY-15** `must` `consensus` Align two neighbouring edges exactly or separate them clearly, never by 1 to 3px.
  values: 1 to 3px offsets are defects
  why: Edges that sit 1 to 3px apart look like a failed attempt at alignment.
  check: Compare bounding-box x and y positions of adjacent elements; flag differences of 1 to 3px. Measure in the rendered page at device scale factor 2; do not reason from the CSS.
  unless: Intended optical corrections (LAY-23).
- **LAY-16** `should` `practice` Use one content wrapper for the header, every section and the footer.
  values: .wrap { width: min(100% - 2 * var(--gutter), var(--max)); margin-inline: auto } with --max between 1120px and 1280px; app sections keep one page width, with reading content narrowed inside it
  why: Different wrapper widths per section make the left and right edges jump as the page scrolls.
  check: Read the x position of the content wrapper in header, each section and footer; all must match.
  unless: Prose inside the wrapper, which takes a narrower measure (LAY-20).
- **LAY-17** `should` `consensus` Lay regions out on a shared column grid: 12 columns on desktop, 8 on tablet, 4 on phones.
  values: Gutter 24px desktop, 16px phone; spans such as 6+6, 4+4+4, 3+3+3+3; grid-template-columns: repeat(12, minmax(0, 1fr))
  why: Shared tracks are what make blocks in different sections start and end on the same lines.
  check: Check that each block starts and ends on a column line and that no block has an ad hoc pixel width.
  unless: Single-column documents and dense app shells with fixed side panels.
- **LAY-18** `must` `consensus` Keep body content at least 16px from the viewport edge, and 24px or more above phone widths.
  values: padding-inline: 16px on phones, 24 to 32px on tablets, 40 to 80px on desktop; full-width buttons stay inside these margins
  why: Text and controls pressed against the screen edge look clipped and collide with curved corners and gesture zones.
  check: At 320 and 375px wide, measure from the viewport edge to the nearest text or control; fail under 16px.
  unless: Backgrounds and media that bleed on purpose (LAY-19).
- **LAY-19** `should` `practice` Let an element keep the full gutter or run clearly past the edge, on both sides or neither.
  values: Backgrounds and media may bleed; text and controls stay inside the margins. .full-bleed { grid-column: 1 / -1 }; a cropped element is cut by at least 24px, never a sliver
  why: Crossing an edge by a few pixels, or bleeding to one side only, reads as overflow.
  check: Look for elements whose box crosses the wrapper edge by under 24px or on one side only.
  unless: A horizontal scroller (LAY-46), and the picture in a split, which may bleed off its outer edge.
- **LAY-20** `should` `research` Cap running text at 75 characters per line.
  values: max-width: 50ch on text blocks
  why: Prose needs a short measure to be readable.
  check: Count characters in a full line of body text at desktop width; inspect max-width on paragraph containers.
- **LAY-21** `should` `practice` Give every row of a list the same column template, with an empty track for missing content.
  values: grid-template-columns: 32px minmax(0, 1fr) 80px 24px on every row, or subgrid; status dots hang in the gutter
  why: Fixed tracks keep columns lined up across rows even when one row lacks an icon, badge or value.
  check: Remove an optional cell from one row and confirm the other cells keep their x positions.
- **LAY-22** `must` `research` Right-align numbers in tabular figures, start-align text, and give each header its column's alignment.
  values: td.num, th.num { text-align: right; font-variant-numeric: tabular-nums }, in right-to-left pages too; identifying column first, actions last
  why: Numbers aligned on the right edge compare by magnitude, and a header must sit over the values it names.
  check: Inspect text-align on numeric cells and their headers; fail centred headers over right-aligned values.
- **LAY-23** `consider` `consensus` Correct optical alignment after geometric alignment, by one or two pixels.
  values: Icon side of a text button: 2px less padding (16px and 14px). Tracked text: remove trailing letter-spacing.; Centre an icon on its label's cap height, not the line box.
  why: Icons and triangles carry less visual mass than their boxes, so strict box alignment can look off.
  check: Screenshot the control at 2x and compare the visible ink margins on both sides.
  unless: Play triangles, which shift in proportion to their width (SUR-52).
- **LAY-24** `should` `consensus` Top-align the contents of a row as soon as any text in it can wrap.
  values: align-items: flex-start; align small icons with the first line of text
  why: A centred avatar or icon beside three lines of text drifts away from the first line it belongs to.
  check: Render the row with a long string that wraps to three lines and check the icon stays on line one.
  unless: Rows whose text is forced to one line.
- **LAY-25** `consider` `practice` Pick one alignment model for a page, left or centred, and hold it in every section.
  values: Default to left alignment for anything longer than three lines; centre a heading block only over a symmetric body
  why: Mixed centred and left-aligned blocks leave the page without a consistent reading edge.
  check: List text-align and justify values of each section heading block; they should match.
  unless: A single centred statement, such as a closing call to action.
- **LAY-73** `should` `practice` Let the outer section own background and block padding, and the inner wrapper own width and inline padding.
  values: section { padding-block: var(--section-gap); background: var(--ground) } section > .wrap { width: min(100% - 2 * var(--gutter), var(--max)) }; change background only at section edges
  why: Backgrounds then run edge to edge while content stays on the shared wrapper lines.
  check: Inspect each section: the background sits on the full-width element and the max-width on its child.
- **LAY-74** `should` `practice` Align text of different sizes in one row on a shared baseline.
  values: align-items: baseline on the row; align-self: center on any button in it
  why: Centre alignment makes the small text float above the line the large text sits on.
  check: Compare the baseline y position of each text run in the row.
- **LAY-75** `should` `practice` Centre overlays with grid or flex so their edges paint on whole pixels, never with translate(-50%, -50%).
  values: wrapper { position: fixed; inset: 0; display: grid; place-items: center }
  why: At an odd width or height the translate can stop on a half pixel and smear a 1px border over two, while the browser snaps a laid-out box to whole pixels.
  check: At 1x, screenshot a dialog with an odd width: each side of its 1px border is exactly one pixel wide.
- **LAY-76** `should` `practice` Align matching parts across side-by-side cards so titles, prices, lists and buttons share a line.
  values: grid-template-rows: subgrid with grid-row: span 4 on each card, and a fixed grid-row per part when a card can lack one; a flex column with margin-top: auto on the action lines up the action only
  why: Cards with different text lengths otherwise put the same element at a different height in each column.
  check: Read the top offset of each card's button and title across the row; they must match.
- **LAY-77** `should` `research` Size each field to its expected value.
  values: GOV.UK gives a postcode field its 10-character width; one column of fields
  why: Field width tells people how much to type.
  check: Compare each field's width with the length of its expected value; flag one that is clearly too long or too short.
- **LAY-78** `consider` `opinion` Draw the hairlines of a cell grid with a 1px gap over a line-coloured parent.
  values: display: grid; gap: 1px; background: var(--line) on the parent; background: var(--surface) on each cell
  why: Borders on every cell double up where cells meet and leave uneven outer edges.
  check: Inspect the cell grid's CSS: the parent carries display: grid, gap: 1px and the line colour as background; each cell carries the surface colour. No cell may also set a border. Render and measure: gridlines are exactly 1px with even outer edges.
  unless: A grid whose last row is not full, because the empty tracks show as a block of line colour.
