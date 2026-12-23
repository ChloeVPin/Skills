# UX: Navigation and information architecture
Structure follows what users do, and navigation always shows where they are.

- **UXF-22** `must` `research` Organise structure around user tasks and their sequence, never around the company's departments.
  why: Users look for what they want to do, and they do not know how the organisation is divided.
  check: Rank user tasks by frequency and confirm the top three are reachable from the first level of navigation.
- **UXF-23** `should` `practice` Write the site map, navigation tiers, per-view content priority and critical flows before any visual design.
  values: tiers: global (primary), local (within a section), utility (account, settings, help), contextual inline links; plus the mobile adaptation
  why: Structural mistakes are cheap to fix in an outline and expensive to fix in finished screens.
  check: Confirm an outline exists that names the view where users spend most of their time. In an existing codebase, extend its routes and layouts.
  unless: A single-screen change inside an existing structure needs no new site map.
- **UXF-24** `must` `research` Label navigation in users' own words and reuse the exact label in nav, headings, search and empty states.
  values: plain nouns; no internal product names; the page heading matches the link that led to it
  why: One name per thing lets people recognise a destination when they reach it.
  check: For each nav link, compare its text with the destination's h1 and any call to action for the same place.
- **UXF-25** `should` `consensus` Cap top-level destinations at five in a mobile bottom bar and seven in a desktop top bar.
  values: bottom bar: 3 to 5; top bar: 4 to 7, aim for 5; beyond 7, rework the structure
  why: Short navigation is scannable in one glance and fits without wrapping.
  check: Count direct children of the primary nav at 375px and 1280px wide. Labels must not wrap.
- **UXF-26** `should` `consensus` Choose navigation by platform and count: bottom bar on mobile, top bar up to seven, sidebar for more or nested destinations.
  values: bottom bar 3 to 5 (mobile); top bar 4 to 7; sidebar for 8+ or nested, shown from 1024px; grouped sidebar beyond 10; tabs for 2 to 5 parallel views; segmented control for 2 to 4 views
  why: Each pattern has a capacity, and overfilling it hides destinations.
  check: Count destinations and compare the pattern used with the table at 375px, 768px and 1280px.
- **UXF-27** `should` `research` Keep primary navigation visible on desktop and reserve hamburger drawers for small screens or secondary navigation.
  values: visible primary nav from 1024px NN/g study: hidden navigation was used in 27% of desktop tasks against 48% when visible, and desktop tasks took at least 39% longer. On phones, show up to 4 top-level links before hiding any.
  why: Destinations hidden behind a menu icon are used less because people forget they exist.
  check: At 1280px wide, confirm primary destinations are in the DOM and visible without a click.
- **UXF-28** `should` `research` Pair every navigation icon with a visible text label.
  values: icon + text label on every bottom-bar item
  why: Few icons are understood by everyone, and labels remove the guess.
  check: Find nav items whose only child is an svg or img. Each needs visible text, or a tooltip plus aria-label as the minimum.
  unless: A collapsed icon rail on desktop may rely on tooltips if the expanded state shows labels.
- **UXF-29** `must` `research` Mark the current location in navigation on every screen.
  values: aria-current="page" on the link to the page itself, or aria-current="true" on the link to its section when the page has no link of its own, plus a visible active style that does not rely on colour alone
  why: Users need to know where they are before deciding where to go next.
  check: On each route that the main navigation lists or groups under a section, query [aria-current] in it and expect exactly one match, visibly distinct.
- **UXF-30** `must` `std` Keep navigation in the same place and order on every screen.
  values: utility items (account, notifications, settings, help) grouped apart, typically top right on desktop WCAG 3.2.3 (AA): navigation repeated across pages keeps the same relative order.
  why: Stable placement lets users reach for navigation without looking for it.
  check: Compare the DOM order and position of each repeated nav across five routes including one deep page. They must match.
  unless: Focused flows such as checkout may strip navigation down to a way back.
