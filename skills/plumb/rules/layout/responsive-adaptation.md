# Layout: Responsive adaptation
Each width gets its own composition, built from the narrowest upward and driven by available space.

- **LAY-54** `must` `std` Set the viewport meta tag to device width at scale 1 and never disable zoom.
  values: <meta name="viewport" content="width=device-width, initial-scale=1">; never user-scalable=no; leave maximum-scale unset (WCAG needs 2x, 5x is best practice)
  why: Without it phones render a desktop-width page, and blocking zoom fails WCAG 1.4.4 for low-vision users.
  check: Grep the head for user-scalable=no, user-scalable=0 and maximum-scale=1; all fail.
- **LAY-55** `should` `research` Write the narrow single-column layout first and add complexity with min-width queries.
  values: Base styles at 320 to 375px; @media (min-width: 48rem) or (width >= 48rem)
  why: Starting narrow forces content priority, and additive queries are simpler than overrides that undo a desktop layout.
  check: Grep for max-width media queries; a codebase that is mostly max-width was built desktop-first.
- **LAY-56** `should` `consensus` Add a breakpoint where the content stops fitting, and keep to about three.
  values: Common results: 640, 768, 1024px; clamp() for fluid values between
  why: Device-size breakpoints chase hardware that keeps changing and leave the layout broken between them.
  check: Drag the viewport from 320 to 1920px; every width must hold, with no cramped or stretched range.
- **LAY-57** `should` `consensus` Adapt reusable components with container queries, on a container that has a definite width.
  values: .list { container-type: inline-size } @container (width < 400px) { ... }; declare the container on an ancestor, never on the element being styled; find the threshold by resizing the container, not by reusing viewport breakpoints; cqi units inside clamp() for fluid padding
  why: A component placed in a narrow sidebar must respond to its own space, which a viewport query cannot see.
  check: Place the component in a 300px column on a wide viewport and confirm it takes its narrow form.
  unless: Page-level layout, which uses media queries.
- **LAY-58** `must` `consensus` Recompose each pattern for narrow widths instead of scaling the wide layout down.
  values: Sidebar to labelled rail (UXF-28) to drawer; modal to full-screen sheet; popover content to a sheet at compact widths (Apple HIG, iOS and iPadOS: reserve popovers for wide views); card grid 4, 3, 2, 1 columns; tabs to a scrolling row; secondary content folded; content dialogs become bottom sheets below 600px while alerts stay centred; below 768px remove rotations and negative-margin overlaps; phone to tablet: list and detail side by side
  why: A shrunk desktop layout passes overflow checks while its text and targets become too small to use.
  check: At 375px check body text is 16px or more and targets 24px or more, 44px where A11-49 applies; grep for transform: scale on layout wrappers.
- **LAY-59** `should` `practice` Give navigation a dedicated narrow-width pattern, and keep the primary action outside the menu.
  values: Bottom tab bar or drawer below the breakpoint; between 640 and 1023px keep the primary button beside a 44x44px menu button; at 390px never leave links past a clipped edge without a menu button, wrap or fade cue
  why: A desktop link bar that wraps or scrolls off-screen is unusable, and an action hidden in a menu is rarely found.
  check: At 375px and 768px check that no nav link wraps or clips and the primary action is visible.
- **LAY-60** `should` `consensus` On narrow screens, scroll dense lookup tables sideways in their own wrapper and stack comparison tables into cards.
  values: overflow-x: auto on a wrapper with a visible scroll cue; or rows as labelled cards; hide low-priority columns first; keep the row-naming column and the action column in view; give each table a flexible primary column, a minimum width and a stacked tier; when a table stacks into labelled cards, each cell's label comes from the markup (a data-label copied from its th and shown with attr(), or real text), never from words written in the stylesheet, which translation and content edits miss, and the header cells stay in the accessibility tree (A11-97); this is our rule, and Hallmark's arcade theme shows the failure, writing its column labels as CSS content strings and hiding thead with display: none
  why: Lookup needs columns kept intact, while comparing plans across a sideways scroll is impractical.
  check: At 375px confirm the table never widens the page and every value keeps a visible label. Change a column header in the markup: the stacked label follows. Read the stacked table with a screen reader: it is still announced as a table.
- **LAY-61** `must` `std` Size app shells and overlays with 100dvh and in-flow full-height sections with 100svh; never use 100vh on mobile.
  values: .app { height: 100dvh } .hero { min-height: 100svh }; supported since Chrome 108, Firefox 101 and Safari 15.4
  why: 100vh is the tallest viewport, so content sits under the browser bar, while dvh on in-flow sections reflows the page mid-scroll.
  check: Grep for 100vh and h-screen; test on a phone browser with the address bar shown and hidden.
