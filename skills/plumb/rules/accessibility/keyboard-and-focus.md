# Accessibility: Keyboard and focus
Everything a pointer can do must be reachable, visible and predictable from the keyboard.

- **A11-26** `must` `std` Give every pointer interaction a keyboard path that follows the standard keys for its pattern, with no focus traps.
  values: WCAG 2.1.1 (A), 2.1.2 (A). Tab moves between widgets; arrows move inside composite widgets; Enter and Space activate buttons; Enter follows links; Escape closes the most recently opened overlay; Home and End, optional in the APG, jump in tabs and lists.
  why: Keyboard, switch and voice users depend on the same key conventions across every site.
  check: Unplug the mouse and complete each core flow; note any control you cannot reach, operate or leave.
  unless: Freehand drawing and other functions that depend on the path of the movement need no keyboard path, but they still must not trap focus.
- **A11-27** `must` `std` Give hover-revealed content and actions a focus trigger and a touch trigger.
  values: WCAG 2.1.1 (A). Pair :hover with :focus-visible or :focus-within; on touch, show the actions by default or behind a tap.
  why: Hover is unreliable on touch screens and a keyboard does not trigger it, so hover-only content can be unreachable there.
  check: grep for :hover rules that change display, opacity or visibility and confirm a matching focus rule exists.
- **A11-28** `must` `std` Use only tabindex 0 and -1; never a positive value.
  values: WCAG 2.4.3 (A). tabindex="0" joins the tab order; tabindex="-1" takes focus from script or a click, not from Tab.
  why: Positive tabindex pulls elements out of document order and breaks the focus sequence for the whole page.
  check: grep -iE "tabindex=[\"'{]?[1-9]" returns nothing.
- **A11-29** `should` `std` Make each composite widget one Tab stop and move within it with arrow keys through roving tabindex or aria-activedescendant.
  values: Active item tabindex="0", the others -1. Combobox: focus stays in the input and aria-activedescendant points at the active option. Tabs: role tablist / tab / tabpanel, with panels kept in the DOM. Home and End jump to the first and last item (optional in the APG for tabs and toolbars), lists support typeahead, and handled arrow keys call preventDefault. Re-entering lands on the selected or last-focused item, or on the first item in menubars and toolbars.
  why: A toolbar or tab list with a Tab stop per item makes keyboard users press Tab once per item.
  check: Tab into a tab list or toolbar: one Tab enters, arrows move, the next Tab leaves. Open a menu from its button: arrows move, Tab leaves.
- **A11-30** `must` `std` Style keyboard focus with :focus-visible, and never remove an outline without an equally visible replacement.
  values: WCAG 2.4.7 (AA). :focus-visible { outline: 2px solid var(--focus-ring); outline-offset: 2px }
  why: Without a visible indicator keyboard users cannot tell where they are on the page.
  check: grep for outline: none and outline: 0; each must sit beside a :focus-visible rule that draws a ring. Then Tab through every control.
- **A11-31** `should` `std` Draw the focus ring as a solid outline at least 2px thick, offset 2px, shown instantly with no transition.
  values: WCAG 2.4.13 (AAA) asks for an indicator area at least equal to a 2 CSS px thick perimeter of the component. outline: 2px solid; outline-offset: 2px. Outlines follow border-radius in current browsers (Safari from 16.4). Where a ring is drawn with box-shadow, write outline: 2px solid transparent, not outline: none: forced colours drop box-shadow and paint the transparent outline in a system colour, which keeps the outline this rule's exception asks for (SUR-18 does the same for borders). This is our addition; Hallmark shows the failure on its text fields: the dusk, refract, specimen and vantage themes remove the outline there and draw focus with box-shadow alone.
  why: A thick offset outline stays visible on any fill and survives forced-colours mode, where box-shadows disappear.
  check: Inspect :focus-visible computed style: outline-style solid, outline-width >= 2px; no transition on outline. For rows that show focus as a highlight, the focused fill differs from the unfocused row by 3:1 or more and from the selected fill. Emulate forced-colors: active and Tab to each field: a ring shows.
  unless: Text fields may show a border colour change plus a soft 3px ring, and items inside a list, listbox, menu or grid a full-row highlight at 3:1 against the unfocused row and distinct from selection, provided an outline remains in forced colours.
