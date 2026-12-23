# Interaction: Forms
Help people enter data once, in their own format, and never lose it.

- **INT-35** `must` `std` Give every input a visible, programmatically linked label, and never use the placeholder as the label.
  values: <label for="email">Email</label><input id="email">; placeholder holds an example only; no floating labels: the label stays above the field; checkbox, radio and switch labels sit beside the control; wrap groups in fieldset with legend
  why: Placeholders vanish on the first keystroke and usually fail contrast.
  check: Query all input, select and textarea elements; each has a label with matching for, a wrapping label, or aria-labelledby.
  unless: A lone search field may use a visually hidden label with a search icon.
- **INT-36** `should` `research` Stack each field as label, then format hint, then input, then error text, in a single column.
  values: Label above; hint linked by aria-describedby; input at least 44px tall on touch; one column below 640px; reserve the error line (min-height: 1lh); GOV.UK puts the error between hint and input, NN/g below or next to the field; keep hints to one line of plain text
  why: A hint above the input is in view before typing starts.
  check: Inspect DOM order per field; no label sits left of or inside its input, and no hint lives only in the placeholder.
  unless: Short related pairs such as city and postcode may share a row.
- **INT-37** `must` `std` Set type, inputmode, autocomplete, enterkeyhint and spellcheck to match what each field collects.
  values: type="email|tel|url"; inputmode="numeric|decimal"; autocomplete="email|name|tel|street-address|postal-code|cc-number|username|current-password|new-password|one-time-code"; spellcheck="false" on emails, codes, usernames, URLs; autocapitalize="none" autocorrect="off" on usernames, emails and codes; enterkeyhint="send|search|next"; all enterkeyhint values: enter, done, go, next, previous, search, send; WCAG 1.3.5 (AA) requires autocomplete on fields about the user; browsers may ignore autocomplete="off" on sign-in fields
  why: These attributes select the right mobile keyboard, enable autofill and password managers, and remove false spelling marks.
  check: Grep inputs that lack autocomplete; focus each field on a phone and confirm the keyboard matches the data.
  unless: Set autocomplete="off" on non-identity fields that wrongly summon a password manager.
- **INT-38** `must` `std` Never block paste in any field, including passwords and one-time codes.
  values: split one-time-code boxes accept a full pasted code; WCAG 3.3.8 (AA): blocking paste or password managers fails unless another sign-in method needs no transcription
  why: Blocking paste breaks password managers and forces error-prone retyping.
  check: Grep for onpaste handlers and paste listeners that call preventDefault.
- **INT-39** `must` `consensus` Wrap fields in a form element with a real destination and a submit button so Enter submits.
  values: Textarea: Enter adds a newline, Cmd/Ctrl+Enter submits; skip custom Enter handling while event.isComposing is true; if (e.isComposing || e.keyCode === 229) return; submit with form.requestSubmit(), never form.submit()
  why: Keyboard submission is expected everywhere, and a form that goes nowhere pretends to work.
  check: Press Enter in each single-line field; grep for inputs outside a form, action="#", and keydown Enter handlers without an isComposing check.
  unless: Chat composers: Enter sends and Shift+Enter adds a newline.
- **INT-40** `should` `research` Validate a field when the user leaves it, then re-check on each keystroke only while that field shows an error.
  values: Validate on blur and on submit; once invalid, validate on input and remove the message and aria-invalid as soon as the value passes; Baymard: fixed-length values such as postcodes and card numbers may validate once the full length is typed
  why: Errors shown while someone is still typing flag incomplete input, and stale errors after a fix mislead.
  check: Type one character in an empty required field: no error appears. Leave it invalid: the error appears. Fix it: the error clears before blur.
  unless: Never flag an untouched empty field before submit. Check a new password or user name while it is typed. GOV.UK says to wait until the user submits.
- **INT-41** `should` `research` Keep the submit button enabled until a request is in flight, and show what to fix when it is pressed.
  why: A disabled submit button gives no clue about what is missing and cannot take focus to explain.
  check: Grep for disabled={!isValid} or similar; load the empty form and confirm the submit button is focusable and reports errors on click.
  unless: A destructive confirmation whose label states its one requirement, such as typing the object name. Native Apple apps, where Apple makes Next or Continue available only once the required data is entered.
