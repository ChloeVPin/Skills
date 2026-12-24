# Typography: Wrapping, truncation and overflow
Text length is unknown at build time, so every slot needs a plan for long content.

- **TYP-33** `should` `consensus` Apply text-wrap: balance to headings and short centered blocks.
  values: h1, h2, h3 { text-wrap: balance } (ignored past 6 lines in Chromium, 10 in Firefox) Support: Chrome 114, Firefox 121, Safari 17.5.
  why: Balanced lines prevent a long first line followed by one stranded word.
  check: Computed text-wrap on headings; no heading ends in a one-word line at 390px or 1440px.
  unless: Text that streams in (TYP-84).
- **TYP-34** `should` `consensus` Apply text-wrap: pretty to paragraphs, list items and captions.
  values: p, li, figcaption, blockquote { text-wrap: pretty } Support: Chrome 117, Safari 26; Firefox has no support and falls back to normal wrapping. MDN warns that pretty is slower than the default algorithm.
  why: It avoids a lone last word without the cost of balancing every line.
  check: grep for text-wrap: pretty on p, li, figcaption and blockquote; confirm code, pre and very long articles are skipped and streamed text is excluded. Note Firefox has no support and falls back to normal wrapping, and check rendering cost on long pages as MDN warns.
  unless: Skip code, pre and very long articles. Text that streams in (TYP-84).
- **TYP-35** `should` `consensus` Place manual line breaks in headings only between phrases, and check them at every width.
  values: Re-author the break for the phone layout; rebalance by cutting a word.
  why: A hard break tuned for desktop lands mid-phrase on a phone.
  check: grep br tags inside h1 to h3; view each at 320px, 768px and 1440px. Also view at 375px.
- **TYP-36** `should` `consensus` Choose wrap, truncate or clamp per field: wrap titles, truncate metadata first, and never truncate numbers, amounts or dates.
  values: Wrap: names, titles. End-truncate: role, description. Middle-truncate: file names, paths, hashes, emails ('Q3-report…v12-final.pdf'). Clamp: previews in fixed-height cards, 2 lines. Narrow table cells whose values must stay distinguishable use the middle ellipsis.
  why: Each strategy keeps different information, and a cut number or date is wrong data.
  check: List text fields with their overflow strategy: names and titles wrap; role and description end-truncate; file names, paths, hashes and emails middle-truncate; previews in fixed-height cards clamp at 2 lines. Flag any number, amount or date that is truncated or clamped mid-value.
- **TYP-37** `should` `std` Use the complete CSS recipe for each kind of truncation.
  values: One line: overflow: hidden; text-overflow: ellipsis; white-space: nowrap. Several lines: display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden.
  why: -webkit-line-clamp does nothing without the box display and orientation.
  check: Every element with -webkit-line-clamp also has display: -webkit-box and overflow: hidden.
- **TYP-38** `should` `std` Give truncated text a way to be read in full.
  values: Tooltip that also opens on keyboard focus, expand control or a detail view. A title attribute alone does not reach touch or keyboard users.
  why: Truncation hides information that some users need.
  check: For each truncated element, verify the full text is reachable: a tooltip that also opens on keyboard focus, an expand control, or a detail view. A title attribute alone fails. Keyboard-test one instance per field type; touch-test that the tooltip is reachable without hover.
- **TYP-39** `must` `std` Let URLs, emails and IDs break with overflow-wrap: anywhere, and never use word-break: break-all on prose.
  values: overflow-wrap: anywhere; min-width: 0 on the flex or grid child overflow-wrap: anywhere needs Safari 15.4 or later; older engines take overflow-wrap: break-word, which does not shrink min-content width.
  why: Strings without spaces overflow their container, while break-all splits ordinary words.
  check: Paste a 200-character URL into every user-content slot; no horizontal scrollbar appears.
- **TYP-40** `should` `consensus` Set white-space: nowrap on badges, tabs and button labels, and size each control around its text.
  why: A label that wraps looks broken and makes sibling controls uneven in height.
  check: At 320px width no button, tab or badge shows two lines.
  unless: Translated labels that cannot be shortened, and labels at enlarged text sizes, which wrap rather than clip (LAY-40, LAY-108).
- **TYP-41** `should` `consensus` Join a number to its unit, and the parts of shortcuts and product names, with non-breaking spaces.
  values: 10&nbsp;MB; ⌘&nbsp;K; or white-space: nowrap around number plus unit Also: &copy;&nbsp;2025; Fig.&nbsp;3; Dr.&nbsp;Smith; &sect;&nbsp;12; CJK number plus unit (38 秒).
  why: A value split from its unit across two lines is easy to misread.
  check: grep rendered strings for number-unit pairs, shortcuts, and abbreviations split by a normal space: 10 MB, ⌘ K, © 2025, Fig. 3, Dr. Smith, § 12, CJK number-unit pairs. Each must use a non-breaking space or a nowrap wrapper. Render at narrow widths and confirm no split occurs.
  unless: Do not glue ordinary words to control heading wraps; use text-wrap: balance.
- **TYP-42** `must` `consensus` Test every text slot with real long content at each breakpoint and fix all overflow.
  why: Placeholder copy hides the overflow that real names, numbers and translations cause.
  check: Insert a 60-character name, a German translation and a 12-digit number; scan 320px to 1440px for clipped or overflowing text.
- **TYP-43** `should` `consensus` Reserve the bold width of tabs and links that become bold when selected.
  values: .tab::after { content: attr(data-text); font-weight: 600; visibility: hidden; display: block; height: 0; overflow: hidden } Layout: .tab { display: inline-grid } with both copies in one cell. Apply any text-box trim to the hidden copy too.
  why: Bold text is wider, so the change shifts every neighbor.
  check: Toggle the selected state and watch the neighbors; nothing moves.
- **TYP-83** `should` `practice` Never truncate text that names or confirms an action; let it wrap or shorten the copy.
  values: Order of fallbacks: wrap to two lines, flexible height, a shorter copy variant, then a minimum scale factor on native
  why: A clipped label such as "Delete Acc…" hides exactly what the person is about to do.
  check: At the narrowest width and the largest text size, read every button, menu item and dialog title in full.
- **TYP-84** `should` `practice` Leave text-wrap: balance and pretty off text that streams in, and space streamed blocks with margin-top only.
  values: Streamed prose: margin-top only; no :last-child or :has() spacing rules
  why: Balanced wrapping recomputes every line as tokens arrive, so words jump between lines while the person reads.
  check: Stream a long reply at slow speed and watch earlier lines; no word may move after it is painted.
- **TYP-85** `consider` `opinion` Size a decorative full-width line in vw from its character count; never size readable text in vw alone.
  values: font-size is about container width / (characters x k); k is the line's own width in em divided by its character count, measured in the chosen face
  why: A screen-wide line that wraps or overflows at one width destroys the effect it exists for.
  check: View at 390px and 1440px; the line stays on one row and its container clips any excess.
  unless: Any text people need to read: viewport-only sizes ignore zoom and fail WCAG 1.4.4 (F94).
- **TYP-102** `should` `std` Set a lang attribute on every element that uses hyphens: auto, and mark manual break points with soft hyphens.
  values: <html lang="en">; hyphens: auto; &shy; inside long words; <wbr> for a break with no hyphen
  why: Browsers hyphenate only when the language is declared and a dictionary for it exists.
  check: Every hyphens: auto rule applies inside an element with a valid lang.
