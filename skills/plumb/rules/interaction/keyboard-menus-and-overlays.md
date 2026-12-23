# Interaction: Keyboard, menus and overlays
Floating surfaces and shortcuts must behave the same for keyboard, pointer and touch.

- **INT-63** `must` `std` Ignore single-key shortcuts while focus is in a text field, and fire a shortcut only on an exact modifier match.
  values: Skip when the target is input, textarea, select or contenteditable; compare ctrlKey, metaKey, altKey and shiftKey exactly; Escape still closes overlays; let users remap or switch off single-character shortcuts; also skip events that are already defaultPrevented; WCAG 2.1.4 (A): a single-character shortcut must be switchable off, remappable, or active only on focus
  why: Otherwise typing triggers actions, and Ctrl+K also fires a plain K shortcut.
  check: Type the shortcut letters into a text field and confirm nothing fires; press Ctrl+K and confirm the K action does not run.
- **INT-64** `must` `std` Return focus to the trigger when a menu, popover or dialog closes.
  values: Store document.activeElement on open; call trigger.focus() on close by selection, Escape or outside click; record the focus target for Escape, Cancel, success, failure and a removed opener; Escape closes only the top layer
  why: Keyboard users otherwise restart from the top of the page.
  check: Open each overlay from the keyboard, press Escape, and read document.activeElement; it is the trigger.
  unless: When the trigger was removed, focus the nearest logical element.
- **INT-65** `should` `consensus` Delay the first tooltip, then open neighbouring tooltips at once with no animation while one is already showing.
  values: First open delay 300-500ms; zero delay and 0ms transition while warm; put transition-delay on the :hover rule only; warm window about 350ms; no delay on keyboard focus; close a trigger's tooltip while its menu is open
  why: The first delay prevents accidental tooltips, and after that it only slows someone scanning a toolbar.
  check: Hover along a toolbar; the first tooltip waits, the rest appear instantly.
- **INT-66** `should` `consensus` Use a safe triangle between a menu item and its submenu so diagonal pointer travel keeps the submenu open.
  values: Triangle from the pointer position to the two near corners of the submenu; ignore sibling hover inside it; drop the triangle after 300ms without progress; limit submenus to one level
  why: Moving straight toward a submenu crosses sibling items, which closes it before the pointer arrives.
  check: Open a submenu and move diagonally to its far corner at normal speed; it stays open.
- **INT-67** `should` `research` Use a modal only when the task needs interruption or protected focus, and always give it a visible exit and Escape.
  values: Prefer inline editing or a partial-height sheet; consider a full-screen modal for viewing media or for a complex multistep task such as marking up a document or editing a photo (Apple HIG); the modal contains everything needed to finish; a title on every modal; one path through any subviews, with no control inside that looks like or sits where the dismiss button does (Apple HIG); close one modal before presenting another (UXF-81), except an alert, which may appear above an open modal, never more than one at a time (Apple HIG); APG: Escape closes, and a visible close button in the Tab sequence is strongly recommended
  why: A modal hides context and adds dismissal work, so it must be justified by the task.
  check: For each dialog, check whether the task could be done inline; press Escape and find a visible close or cancel control. Inside each modal, no other button looks like or sits in the place of its close control, and no action opens a second modal except a single alert.
- **INT-68** `must` `std` Make sliders fully keyboard operable and let the value be typed exactly.
  values: Arrow: one step; Home/End: bounds; Page Up/Down: a larger step, optional in APG (ten steps is our default); Shift+Arrow for ten steps is a common extra outside APG; typed entry: Enter commits, Escape cancels; set aria-valuenow, aria-valuemin and aria-valuemax
  why: Dragging finds a region, while keys and typing land a precise value and serve users who cannot drag.
  check: Focus each slider and press Arrow, Page Up, Home and End; the value and aria-valuenow change each time.
  unless: Native input type="range" already handles the keys.
- **INT-69** `should` `practice` Show that a scroll container has more content with a fade, a visible scrollbar, or a partly visible next item.
  values: mask-image fade on the scroll edge; or size carousel items so the next one is cut off; we never put scrollbar-width: none or ::-webkit-scrollbar { display: none } on html, body, a universal selector or the main content scroller, because the page's scrollbar is the reader's position indicator and drag handle (PRO-82 tests scrollbar drag); hide a scrollbar only on a secondary strip, such as a carousel, that keeps another overflow cue and a keyboard or button way to scroll; Meng To's demos do the opposite: company-logos hides every scrollbar with a universal selector, and horizontal-scroll-scenes hides the document's
  why: A clean edge that happens to align with a row gives no hint that more exists.
  check: At each breakpoint, look at every scroll container at rest; something signals overflow. Grep scrollbar-width: none and ::-webkit-scrollbar { display: none }: none applies to the root, a universal selector or the main content scroller.