- **UXF-31** `should` `consensus` Keep primary content within three levels of hierarchy and show breadcrumbs at three or more levels.
  values: max 3 levels; breadcrumbs from depth 3; URL pattern /section/subsection/item-slug; last crumb is plain text with aria-current="page"; crumbs show hierarchy, never history; when the trail is wider than its container, fold the middle crumbs, from the second on, into one ellipsis button whose accessible name counts them, and which opens them as a menu; the first crumb, the parent link and the current page stay, and a folded crumb returns as soon as it fits (fluid-functionalism breadcrumb; Apple's path control likewise hides the names between the first and last items); on phones show only the parent
  why: Deep trees hide content, and breadcrumbs show how to climb back.
  check: Compute the maximum path depth from the route table. Pages at depth 3 or more need a breadcrumb nav. The last breadcrumb must not be a link. Narrow the container until the trail overflows: the middle crumbs fold into one counted menu, and the first crumb, the parent and the current page stay.
- **UXF-32** `should` `practice` Reflect filters, tabs, sort, pagination and the open item in the URL.
  values: query parameters for filter, sort and page; path segments for items; history.pushState() or router equivalent
  why: State in the URL makes views shareable and keeps Back, Forward and reload working.
  check: Apply a filter, switch tab, copy the URL into a new window and expect the same view.
  unless: Transient state such as an open tooltip or hover stays out of the URL.
- **UXF-33** `must` `consensus` Make Back return to the previous view with its scroll position, filters and input intact.
  values: also restore the pages already loaded in a long list
  why: Losing position after Back makes users repeat work and stop exploring.
  check: Scroll a filtered list, open an item, press Back. Scroll offset, filters and typed input must match.
- **UXF-34** `should` `consensus` For each list that will grow, choose pagination, filtering, search or archiving before building it.
  values: pagination where position and accuracy matter; infinite scroll for casual browsing; show position in paged or virtualised tables, such as "1 to 50 of 1,240"; show the most relevant items first with a way to view more
  why: A list designed for ten items fails without warning at ten thousand.
  check: Render each list with 1,000 items and confirm a chosen pattern handles it.
- **UXF-35** `should` `consensus` Keep search reachable at every screen size, and answer zero results with suggestions and a way to clear filters.
  values: recent or suggested queries on focus; on zero results: a message, alternative queries, a clear-filters action; one app-wide search location; current scope named in the placeholder or a scope bar, broad by default, about 3 scopes at most; a clear button in the field; a clear-history action; zero results name the query; where search is a main task, give it a primary position, such as its own tab in a tab bar or a place among the main toolbar actions (Apple HIG Searching); where search takes filter tokens, offer them among the suggestions so people learn which exist (Apple HIG Search fields). WCAG 2.4.5 (AA): more than one way to reach a page, such as navigation plus search.
  why: Search is the fallback when browsing fails, so it must never end in a blank page.
  check: Check search is present at 375px wide. Search a nonsense string and confirm the page offers a next step.
  unless: Search does not replace clear structure. Fix the navigation as well.
- **UXF-74** `must` `std` Keep tab bars fixed: never add, remove, reorder, hide or disable a tab, and explain unavailable content inside it.
  values: icon and title on every tab, one word whenever possible; badge a tab only for critical new or updated information
  why: A tab that vanishes or greys out makes the app appear unstable and unpredictable.
  check: Render the tab bar signed out, with empty data and with a restricted role. The same tabs appear in the same order, none disabled.
  unless: Customisation the user chooses, which Apple HIG supports on iPad. The rule comes from native tab bars.
- **UXF-75** `should` `std` Use tab bars for navigation only, segmented controls to switch or filter the current view, and toolbars for actions.
  values: segments all text or all icons, noun labels, similar widths; no action segment among selection segments; in-page tabs also take a noun or short noun phrase that predicts the panel, a verb phrase only where it fits better (Apple HIG Tab views); on macOS, switch views in the main window area with a tab view, and keep segmented controls for switching views in a toolbar or inspector pane (Apple HIG Segmented controls)
  why: Mixing actions and destinations in one bar makes both unpredictable.
  check: For each item in a tab bar or segmented control, confirm it changes the view and triggers no create, delete or submit.
- **UXF-76** `should` `practice` Give every screen of an installed web app its own Back or close control.
  values: detect with matchMedia('(display-mode: standalone)'); applies to every screen reachable from the entry screen
  why: Standalone display mode removes the browser's Back button, so a screen without one is a dead end.
  check: Launch in standalone mode and visit each route. Each shows a working Back or close control.
- **UXF-77** `should` `practice` Make every deep link, notification tap and shortcut work from a cold start, signed out, or with its target deleted.
  values: validate the payload; signed out: sign in, then continue to the target; target gone: explain and link to the parent list; route every entry point through one navigation function
  why: Entry points arrive when the app is closed, signed out or out of date as often as when it is ready.
  check: Open each deep link in a fresh signed-out session and with a deleted item id. Expect a sign-in that resumes, or a not-found page with a way back.
- **UXF-78** `should` `practice` Hold results still while focus is in a filter panel or a cell editor, and on phones apply filters only on an Apply action.
  values: dim the whole result set while refetching; phones: a filter sheet with an Apply button; inline editing: while a cell editor has focus or an open popup, rows keep their sort order, filtering and page, and edits still show; when the editor lets go, its row settles into its sorted, filtered and paged place (fluid-functionalism data-table)
  why: Results that jump on every change and update piecemeal make people lose their place.
  check: Change three filters in a row by keyboard. The result list does not scroll, and it dims as one block during refetch. Sort by a column and edit a cell in it so the row would move: it stays until focus leaves the editor, then settles.
- **UXF-79** `should` `practice` Mark the end of a loaded list, keep loaded items when a later page fails, and hold new items behind a button.
  values: 'Showing 40 of 40'; inline Retry below the last loaded row; a '3 New' button that reveals arrivals; hide pagination when everything fits one page
  why: A feed that just stops reads as broken, and content inserted above pushes the reader off their place.
  check: Scroll to the end, fail page 2 with a 500, and push a new item. Expect an end marker, an inline Retry with page 1 intact, and no scroll jump.
- **UXF-80** `consider` `std` Keep menus to one submenu level of about five items, and sidebars to two hierarchy levels.
  values: submenu: 1 level, about 5 items, then make a new menu; sidebar: 2 levels; keep related commands in one group with frequent ones first
  why: Nested menus hide commands and are hard to steer through, and deep sidebars are hard to scan.
  check: Measure nesting depth in each menu and sidebar tree. A submenu inside a submenu or a third sidebar level fails.
- **UXF-117** `should` `research` Make each link's label and nearby text predict its destination, and confirm the match at the top of that page.
  values: NN/g information scent: specific labels, no jargon or brand terms, no 'More' or 'Learn more'; summary text adds detail; the landing page shows early that the user is on track.
  why: People choose links by estimating the value behind them, and they leave when the page does not confirm the guess.
  check: For each navigation link, compare its label with the h1 of the page it opens.
- **UXF-119** `must` `std` Offer at least two ways to reach each page, such as navigation plus search or a site map.
  values: WCAG 2.4.5 Multiple Ways (AA): navigation, search, site map, table of contents or links from related pages.
  why: WCAG 2.4.5 requires it at level AA, because people differ in how they find things.
  check: Pick five deep pages and reach each by two different routes.
  unless: Pages that are a step in, or the result of, a process, such as a checkout step.
- **UXF-140** `should` `std` Switch between a few panels of related content with visible tabs, not a select or pop-up menu.
  values: tabs take one click and show every choice, while a pop-up or select takes two and hides the choices (Apple HIG, macOS tab views); tab counts follow UXF-26; a select still suits choosing a value (INT-90)
  why: Tabs show every panel at once and switch in one click, while a menu hides them behind an extra click.
  check: Find each select, pop-up button or dropdown that swaps one panel for another: it holds more panels than UXF-26 allows as tabs, or it is replaced by a tab list.
  unless: Too many panels to show as tabs, where a select or a menu of views is acceptable.
- **UXF-144** `should` `std` Use page dots only for a flat, ordered sequence of up to about 10 peer pages.
  values: one dot per page in a fixed order, a solid dot for the current page, dots equally spaced (Apple HIG); more than about 10 peer pages: a grid or list people can open in any order; hierarchical or non-sequential pages: a sidebar or split view (Apple HIG); carousels keep previous and next buttons (A11-50)
  why: Dots promise one ordered row of equal pages, and more than about ten cannot be counted at a glance.
  check: Count the dots in each pager and carousel: ten or fewer, each standing for a page at the same level, in one fixed order.
- **UXF-145** `should` `std` Open content in the current window or tab by default, and leave opening a new one to the person's explicit choice.
  values: On the web: links without target="_blank" (W3C G200), so the browser's own open-in-new-tab gestures stay the person's choice; a link that must open a new tab says so (A11-84, WRI-107). In apps with windows: offer the new window as a command in a context menu or the File menu (Apple HIG).
  why: New windows and tabs opened unasked can disorient people, and too many of them clutter the app.
  check: Activate each link and command that shows content: it opens in place unless the person chose a new window or tab; grep target="_blank" and window.open and justify each one.
  unless: Content that must stay open beside the current task, such as a compose window beside the message it answers (Apple HIG), or help that would otherwise interrupt a form in progress.
- **UXF-147** `should` `practice` Keep a paginated table on its page through edits, moves, deletes and undo; return to page 1 only for a new search, filter or sort.
  values: TanStack Table: set autoResetPageIndex: false, since every edit to data otherwise returns to page 1. That also turns off the automatic reset on filter and sort, so set pageIndex to 0 yourself on a new search, filter or sort, and step back to the last page that has rows when the current one empties. Micka Touillaud's fluid-functionalism data table behaves this way.
  why: Jumping to page 1 after an edit on a later page throws people out of the place they were working.
  check: On page 2 or later, edit a cell, delete a row and undo: the table stays on that page. Delete every row of the last page: it steps back one page. Apply a filter and then a sort from page 2: each returns to page 1.
- **UXF-148** `should` `practice` When active filters are out of sight in a collapsed filter row, mark the control that reopens it.
  values: Micka Touillaud's fluid-functionalism data table puts a dot on the Filter button while filters apply out of sight, shows the button pressed while the filter row is open, and drops the row when nothing is filtered. The dot also needs a text equivalent (WCAG 1.3.1), such as the accessible name "Filters, 2 active".
  why: Rows hidden by a filter nobody can see read as missing data.
  check: Apply a filter and collapse the filter row: the Filter control shows a mark and its accessible name says filters are active.
