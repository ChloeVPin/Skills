# Performance: Layout stability
Content must arrive at its final size and position, so nothing moves under the user's eyes or finger.

- **PRF-19** `must` `std` Give every img width and height attributes matching its intrinsic size, with height: auto in CSS.
  values: <img width="1200" height="800">; img { max-width: 100%; height: auto }. Use aspect-ratio when the size is unknown; store dimensions at upload for CMS images. Video and iframe elements need width and height or aspect-ratio too.
  why: The browser reserves the correct box from the aspect ratio before any image bytes arrive.
  check: document.querySelectorAll('img:not([width]),img:not([height])') is empty, or each has a CSS aspect-ratio.
- **PRF-20** `must` `std` Reserve space for embeds, ads, banners and async regions, and never insert content above what is on screen.
  values: CLS <= 0.1. min-height or aspect-ratio: 16 / 9 on the container; late banners overlay or take a pre-reserved slot. Size ad and embed placeholders to a realistic minimum for the final content, and check them with long translations and at narrow widths.
  why: Late content that pushes the page down causes misclicks and lost reading position.
  check: Record a throttled load and watch for jumps; read layout-shift entries from a PerformanceObserver.
  unless: The user's own action inserts the content, such as pressing Refresh, and the shift comes right after it.
- **PRF-21** `should` `practice` Fix layout shift by making the final size known up front; never hide, fade or delay content to mask it.
  values: Reserved space, explicit dimensions, matched fallback font metrics, tabular numbers, same-size skeletons.
  why: Masking keeps the shift and adds waiting.
  check: Remove any opacity or visibility delay added near a shifting element and confirm the layout still holds.
- **PRF-22** `should` `practice` Check for shifts after load: validation errors, changing button labels, counters, hover states, dialogs and appended lists.
  values: Reserve the error line under each field; set min-width on buttons whose label changes; use font-variant-numeric: tabular-nums on counters. Movement the user just caused is expected.
  why: Load-time metrics miss the shifts users hit most often while working.
  check: Trigger each state while recording; CLS leaves out shifts within 500ms of a tap, click or key press (hadRecentInput is true), so judge by eye.
- **PRF-23** `should` `practice` Watch a slowed recording as well as reading the CLS number.
  why: The metric misses transform-based movement, in-place growth and off-screen shifts, and a script in the page cannot see shifts inside cross-origin iframes.
  check: Step through a throttled recording frame by frame at both viewport widths.
- **PRF-24** `should` `consensus` Resolve theme, auth state, sidebar state and breakpoint layout before first paint.
  values: Read the session on the server and redirect there; keep UI state in a cookie; set data-theme from a small blocking inline script in head; choose layouts with CSS media queries.
  why: State read on the client after render makes the page flash from one layout or theme to another.
  check: Hard-reload in dark mode, logged in, with the sidebar collapsed: the first frame matches the final frame.
- **PRF-25** `should` `practice` Format dates and numbers with the same locale and time zone on server and client.
  values: Pass locale and time zone explicitly to Intl formatters, or render a fixed-width placeholder until the client value is known.
  why: A mismatch re-renders the text after hydration and changes its width.
  check: Set the browser to a different time zone and locale than the server and reload: no text changes after load.
- **PRF-26** `should` `std` Preload only the fonts used above the fold and set font-display to swap or optional.
  values: <link rel="preload" as="font" type="font/woff2" href="…" crossorigin>; font-display: swap, or optional when the page may keep the fallback font if the web font arrives late. Match fallback metrics with size-adjust and ascent-override. Add descent-override and line-gap-override for a closer match. React Native: embed fonts at build time instead of loading them at runtime.
  why: Late fonts either hide text or reflow it when they arrive.
  check: Every font preload in head is used above the fold; each @font-face has font-display; the throttled recording shows no reflow at swap.
- **PRF-77** `should` `std` When debugging a layout shift, find the element that was inserted or resized, not the one that moved.
  values: new PerformanceObserver(…).observe({ type: "layout-shift", buffered: true }); skip entries with hadRecentInput; inspect entry.sources[].node, then look above it in the DOM. Score = impact fraction times distance fraction.
  why: The element that visibly jumps is the victim, and the fix belongs to whatever pushed it.
  check: The change note names the inserted or resized element and how its space is now reserved.
- **PRF-96** `should` `std` Keep a reserved ad or embed slot at its size when nothing loads; never collapse it.
  values: Hold the min-height and show a placeholder or house content in an unfilled slot.
  why: Removing reserved space moves the page as much as inserting late content does.
  check: Block the ad or embed request and reload; content below the slot stays in place.