- **INT-106** `should` `consensus` Build blocking overlays on the native dialog element opened with showModal, and menus, tooltips and toasts on the popover attribute.
  values: dialog.showModal(), never the open attribute or show() for blocking dialogs; popover="auto" for menus: opening one closes other auto popovers, and one click or tap on another trigger closes the open popover and opens the new one (Apple HIG); popover="hint" for tooltips, which leaves auto popovers open and falls back to manual where unsupported; popover="manual" for toasts; custom position: position: fixed; inset: 0; margin: auto
  why: The top layer gives focus containment, Escape, inert background and stacking for free, with no z-index contest.
  check: Grep for z-index values of 999 or more and hand-written focus traps; Tab inside an open dialog never reaches the page. With a popover open, click another popover's trigger once: the first closes and the second opens.
  unless: A project component library that already provides accessible dialogs and popovers.
- **INT-107** `should` `practice` Lock page scroll behind a modal with CSS overflow rules, never by setting position: fixed on body.
  values: html:has(dialog:modal) { overflow: hidden } dialog:modal { overscroll-behavior: contain } html { scrollbar-gutter: stable }
  why: Fixing the body resets the scroll position and jolts the layout when the modal closes.
  check: Scroll the page halfway, open and close a modal; the scroll position and content width are unchanged.
- **INT-108** `must` `consensus` Allow outside-click dismissal only when closing loses nothing; otherwise close through buttons and Escape, with a confirmation.
  values: closedby="any" for empty or read-only overlays; closedby="closerequest" plus a cancel handler for dirty ones; destructive confirmations ignore outside clicks; block all dismissal while a submit is pending; swipe-to-dismiss with unsaved changes asks first; closedby is not Baseline: Chrome and Edge 134, Firefox 141, Safari only from 27.3 (in beta since 7 December 2026; re-check when it ships); on touch, Firefox passes a backdrop tap with closedby="any" through to what lies behind the dialog (Chrome did until 154), so keep a script fallback; without the attribute a showModal dialog behaves as closerequest
  why: One stray click outside a half-filled dialog must never destroy the work inside it.
  check: Type into a dialog form, then click the backdrop and press Escape; the text survives or a discard prompt appears.
  unless: Non-modal popovers, which close on outside click and keep the changes made.
- **INT-109** `should` `std` Order dialog buttons by the platform convention, keep that order everywhere, and never make a destructive button the default.
  values: Apple: default button trailing, Cancel leading; stacked: default on top, Cancel at the bottom; action sheets: destructive choices first in the destructive style, Cancel at the bottom. Windows: primary leftmost, Cancel rightmost. Web: follow the platform most users are on. Initial focus on Cancel in destructive dialogs; no autofocus on Delete; sheets show Cancel or Back with Done, never all three
  why: A fixed order builds muscle memory, and Return must not confirm destruction by reflex.
  check: Open each destructive dialog and press Enter at once; nothing is deleted.
- **INT-110** `should` `std` Reserve alerts for critical situations that need a decision, show one at a time, and never show one at launch.
  values: Information that can sit in context goes inline; transient confirmations use a toast or snackbar; never stack alerts; never put a warning in a popover, which people can miss or close by accident (Apple HIG): use an alert when it needs a decision and inline text when it does not; on Apple platforms, offer the choices raised by the user's own action, such as deleting or saving a draft on cancel, in an action sheet tied to that action, and keep alerts for unexpected problems (Apple HIG)
  why: Each needless alert teaches people to dismiss the next one unread.
  check: List every alert and modal confirmation; each must demand a decision the user cannot make inline. No warning appears in a popover.
- **INT-111** `must` `std` Limit tooltips to a short, non-interactive label that also opens on focus, stays open while hovered, and closes on Escape.
  values: role="tooltip" with aria-describedby, omitted when it repeats aria-label; no auto-close timer; no links or buttons inside, use a popover; never the only copy of needed information; WCAG 1.4.13 (AA): dismissible without moving pointer or focus, hoverable, and persistent
  why: Hover-only, self-closing or essential tooltip content fails WCAG 1.4.13 and never reaches touch users.
  check: Tab to each tooltip trigger and confirm it opens; move the pointer onto the bubble and confirm it stays; press Escape.
  unless: Full text of a truncated value may appear in a tooltip, since the value is also in the cell.
- **INT-112** `should` `std` Place initial focus on purpose when an overlay opens: a menu's first item or search field, a long dialog's heading.
  values: Menu with search: focus the field and route typing on rows into it; dialog longer than one screen: focus the heading with tabindex="-1"; destructive dialog: Cancel; APG: a menu focuses its first item, and disabled items stay focusable
  why: Focus placement decides what a keyboard or screen reader user meets first.
  check: Open each overlay by keyboard and read document.activeElement; it matches the table above.