- **INT-42** `must` `consensus` While a submission runs, ignore repeat activations, keep the label visible beside a spinner, and hold the button width.
  values: aria-disabled="true" and aria-busy="true" plus a handler guard; send an idempotency key; stack idle and busy content in one grid cell or keep the label mounted at opacity 0; spinner 16px, one lap per second; optional progressive label such as "Checking out…"; GOV.UK: also reject duplicate submissions on the server, since a script guard fails without JavaScript
  why: This prevents duplicate writes, tells assistive technology which button is busy, and stops the layout from shifting.
  check: Click submit 10 times fast and confirm one request is sent; measure the button width before and during loading.
- **INT-43** `must` `std` Show each error as text next to its field, linked with aria-describedby and aria-invalid, and focus the first invalid field after failed submit.
  values: aria-invalid="true" aria-describedby="email-error"; reserve one line of height for the message; add a linked summary at the top when several fields fail; with three or more errors focus a summary whose links repeat the inline messages word for word, and prefix the page title with "Error: "; WCAG 3.3.1 (A) requires the field in error to be identified and described in text
  why: Users land where the fix is needed, and screen readers announce the problem together with the field.
  check: Submit an invalid form: focus moves to the first bad field, or to the summary with three or more errors; each bad field has aria-invalid; and the inline messages do not move the submit button.
- **INT-44** `must` `research` Keep every entered value when a submission or request fails.
  values: Also keep values when dependent options reload.
  why: Clearing a form on failure punishes the user for a system problem.
  check: Force the request to fail with the network blocked; every field, upload and draft still holds its value, and retry sends it again.
  unless: The password after a failed sign-in, which GOV.UK says to clear.
- **INT-45** `must` `consensus` Warn before leaving a view with unsaved changes, autosave long forms, and never warn when nothing changed.
  values: beforeunload plus a router guard, both conditional on a dirty flag; persist drafts and the current step; no Reset or Clear-form button; no Save button on a page that autosaves. Apple HIG suggests keeping an unsaved-changes dot for manual save only, since under autosave it implies people must act; an "Edited" label is fine if it clears as soon as the save completes
  why: Silent loss of typed work is the most costly form failure, and needless prompts train users to dismiss them.
  check: Edit a field and navigate away: a prompt appears. Open and leave without editing: no prompt. Reload a long form: the draft returns.
- **INT-46** `should` `research` Accept input in any reasonable format, trim it, and normalise it yourself instead of blocking keystrokes.
  values: value.trim(); strip spaces, hyphens and brackets from numbers and codes; accept accents and apostrophes in names; keep an invalid entry visible, never clamp it silently; format displayed numbers with Intl.NumberFormat for the user locale; GOV.UK: accept month names in date fields, and accept a typed unit or currency symbol the form already shows
  why: Formatting is the system job, and blocking keystrokes confuses people because they get no explanation.
  check: Paste " 555 867-5309 " into a phone field and a name with an apostrophe into a name field; both are accepted.
  unless: Ambiguous dates: use a date picker, separate fields, or typed entry echoed back with the month named.
- **INT-47** `should` `research` Mark required and optional fields both, in text or with an explained asterisk, and use one convention across the product.
  values: Required: an asterisk explained once, or the word "Required", plus the required attribute; optional: "(optional)" suffix on the label
  why: In Baymard checkout testing 32% of users skipped a required field when only optional fields were marked.
  check: Read each form: every required field carries a marker and the required attribute, and every optional field says "(optional)".
  unless: Sign-in forms need no markers, and Baymard found short sign-up and contact forms far less affected. One-question-per-page services may mark only optional questions, as GOV.UK does.
- **INT-48** `should` `research` Make switches and other toggles take effect immediately, with no separate Save step.
  values: Apply on change and roll back with a message if the request fails; use a checkbox when the value belongs to a form that submits
  why: A switch implies an instant state change, so one that waits for Save breaks its own metaphor.
  check: Flip each switch and reload without pressing anything else; the new state persists.
- **INT-89** `must` `std` Give every button inside a form an explicit type, with type="button" on any that does not submit.
  values: <button type="button">; a button associated with a form defaults to type="submit"
  why: A button without a type defaults to submit, so an "Add row" or "Show password" click sends the form.
  check: Query "form button:not([type])"; expect zero matches.
- **INT-90** `should` `research` Pick the choice control by option count: radios for up to four, a select for five to ten, a searchable combobox beyond.
  values: 2-4: stacked radios; 5-10: select; over 10: combobox with type-ahead; an optional select includes an empty item that clears it
  why: Radios show every option at once, and long selects are slow to scan without search.
  check: Count options per select; flag selects with fewer than five or more than ten options.
  unless: A longer select is acceptable when users cannot guess the options and so cannot type to search.
