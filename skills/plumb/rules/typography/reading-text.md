# Typography: Reading text
Size, measure and leading decide whether paragraphs get read.

- **TYP-13** `must` `research` Set reading text at 1rem (16px) or larger, in rem units.
  values: Body 1rem; dense product UI text (controls, menus, table cells) may use 0.875rem Set no px font-size on the root element. Brand-page body may run 16 to 20px. Menu rows, descriptions and facts on public pages: 16px/24px. WCAG sets no minimum font size; 1.4.4 (AA) only requires that text resizes to 200% without loss. Reference points: USWDS body at least 16px; GOV.UK body 19px; Butterick 15 to 25px.
  why: Smaller body text fails many readers, and rem honors the browser font-size setting and zoom.
  check: Computed font-size of p is 16px or more at default settings; set the browser default to 20px and confirm text grows. grep html { font-size: ...px }.
- **TYP-14** `should` `consensus` Set no text below 12px, and keep captions and metadata at 12 to 13px.
  values: Floor 12px; caption 13px. Native apps follow the platform minimum: iOS 11pt, macOS 10pt, visionOS and watchOS 12pt, tvOS 23pt; Material label small is 11sp.
  why: Below 12px legibility collapses for many readers, and shrinking text to fit more reads as a wireframe.
  check: Query all text nodes and flag any computed font-size under 12px.
- **TYP-15** `must` `consensus` Keep input text at 16px or larger on touch devices.
  values: 16px below 640px, 14px allowed above (Tailwind: text-base sm:text-sm) Scope the bump to touch: @media (pointer: coarse) { input, select, textarea { font-size: 16px } }. Disabling zoom in the viewport meta blocks the resizing that WCAG 1.4.4 (AA) requires.
  why: iOS Safari zooms the page when a focused input has smaller text.
  check: Focus each input, select and textarea in iOS Safari; the page must not zoom. grep maximum-scale=1 and user-scalable=no in the viewport meta; neither is an acceptable fix.
- **TYP-16** `must` `research` Cap prose at 45 to 75 characters per line, aiming for about 65.
  values: max-width: 55ch to 65ch on the text container. UI body 45-65 characters; captions 40-60; phones 35-60. Quick test: a full line holds two to three lowercase alphabets. Safe container: max-width: min(65ch, 90vw). A lead paragraph takes about 40ch.
  why: Long lines make the eye lose its place on the return sweep, and very short lines chop the rhythm.
  check: Count characters in a full rendered line of real copy at each breakpoint; recount when the face or size changes.
  unless: Tables and code blocks may run wider.
- **TYP-17** `must` `research` Set line-height unitless and by role: tight for display, moderate for headings, open for body.
  values: Display 1.0-1.1; headings 1.1-1.3; body 1.5 (range 1.4-1.6); long-form up to 1.75 UI labels 1.2-1.4.
  why: The best leading shrinks as type grows, and unitless values scale with font size.
  check: grep line-height values in px; divide computed line-height by font-size for each role.
- **TYP-18** `must` `consensus` Give any text that wraps a line-height of at least 1.3, and 1.4 once it reaches three lines.
  values: Tight leading is for one or two lines in a height-limited row, or a display heading of up to two lines (TYP-17). Apple HIG says the same for native text: avoid tight leading at three or more lines.
  why: Tight leading suits a single line; wrapped lines at tight leading collide.
  check: Find elements taller than one line whose line-height to font-size ratio is under 1.3, other than display headings of exactly two lines.
  unless: A display heading of up to two lines may keep TYP-17's 1.0-1.1; at three lines this rule applies.
- **TYP-19** `should` `consensus` Increase line-height for longer lines, serif faces and light text on dark backgrounds.
  values: On dark surfaces also add slight tracking, or one weight step if strokes look thin
  why: Each of those makes the next line harder to find or the text look tighter.
  check: For each of the three conditions (lines longer than the body default, a serif face, light text on a dark background), compare the computed line-height with the base body value: it must be increased, or on dark surfaces tracking or one weight step added. Record per case.
- **TYP-20** `should` `consensus` Avoid combining line-height near 1 with overflow: hidden on a text box.
  why: Stacked diacritics, descenders and tall scripts such as Vietnamese and Thai get clipped.
  check: Render accented capitals and descenders (for example a Vietnamese name and 'gypsy') in the element and look for cut strokes. Test strings: Đặng Thị Ngọc Hân; สมศักดิ์ ใจดี; نور الهدى عبد الرحمن.
- **TYP-21** `should` `research` Align interface text to start, and justify only long-form columns with hyphenation on.
  values: text-align: start. If justified: text-align: justify; hyphens: auto; correct lang attribute. hyphens: auto does nothing without a lang attribute and a hyphenation dictionary for that language.
  why: Justified text without hyphenation opens rivers of space, and start follows the reading direction.
  check: grep text-align: justify; each hit needs hyphens: auto and a lang attribute.
- **TYP-22** `should` `research` Center only short statements; left-align paragraphs and keep a heading on the same edge as its body.
  why: Centered paragraphs have ragged starts, which makes each new line harder to find.
  check: Flag text-align: center on any block that renders more than three lines.
- **TYP-23** `should` `practice` Never shrink or gray out body text to make a layout fit; cut the copy instead.
  values: Card body at reading size in near-full ink, at most 2 lines; table cells stay at the UI body size (14px) A sentence the person must read (a fee, a limit) takes at least 14px in the secondary text color or stronger.
  why: Small muted paragraphs are unreadable and mark a layout as generated.
  check: Flag paragraphs with font-size under 14px or text contrast under 4.5:1.