- **INT-113** `should` `std` Make the whole column header the sort control, expose direction with aria-sort, and reverse on a second click.
  values: <th aria-sort="ascending"><button>Name</button></th>; reserve the width of checkbox and row-action columns and change only their opacity on hover; set aria-sort only on the currently sorted column; show a distinct neutral icon on unsorted sortable columns
  why: A small sort icon is a poor target, and without aria-sort the order is invisible to assistive technology.
  check: Click anywhere in a header cell twice; the order flips and aria-sort updates.
- **INT-114** `should` `std` Keep platform-standard shortcuts for their standard commands, and define custom ones only for the most frequent actions.
  values: Cmd/Ctrl+Z, Shift+Cmd/Ctrl+Z, C, V, X, A, F, S, comma for settings; Space plays and pauses a media player (Apple HIG), only while the player has focus (A11-104); never derive a custom shortcut by adding a modifier to an unrelated standard one; list shortcuts in menus and keep unavailable ones visible but disabled; where the app has a menu bar, show them in the main and menu-bar menus and leave them out of context menus (Apple HIG), but an app with no menu bar may show them in context menus; Apple HIG modifier order of preference: Command first, Shift as a secondary, Option sparingly, avoid Control
  why: Repurposing Cmd+Z, Cmd+C or Cmd+F breaks habits people bring from every other application.
  check: Grep keydown handlers for standard combinations and confirm each performs the standard command. Focus a media player and press Space: playback toggles; with focus outside it, Space scrolls the page.
- **INT-124** `must` `std` Open a menu button with Enter, Space or Down Arrow, focus the first item, and move between items with the arrow keys.
  values: Button: aria-haspopup="menu", aria-expanded; Up Arrow may open on the last item; Home and End jump; typing a letter moves to a matching item; Enter activates and closes; Escape closes and refocuses the button; Tab closes the menu and moves on
  why: These are the keys that keyboard and screen reader users already know from every native menu.
  check: Operate each menu with the keyboard alone: open, arrow through, Escape; focus lands back on the button.
  unless: Navigation lists of plain links, which need no menu role.
- **INT-125** `should` `std` Move between tabs with arrow keys that wrap, and activate a tab on focus only when its panel appears without delay.
  values: Left and Right for horizontal lists, Up and Down when aria-orientation="vertical"; Home and End optional; manual mode: Space or Enter activates; Tab leaves the list for the panel; a panel with no focusable content gets tabindex="0"
  why: Automatic activation with slow panels makes every arrow press wait for a load.
  check: Arrow across the tab list with the network throttled; focus never waits on a panel load.
- **INT-126** `should` `std` Give every listbox type-ahead, Home and End keys, and in multi-select lists toggle options with Space alone.
  values: Type-ahead matters most past 7 options; Home and End past 5; Shift+Arrow, Shift+Space and Ctrl+A are optional extras; aria-multiselectable="true" on multi-select; aria-selected for single, aria-checked for multi; no links or buttons inside options
  why: Long lists are slow to cross one arrow press at a time, and modifier-only selection is hard to discover.
  check: Focus the list and type the first letters of an option; focus jumps to it.
  unless: A native select, which already does this.
- **INT-127** `must` `std` Build every show-and-hide section on a button with aria-expanded that toggles on Enter and Space.
  values: <button aria-expanded="false" aria-controls="panel">; set true while the content shows; or the native details and summary elements
  why: A real button is focusable, announces its state and responds to both keys with no extra script.
  check: Tab to each expander, press Enter and Space; the panel toggles and aria-expanded flips.
- **INT-128** `should` `std` Open popovers from a button with popovertarget, so the browser handles toggling, Escape, focus return and aria-expanded.
  values: <button popovertarget="menu">; popovertargetaction="show|hide|toggle" (default toggle); the popover follows the button in Tab order; showPopover({ source }) sets focus order but not the ARIA relationship
  why: The declarative link gives correct keyboard and screen reader behaviour that script-opened popovers must rebuild by hand.
  check: Open a popover by keyboard, press Escape and read document.activeElement; it is the invoking button.
  unless: Hover and focus tooltips, which open from events.
- **INT-129** `should` `std` In a native dialog, mark the initial focus target with autofocus, and never set tabindex on the dialog element.
  values: <button autofocus>Close</button>; put autofocus on the control the user most likely needs, or on the close button when nothing does; <form method="dialog"> closes the dialog and sets returnValue
  why: showModal otherwise focuses the first focusable element, which is often a close icon or a destructive button.
  check: Open each dialog and read document.activeElement; it is the element carrying autofocus.