- **INT-91** `should` `practice` Keep unavailable options and menu items in place, shown disabled, instead of removing them.
  values: aria-disabled="true" on the item; a menu stays openable when every item is unavailable; APG: disabled menu items stay focusable and cannot be activated
  why: Items that vanish make people hunt for them and hide the fact that the option exists.
  check: Grep option lists for .filter on availability outside context menus; open each menu in a state where items do not apply.
  unless: Items the user has no permission ever to see. Context menus, which leave out actions that cannot run now (macOS context menus may keep Cut, Copy and Paste dimmed); main and menu-bar menus still dim them (Apple HIG).
- **INT-92** `should` `research` Give password fields a Show button, drop the Confirm Password field, and never prefill a password value.
  values: <button type="button" aria-controls="pw">Show</button>; revert to type="password" on submit; autocomplete="new-password" or "current-password"; offer an alternative to puzzle CAPTCHAs
  why: Seeing the password helps people catch typos, and a prefilled value exposes a secret.
  check: Grep for "confirm" password inputs and for value= on type="password" fields.
- **INT-93** `should` `research` State a character limit beside the label and let text overflow with a count, instead of cutting input with maxlength.
  values: Show a live count, or only past a threshold such as 75% when few users reach the limit; aria-live="polite" after typing pauses; count reads "You have 12 characters too many"; GOV.UK error wording: "Job description must be 350 characters or less"; add a count only when a real limit exists
  why: maxlength silently truncates pasted text, so people lose words without noticing.
  check: Paste text longer than the limit; all of it stays in the field and the count shows the excess.
  unless: Fixed-length codes such as a 6-digit OTP.
- **INT-94** `should` `practice` Build file drop zones around a real, labelled file input, and react to drags only when they carry files.
  values: <input type="file" accept="..."> visually hidden, never display: none; e.dataTransfer.types.includes("Files"); dropEffect = "copy"; ignore dragleave into children; test accept with upper-case extensions and wrong MIME types; MDN: hide the input with opacity: 0, since visibility: hidden and display: none remove it from assistive technology; accept is a hint, so validate on the server; tell the user which dropped files were refused and why, never discard them silently (Nuxt UI: listen to the reject event; its example names each refused file in an error toast); a selected image slot that supports copy and paste offers the standard Copy, Paste and Delete commands and shortcuts (Apple HIG image wells)
  why: A real input keeps keyboard, screen reader and mobile pickers working when drag and drop is unavailable.
  check: Tab to the drop zone and press Enter; the file picker opens. Drag selected text over it; no highlight appears. Drop a file of the wrong type; a message names the file and the reason. Select an image slot and press Cmd/Ctrl+V; the copied image fills it.
- **INT-95** `should` `practice` On forms that render their own errors, set novalidate, keep the native constraint attributes, and style invalid fields only after interaction.
  values: <form novalidate> with required, type and pattern kept; form[data-submitted] :user-invalid { ... }; never input:invalid at rest; :user-invalid has been in all major browsers since November 2023
  why: Native attributes still feed assistive technology and the validity API, while :invalid at load paints empty fields red.
  check: Load the form untouched; no field shows error styling. Grep CSS for :invalid without :user-invalid.
- **INT-96** `should` `practice` Focus the input when the user clicks anywhere in its visual container, including its icon and padding.
  values: Prefix and suffix icons sit inside the field, cleared by padding-inline; decorative ones get pointer-events: none; interactive ones are separate labelled buttons; reserve about 24px at the trailing edge for clear, error or spinner
  why: A field that looks like one box should behave like one target.
  check: Click the search icon and the padding of each field; the caret appears in the input.
- **INT-117** `should` `research` Collect whole numbers in a text input with inputmode="numeric", and avoid type="number" for anything that is not a quantity.
  values: <input type="text" inputmode="numeric">; decimals: inputmode="decimal"; when negatives are allowed omit inputmode, since some keypads lack a minus key; inputmode does not validate
  why: Number inputs can change value on scroll and give no clear feedback when someone types a non-digit.
  check: Grep for type="number"; each match is a true quantity, never a card number, code, phone number or year.
  unless: Quantities adjusted in small steps, where the spinner helps.
- **INT-118** `should` `research` Ask for a known date with three labelled text fields for day, month and year, and never auto-advance between them.
  values: Fieldset with a legend; Day and Month 2 characters wide, Year 4; inputmode="numeric"; birth dates: autocomplete="bday-day", "bday-month", "bday-year"; accept "jan" and "january"; hint such as "For example, 27 3 2007"
  why: Known dates are quicker to type than to find in a calendar, and automatic tabbing fights normal keyboard habits.
  check: Type a month name and a one-digit day; both are accepted, and focus moves only when Tab is pressed.
  unless: Dates chosen against a calendar, such as a booking or a date range.