- **A11-32** `must` `std` Give the focus indicator at least 3:1 contrast against the colour beside it: the background for a ring outside the control, the fill for a ring inside it.
  values: WCAG 1.4.11 (AA): 3:1 against adjacent colours. 2.4.13 (AAA): 3:1 change between the focused and unfocused states. A two-colour ring drawn outside the control works on any one solid background when its two colours have at least 9:1 contrast with each other. Use a brand colour only after checking it at 3:1 on every background. A browser default ring that the author has not modified is exempt from 1.4.11, and from 2.4.13 only while its background colour is unmodified too, but must stay visible.
  why: A ring that matches the button fill or the page background is present in code and invisible in use.
  check: Measure an outside ring against the page surface and an inside ring against the control fill, in light and dark themes.
- **A11-33** `must` `std` Keep the focused element clear of sticky headers, footers and banners.
  values: WCAG 2.4.11 (AA): the focused element must not be entirely hidden by author-created content. html { scroll-padding-block-start: <header height>; scroll-padding-block-end: <footer height> } or scroll-margin on targets; use one mechanism. 2.4.12 (AAA) asks that no part of the focused element is hidden. Example: scroll-margin-top: 80px; scroll-margin-bottom: 60px, matched to the bar heights. Toasts and cookie banners count as obscuring chrome.
  why: Focus that scrolls under fixed chrome is hidden, so the user loses their place.
  check: Tab backwards up a long page with the sticky header present: every focused control is fully visible.
- **A11-34** `must` `std` Open modals with showModal or make the rest of the page inert, move focus inside, and return it on close.
  values: WCAG 2.4.3 (A), 2.1.2 (A). <dialog> + showModal(); custom: role="dialog" aria-modal="true" aria-labelledby, inert on the background. Escape and a visible cancel close it. Destructive confirmations start focus on the safest action. Initial focus goes to an explicitly marked element, else the first focusable, else the container. Native: accessibilityViewIsModal on iOS, with the two-finger scrub mapped to dismiss.
  why: Focus that escapes behind a modal leaves keyboard and screen reader users operating a page they cannot see.
  check: Open the dialog: Tab never reaches the page behind it, Escape closes it, and document.activeElement is the trigger afterwards.
  unless: Non-modal disclosures, menus and popovers do not trap focus.
- **A11-35** `should` `practice` After client-side navigation, move focus to the new view's h1 or main element.
  values: tabindex="-1" on the h1 or main, then .focus(). Restore scroll position on back and forward; scroll to top on new navigation. In-page links into a pinned scroll scene (Meng To's scroll-scrubbed-object-handoff): the link scrolls to the position where that scene is fully shown; after a keyboard activation (the click event's detail is 0), focus moves to the destination heading (tabindex="-1") with focus({ preventScroll: true }) once scroll progress has settled (past 0.96 in the source); in the stacked layout the anchor sits at the final scene's own offset.
  why: A route change without a page load is silent, and focus stays on a link that may no longer exist.
  check: Activate an in-app link, then read document.activeElement: it sits inside the new view. Activate a link into a pinned scene with Enter: the destination scene is complete and document.activeElement is its heading.
- **A11-36** `must` `std` Keep tooltips free of interactive content, and make any hover or focus popup dismissible, hoverable and persistent.
  values: WCAG 1.4.13 (AA). Escape dismisses without moving focus (not required for an input error); the pointer can move onto the popup; it stays until dismissed, the trigger loses hover and focus, or its information is no longer valid.
  why: Controls inside a hover tooltip cannot be reached by keyboard, and popups that vanish early defeat magnifier users.
  check: Hover a tooltip trigger, move the pointer onto the tooltip, then press Escape.
- **A11-37** `should` `practice` Use the disabled attribute for unavailable controls, and aria-disabled only when the control must stay focusable.
  values: aria-disabled="true" needs a handler guard and an explicit disabled style. Never set both attributes.
  why: Native disabled removes the control from the tab order, which hides the reason it is unavailable.
  check: grep for elements carrying both disabled and aria-disabled; test that aria-disabled buttons ignore clicks and Enter.
