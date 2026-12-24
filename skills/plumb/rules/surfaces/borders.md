# Surfaces: Borders
Lines carry structure and state.

- **SUR-22** `must` `std` Give an input or button edge at least 3:1 contrast where it is the only cue to the control.
  values: 3:1 against the adjacent surface for input and ghost-button borders that are the only cue to the control (WCAG 2.2 SC 1.4.11, AA; 2.999:1 fails); disabled controls are exempt
  why: WCAG 1.4.11 requires 3:1 where the edge is what identifies a control.
  check: Measure the border of every text input, labelled or not, or its fill where it has no border, and the edge of every button that shows no text or icon.
- **SUR-23** `should` `consensus` Draw decorative borders and dividers in a translucent colour.
  values: light: black at 8-14% alpha; dark: white at 6-12% alpha; tune per surface; dividers at about half the border strength
  why: An alpha line adapts to any background, while a fixed grey suits only the surface it was picked on.
  check: Grep border colours for opaque greys such as #e5e5e5 or #ccc. Check each hairline against the raised surface colour as well as the page background.
  unless: Input borders that must reach 3:1.
- **SUR-24** `should` `practice` Use 1px for resting borders and 2px for selected and focused states.
  values: 1px rest; 2px selected or focused
  why: Line weight then signals state, and browsers round a fractional border down to whole device pixels, so 1.5px paints as 1px on a 1x screen.
  check: Grep border-width for 1.5px and other fractions.
  unless: Half-pixel highlight layers inside a shadow stack on high-density screens.
- **SUR-25** `should` `practice` Reserve the border's space in every state.
  values: border: 1px solid transparent at rest, or use box-shadow or outline for the state edge
  why: A border that appears on hover or selection shifts the element by 1-2px.
  check: Toggle each state and watch for layout shift.
- **SUR-26** `should` `consensus` Never mark a callout or card with a coloured stripe down one side or a thick accent edge on rounded corners.
  values: use a tinted surface with a role icon, or a full 1px border; mark a selected navigation item with a background fill plus colour or weight
  why: The side stripe is a recognised generated-UI habit, fights the radius and is weak for colour-blind users.
  check: Grep border-left and border-top with widths of 3px or more plus a border-radius.
- **SUR-27** `should` `consensus` Use few dividers; separate with spacing first.
  values: 1px dividers between rows and none between columns, except between two numeric columns
  why: Extra lines add weight without adding structure.
  check: Delete each hr and border-bottom in turn; restore only those whose removal confuses grouping.
- **SUR-28** `consider` `consensus` Soften the edge where content scrolls under sticky chrome with a mask fade.
  values: mask-image: linear-gradient(to bottom, transparent, black 15%); add -webkit-mask-image with the same value only where the project supports Chrome before 120 or Safari before 15.4 (mask-image is Baseline since December 2023); fade length 24px with matching padding at the faded end; ease the stops (.36 at 5px, .64 at 10px, .84 at 14px, .96 at 19px); fade an end only while more content lies beyond it
  why: A fade only at the overlap is lighter than a permanent divider.
  check: grep every mask-image use: where the project's browser targets include Chrome before 120 or Safari before 15.4, each declares -webkit-mask-image beside it. The fade length matches the padding at the faded end, and each faded end has more content beyond it. Render with content scrolled under the chrome: no hard seam.
- **SUR-29** `consider` `practice` Keep gradient borders to 1px, low alpha, one hierarchy level, and static by default.
  values: 1px (2px for one hero card); 135deg; stops under 0.4 alpha; background: linear-gradient(fill,fill) padding-box, linear-gradient(135deg,a,b,c) border-box; border: 1px solid transparent
  why: A subtle edge frames content, and a shiny or animated one competes with it.
  check: Count gradient-bordered components per view; check both themes.
- **SUR-68** `consider` `practice` Show a sticky header's bottom hairline only after content has scrolled under it.
  values: Toggle a 1px translucent border-bottom from a scroll timeline or an IntersectionObserver sentinel
  why: A line under a header at rest divides nothing, while a line during scroll explains the overlap.
  check: Load the page at scroll position 0 and after scrolling 100px; the hairline appears only in the second.
- **SUR-69** `consider` `practice` Style custom scrollbars as a thin thumb that widens on hover, and skip them on touch devices.
  values: track hit area 10px; apply only inside @media (pointer: fine)
  why: A heavy scrollbar competes with content, while a thin one with a wide hit track stays usable.
  check: Grep ::-webkit-scrollbar and scrollbar-width rules; each sits inside a fine-pointer query.
- **SUR-70** `consider` `practice` Render keyboard shortcuts as kbd elements in one key-cap style across the product.
  values: <kbd>: height 18px, filled or 1px bordered, never bare text
  why: A single cap style lets people recognise a shortcut at a glance in menus, tooltips and docs.
  check: Grep for shortcut text such as Ctrl, Cmd and the command glyph outside a kbd element.
- **SUR-85** `must` `std` Show each control state, such as selected, checked or focused, with 3:1 contrast against adjacent colours.
  values: WCAG 2.2 SC 1.4.11 (AA); checkbox tick, radio dot, toggle thumb, selected-tab marker and focus ring each reach 3:1; an unmodified browser focus ring is exempt
  why: A state shown only by a faint edge or tint is invisible to people with low vision.
  check: For each state, take the indicator's colour and the colour beside it from the computed styles, not from a screenshot, and compare them.
  unless: Disabled controls, and hover effects, which do not need 3:1 themselves.
- **SUR-97** `should` `std` Give a custom scrollbar thumb clear contrast against its track and a hit area large enough for touch.
  values: scrollbar-color: <thumb> <track>; scrollbar-width: thin at the narrowest; forced-colors mode resets scrollbar-color to auto
  why: A scrollbar is a control, and a faint or hair-thin thumb cannot be seen or grabbed.
  check: Measure thumb against track contrast, and drag the thumb with a finger on a touch screen.
- **SUR-100** `consider` `std` Divide resizable panes with a 1px line and a wider invisible drag area, and use a thicker line only for a specific need.
  values: painted divider 1px (Apple HIG, macOS: the thin divider is 1pt); a specific need is, for example, table rows with strong lines on both sides that make a thin divider hard to see (Apple HIG, macOS); hit area at least 24px across (WCAG 2.5.8, INT-15), 44px on touch (A11-49), e.g. ::before { content: ""; position: absolute; inset: 0 -12px } on a divider with position: relative; a focusable divider is role="separator" with aria-valuenow, moved with the arrow keys (APG window splitter, A11-50); pane limits: LAY-86
  why: A thin line leaves the most room for content, and the wide hit area keeps it easy to grab.
  check: Measure the divider: 1px painted and at least 24px of hit area. Drag it, then focus it and move it with the arrow keys. Beside ruled tables, confirm it is still visible.