- **INT-119** `should` `std` Size each field to the length of the answer it expects.
  values: Fixed widths for known lengths: postcode, phone number, year, security code; fluid width for names, email and free text; keep stacked fields in a few consistent widths
  why: Field width tells people how much to enter.
  check: Compare each input width with its longest valid value; a 5-character code does not sit in a full-width field.
- **INT-120** `should` `research` Preselect a radio option only when one safe, common default exists; otherwise leave the group empty and offer a neutral option.
  values: Safe default: the choice most users take with no cost if wrong. No default for consent, personal or legal questions; add "None of these" or "I do not know" when valid
  why: A preset answer can be submitted unnoticed, and a selected radio cannot be cleared again.
  check: List every radio group that loads with a checked option and confirm a wrong default would cost the user nothing.
- **INT-121** `should` `std` Prefix address and payment autocomplete tokens with shipping or billing when one form collects both.
  values: autocomplete="shipping street-address", "billing postal-code"; token order: optional section-* name, then shipping or billing, then the detail token, with webauthn last
  why: The prefix gives each block its own autocomplete values, so the browser does not have to infer which address a field belongs to.
  check: Read each field's autocomplete value; every shipping field carries shipping and every billing field carries billing, after any section-* name.
  unless: Forms with a single address.
- **INT-122** `should` `research` Require at least 8 characters for a new password, set no maximum, and state every restriction before the user types.
  values: Minimum: GOV.UK 8; NIST SP 800-63B-4 15 when the password is the only factor, 8 with a second factor; no maxlength, which silently truncates pasted values; same rules on every screen that takes the password; reject common passwords; after a failed sign-in do not say which of the two fields was wrong
  why: Length limits block passphrases, and hidden rules surface only as errors.
  check: Paste a 64-character password into sign-up and sign-in; both accept it whole.
- **INT-132** `consider` `std` Ask for gender only when the product needs it, and then consider options such as nonbinary, self-identify and decline to state.
  values: Needed for, e.g., health or legal reasons (Apple HIG); self-identify can open a free-text field (ours); optionally let people give the pronouns they want to be addressed by (Apple HIG); when nothing needs the answer, remove the field (UXF-45).
  why: Most products never use a person's gender, and a two-option question excludes people who are neither or would rather not say.
  check: Find every gender field and name the need it serves; remove it if there is none. Where it stays, confirm it offers more than two options and a way to decline.
- **INT-133** `should` `std` Offer passkeys in place of passwords where possible, and where passwords remain, back them with two-factor authentication.
  values: Passkeys (WebAuthn), with autocomplete="username webauthn" on the username field for autofill; password sign-in requires a second factor; code fields accept paste and autofill (autocomplete="one-time-code", INT-38, A11-54); on Apple platforms, Face ID, Optic ID or Touch ID protect an app people stay signed in to
  why: A password alone can be guessed, reused or phished; a passkey removes the shared secret, and a second factor stops a stolen password from being enough.
  check: Create an account and sign in with a passkey alone; then sign in with a password and confirm a second factor is required.
- **INT-134** `should` `std` Use a select to choose one of several mutually exclusive values, and a menu button for a list of actions or submenus.
  values: Apple names them pop-up button (select) and pull-down button (menu button). A select shows the current choice; a menu button has aria-haspopup="menu" (INT-124). Never put an action in a select, and never let a change navigate or submit (INT-77). Multiple selection: checkboxes (UXF-72).
  why: A list that looks like a value picker but runs commands surprises people, and a command menu cannot show a current choice.
  check: Read every select's options; each is a value, none runs a command such as Delete or Export, and none opens a submenu.
- **INT-138** `should` `practice` When a combobox closes without a pick, show the current selection in the field again and clear the typed query.
  values: Micka Touillaud's fluid-functionalism keeps what the field shows apart from what filters: opening with a selection shows its label and lists every option until the user types; closing without a pick, by Escape or an outside press, restores the label and empties the query. APG likewise has Escape close the popup without changing the earlier choice.
  why: Leftover query text makes the field claim a value that was never chosen.
  check: Pick an option, reopen, type a few letters and press Escape: the field shows the picked label, and reopening lists every option.
  unless: A combobox that accepts free text, where the typed text is the value.
