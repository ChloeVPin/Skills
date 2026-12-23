# Visual effects, imagery and 3D: Data graphics
Charts are evidence, so the encoding must be honest and readable without a lookup.

- **VIS-39** `must` `consensus` Start bar lengths at zero and put peer bars on one scale.
  values: Bars at most 24px thick with 2 to 4px gaps. Derive the value domain from the data plus every reference line, with headroom. Label any truncated axis on the chart, for example "axis starts at 94%".
  why: Length encodes the value, so a cropped axis exaggerates small differences.
  check: Inspect the value axis minimum of every bar chart: it is 0, or the chart carries a visible range-view label.
  unless: A clearly marked range view answers the question better; then use dots or lines, not bars.
- **VIS-40** `should` `consensus` Label chart series directly, state units, period and comparator beside values, and chart only when it beats a table or sentence.
  values: Table for precise lookup, sentence for one conclusion, chart for a relationship. Comparison: bars. Trend: line. Part-to-whole: stacked bar. Distribution: histogram. Relationship: scatter. Small screens: fewer points or a table. Capacity: one value is a stat tile; a line needs four or more points and at most about six series; pie or donut at most five slices with gaps above 5%; vertical bars under 20 categories, horizontal for 20 to 50, a table beyond. Name series at line ends when the widest name plus 8px fits in a quarter of the width, else in a legend row with reserved height.
  why: Direct labels remove the legend lookup, and a number without its basis cannot be judged.
  check: Each chart has a caption or labels naming unit and period; no sparkline appears without a labelled metric; no 3D bars or heavy gridlines.
- **VIS-41** `should` `practice` Lay out a chart at the container's measured pixel width, and never scale a fixed viewBox to fit.
  values: Pure layout function returns every position in pixels; the component only renders it. Measure outside labels with canvas measureText in the rendered font (0.62em per character before fonts load), then derive the plot rectangle. Re-run after document.fonts.ready and in a ResizeObserver.
  why: A scaled viewBox shrinks text and strokes with the chart, so labels become unreadable on phones and heavy on wide screens.
  check: Run the layout at 260, 320, 390, 768 and 1040px and assert no label overlaps or leaves the SVG. grep for preserveAspectRatio or a fixed viewBox on chart SVGs.
- **VIS-42** `should` `practice` When a chart runs out of width, shorten formats and thin labels before dropping data; never rotate labels or go below 11px.
  values: Order: shorter formats, evenly thinned labels, fewer gridlines, labels inside the plot, drop secondary text, names to a legend row, less data. At most about 8 labels per axis. Anchor the first label to start and the last to end. Category labels wider than their band: switch to horizontal bars.
  why: Rotated or tiny labels are the first thing to fail on a phone, and an ordered ladder keeps the data visible longest.
  check: Render at 320px wide; grep chart code for rotate( on tick labels and font sizes under 11px.
- **VIS-43** `should` `practice` Encode missing and future values as null so lines break and bars are absent, never as zero.
  values: Untracked stacked segment: dashed cap, total shown as a lower bound such as "1,150+".
  why: A zero is a measurement, so drawing it for absent data shows a fall that never happened.
  check: Feed the chart a series with a gap and confirm the line stops and resumes with no dip to the baseline.
- **VIS-44** `should` `practice` Place axis ticks on round steps of 1, 2 or 5 times a power of ten, and format values for people.
  values: Tick count derived from plot height; formats such as $400, 10M, Nov 4. Use fixed bounds when the range is meaningful for all data, such as 0 to 100% for battery.
  why: Familiar steps let a reader interpolate between gridlines without reading every label.
  check: Read the tick values in the rendered chart; none should be an arbitrary number such as 37 or 143.
- **VIS-45** `should` `practice` Limit a chart to three hues plus a grey Other, and make gridlines the quietest marks on it.
  values: Primary series 2px in the first colour; comparison series thinner and neutral grey. Contrast order: gridlines, then axis, then text, then data. 3 to 5 solid 1px gridlines. No dot on every point, no bar borders, no shadows; mark only today, the latest value and crossings. Separate adjacent colour segments in a stacked bar or area with a thin gap in the ground colour, not a border (Apple HIG asks for separators between contiguous areas of colour; the gap is the canon's reading). Ground under a chart: plain fade or still low-contrast grain.
  why: Readers hold only a few colour meanings at once, and loud scaffolding competes with the data.
  check: Count distinct hues in the rendered chart; inspect gridline stroke against label and series colours; adjacent stacked segments show a gap between their colours.
- **VIS-46** `should` `practice` Never plot two units on dual y-axes; give each unit its own small chart on a shared x-axis.
  why: The crossing points of two independent scales are artefacts of the axis ranges, and readers take them as meaningful.
  check: grep chart configs for a second y scale, yAxisId, y2 or orientation: "right".
- **VIS-47** `should` `practice` Aggregate data before drawing when a line exceeds 0.5 points per pixel or bars fall under about 4px wide.
  values: Heatmap cells at least about 8px. State the bucket size in the tooltip. Live charts: buffer the last 60 to 300 seconds, downsample older data and provide a pause control. At most about 500 candles visible.
  why: Marks denser than the pixel grid alias into noise and cost render time with no added information.
  check: Compute points / plotWidth and plotWidth / barCount at the narrowest supported width.
- **VIS-82** `should` `std` Give every chart of one dataset, such as a preview and its expanded view, one chart type and the same colours, marks, annotations and layout.
  values: Apple Health Trends: each small trend chart and the full view it opens share style, colours, marks and annotations. Charts with a similar purpose also share type and style; change type or style only to highlight a meaningful difference between charts. Series colours across charts: COL-67.
  why: A matching style tells people the data is the same and lets them carry what they learned from one chart to the next.
  check: Open each chart preview and its expanded view side by side: same chart type, series colours, mark shapes, annotation style and axis placement.
- **VIS-83** `should` `std` Show a chart's key values and main message without interaction, and keep scrubbing, tapping and hovering for extra detail.
  values: Apple Stocks: the line for the chosen period is on screen at rest; dragging a vertical indicator through it adds the value at a chosen time. Hover-only content is already barred by INT-05; the one-sentence summary and data table come from A11-22.
  why: Anything shown only on interaction is missed by people who never think to scrub, hover or tap.
  check: Load each chart and touch nothing: the headline value, period and main trend are readable; scrubbing or hovering only adds point values.
