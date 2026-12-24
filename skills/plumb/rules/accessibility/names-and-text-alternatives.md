# Accessibility: Names and text alternatives
Every control, image and data graphic needs words that a screen reader can speak.

- **A11-16** `must` `std` Give every icon-only control an accessible name that states its action.
  values: WCAG 4.1.2 (A), 1.1.1 (A). aria-label="Close" or visually hidden text inside the button. A tooltip helps sighted users and does not replace the name.
  why: Without a name the control is announced as an unlabelled button and its purpose is lost.
  check: For each button or link with no text node, read the computed name in the browser accessibility pane; it must be non-empty.
- **A11-17** `must` `std` Hide decorative icons and SVGs with aria-hidden, and give meaningful standalone graphics role img plus a label.
  values: WCAG 1.1.1 (A). <svg aria-hidden="true">; <svg role="img" aria-label="Verified account">; illustrations built from HTML take role="img" and aria-label on the wrapper.
  why: Decorative graphics add noise when announced, and meaningful ones can say nothing useful without a name.
  check: Every inline svg without interactive parts has either aria-hidden="true" or role="img" with a label; none has neither.
- **A11-18** `must` `std` Include the visible label text in the accessible name, and prefer visible text or aria-labelledby over aria-label.
  values: WCAG 2.5.3 (A). Name precedence: aria-labelledby, then aria-label, then native label or content, then title. Start the name with the visible label so voice commands match.
  why: Voice control users speak the words they see, and a different hidden name makes the command fail.
  check: For each control with aria-label, confirm the label string contains the visible text.
- **A11-19** `must` `std` Give every form field a visible label bound to the control; never use the placeholder as the label.
  values: WCAG 1.3.1 (A), 3.3.2 (A), 4.1.2 (A). <label for="email">Email</label><input id="email">
  why: Placeholders vanish on input, which leaves the field unidentified.
  check: Each input, select and textarea has a label with matching for/id, or sits inside its label; clicking the label focuses the field.
  unless: A single obvious field such as a search box may use a visually hidden label next to a labelled submit button.
- **A11-20** `must` `std` Write alt text by purpose: empty for decoration, the meaning for information, the action for linked or button images.
  values: WCAG 1.1.1 (A). alt="" for decorative; alt="Search" for a magnifier button; the exact words for an image of text; a summary plus nearby data for complex images. Where a caption or label sits beside the image, Apple HIG suggests the alt carry only what the image itself adds, not the caption again. Render content images with img, since CSS backgrounds have no alt.
  why: Alt text replaces the image, so it must carry what the image contributes and nothing else.
  check: document.querySelectorAll('img:not([alt])') is empty; no alt starts with "image of" or repeats a file name.
- **A11-21** `should` `practice` Hide text visually with the clip pattern when it must stay available to screen readers.
  values: .sr-only { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; border: 0 }
  why: display: none and visibility: hidden both remove the text from the accessibility tree.
  check: grep the utility class: it uses clip or clip-path with 1px size, and no display: none.
- **A11-22** `must` `std` Pair every chart with a data table or text alternative and a one-sentence summary of what it shows.
  values: WCAG 1.1.1 (A). A visible or disclosed table with th scope; word clouds, treemaps and 3D plots are supplements to the table. For an SVG chart: aria-hidden on the svg, a label on a figure element around it, and a table that is visible, toggled or visually hidden, never display: none.
  why: A chart holds more than a short label can convey, a canvas exposes none of it to screen readers, and many people find complex images difficult to understand.
  check: Each chart has an adjacent table, details element or linked data view, plus a sentence stating the takeaway.
- **A11-23** `must` `std` Make interactive charts and maps operable by keyboard, with focusable data points or markers and visible focus.
  values: WCAG 2.1.1 (A). Maps: named region, arrow keys pan, + and - zoom, focusable markers, a text list of features.
  why: Tooltips and drill-downs that need a mouse lock keyboard and switch users out of the data.
  check: Tab into the chart: each interactive point or marker takes focus and shows the same values as hover.
  unless: The chart is static and its table carries all the detail.
