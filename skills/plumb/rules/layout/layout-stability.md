# Layout: Layout stability
Nothing on the page should move unless the user moved it.

- **LAY-48** `must` `std` Reserve the box for every image, video, iframe and embed before it loads.
  values: width and height attributes, or aspect-ratio: 16 / 9 on a wrapper; size the avatar wrapper so the fallback fills the same box; fixed aspect-ratio on canvas and shader mounts; width and height attributes on inline SVG
  why: Media with no reserved size starts at zero or 300x150 and pushes content when it arrives.
  check: Throttle the network and reload; Cumulative Layout Shift from media must be 0.
- **LAY-49** `must` `std` Reserve space for content that arrives late, or place it where it pushes nothing.
  values: min-height on the slot; skeleton lines in the final line box; cookie and announcement bars rendered on the server or as fixed overlays; page-top banners as position: sticky so they take their own height
  why: Banners, ads and data-dependent blocks inserted after load shove the page down under the reader.
  check: Record a slow load and step through frames; no element below an async block may change position.
- **LAY-50** `should` `consensus` Keep an element's width constant when its content changes state.
  values: Stack all labels in one cell: display: inline-grid with grid-area: 1 / 1, inactive ones visibility: hidden; tabular-nums; min-width in ch; table-layout: fixed
  why: A button that resizes between Save and Saving, or a count that grows from 9 to 10, shifts its neighbours.
  check: Toggle each state and compare the element's bounding width before and after; grep :hover rules for font-weight.
- **LAY-51** `should` `consensus` Set scrollbar-gutter: stable on the root and test with scrollbars always visible.
  values: html { scrollbar-gutter: stable }; Baseline since December 2024; reserves nothing where scrollbars are overlays
  why: The page shifts about 15px when a scrollbar appears or a dialog locks scrolling, and overlay scrollbars hide this on macOS.
  check: Enable always-visible scrollbars, open a modal and navigate between short and long pages; content must not move sideways.
- **LAY-52** `should` `practice` Keep a sticky header at one height in every scroll state.
  values: Fixed height token, such as 72px desktop and 56px phone; shrink contents with transform if needed
  why: A header that changes its layout height when it sticks moves the content under it.
  check: Scroll past the sticky threshold and compare the header's offsetHeight before and after.
- **LAY-53** `must` `std` Offset anchor targets and page content by the height of any fixed or sticky bar.
  values: html { scroll-padding-block-start: var(--header-height) }; padding-bottom equal to a fixed bottom bar's height; scroll-padding-block-end for a sticky footer
  why: Hash links, focused fields and the first section otherwise land underneath the bar.
  check: Follow an in-page link and Tab to a field near the top; the target must be fully visible below the header.
- **LAY-87** `should` `practice` Keep a region's frame in its empty and error states.
  values: Table keeps its header row; a tab stays visible and shows its first-run state
  why: A table that keeps its header shows what will appear and stops the page jumping when data arrives.
  check: Load each region with no data and with a failed request; the outer box and headers stay put.
- **LAY-88** `should` `practice` Render hover-revealed and conditional elements at all times and toggle their opacity or disabled state.
  values: Meta row always rendered, fading in over 150ms on hover or focus-within and shown on touch; menu checkmark slot at fixed width; unavailable menu rows disabled in place
  why: Adding or removing a row or slot on hover or state change shifts everything after it.
  check: Hover each row and toggle each state while watching whether neighbours move.
- **LAY-89** `should` `practice` Offset each stacked sticky element by the combined height of those above it.
  values: top: var(--banner-height) on the second element; z-index from the layer scale (SUR-06)
  why: Two elements pinned at top: 0 overlap, and one hides the other.
  check: Grep position: sticky; more than one element with top: 0 in the same scroller fails.
- **LAY-101** `must` `std` Keep the focused element at least partly visible beside sticky headers, footers and banners.
  values: WCAG 2.2 SC 2.4.11 (AA); scroll-padding-block equal to the pinned bar heights (technique C43); a bar that fully covers the focused control is failure F110
  why: A keyboard user who cannot see where focus is cannot operate the page.
  check: Tab through the page forwards and backwards with every sticky bar and banner showing; no focused control is fully covered.
- **LAY-110** `should` `std` Keep a reserved slot at its size when nothing loads, and show a placeholder instead of collapsing it.
  values: min-height or aspect-ratio on the slot; target a Cumulative Layout Shift of 0.1 or less at the 75th percentile of visits
  why: Collapsing an empty ad or embed slot shifts the page as much as inserting content does.
  check: Block the ad or embed request and reload; nothing below the slot moves.