- **A11-78** `must` `std` Make a scrolling region with no focusable content keyboard-scrollable by giving it tabindex 0, a role and a name.
  values: WCAG 2.1.1 (A). <div tabindex="0" role="region" aria-label="Install command">
  why: Without a focus stop, keyboard users cannot scroll an overflowing code block or table.
  check: For each element with overflow auto or scroll and scrollWidth above clientWidth, confirm it has tabindex 0, a role and a name, or a descendant takes focus.
  unless: The region already contains a focusable element.
- **A11-79** `must` `std` Let Escape then Tab leave any editor that captures Tab for indentation, and say so near the editor.
  values: WCAG 2.1.2 (A). Visible hint: "Press Esc then Tab to leave the editor."
  why: An editor that swallows Tab with no documented exit is a keyboard trap under WCAG 2.1.2 (A).
  check: Focus the code editor, press Escape then Tab: focus moves to the next control.
  unless: Another keyboard exit works and is named beside the editor.
- **A11-80** `should` `practice` When the focused element is removed, move focus to a logical neighbour instead of letting it fall to body.
  values: Deleted row: the next row, else the previous, else the list heading. Dismissed panel or toast action: the control that opened it. Collapsed section: its toggle.
  why: Browsers otherwise move focus to body, so no control in the interface has focus any more.
  check: Delete a row, close a panel and submit a form by keyboard; after each, document.activeElement is not body.
- **A11-86** `should` `practice` Move focus only when a new context needs immediate action; never move it because content updated.
  values: Move focus for a blocking dialog or an error summary. Keep pending controls in the DOM with aria-busy or aria-disabled so focus and layout hold. Hide skeletons from the accessibility tree. Native: post an announcement, or a layout-changed notification without a target element, instead.
  why: Unrequested focus jumps lose the user's place and interrupt typing.
  check: Trigger each async update while typing in a field: document.activeElement stays put.
  unless: Client-side navigation changed the view (A11-35), the focused element was removed (A11-80), a menu, popover or dialog closed (INT-64), or a submit failed (A11-67).
- **A11-88** `should` `std` Merge a control's label, value and hint into one focus stop; add a separate stop only for an interactive part.
  values: Text field with label and hint: 1 stop, plus 1 for an interactive trailing icon. Checkbox with label: 1. List row with icon, title and subtitle: 1, plus trailing action. iOS: .accessibilityElement(children: .combine) with hidden controls restored as named custom actions. Compose: mergeDescendants = true.
  why: When every static part is its own stop, people have to interact a lot to move across the screen.
  check: Swipe or Tab through each compound component and count stops against its interactive parts.
- **A11-104** `must` `std` Let users turn off or remap any shortcut that uses a single letter, number or symbol key.
  values: WCAG 2.1.4 (A). One of: a setting to turn the shortcut off, a setting to remap it to include Ctrl or Alt, or a shortcut active only while its component has focus.
  why: Keyboard users and some speech input users trigger single-key shortcuts by accident.
  check: grep keydown handlers that test a bare key with no modifier outside a text field; confirm a setting disables or remaps each, or that it works only while its component has focus.
- **A11-105** `must` `std` Never change context when a control receives focus or its value changes; wait for an explicit action.
  values: WCAG 3.2.1 (A), 3.2.2 (A). No navigation, form submit, new window or focus move on focus or on change. A select that navigates needs a Go button, or a warning before the control.
  why: A page that navigates or submits as a user tabs or arrows through options takes control away from them.
  check: grep onfocus, onchange and onblur handlers for location changes, submit() and focus() calls.
  unless: The change follows a new value, never focus alone, and the user was told about it before using the control.
- **A11-112** `consider` `practice` When a whole card selects a checkbox or radio, draw the keyboard focus ring around the card, not the small control inside.
  values: Micka Touillaud's fluid-functionalism does this so the focus mark matches the target. label.card:has(input:focus-visible) { outline: 2px solid var(--focus-ring); outline-offset: 2px }, and the input inside draws no ring of its own. The card's ring meets A11-31 and A11-32.
  why: The ring should mark the whole area that a click or Space acts on, and a ring on the small box misstates it.
  check: Tab to each choice card: one ring surrounds the whole card and none sits on the checkbox or radio.
