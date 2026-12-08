# Writing: Buttons, links and form text
Labels are promises about what happens next.

- **WRI-12** `must` `std` Label every button with a verb plus its object, stating what will happen.
  values: 1 to 5 words Add the noun whenever context does not make it obvious ('Delete message'). Menu items drop articles ('New folder'). Name the sign-in method ('Sign in with Face ID'). A nav action uses the job's own verb (Book, Shop, Listen).
  why: The label decides what people expect the control to do.
  check: Match button text against ^(OK|Submit|Confirm|Yes|No|Continue)$.
- **WRI-13** `must` `std` Write link text that names its destination and makes sense when read alone.
  values: No arrow glued to link or button text.
  why: Screen-reader users browse a list of links, where 'click here' means nothing.
  check: List all links by text: none reads 'here', 'click here', 'read more' or a bare 'Learn more', and no URL carries two different labels.
- **WRI-14** `must` `std` Name icon-only buttons for their action, and make each accessible name contain the visible label.
  values: WCAG 2.5.3 (A): the accessible name contains the visible label text, best at its start.
  why: Voice-control users speak the visible label, and a glyph name tells nobody what the button does.
  check: Compare each control's accessible name with its visible text in the accessibility tree.
- **WRI-15** `should` `std` Label a toggle for what happens when it is on, in positive terms.
  values: State the setting's scope and whether it applies at once. A menu item that flips uses a changing action label ('Show map' / 'Hide map'); add a verb where the label could read as a state ('Turn HDR on').
  why: A negative label turns the switch into a double negative.
- **WRI-16** `should` `std` End labels that open a further step, and in-progress labels, with the ellipsis character.
  values: 'Rename…', 'Export…', 'Saving…' (U+2026)
  why: The ellipsis signals that more input is needed or that work is under way.
  check: Click each label ending in an ellipsis; a dialog or further input must follow. An ellipsis on an action that runs at once is a defect.
- **WRI-17** `should` `research` Use placeholders only for an example value in the accepted format, never for the label or instructions.
  values: name@example.com. Requirements, units and privacy notes go in visible help text. A search field may say what can be found ('Search recipes and ingredients'). WCAG 3.3.2 (A) needs a label or instruction that stays available; a placeholder alone does not.
  why: A placeholder vanishes on typing, so anything the user must remember cannot live there.
  check: Find placeholder values starting with Enter, Type, Please or Your; every input also has a visible label.
- **WRI-18** `should` `std` State requirements positively as helper text before the user types.
  why: Showing the rule up front prevents the error, and saying what to do is clearer than what to avoid.
- **WRI-19** `should` `practice` Beside a disabled control, say why it is unavailable and what unlocks it.
  why: A disabled control with no reason leaves the user stuck.
- **WRI-20** `should` `std` Link straight to a setting you mention instead of describing the path to it.
  why: A link is one step; a described path is several.
- **WRI-21** `should` `research` Explain why a permission or sign-in is needed before the system prompt appears.
  values: NN/g pattern: "[App] would like to access your [resource] so that you can [benefit]", shown when the user picks the feature that needs it.
  why: Unexplained system prompts get denied.
- **WRI-74** `must` `std` Refer to a control by its name, never only by shape, color, position or sound.
  values: WCAG 1.3.3 (A) fails instructions that rely solely on shape, colour, size, position, orientation or sound; adding the label passes. Material: name the control by its label, without its type.
  why: Position and color change across screen sizes and themes and mean nothing to a screen reader user.
  check: Search copy for 'green', 'red', 'on the right', 'on the left', 'above', 'round' next to 'button' or 'icon'.
- **WRI-75** `must` `research` Never put a requirement, consequence or recovery step only in a tooltip, or lasting guidance only in an empty state.
  why: Tooltips are missed on touch and by many keyboard users, and an empty state disappears with the first item.
  check: Disable hover and add one item to each list; every instruction needed to finish the task is still on screen.
- **WRI-76** `should` `std` Write a tooltip as one verb-first phrase of at most 60 to 75 characters, in sentence case with no final period.
  values: maximum 60-75 characters (Apple HIG, macOS and visionOS); describe only the control under the pointer; leave out the control's own name
  why: A tooltip is read in the half second before a click, so it has room for one phrase.
  check: Flag title and tooltip strings over 75 characters or ending in a period.
- **WRI-77** `consider` `std` Show shortcut modifier keys in the platform's fixed order.
  values: Apple: Control, Option, Shift, Command (⌃⌥⇧⌘), then the key
  why: A shortcut written in a different order on each screen looks like a different shortcut.
  check: List every shortcut hint in the product and compare the modifier order.
- **WRI-107** `should` `research` Give different destinations different link text, and say in the link when it opens a file or a new tab.
  values: GOV.UK: 'Application form (PDF, 19.5KB)'; say when a link opens in a new tab or leaves the site; links to one page share one text.
  why: Identical labels for different pages cannot be told apart in a list of links, and an unannounced download disorients.
  check: Group links by text: each text maps to one URL. Find target="_blank" and file links with no notice in the text.
- **WRI-108** `should` `std` Put no full stop at the end of headings, titles, labels, buttons or tooltips.
  values: Microsoft: no period or colon after titles, headings and UI titles. Apple: none on button titles, notification titles and tooltips; an alert title that is a complete sentence keeps its punctuation.
  why: These are labels, and the platform style guides tell writers to drop their end punctuation.
  check: Search heading, button and title-attribute text for a trailing '.' or ':'.
  unless: A label that is a question keeps its question mark.