- **LAY-62** `must` `std` Pad fixed and edge-touching UI with safe-area insets, with viewport-fit=cover set.
  values: padding-bottom: calc(16px + env(safe-area-inset-bottom, 0px)); same for top bars, toasts and sheets; or max(12px, env(safe-area-inset-bottom)); padding-inline: max(16px, env(safe-area-inset-left)) for landscape; bar height: calc(44px + env(safe-area-inset-top)); Android: status bar, navigation bar, cutout and IME insets
  why: Notches, rounded corners and the home indicator cover controls, and the insets are zero unless the meta tag opts in.
  check: Grep for position: fixed and sticky bars with no env(safe-area-inset-*); test in a notched-device simulator in both orientations. Confirm the layout is still correct when every inset is 0px.
- **LAY-63** `must` `consensus` Keep critical actions where zoom, scrolling and the on-screen keyboard cannot hide them.
  values: Dialog: max-height: 100dvh, scrolling body, action row outside the scroll area; dvh ignores the on-screen keyboard by default, so lift the action row as in LAY-90; phones: primary actions in the lower half; width: min(90vw, 600px); test at 320px height
  why: A submit button below the fold of a tall modal or under the keyboard cannot be reached.
  check: At 375x667 with 200% zoom and the keyboard open, confirm the primary action is visible and tappable.
- **LAY-64** `must` `std` Branch layout on available width, never on device type or orientation name.
  values: Media and container width queries; size classes on native platforms
  why: A tablet window can be phone-width and a phone can be landscape, so device checks pick the wrong layout.
  check: Grep for user-agent checks, isMobile and isTablet flags that switch layout.
- **LAY-65** `should` `consensus` Test at 320, 375, 768, 1024 and 1440px, between them, in landscape and at 200% zoom.
  values: Sweep the width continuously; rotate a phone; set browser zoom to 200%; 812x375 landscape with no rotate-device prompt; native: Split View, multi-window and fold postures; start with the largest and smallest sizes, longest locale and largest text
  why: Layouts can fail at in-between widths and under zoom, where nobody looked.
  check: Run the overflow check from LAY-41 at each width and screenshot each for misalignment.
- **LAY-66** `consider` `practice` Write media queries in rem or em.
  values: @media (min-width: 48rem)
  why: Queries in rem switch to the narrow layout when a user's larger font size needs it, which px queries ignore.
  check: Set the browser default font size to 32px and confirm the layout steps down.
  unless: Codebases whose framework fixes breakpoints in px.
- **LAY-90** `should` `practice` Lift bottom-pinned inputs above the on-screen keyboard using the visual viewport.
  values: viewport meta: interactive-widget=resizes-content; fallback on visualViewport resize: covered = innerHeight - visualViewport.height - visualViewport.offsetTop; ignore while scale > 1; interactive-widget works in Chrome and Firefox on Android and has no support in Safari on iOS
  why: iOS draws the keyboard over the layout viewport, so a composer pinned to the bottom ends up hidden.
  check: Focus the field on an iPhone and an Android phone; the field and its submit control stay visible.
- **LAY-91** `should` `practice` Write breakpoints with range syntax or in one direction, never max-width N minus 1 beside min-width N.
  values: @media (width < 768px) and @media (width >= 768px)
  why: A fractional width such as 767.5px matches neither query, so the layout loses both sets of styles.
  check: Grep for max-width: 767px, 1023px and similar values that sit one below a min-width query.
- **LAY-92** `should` `practice` Above the wrapper's maximum width, centre the content and let only the gutters grow.
  values: Wrapper capped at 1280 to 1520px; column counts fixed above 1440px; cap any vw-sized visual; test at 1920 and 2560px
  why: Content pinned left or stretched across a 2560px monitor loses its measure and its composition.
  check: Load at 2560px: the content column is centred and line lengths match those at 1440px.
- **LAY-93** `must` `std` At 400% zoom, reflow text with no sideways scroll.
  values: Emulate 320x256; WCAG strongly suggests that sticky and fixed bars turn static at small viewport sizes, or that the user can toggle them (technique C34 shows the media queries)
  why: At 400% zoom a 1280 by 1024 window is 320 by 256 CSS pixels, where sticky or fixed bars can make reading difficult.
  check: Set the viewport to 320x256; text reads with no sideways scroll.
- **LAY-94** `must` `std` Keep every function reachable at every width; change the arrangement, never the feature set.
  values: Wider layouts may show more at once or swap a tab bar for a sidebar; narrow ones keep section order and content
  why: People on phones need the same tasks, and a hidden feature looks like a missing one.
  check: List the actions available at 1440px and find each one at 375px.
- **LAY-95** `should` `practice` Order toolbar items by priority and define which ones move into an overflow menu as width shrinks.
  values: Leading: back and title. Centre: common controls. Trailing: search and the primary action, always visible. Add a More item only when something is hidden. Group items by function and frequency of use, in at most three groups (Apple HIG).
  why: Without a stated priority, the items that drop first are whichever sit last in the markup.
  check: Narrow the toolbar step by step; the primary action never enters the overflow menu. Count the toolbar's groups: three or fewer.
