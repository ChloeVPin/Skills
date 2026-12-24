# Accessibility: Semantics and structure
Correct elements, order and document metadata give assistive technology the same page that sighted users see.

- **A11-01** `must` `std` Use the native element that matches the behaviour: button for actions, a with href for navigation, native inputs inside a form.
  values: WCAG 4.1.2 (A), 2.1.1 (A). <button type="button">, <a href>, <details>/<summary>, <dialog> or popover, <select>, <input>
  why: Native elements bring role, focus, keyboard activation and form behaviour that a styled div lacks.
  check: grep for onClick on div/span, role="button", and <a> without href; each hit needs a native replacement, or a custom widget that passes A11-03. An <a> without href may stay only as a placeholder for a link, such as the current page in a nav.
- **A11-02** `must` `std` Mark up a control that points to a resource, on this page or another, as a link and one that triggers an action as a button.
  values: WCAG 4.1.2 (A).
  why: Links support open-in-new-tab and middle-click.
  check: grep for buttons whose handler only navigates, and anchors with href="#" or javascript: URLs.
- **A11-03** `must` `std` Build custom widgets only when no native element fits, then implement the full WAI-ARIA pattern for the role.
  values: WCAG 4.1.2 (A), 2.1.1 (A). role="button" needs tabindex="0" plus Enter and Space. Modal dialogs also need Escape, focus containment and focus return. Try select, details or a radio group first. Add Enter and Space key handlers only to non-native elements; a native button already fires click on both keys.
  why: An ARIA role promises a keyboard model, and a role without that behaviour misleads screen reader users.
  check: For each role= attribute, open the matching APG pattern and press every listed key.
  unless: A maintained primitive library already implements the pattern.
- **A11-04** `must` `std` Expose one main landmark, wrap site chrome in header, nav and footer, and label any landmark type that appears twice.
  values: WCAG 1.3.1 (A). <main id="main">, <nav aria-label="Primary">, <nav aria-label="Footer">
  why: Screen reader users jump between landmarks, and unlabelled duplicates are indistinguishable in that list.
  check: document.querySelectorAll('main:not([hidden])').length === 1; every repeated nav has its own name from aria-label or aria-labelledby, and so does every repeated aside outside an article or section. Navs with the same links share one name.
- **A11-05** `should` `std` Use one h1 per page and descend heading levels one step at a time, choosing the level by structure.
  values: WCAG 1.3.1 (A) requires anything that looks like a heading to be marked up as one: h1 to h6, or role="heading" with aria-level. One h1 (MDN) and unskipped levels (W3C WAI) are advice, not a success criterion; 2.4.6 (AA) covers descriptive headings. Skipping is acceptable when closing a subsection. Size headings with CSS classes, never by picking a different level. Name a section with a real heading element or leave it unnamed; a small grey div label is no heading.
  why: Headings are the main way screen reader users scan a page, so a missing level reads as missing content.
  check: List h1 to h6 in DOM order: exactly one h1 and no jump such as h2 to h4.
  unless: Titles inside an embedded demo or illustration use div so they stay out of the host page outline.
- **A11-06** `must` `std` Make a skip link the first focusable element whenever navigation or other chrome precedes the main content.
  values: WCAG 2.4.1 (A) requires a way to bypass blocks repeated across pages. A skip link (technique G1) is one sufficient technique; landmarks (ARIA11) and headings (H69) are others. <a class="skip-link" href="#main">Skip to content</a>; visually hidden until focused, then shown above the fixed header without shifting layout.
  why: Keyboard users otherwise tab through the whole header on every page load.
  check: Load the page and press Tab once: a visible skip link appears, and after Enter the next Tab lands in main, not in the header.
  unless: Main content is already the first thing in the DOM.
- **A11-07** `must` `std` Keep DOM order identical to visual reading order and never reorder content with order, row-reverse or grid placement.
  values: WCAG 1.3.2 (A), 2.4.3 (A)
  why: Focus and screen readers follow the DOM, so a visual reorder makes them jump around the screen.
  check: grep for order:, flex-direction: row-reverse / column-reverse and explicit grid-row / grid-column; then Tab through and watch the focus path. Also grep grid-auto-flow: dense and grid-area.
