# Layout: Direction and translation
A layout must survive right-to-left scripts and longer words without per-locale patches.

- **LAY-67** `should` `consensus` Use logical properties and start/end values for anything that depends on reading direction.
  values: margin-inline-start, padding-inline-end, inset-inline-start, border-inline-end, text-align: start
  why: Logical properties mirror on their own under dir="rtl", so no per-locale overrides are needed.
  check: Grep for margin-left, padding-right, left:, right:, text-align: left and utility classes ml-, pr-, text-left.
  unless: Physical geometry such as shadow offsets, and transforms, which need explicit [dir="rtl"] rules.
- **LAY-68** `must` `std` In right-to-left locales mirror layout, directional icons and progress, and leave logos, numerals, clocks and media controls unmirrored.
  values: Mirror: back arrows, chevrons, steppers, progress bars, ratings. Keep: digits, play and pause, logos, charts' time axes.; Also keep checkmarks, search icons and photos unmirrored; sliders and progress fill from the right; media scrubbers keep their left-to-right direction
  why: Direction carries meaning for arrows and steps, while digits and playback icons keep one orientation in every script.
  check: Set dir="rtl" on the root and review each icon, carousel, slider and chart individually.
- **LAY-69** `should` `research` Test each layout with text 40% longer than the English before translations exist.
  values: Pseudo-localise, or pad every string to 140%; check navigation labels together; labels of up to 10 characters grow to 200 to 300% of the English length, strings over 70 characters to about 130%; also test with doubled strings
  why: Long strings grow about 30% in translation and short labels can triple, and overflow is cheapest to fix before shipping.
  check: Run the padded build at 375px and desktop; no label may clip, overlap or force a second row unplanned.
- **LAY-98** `should` `std` Set dir="auto" on every element that shows user-written text.
  values: <p dir="auto">, <input dir="auto">, <textarea dir="auto">
  why: A right-to-left message inside a left-to-right interface otherwise gets the wrong alignment and punctuation order.
  check: Enter Arabic or Hebrew text in each input and message view; it aligns to the right.
- **LAY-107** `should` `std` On Apple platforms, align a paragraph of three or more lines by its own language, and shorter text by the interface direction.
  values: Apple-platform guidance; on the web follow LAY-98 instead (dir="auto" with text-align: start aligns every block by its first strong character). List items keep one alignment even when scripts mix.
  why: A left-to-right paragraph set flush right hides the start of every line.
  check: In an Apple-platform build, render an English paragraph inside an Arabic interface and check that it starts at the left.