- **LAY-96** `should` `std` On native platforms use the system navigation containers and switch them by size class.
  values: iOS: tab bar for top-level sections, never for actions; five or fewer tabs so no More tab appears. Android: navigation bar with 3 to 5 destinations at compact width, navigation rail on larger windows, no bottom bar on large screens.
  why: System containers already handle insets, back behaviour and the change from phone to tablet.
  check: List top-level destinations and test each width class: iOS uses the tab bar for sections (never actions) with five or fewer tabs so no More tab appears; Android uses a navigation bar with 3 to 5 destinations at compact width, a rail on larger windows, and no bottom bar on large screens. Web apps are exempt and follow LAY-59.
  unless: Web apps, which follow LAY-59.
- **LAY-97** `consider` `std` On foldables keep selection and scroll position across fold changes and keep content off the hinge.
  values: Outer screen as compact width, inner as regular width; partly open: primary and secondary views on either side of the hinge
  why: Opening the device continues one task, so a reset view or a control split by the hinge breaks it.
  check: Fold and unfold with an item selected and a list scrolled; both survive.
- **LAY-99** `must` `std` Support both portrait and landscape, and never lock the view or ask people to rotate the device.
  values: WCAG 2.2 SC 1.3.4 (AA); no orientation lock in the manifest or CSS; a rotate-device message is failure F100
  why: People with a device mounted in one position cannot turn it, so a locked orientation shuts them out.
  check: Rotate a phone or emulate 812x375; content and controls stay usable with no rotate prompt.
  unless: An orientation that is essential, such as a piano keyboard or a bank cheque capture.
- **LAY-103** `should` `std` Exempt only content that needs two dimensions from reflow, such as data tables, maps, diagrams, video and editors with fixed toolbars.
  values: WCAG 2.2 SC 1.4.10 (AA): 320 CSS px wide for vertical pages, 256 CSS px tall for horizontal ones; the exempt part scrolls inside its own box
  why: WCAG allows two-way scrolling only where usage or meaning needs a two-dimensional layout, and each table cell must still reflow.
  check: At 320px wide, list everything that has to be scrolled both ways to be read and confirm each needs a two-dimensional layout.
- **LAY-104** `should` `std` On Android, switch layouts on window size classes at 600, 840, 1200 and 1600dp of window width.
  values: compact < 600dp; medium 600 to 839dp; expanded 840 to 1199dp; large 1200 to 1599dp; extra-large from 1600dp; height: compact < 480dp, medium 480 to 899dp, expanded from 900dp; no two-pane layout at compact height
  why: Size classes describe the window the app has, which split screen, folding and resizing change while it runs.
  check: Grep for isTablet-style checks and orientation branches; resize the window through each breakpoint.
  unless: Web layouts, which take breakpoints from content (LAY-56).
- **LAY-106** `should` `std` Use container-type: inline-size by default, and container-type: size only on a box with an explicit block size.
  values: container-type: inline-size for width queries; container-type: size needs height, block-size or a stretched grid or flex track
  why: Size containment stops a box taking its size from its contents, so a size container with no set height collapses.
  check: Grep container-type: size and confirm each such element has a definite height.
- **LAY-108** `should` `std` When text size grows, stack side-by-side items vertically and let rows and containers grow taller.
  values: Switch a row to a column at the largest text sizes; rows grow to several lines; no fixed row height
  why: Large text needs the full width, and a row held at one line crops or overlaps it.
  check: Set the largest system text size, or 200% text zoom, and check each row for cropped or overlapping text.
- **LAY-111** `should` `research` After columns stack on narrow screens, check that related items are still next to each other.
  values: Each caption, label and action stays adjacent to its subject in source order at every breakpoint
  why: Stacking can pull a label, caption or action away from its subject and attach it to the wrong neighbour.
  check: At 320 and 375px, read each stacked section top to bottom and confirm every caption and button follows its own subject.
- **LAY-112** `should` `std` On tvOS, inset primary content 60pt from the top and bottom and 80pt from the sides.
  values: tvOS safe area: 60pt top and bottom, 80pt left and right; partly hidden items the same width on both sides
  why: Overscan and TV display settings crop the edges of the picture.
  check: Inspect the outermost content frame at 1920x1080.
  unless: Backgrounds and full-screen media.
- **LAY-121** `should` `std` When people can hide a pane, give two or more ways to restore it, such as a toolbar button and a keyboard shortcut.
  values: A toolbar button that stays visible while the pane is hidden, and a menu command with a keyboard shortcut (Apple HIG, macOS). Panes worth hiding sit beside an editing area, such as the navigator and presenter notes in Keynote (Apple HIG).
  why: A single toggle is easy to lose, and a pane people cannot find again is a feature they no longer have.
  check: Hide each pane, then restore it once with its button and once with its keyboard shortcut.
