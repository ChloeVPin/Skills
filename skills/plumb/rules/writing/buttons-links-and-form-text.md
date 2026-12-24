# Writing: Buttons, links and form text
Labels are promises about what happens next.

- **WRI-12** `should` `std` Label a button with a verb that says what will happen, and add the object when the context does not make it obvious.
  values: Example: 'Delete message'. Menu items drop articles ('New folder'). Name the sign-in method ('Sign in with Face ID'). A nav action uses the job's own verb (Book, Shop, Listen).
  why: The label decides what people expect the control to do.
  check: Match button text against ^(OK|Submit|Confirm|Yes|No)$.
  unless: Steps of one flow may use Continue or Next, a purely informational alert may use OK, and a button that cancels says Cancel.
- **WRI-13** `must` `std` Write link text that names its destination and makes sense when read alone.
  values: No arrow glued to link or button text.
  why: Screen-reader users browse a list of links, where 'click here' means nothing.
  check: List all links by text: none reads 'here', 'click here', 'read more' or a bare 'Learn more', and no URL carries two different labels.
- **WRI-14** `must` `std` Name icon-only buttons for their action, and make each accessible name contain the visible label.
  values: WCAG 2.5.3 (A): the accessible name contains the visible label text, best at its start.
  why: Voice-control users speak the visible label, and a glyph name tells nobody what the button does.
  check: Compare each control's accessible name with its visible text in the accessibility tree; a button that shows only an icon, or a symbol such as >, needs a name that states its action.
- **WRI-15** `should` `std` Label a toggle for what happens when it is on, in positive terms.
  values: A menu item that flips uses a changing action label ('Show map' / 'Hide map'); add a verb where the label could read as a state ('Turn HDR on').
  why: A negative label turns the switch into a double negative.
  check: List every toggle label: each states what happens when it is on, in positive terms. Flag negative labels. A menu item that flips uses a changing action label ('Show map' / 'Hide map'); add a verb where the label could read as a state.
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
  check: For each constrained field, find its helper text and confirm it exists before the user types (present at rest, not only after an error) and states the requirement positively ('Use 8+ characters', not 'don't use short passwords').
- **WRI-19** `should` `practice` Beside a disabled control, say why it is unavailable and what unlocks it.
  why: A disabled control with no reason leaves the user stuck.
  check: Enumerate disabled controls in the UI: each has text beside it saying why it is unavailable and what unlocks it. A disabled control with no adjacent reason is a failure.
- **WRI-20** `should` `std` Link straight to a setting you mention instead of describing the path to it.
  why: A link is one step; a described path is several.
  check: grep copy for described paths to settings ('go to Settings, then Network'). Replace each with a direct link to the setting and verify the link target resolves.
  unless: The platform offers no link to that setting, such as a browser's own settings from a web page; then name the path.
- **WRI-21** `should` `research` Explain why a permission or sign-in is needed before the system prompt appears.
  values: NN/g pattern: "[App] would like to access your [resource] so that you can [benefit]", shown when the user picks the feature that needs it. Apple purpose string (the copy the system alert shows): one brief, complete sentence in sentence case and active voice, ending with a period, saying how and why the data is used, such as "The app records during the night to detect snoring sounds."; never a vague reason such as "Microphone access is needed for a better experience." or a bare instruction such as "Turn on microphone access."
  why: Unexplained system prompts get denied.
  check: For each permission or sign-in request, confirm an in-app explanation appears before the system prompt, triggered when the user picks the feature that needs it. Trigger the prompt and check the order.
- **WRI-74** `must` `std` Refer to a control by its name, never only by shape, color, position or sound.
  values: WCAG 1.3.3 (A) fails instructions that rely solely on shape, colour, size, position, orientation or sound; adding the label passes. Material: name the control by its label, without its type.
  why: Position and color change across screen sizes and themes and mean nothing to a screen reader user.
  check: Search copy for 'green', 'red', 'on the right', 'on the left', 'above', 'round' next to 'button' or 'icon'.
- **WRI-75** `must` `research` Never put a requirement, consequence or recovery step only in a tooltip, or lasting guidance only in an empty state.
  why: Tooltips are missed on touch, and by keyboard users when they open only on mouse hover, and an empty state disappears with the first item.
  check: Disable hover and add one item to each list; every instruction needed to finish the task is still on screen.
- **WRI-76** `should` `std` Write a tooltip as one verb-first phrase of at most 60 to 75 characters, in sentence case with no final period.
  values: maximum 60-75 characters (Apple HIG, macOS and visionOS); describe only the control under the pointer; leave out the control's own name
  why: A tooltip is a small, transient view, so it has room for one phrase.
  check: Flag title and tooltip strings over 75 characters or ending in a period.
- **WRI-77** `consider` `std` Show shortcut modifier keys in the platform's fixed order.
  values: Apple: Control, Option, Shift, Command (⌃⌥⇧⌘), then the key
  why: A shortcut written in a different order on each screen looks like a different shortcut.
  check: List every shortcut hint in the product and compare the modifier order.
- **WRI-107** `should` `research` Give different destinations different link text, and say in the link when it opens a file or a new tab.
  values: GOV.UK: 'Application form (PDF, 19.5KB)'; say when a link opens in a new tab or leaves the site; links to one page have consistent text.
  why: Identical labels for different pages cannot be told apart in a list of links, and an unannounced new tab can disorient.
  check: Group links by text: each text maps to one URL. Find target="_blank" and file links with no notice in the text.
- **WRI-108** `should` `std` Put no full stop at the end of headings, titles, labels, buttons or tooltips.
  values: Microsoft: no period or colon after titles, headings and UI titles. Apple: none on button titles, notification titles and tooltips; an alert title that is a complete sentence keeps its punctuation; in macOS a label that introduces a control, such as a combo box or slider, ends with a colon.
  why: These are labels, and the platform style guides tell writers to drop their end punctuation.
  check: Search heading, button and title-attribute text for a trailing '.' or ':'; in macOS apps, a colon after a label that introduces a control passes.
  unless: A label that is a question keeps its question mark, and in macOS apps a label that introduces a control ends with a colon.
- **WRI-117** `should` `std` Name Face ID, Touch ID or Optic ID only on a device that offers it; on the web, say passkey.
  values: Apple platforms: read the available type from LABiometryType and use the matching name (Apple HIG). On the web, a site is never given the biometric data and a passkey may live on another device, so never name a biometric. To decide whether to offer creating a passkey, check PublicKeyCredential.getClientCapabilities() for passkeyPlatformAuthenticator, where supported.
  why: Naming a method the device lacks sends people looking for an option that does not exist.
  check: Open sign-in and security settings on a device or simulator without biometrics: no string names Face ID, Touch ID or Optic ID; grep for those names hard-coded rather than chosen from the detected type.