- **TYP-75** `should` `research` Separate paragraphs with vertical space or a first-line indent, never both, and never with doubled br tags.
  values: p + p { margin-top: 0.75em to 1em } or text-indent: 1.5em with no margin. Product prose in whole pixels: 12px between blocks, 4px between list items, 24px list indent.
  why: Two signals for one break waste space, and br pairs cannot be restyled or read as paragraphs by assistive tech.
  check: grep <br><br> and <br /><br />; flag paragraphs that have both text-indent and a top or bottom margin.
- **TYP-76** `consider` `opinion` Keep timed on-screen text visible long enough to read twice at about 140 words per minute.
  values: 140 words per minute comfortable; 180-200 is a ceiling; shortest caption event about 1 second; animate per character only on short titles
  why: Captions and animated titles that leave before a reader finishes carry no information.
  check: Count the words, divide by 140 and double it; the hold time in minutes must be at least that.
  unless: Text that stays on screen after the animation ends.
- **TYP-77** `consider` `practice` Set minimum text size by medium: 24px on a 1920x1080 slide, 10pt in print, 16px on the web.
  values: Slides 24px or more; print body 10 to 12pt; web body 16 to 18px
  why: Viewing distance changes how large a glyph appears, so one floor cannot serve every medium.
  check: Measure the smallest text per medium: a 1920x1080 slide keeps text at 24px or more, print body stays within 10 to 12pt, web body at 16 to 18px. Flag anything below its medium's floor.
- **TYP-96** `must` `std` Make all text resize to 200 percent without clipping, overlap or lost functionality.
  values: Size text and its containers in rem or em; no fixed-height text boxes. Captions and images of text are exempt.
  why: WCAG 1.4.4 (AA) requires it, and people with low vision rely on browser zoom and text-size settings.
  check: Zoom to 200% and set the browser default font size to 32px; nothing is clipped, truncated or overlapped (failure F69).
- **TYP-97** `must` `std` Keep content intact when users override line height, paragraph, letter and word spacing to the WCAG text-spacing values.
  values: line-height 1.5; spacing after paragraphs 2em; letter-spacing 0.12em; word-spacing 0.16em, all relative to font size
  why: WCAG 1.4.12 (AA) requires no loss of content or function under those overrides.
  check: Inject * { line-height: 1.5 !important; letter-spacing: 0.12em !important; word-spacing: 0.16em !important } p { margin-bottom: 2em !important }; no text is cut off or overlaps.
- **TYP-98** `consider` `std` For WCAG AAA text blocks, cap lines at 80 characters, avoid justification and allow 1.5 line spacing.
  values: 80 characters or glyphs, 40 for CJK; no justified text; line spacing at least 1.5 within paragraphs; paragraph spacing at least 1.5 times line spacing; 200% resize with no horizontal scroll; user-selectable text and background colors. A mechanism to reach these values is enough; the default design need not use them.
  why: WCAG 1.4.8 (AAA) lists these as presentation settings users must be able to reach.
  check: For AAA-target pages, verify a mechanism reaches each 1.4.8 setting: lines capped at 80 characters (40 for CJK), no justified text, line spacing at least 1.5, paragraph spacing at least 1.5 times line spacing, 200% resize with no horizontal scroll, and user-selectable text and background colours. Test each; the default design need not use them, only allow them.
  unless: Projects that target AA only.
- **TYP-99** `must` `std` Never set font-size in viewport units alone; add a rem term so text still scales.
  values: font-size: calc(1rem + 1vw) or clamp(1rem, 0.8rem + 1vw, 1.5rem). A rem + vw size grows slower than zoom: on a 1280px-wide window these grow 1.556x and 1.6x at 200% zoom (plain rem grows 2x) and 2.11x and 2.13x at 300%. WCAG asks that text can reach double size by some zoom or text-size setting, not by the 200% step. Keep the vw term no larger than the rem term at 1280px so the text doubles by 300% zoom (the canon's test ceiling), keep body text in rem, and limit fluid sizing to large display type.
  why: Viewport-sized text ignores zoom and text-size settings, which WCAG lists as failure F94 of 1.4.4.
  check: grep font-size values whose only length is vw, vh, vmin or vmax and fail them; then on a 1280px-wide window record each fluid size's rendered px at 100% zoom, zoom to 300% and fail any that is less than 2x its 100% size.
- **TYP-100** `should` `research` Space paragraphs 1em to 1.5em apart and list items at least 0.5em apart.
  values: p + p { margin-top: 1em }; li + li { margin-top: 0.5em }
  why: USWDS finds that less than 0.5em fails to separate blocks and more than 1.5em breaks the flow.
  check: Measure computed styles at rendered size: p + p margin-top sits between 1em and 1.5em; li + li margin-top is at least 0.5em. Flag either bound violated.
- **TYP-111** `should` `std` When a container's width follows the viewport, never set font-size in container query units alone; add a rem term, as TYP-99 requires for viewport units.
  values: Applies to cqi, cqw, cqh, cqb, cqmin and cqmax, and to min(), max() or a custom property where that term wins. font-size: calc(1rem + 1cqi). WCAG failure F94 names viewport units only; container units act the same here because each is 1% of a container that shrinks in CSS pixels as zoom grows (our reading, confirmed by test).
  why: Zoom shrinks a fluid container in CSS pixels, so text sized only by it stays the same size on screen.
  check: Grep font-size, and the custom properties it uses, for cq units, then apply TYP-99's zoom measurement to each one.
  unless: The container has a fixed size in rem or px on the axis the unit measures, so zoom enlarges it like everything else. A fixed width with container-type: inline-size covers cqi and cqw in horizontal text; cqh, cqb, cqmin and cqmax can still fall back to the small viewport and fail.
