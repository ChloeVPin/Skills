# Verification log: interaction

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 129 rules. Verbatim sentences live in notes/wp1-verdicts.md, notes/wp3b-platform-guidance.md and notes/self-verification.md.

## (a) Corrections

- **INT-10, INT-72, INT-16, INT-23** (must-rule maybes, decided 2026-12-08; open-questions.md "Must-rule maybes"): INT-10 lets an option list mark its choice with a checkmark alone (Apple HIG Lists and tables); INT-72 lets an Apple custom keyboard play the system key click (Virtual keyboards: "Play the standard keyboard sound while people type."); INT-16's 12 and 24 figures are now Apple's hit-region padding, not gaps (Pointing devices: "about 12 points of padding around elements that include a bezel"), and pointer bar buttons' hit regions may meet ("Create contiguous hit regions for custom bar buttons."); INT-23 keeps right-click opening a context menu and allows a custom one only on elements with their own actions (Context menus: "Always make context menu items available in the main interface, too."). Patches in patches/interaction.json.
None applied. One rule carries a proposed dated note for the owner (INT-108, below).

## Confirmed as stated (fetched 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| INT-13 | one or two prominent buttons per view | Apple HIG Buttons: "Keep the number of prominent buttons to one or two per view." |
| INT-14 | destructive style for actions people didn't deliberately choose | Apple HIG Alerts: "Use the destructive style to identify a button that performs a destructive action people didn't deliberately choose." |
| INT-15 | 24x24 AA floor, 44x44 AAA touch | WCAG 2.2 2.5.8 (AA) / 2.5.5 (AAA) |
| INT-43 | GOV.UK error summary at top, repeats each message next to each error; focus moves to it | GOV.UK Design System error-summary component (fetched this pass): "you must show both an error summary and an Error message component next to each answer that contains an error."; "Put the error summary at the top of the main container."; "You must: move keyboard focus to the error summary" |
| INT-09 | disabled controls: prefer an enabled control that explains | GOV.UK Button: "Disabled buttons have poor contrast and can confuse some users, so avoid them if possible." |
| INT-41 | HIG keeps Continue (and a sheet's Done) inactive until required data is present (disagreements note) | Apple HIG Entering data: "if you include a Next or Continue button after a set of text fields, make the button available only after people enter the data you require." HIG Sheets shows "an inactive Done button" on the first and middle steps of a multi-step sheet, in illustrations only (open-questions.md item 13) |
| INT-51 | NN/g limits behind the indicator thresholds | NN/g Response Times: 0.1 s instant, 1 s flow of thought, 10 s attention; "percent-done progress indicators should be used for operations taking more than about 10 seconds". The 300ms show delay is consensus, not claimed from this article |
| INT-68 | arrows, Home, End required; Page Up/Down optional; Shift+Arrow outside APG | APG Slider: "Page Up (Optional)", "Page Down (Optional)"; no Shift+Arrow and no ten-step size anywhere in the pattern |
| INT-90 | GOV.UK treats select as a last resort | GOV.UK Select: "The select component should only be used as a last resort in public-facing services" |
| INT-111 | APG tooltip is work in progress; binding requirements from WCAG 1.4.13 | APG Tooltip: "This design pattern is work in progress; it does not yet have task force consensus." The canon cites WCAG 1.4.13 directly for the binding part |
| INT-112 | APG: a menu focuses its first item; disabled items stay focusable | APG Menu: "keyboard focus is placed on the first item"; "Disabled menu items are focusable but cannot be activated." |
| INT-120 | never preselect a radio option | GOV.UK Radios: "Do not pre-select radio options as this makes it more likely that users will: not realise they've missed a question; submit the wrong answer" |
| INT-109 | platform dialog-button order conventions | Apple HIG Alerts + Microsoft Learn dialogs-and-flyouts both confirmed live (200) this pass; the sentence-level ordering claims (Apple destructive-at-top, Windows primary-first) rest on the December 2026 log, not re-fetched |

## Flagged for owner decision (no unilateral change)

- **INT-108 (closedby)**: the canon's correction says "Safari does not support it." Still true for shipped stable Safari (≤ 27.2) as of 2026-12-08: BCD lists Safari 27.3 as version_added; caniuse shows "27.3 - TP: Supported"; MDN's closedBy page still says "Limited availability"; web-platform-dx says Baseline blocked by Safari. A WebKit commit (5c29ff6) enables closedby "in stable". Proposed patch: add the dated note "Safari 27.3 (TP/beta as of Nov 2026) adds it; re-check at GA" rather than reversing the claim. Third-party reports expect a December 2026 GA — unconfirmed by Apple (open-questions.md item 5). Update, later on 2026-12-08: Apple's Safari 27.3 Beta Release Notes (beta since 7 December 2026) list "Added support for close watchers and the closedby attribute for dialog elements." The patch now says Safari supports it only from 27.3, still in beta, to re-check when it ships, and adds that on touch Firefox passes a backdrop tap with closedby="any" through to what lies behind the dialog (Chrome did until 154), from the MDN browser-compat-data notes.
- **INT-98 (must/std)**: primary reference is an expired Internet-Draft (expires 18 April 2026) whose status text forbids citing it as more than "work in progress"; live support is Stripe vendor guidance. Partly supported per WP1; rebase decision belongs to the owner (open-questions.md item 1).

## (b) Could not verify

- INT-113 (aria-sort on th): not fetched this pass; rests on the December 2026 log.
- INT-35's NN/g placeholder article: URL confirmed live (200) this pass; sentence-level read not repeated.

## (c) Changes made

- WP2: no interaction rule was missing a check. INT-98's check exists already; only flags above.

## WP1 full pass (2026-12-08)

18 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 10, partly supported 8, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: INT-23, INT-35, INT-98. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Quotes and per-rule notes: notes/wp1-batch-5.md, notes/wp1-verdicts.md (first pass).

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/interaction.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 17 rules refined, 43 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **INT-100** (should/research; P201; Apple HIG): changed values, check.
- **INT-101** (should/std; P350; fluid-functionalism): changed values, check.
- **INT-106** (should/consensus; P169; Apple HIG): changed values, check.
- **INT-109** (should/std; P153; Apple HIG): changed values.
- **INT-11** (must/std; P250; Meng To): changed values, check. `must` rule; delegated review: accept.
- **INT-110** (should/std; P170, P151; Apple HIG): changed values, check.
- **INT-114** (should/std; P065, P120; Apple HIG): changed values, check.
- **INT-14** (must/consensus; P122; Apple HIG): changed values. `must` rule; delegated review: soften.
- **INT-45** (must/consensus; P038; Apple HIG): changed values. `must` rule; delegated review: soften.
- **INT-52** (should/consensus; P046; Apple HIG): changed values, check.
- **INT-54** (should/consensus; P359; fluid-functionalism): changed values, check.
- **INT-67** (should/research; P055, P056, P057; Apple HIG): changed values, check.
- **INT-87** (should/practice; P174; Apple HIG): changed values, check.
- **INT-91** (should/practice; P069, P118; Apple HIG): changed check, unless.
- **INT-94** (should/practice; P181, P319; Apple HIG, UI UX Pro Max): changed values, check.
- **INT-69** (should/practice; Q114; Meng To): changed values, check.
- **INT-03** (must/consensus; Q208; Meng To): changed values.

Added:

- **INT-130** (should/std; P058; Apple HIG): Let a task the person started, such as an upload, export or processing job, finish when they switch away or move to another view..
- **INT-131** (should/std; P204; Apple HIG): Show the progress of each kind of operation in the same place every time..
- **INT-132** (should/std; P015; Apple HIG): Ask for gender only when the product needs it, and then offer more than two options, including self-identify and decline to state..
- **INT-133** (should/std; P022; Apple HIG): Offer passkeys in place of passwords where possible, and where passwords remain, back them with two-factor authentication..
- **INT-134** (should/std; P125; Apple HIG): Use a select for one of several mutually exclusive values, and a menu button for actions, multiple selection or submenus..
- **INT-135** (consider/std; P149; Apple HIG): In a token input, turn typed text into a token on comma and on Return, and give each token its own menu of actions..
- **INT-136** (consider/std; P190; Apple HIG): Place a stepper beside the field that shows the value it changes, and make that field editable when values can vary widely..
- **INT-137** (consider/std; P191; Apple HIG): On a desktop stepper with a large value range, let Shift-click change the value by a larger step..
- **INT-138** (should/practice; P343; fluid-functionalism): When a combobox closes without a pick, show the current selection in the field again and clear the typed query..
- **INT-139** (consider/practice; P364; fluid-functionalism): Let a multi-line field grow with its text from about three lines to about ten, then scroll inside it..
- **INT-140** (should/std; P213; Apple HIG): Bind gestures that can fire by accident, such as Apple Pencil double tap and squeeze, only to easily undone actions that do not modify content..
- **INT-141** (consider/std; P215; Apple HIG): On iPadOS, let Apple Pencil make a mark the moment it touches a drawing canvas, with no tool button or mode to choose first..
- **INT-142** (consider/std; P227; Apple HIG): In grids and canvases that allow multiple selection, let a click and drag across items select them inside a visible rectangle..
- **INT-143** (should/std; P102; Apple HIG): Present hierarchical rows as a tree table with expand and collapse controls in the first column only, and flat data as a plain table..
- **INT-144** (consider/std; P103; Apple HIG): Let people expand a tree node and all its descendants in one action, such as Option- or Alt-click on its disclosure control..
- **INT-145** (should/std; P109; Apple HIG): Make every control inside a tab panel act only on that panel's content, never on another tab's..
- **INT-146** (should/std; P116; Apple HIG): Fill a context menu with the commands most likely needed for the selected item, and leave advanced or rare commands to the main interface..
- **INT-147** (should/std; P117; Apple HIG): If one kind of item has a context menu, give every item of that kind one, wherever it appears in the product..
- **INT-148** (consider/std; P121; Apple HIG): Use separators to split a context menu into no more than about three groups..
- **INT-149** (should/std; P126, P127; Apple HIG): On Apple platforms, keep the menu bar's standard menus in the system order, and give each menu a short, preferably one-word title..
- **INT-150** (should/std; P128; Apple HIG): On Apple platforms, list every command in the menu bar, including commands also offered in toolbars, context menus or elsewhere..
- **INT-151** (should/std; P154; Apple HIG): Give an action sheet few enough choices that it never scrolls..
- **INT-152** (consider/std; P164; Apple HIG): Keep a popover to a few facts or a couple of related actions, sized to its content..
- **INT-153** (consider/std; P166; Apple HIG): On Apple platforms, add Close, Cancel or Done to a popover only when it clarifies exiting with or without saving..
- **INT-154** (should/std; P167; Apple HIG): Keep a popover that allows several selections open until it is dismissed, and close one on selection only when it offers a single choice..
- **INT-155** (should/std; P168; Apple HIG): Show one popover at a time, never open a popover from inside another, and let nothing but an alert appear above a popover..
- **INT-156** (consider/std; P172; Apple HIG): When content scrolls a page at a time, carry the last line or row of each page over to the top of the next..
- **INT-157** (consider/std; P187; Apple HIG): Apply a slider's effect live while it moves, so people see the result before they let go..
- **INT-158** (consider/std; P189; Apple HIG): Label a slider's minimum and maximum, add intermediate tick labels only when needed, as on nonlinear scales, and show the thumb's value on hover and focus..
- **INT-159** (consider/opinion; P317; UI UX Pro Max): Drive a command's button, menu item and shortcut from one enabled state, so a shortcut never runs where its button is unavailable..
- **INT-160** (consider/practice; P335; fluid-functionalism): Show key-cap hints only where a hardware keyboard is likely, and keep every tappable control on all devices..
- **INT-161** (should/practice; P338; fluid-functionalism): In a two-step pick such as a date range, commit only the finished pick, and let Escape mid-pick restore the previous value..
- **INT-162** (consider/practice; P341; fluid-functionalism): Wrap circular values such as hue past their ends instead of clamping them..
- **INT-163** (consider/practice; P347; fluid-functionalism): While a menu or select list is open, stop the page beneath reacting to hover, and let a press outside only close it..
- **INT-164** (consider/practice; P360; fluid-functionalism): In a message composer, let Up recall earlier messages only while the caret sits on the first line, and restore the draft past the newest..
- **INT-165** (consider/practice; P367; fluid-functionalism): Open every tooltip in a group of neighbouring controls on one shared side, such as all below a toolbar..
- **INT-166** (should/std; P066; Apple HIG): Let only one audio source play at a time: when a video or sound starts, pause or mute any other that is playing..
- **INT-167** (consider/std; P032; Apple HIG): Put Share in an easy place such as the toolbar, and once content is shared, show beside it who it is shared with..
- **INT-168** (consider/std; P223; Apple HIG): Keep instructional text off the pointer, and make each control clear enough to use without a cursor-side hint..
- **INT-169** (consider/std; P225; Apple HIG): Match the cursor to what a click or drag will do at that spot, using the standard cursor for each action..
- **INT-170** (consider/practice; P329; UI UX Pro Max): In canvas and WebGL scenes, show a pointer cursor over objects that respond to a click, since nothing in the DOM marks them..
- **INT-171** (consider/std; P099; Apple HIG): Never add a side index to a list whose rows end in controls such as disclosure chevrons, since both sit on the trailing edge..
- **INT-172** (should/practice; Q119; Meng To): When a native input is hidden behind a custom display, show its value and its keyboard focus on what is visible..
