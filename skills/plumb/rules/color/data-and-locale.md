# Color: Data and locale
Chart colour has its own rules, and meaning changes by market.

- **COL-65** `should` `practice` Match the scheme to the data: sequential for ordered values, diverging around a midpoint, distinct hues for categories.
  why: A scheme that implies order or polarity the data lacks misleads the reader.
- **COL-66** `should` `consensus` Use dedicated chart tokens: an ordered categorical set of at most eight hues, taken in order.
  values: max 8 categorical series; 3-step single-hue ramps for tiers; status tokens when a series is a status; chart roles: --chart-1 to --chart-3, --chart-neutral, --chart-target (limits only), --chart-axis, --chart-grid, --chart-text, --chart-surface; a single series takes the accent; reference series take the muted colour
  why: Chart colours need separation from each other that UI colours do not guarantee.
- **COL-67** `should` `practice` Keep one colour per series or relationship across every chart in a view.
  why: A series that changes colour between charts cannot be recognised.
  check: Compare legends across charts on the same page.
- **COL-68** `must` `std` Choose chart palettes that survive colour-vision deficiency, and never separate series by red versus green alone.
  values: vary lightness and add shape, pattern or direct labels; simulate protanopia, deuteranopia and tritanopia in both themes and view in greyscale; fix hue-only differences by changing lightness
  why: Red-green confusion is the most common colour-vision deficiency.
  check: Run a deuteranopia simulation; every series stays distinguishable.
- **COL-69** `should` `std` Keep data marks at 3:1 and data labels at 4.5:1 against the plot background, with pale gridlines.
  values: 3:1 marks; 4.5:1 labels; gridlines around the 200 step
  why: The data has to dominate the grid.
  check: Measure series colours against the chart background.
  unless: WCAG 1.4.11 exempts chart parts when labels and values give the same information as text.
- **COL-70** `consider` `std` Make gain, loss and other meaning-bearing colours per-locale tokens for global products.
  values: --color-gain, --color-loss set per locale Apple Stocks draws a rising price green in English and red in Chinese.
  why: Markets reverse conventions: Chinese financial interfaces show gains in red and losses in green.
- **COL-78** `should` `practice` Print a series name in its series colour only when that colour reaches 4.5:1; otherwise use text colour beside a swatch.
  values: axis text, values and labels stay in ink or muted tokens; swatch sits beside the label
  why: Series colours are tuned for 3:1 marks and often fail as small text, especially yellows and pale tints.
  check: Measure each coloured legend or end-of-line label against the chart surface in both themes.