- **A11-24** `must` `std` Caption prerecorded video, provide transcripts for audio, always render controls, and never autoplay sound.
  values: WCAG 1.2.1 (A), 1.2.2 (A), 1.4.2 (A). 1.4.2 (A) applies to audio that plays automatically for more than 3 seconds and asks for a pause, stop or separate volume control; we ban autoplaying sound outright. <video controls><track kind="captions" srclang="en" src="…"></video>; give every meaningful sound cue a visible equivalent.
  why: Deaf users need the words, and unexpected audio drowns out a screen reader.
  check: Every video with speech has a track of kind captions or captions in the picture; grep for autoplay without muted.
  unless: Media that is a clearly labelled alternative for text already on the page needs no captions or transcript. Autoplay the person started with a link or button whose label says so (INT-115).
- **A11-25** `should` `practice` When splitting text into spans for animation, keep one unsplit accessible copy of the text and hide the fragments.
  values: aria-label with the full string on the parent only when its role takes a name, such as a heading, link or button; on p, div or span, whose roles take none (A11-14), put the full string in a visually hidden copy (A11-21) beside the fragments instead; aria-hidden="true" on each fragment only while that unsplit copy exists. Never split links or inline markup, and keep the text visible without JavaScript. Build the spans by walking text nodes with a TreeWalker; never rewrite innerHTML. Skip script, style and form controls. When text is split into word spans, leave the space between words as a text node; margin or padding never stands in for it, or copied text and find-in-page run the words together (the Neuform demo pages in Meng To's recipes give each word span a right margin in place of the space).
  why: Screen readers announce each span separately, so split headlines are read letter by letter.
  check: Read the split element in the accessibility tree: one node carries the full sentence, and no aria-label sits on a p, div or span. Select the split text, copy and paste it: the words are separated by spaces.
- **A11-81** `should` `practice` Expose a scrubbable chart or figure as one tab stop with a slider role and a spoken sentence per position.
  values: tabindex="0" role="slider" aria-roledescription="interactive chart" aria-valuetext="Sep 14: 2,071 sign-ups, goal reached". Arrow keys step in a logical order, such as along the x axis rather than back and forth; Home and End jump, Escape clears. For a very large dataset, step through subsets of values instead of every point (Apple HIG). Where the scrub runs along one axis, prefer a native input type="range" laid over the plot at opacity: 0, one step per data point, with a name and an aria-valuetext sentence per position (Meng To's painted-product-showcase); it brings the slider role and keys with it (A11-03, INT-68), and a mouse moving over it with no button pressed sets the same value. Draw the focus ring on the wrapper with :has(input:focus-visible); the source uses :focus-within, which also shows on click. Keep the custom slider for plots a range input cannot cover.
  why: One stop with arrow keys gives keyboard and screen reader users the same readout as the hover tooltip.
  check: Focus the chart and press the arrow keys: the screen reader speaks date and value, and a focus ring is visible. On a very large dataset each press moves to the next subset, not the next point. The scrubber is an input element, or the custom slider passes INT-68.
- **A11-84** `should` `practice` Tell users when a link opens a new tab, in text that is part of the link.
  values: <a href="…" target="_blank" rel="noopener">Docs (opens in new tab)</a>; a visible external-link icon with that name also works.
  why: An unannounced new tab breaks the back button and disorients screen reader and magnifier users.
  check: document.querySelectorAll('a[target="_blank"]'): each accessible name mentions the new tab, and the words or an icon are visible.
- **A11-87** `should` `std` Leave the role out of accessible names, and give repeated visible labels a full, unique name.
  values: aria-label="Close", never "Close button". Repeated links: aria-labelledby="read-more-3 heading-3".
  why: Screen readers already speak the role, and names such as "Read more" mean nothing out of context.
  check: List all accessible names: none ends in its own element's role (button, link or image), and no two different actions share one name.
- **A11-89** `should` `practice` Keep name, value, state and hint in their own properties; never write state into the name.
  values: Web: name plus aria-checked, aria-invalid, aria-required, aria-busy, aria-valuetext. iOS: accessibilityLabel, accessibilityValue, accessibilityHint and traits. Android: contentDescription and stateDescription. Error and required glyphs fold into the state. Our addition: a toggle button either keeps one fixed label and carries its state in aria-pressed, or changes its label to name the next action (Pause, then Play) and carries no aria-pressed, as MOT-134 asks of a carousel's stop button; doing both announces "Play, pressed". The same holds for a disclosure whose label swaps while aria-expanded changes. Meng To's html-demo, pricing-page, reveal-hover-effect and reveal-ink-on-hover demos show the failure: each rewrites the label and sets aria-pressed in the same handler.
  why: Assistive technology announces and updates each property separately, and a baked-in state goes stale.
  check: grep aria-label values for on, off, selected, checked, required or error; each belongs in a state attribute. grep handlers that set both textContent or aria-label and aria-pressed or aria-expanded on one control; each control keeps only one of the two.
- **A11-92** `must` `std` Give canvas, WebGL and custom-drawn content a DOM equivalent: real text, real controls and a named image role.
  values: <canvas role="img" aria-label="…"> or aria-hidden when decorative. Headings, copy, links and buttons live in the DOM in reading order. Native: accessibilityRepresentation, or one element per data point.
  why: Pixels drawn in a canvas are invisible to screen readers, search, translation and zoom reflow.
  check: Hide the canvas with display: none: every heading, sentence and navigation control is still present and usable.
- **A11-101** `must` `std` Render text as real text, never as an image of text.
  values: WCAG 1.4.5 (AA). Style headings, banners and buttons with web fonts and CSS.
  why: Real text scales better than an image of text, and it reflows, takes user colours and translates.
  check: Find img, svg and background images that contain words; each is a logo or meets another exception below.
  unless: Logos, text inside a picture with other significant content such as a screenshot, graph or diagram, and text whose exact presentation is essential or user-customisable.
- **A11-102** `must` `std` Provide audio description for prerecorded video and captions for live video that has audio.
  values: WCAG 1.2.5 (AA), 1.2.4 (AA). A described version of the video; live captions through the streaming service.
  why: Blind users miss what is only shown, and deaf users miss what is only said, in live streams as much as recordings.
  check: Play each video with eyes closed, then muted; note any information lost either way.
  unless: No description is needed when the soundtrack already conveys everything important in the picture.
- **A11-103** `must` `std` Write instructions that name the control, never only its shape, colour, size, position or sound.
  values: WCAG 1.3.3 (A). "Select Continue", never "press the green button on the right" or "wait for the beep".
  why: A reference such as the round button on the right means nothing to a screen reader user or on a reflowed layout.
  check: grep copy for left, right, above, below, round, green, red; each instruction also names the control.
- **A11-113** `should` `std` Write each chart element's accessibility label as context, then the actual value, without subjective words, ambiguous formats or colour names.
  values: "June 6: 7,962 steps", not "almost 8,000 steps". Apple names rapidly, gradually and almost as subjective; "June 6", not "6/6"; "60 minutes" or "60 meters", not "60m". Name what a series represents, not its colour, and refer to each axis the same way everywhere. Applies to aria-label and aria-valuetext on marks and scrubbers (A11-81). The one-sentence summary still states the takeaway (A11-22).
  why: Subjective words pass on the author's reading of the data, while actual values let screen reader users judge it for themselves.
  check: Read every mark label and aria-valuetext: each value carries its date or category, none uses rapidly, gradually, almost or a colour name, and dates and units are written out.
- **A11-118** `should` `std` Keep a decorative glyph added with CSS content out of the accessible name of the link or control it decorates.
  values: Text from ::before and ::after counts toward the accessible name, so an arrow or plus sign is read with the link or summary. Give it an empty alternative: content: "\2192" / "" (Chrome 77, Firefox 128, Safari 17.4). An older browser drops the whole declaration, so put a plain content: "\2192" line before it. Or put the glyph in an aria-hidden element (A11-17).
  why: Screen readers read the glyph as part of the name, so links and buttons are announced with stray words such as "right arrow".
  check: Read each link, button and summary in the accessibility tree: its name holds no stray arrow or symbol.