- **A11-08** `must` `std` Set lang on the html element to the page language and on any passage written in another language.
  values: WCAG 3.1.1 (A), 3.1.2 (AA). <html lang="en">; <span lang="fr">
  why: Screen readers pick pronunciation rules from lang, and hyphenation and quotes depend on it too.
  check: document.documentElement.lang is non-empty and matches the visible language.
  unless: Proper names, technical terms, words of indeterminate language, and words that have become part of the surrounding language.
- **A11-09** `must` `std` Set direction with the dir attribute and wrap user-supplied or mixed-direction values in bdi.
  values: WCAG 1.3.2 (A). <html lang="ar" dir="rtl">; <bdi>{username}</bdi>. Never reorder digits by hand.
  why: A lang attribute alone never changes direction, and unisolated mixed text scrambles numbers and punctuation.
  check: On an RTL locale, document.documentElement.dir === 'rtl'; usernames and phone numbers render in the right order.
  unless: The product ships only in left-to-right languages and shows no user-supplied text.
- **A11-10** `should` `practice` Use logical properties for spacing, alignment and position so the layout mirrors under RTL.
  values: margin-inline-start/end, padding-inline-*, inset-inline-start/end, text-align: start/end. Leave left: 50% with translateX(-50%) alone, since centring is direction-neutral.
  why: Physical left and right values stay put when direction flips, which leaves padding and icons on the wrong side.
  check: grep for margin-left, padding-right, left:, right:, text-align: left in components that hold text.
  unless: The value is purely for centring or for a physical effect such as a shadow.
- **A11-11** `should` `std` Mirror directional icons in RTL through one mechanism, and leave logos, checkmarks, clocks and media controls unflipped.
  values: .icon-directional:dir(rtl) { scale: -1 1 }
  why: Arrows and chevrons carry direction, while brand marks and playback symbols mean the same in every script.
  check: Switch dir to rtl: back and next arrows point the other way, play and check icons do not, and no icon flips twice.
- **A11-12** `must` `std` Give every view a unique document title, most specific part first, and update it on client-side navigation.
  values: WCAG 2.4.2 (A). "Billing · Settings · Acme"
  why: The title is the first thing a screen reader announces and the label on tabs and history entries.
  check: Navigate between routes and read document.title after each: it changes and names the current view.
- **A11-13** `must` `std` Never put aria-hidden on a focusable element or on any ancestor of one; use inert to disable a subtree.
  values: WCAG 4.1.2 (A). <div inert> removes the subtree from focus and from the accessibility tree together. Hide off-stage panels, closed drawers and inactive scenes with visibility: hidden or inert; opacity: 0 alone leaves them focusable.
  why: A hidden element that still takes focus leaves screen reader users on a control with no name or role.
  check: document.querySelectorAll(':is([aria-hidden="true"], [aria-hidden="true"] *):is(a[href],button,input,select,textarea,[tabindex])') returns nothing reachable.
- **A11-14** `should` `std` Remove ARIA that adds nothing: labels on generic div or span, roles that repeat the element, and references to missing ids.
  values: Also keep role="menu" for application menus only; site navigation is a list of links inside nav.
  why: Redundant or broken ARIA is ignored at best and overrides correct native semantics at worst.
  check: grep for aria-label on div/span without a role, role="button" on button, role="navigation" on nav; resolve every aria-labelledby and aria-describedby id.
  unless: role="list" on a ul or ol whose markers are removed, because some browsers then drop the list semantics.
- **A11-15** `must` `std` Expose every visual state as a programmatic state: expanded, pressed, selected, current, sorted, invalid.
  values: WCAG 4.1.2 (A). aria-expanded on disclosure and menu buttons; aria-pressed on toggles; aria-selected on tabs; one aria-current per navigation group; aria-sort on sortable column headers. Pair aria-expanded with aria-controls naming the region. aria-checked may be "mixed"; a native checkbox exposes mixed through input.indeterminate = true. Apple HIG suggests the mixed state for a parent checkbox whose group holds differing states; aria-current takes page, step, location, date, time or true. A list of toggle buttons marks the active one with aria-pressed inside role="group" with aria-labelledby.
  why: A state shown only through styling does not exist for a screen reader user.
  check: Toggle each control and confirm the attribute value changes in the DOM along with the visual state.
- **A11-74** `should` `std` Build accordions and show-more panels with details or hidden="until-found" so find-in-page can open them.
  values: <details><summary>…</summary>…</details>; <div hidden="until-found">. hidden="until-found" is never revealed when the element computes to display: none, contents or inline.
  why: Text collapsed with display: none is invisible to browser search and to fragment links.
  check: Press Ctrl+F for a phrase inside a collapsed panel: the panel opens and the match is highlighted.
  unless: The collapsed content is a duplicate or must stay private until requested.
- **A11-75** `consider` `practice` Mark product names, code and identifiers with translate="no".
  values: <span translate="no">Acme Deploy</span>; <code translate="no">
  why: Browser translation otherwise rewrites brand names, commands and IDs into nonsense.
  check: Translate the page in the browser: brand names and code samples stay unchanged.
- **A11-90** `consider` `opinion` Mark technical readouts with their semantic elements: kbd, samp, data, output and dl.
  values: <kbd>Ctrl</kbd>; <output> for a computed result, which is also a polite live region; <dl> for label and value pairs; <data value="…">.
  why: output maps to the status role, which a generic span does not have.
  check: grep for keyboard shortcuts and key-value lists rendered as span or div.
- **A11-93** `must` `std` On native platforms give tappable views the button trait or role and section titles the header trait.
  values: SwiftUI: .accessibilityAddTraits(.isButton), .isHeader. UIKit: insert traits by union, since assignment wipes existing ones. Compose: Modifier.clickable(role = Role.Button), semantics { heading() }; contentDescription = null only for decoration.
  why: Traits drive how VoiceOver and TalkBack announce an element and let users jump by heading.
  check: Set the VoiceOver rotor or TalkBack reading controls to Headings and move through them: every section title is reached.
- **A11-97** `must` `std` Mark data tables with th for header cells, and add scope when a table has both row and column headers.
  values: WCAG 1.3.1 (A). <th scope="col">, <th scope="row">, <caption> in most situations; id and headers attributes for headers that cannot be associated by row or column.
  why: Screen readers speak the matching header with each cell only when headers are marked up and associated.
  check: Inspect each data table: header cells are th, with scope when there are both row and column headers, and no td is styled bold to act as a header.
- **A11-98** `must` `std` Wrap each radio group, checkbox group and set of related fields in a fieldset with a legend.
  values: WCAG 1.3.1 (A), 3.3.2 (A); techniques H71 and ARIA17. <fieldset><legend>Output format</legend>…</fieldset>, or role="group" (role="radiogroup" for radio buttons) with aria-labelledby. Keep the legend short, since some screen readers repeat it with every field.
  why: Without the group name a screen reader announces the options and never the question they answer.
  check: Query input[type=radio] and repeated address blocks; each set sits inside a fieldset with a legend or a labelled role="group" or role="radiogroup".
- **A11-99** `must` `std` Keep repeated navigation in the same relative order on every page, and name repeated same-function components consistently.
  values: WCAG 3.2.3 (AA), 3.2.4 (AA). A search control named "Search" on one page is never "Find" on another. A change the user starts, such as a reordering preference, is allowed.
  why: People who rely on memory, magnification or a screen reader find a control by where it was and what it was called.
  check: Compare the header, navigation and footer of five page types: same order, and names and icons that make the same function recognisable.
- **A11-100** `must` `std` Offer at least two ways to reach each page, such as navigation plus search or a sitemap.
  values: WCAG 2.4.5 (AA). Any two of: navigation links, site search, sitemap, table of contents, links from a hub page.
  why: People differ in how they find content: some find search easier than a long menu, and others prefer a table of contents or site map.
  check: Pick three deep pages and confirm each is reachable by two independent routes.
  unless: The page is a step in, or the result of, a process such as checkout.
- **A11-115** `should` `std` Expose every grouping that is shown only visually, such as an image and its caption or a card's parts, to assistive technology.
  values: WCAG 1.3.1 (A). figure with figcaption for an image and its caption; each card's image, title and details together inside one li or article; form fields: A11-98. Native apps: group the elements so VoiceOver reads each image with its caption (Apple HIG).
  why: A pair that only looks joined, such as a row of images above a row of captions, is read apart by a screen reader.
  check: Read the DOM or accessibility tree of a gallery and a card list: each image is followed by its own caption inside one group, and each card's parts come before the next card starts.
