# Verification log: interaction

Checked 115 rules against WCAG 2.2 Understanding documents, WAI-ARIA APG patterns, MDN, Apple HIG, Microsoft Windows dialog guidance, GOV.UK Design System, Nielsen Norman Group, Baymard, web.dev, Android Accessibility Help and the IETF Idempotency-Key draft. Result: 129 rules (115 kept, 14 added). Basis at the time: consensus 45, standard 43, research 21, practice 18, opinion 2.

Every WCAG criterion named in the file now carries its level (A, AA or AAA).

## (a) Corrections

| Rule | Was | Now | Source |
|---|---|---|---|
| INT-47 | Mark whichever is the minority, required or optional | Mark both required and optional fields. Baymard: 32% of users skipped a required field when only optional ones were marked. NN/g: always mark required, optional-only marking and "all fields required" notes fail. GOV.UK's optional-only style kept as an exception | https://baymard.com/blog/required-optional-form-fields and https://www.nngroup.com/articles/required-fields/ |
| INT-109 | Cancel first, primary at the trailing edge, on every platform | Follow the platform order: Apple puts the default trailing and Cancel leading; Windows puts the primary leftmost and Cancel rightmost; web follows the majority platform. "Never default to destructive" kept | https://developer.apple.com/design/human-interface-guidelines/alerts and https://learn.microsoft.com/en-us/windows/apps/design/controls/dialogs-and-flyouts/dialogs and https://www.nngroup.com/articles/ok-cancel-or-cancel-ok/ |
| INT-90 | Radios for 2-3, select for 4-15, combobox over 15 | Radios for 2-4, select for 5-10, combobox over 10 | https://baymard.com/blog/drop-down-usability (GOV.UK calls select a last resort: https://design-system.service.gov.uk/components/select/) |
| INT-15 | 44x44 touch figure listed beside WCAG 2.5.8 with no level | 24x24 is WCAG 2.5.8 (AA); 44x44 CSS px is 2.5.5 (AAA) and Apple HIG 44pt (visionOS 60pt); Android 48dp. Native browser-sized controls added to the exemptions | https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html |
| INT-115 | Why said "WCAG 1.4.2 sets the three-second limit" | WCAG 1.4.2 (A) allows audio past 3 seconds when a pause, stop or separate volume control exists; the outright ban is marked as our stricter rule | https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html |
| INT-108 | closedby attribute given with no support caveat | closedby is not Baseline: Chrome and Edge 134, Firefox 141, no Safari; script fallback required. Default for showModal is closerequest | https://web-platform-dx.github.io/web-features-explorer/features/dialog-closedby |
| INT-106 | Menus, tooltips and toasts all on popover="auto" | auto for menus, hint for tooltips (does not close auto popovers; falls back to manual), manual for toasts | https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using |
| INT-68 | "Shift+Arrow or Page Up/Down: ten steps" presented as the standard keys | APG requires arrows, Home and End; Page Up/Down are optional "larger step"; Shift+Arrow is outside APG and marked as an extra | https://www.w3.org/WAI/ARIA/apg/patterns/slider/ |
| INT-112 | Menu opens on its "first enabled row" | First item; APG keeps disabled menu items focusable | https://www.w3.org/WAI/ARIA/apg/patterns/menubar/ |
| INT-30 | "0.11 px/ms (about 500 px/s)" | 0.11 px/ms is 110 px/s; 500 px/s is a separate threshold from another source | arithmetic |
| INT-44 | No exception | Unless: the password after a failed sign-in, which GOV.UK says to clear | https://design-system.service.gov.uk/patterns/passwords/ |
| INT-02 | Level should | Level consider, basis opinion (0 credible voices, no primary source for a state precedence) | count of vetted voices |
| INT-104 | Level must | Level consider, basis opinion (0 credible voices, no primary source) | count of vetted voices |

Notes added without changing the position (not counted as corrections):
- INT-43: GOV.UK always shows an error summary and moves focus to it, even for one error; we focus the first invalid field below three errors.
- INT-36: GOV.UK places the error message above the input; we place it below.
- INT-40: Baymard and NN/g support blur-then-live validation; GOV.UK validates on submit only.
- INT-52: NN/g reserves skeletons for full-page loads under 10 seconds.
- INT-51: NN/g bounds are 1 second and 10 seconds; the 300ms figures are practitioner values.
- INT-13: Apple HIG allows one or two prominent buttons; GOV.UK one.
- INT-35: WCAG 3.3.2 does not name placeholders; the ban rests on NN/g and GOV.UK.
- INT-86: the three-height cap is ours; HIG defines medium, large and custom detents.
- INT-111: the APG tooltip pattern is still work in progress; WCAG 1.4.13 (AA) is the binding source.
- INT-76: WCAG 2.5.2 exempts controls that emulate keyboard keys; added to unless.
- INT-25: a keyboard alternative alone does not satisfy WCAG 2.5.7.
- INT-59: WCAG 2.2.1 treats a toast as a time limit only when its information is available nowhere else.
- Tells: "OK/Cancel on destructive ones" reworded to match the corrected INT-109.

Confirmed with no change: WCAG 2.5.8 spacing example (20px targets 4px apart); 2.5.2, 3.2.1, 3.2.2, 2.1.4, 1.4.13, 2.4.7, 1.4.1, 1.4.11 (inactive controls exempt), 3.3.1, 3.3.8 (paste blocking fails); APG dialog focus placement and return, alertdialog, tooltip keys, sortable header with aria-sort; every autocomplete token listed in INT-37 and the seven enterkeyhint values; inputmode values; button default type submit and no interactive content inside button; showModal versus show and open; closedby values any, closerequest, none; :user-invalid (Baseline since November 2023); touch-action manipulation; exponential ramp cannot target 0; play() promise rejection; Android 48dp and 8dp; Apple HIG on alerts at launch, sheets, grabber, drag and drop (3pt drag image, translucency, badge, Option to copy, selection after drop), haptics, undo naming and shortcuts, shortcut rules; NN/g 0.1s, 1s and 10s limits, 2 to 10 second spinners, "3 of 50" progress; GOV.UK character count threshold of 75 and no input blocking, Show button and no confirm-password field; web.dev permission figures.

## (b) Rules not verified by fetch

- INT-18: the iOS behaviour of zooming inputs under 16px comes from practitioners; no Apple or WebKit document was fetched. Only the zoom requirement (WCAG 1.4.4) is referenced.
- INT-23: Android predictive Back was not fetched; the iOS reservations are confirmed in Apple HIG.
- INT-26: the 500ms long press and 10px touch slop are practitioner values. Apple HIG confirms only the 3pt drag-image threshold.
- INT-09, INT-14, INT-59, INT-102: Material Design 3 pages render with script and could not be read, so the 0.38 disabled opacity, snackbar timing and one-at-a-time guidance are unconfirmed. No Material reference is cited anywhere in this topic.
- INT-74: MDN's autoplay guide confirms autoplay blocking but does not describe AudioContext suspend and resume; basis stays practice.
- INT-32: MDN confirms when pointercancel fires and that capture releases on pointerup; lostpointercapture timing was not confirmed.
- INT-98: RFC 9110 section 9.2.2 could not be reached (page too long for the fetcher). Support rests on the IETF Idempotency-Key draft (expired Internet-Draft, not an RFC) and Stripe API documentation.
- INT-31, INT-73, INT-75 (envelope target 0.001), INT-65, INT-66, INT-87, INT-107: formulas and timings are practitioner values with no primary source.
- INT-21, INT-39 (isComposing, keyCode 229), INT-107 (scrollbar-gutter): CSS and DOM behaviour known from specs; only overscroll-behavior and requestSubmit pages were fetched.

## (c) Weakest rules

- INT-02 and INT-104: opinion, no credible backing; lowered to consider.
- INT-98: must with 0 credible voices; kept on API-level sources (a draft and one vendor), not a UI standard.
- Must rules resting on one or two practitioner voices with no primary source: INT-79, INT-85, INT-87, INT-97, INT-94, INT-74. Candidates for should.
- INT-120 (new): GOV.UK and NN/g give opposite advice on radio defaults; the rule splits by risk, which neither source states.
- INT-52 and INT-51: consensus positions that differ in detail from NN/g research.
- INT-43: departs from GOV.UK on where focus goes after a failed submit.
- INT-08, INT-73, INT-102, INT-66: taste or library defaults presented as rules.
- INT-90: the 5 and 10 thresholds come from Baymard checkout testing and are approximate outside e-commerce.

## Rules added (14)

INT-116 concurrent input (WCAG 2.5.6 AAA, HIG); INT-117 numeric text inputs (GOV.UK, MDN); INT-118 three-field dates (GOV.UK); INT-119 field width matches answer (HIG, GOV.UK); INT-120 radio defaults (GOV.UK, NN/g); INT-121 shipping and billing autocomplete prefixes (MDN); INT-122 password length rules (GOV.UK); INT-123 timed messages persist elsewhere (WCAG 2.2.1 A); INT-124 menu button keys (APG); INT-125 tab keys and activation (APG); INT-126 listbox keys (APG); INT-127 disclosure button (APG); INT-128 popovertarget (MDN); INT-129 dialog autofocus (MDN, APG).

WCAG 3.3.7, 3.3.8, 2.5.4 and 3.3.4 were not added here because the accessibility topic already holds them as A11-55, A11-54, A11-108 and A11-111.

## Second pass, 8 December 2026

18 `std` rules whose own text names no standard were read sentence by sentence against their references: 10 supported, 8 partly supported, none unsupported. The `must` rules only partly supported are INT-23, INT-35, INT-98. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **INT-10**: an option list may mark its choice with a checkmark alone (Apple HIG, Lists and tables).
- **INT-16**: Apple's 12 and 24 point figures are padding around a hit region, not gaps, and pointer bar buttons may meet edge to edge (Apple HIG, Pointing devices).
- **INT-23**: right-click keeps opening a context menu. This pass also limited custom menus to elements with their own actions; the fact check found no source for that and removed it.
- **INT-72**: an Apple custom keyboard may play the system key click (Apple HIG, Virtual keyboards).
- **INT-108**: Safari supports `closedby` only from 27.3, which was in beta on 8 December 2026. Check again when it ships.

### Detail added

The level and basis did not change unless listed above.

- Apple HIG: INT-14, INT-45, INT-52, INT-67, INT-87, INT-91, INT-100, INT-106, INT-109, INT-110, INT-114.
- Apple HIG, UI UX Pro Max: INT-94.
- Meng To: INT-03, INT-11, INT-69.
- fluid-functionalism: INT-54, INT-101.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| INT-13 | one or two prominent buttons per view | Apple HIG Buttons: "Keep the number of prominent buttons to one or two per view." |
| INT-14 | destructive style for actions people didn't deliberately choose | Apple HIG Alerts: "Use the destructive style to identify a button that performs a destructive action people didn't deliberately choose." |
| INT-15 | 24x24 AA floor, 44x44 AAA touch | WCAG 2.2 2.5.8 (AA) / 2.5.5 (AAA) |
| INT-43 | GOV.UK error summary at top, repeats each message next to each error; focus moves to it | GOV.UK Design System error-summary component (fetched this pass): "you must show both an error summary and an Error message component next to each answer that contains an error."; "Put the error summary at the top of the main container."; "You must: move keyboard focus to the error summary" |
| INT-09 | disabled controls: prefer an enabled control that explains | GOV.UK Button: "Disabled buttons have poor contrast and can confuse some users, so avoid them if possible." |
| INT-41 | HIG keeps Continue (and a sheet's Done) inactive until required data is present (disagreements note) | Apple HIG Entering data: "if you include a Next or Continue button after a set of text fields, make the button available only after people enter the data you require." HIG Sheets shows "an inactive Done button" on the first and middle steps of a multi-step sheet, in illustrations only |
| INT-51 | NN/g limits behind the indicator thresholds | NN/g Response Times: 0.1 s instant, 1 s flow of thought, 10 s attention; "percent-done progress indicators should be used for operations taking more than about 10 seconds". The 300ms show delay is consensus, not claimed from this article |
| INT-68 | arrows, Home, End required; Page Up/Down optional; Shift+Arrow outside APG | APG Slider: "Page Up (Optional)", "Page Down (Optional)"; no Shift+Arrow and no ten-step size anywhere in the pattern |
| INT-90 | GOV.UK treats select as a last resort | GOV.UK Select: "The select component should only be used as a last resort in public-facing services" |
| INT-111 | APG tooltip is work in progress; binding requirements from WCAG 1.4.13 | APG Tooltip: "This design pattern is work in progress; it does not yet have task force consensus." The rule cites WCAG 1.4.13 directly for the binding part |
| INT-112 | APG: a menu focuses its first item; disabled items stay focusable | APG Menu: "keyboard focus is placed on the first item"; "Disabled menu items are focusable but cannot be activated." |
| INT-120 | never preselect a radio option | GOV.UK Radios: "Do not pre-select radio options as this makes it more likely that users will: not realise they've missed a question; submit the wrong answer" |
| INT-109 | platform dialog-button order conventions | Apple HIG Alerts + Microsoft Learn dialogs-and-flyouts both confirmed live (200) this pass; the sentence-level ordering claims (Apple destructive-at-top, Windows primary-first) rest on the first pass, not re-fetched |

### Notes

- INT-98 keeps `must`. The Idempotency-Key draft it cites has expired, so it now also cites RFC 9110.

## Fact check, 22 December 2026

- **INT-03, INT-11**: credits to Meng To corrected.
- **INT-10, INT-16, INT-72**: the Apple pages behind the detail are now cited.
- **INT-23**: the limit on where a custom context menu may appear had no source and was removed.
- **INT-28**: chart scrubbing is `pan-y pinch-zoom`, so a pinch that starts on the chart still zooms.
- **INT-30**: same correction as MOT-53.
- **INT-101**: the source also listens on the document when nothing has focus.
- **INT-108**: `closedby` became Baseline on 14 December 2026.
- **INT-114**: Apple keeps shortcuts out of context menus, with no exception.

Added: INT-130, INT-132, INT-133, INT-134, INT-138, INT-145, INT-151, INT-154, INT-155, INT-157, INT-161.

## Second check, 22 December 2026

- **INT-28**: sliders, carousels and sheets now add `pinch-zoom` too, so a pinch still zooms. Tested in Chromium, not on a phone.
- **INT-30**: same correction as MOT-53. Vaul's velocity threshold is not always lower than Material's, so that comparison was removed.
- **INT-54**: the chat view in the source does follow a long reply once it outgrows the spacer.
- **INT-91**: Apple says to hide unavailable items in context menus, and does not say it for action sheets.
- **INT-100**: Apple asks for an even pace, not for a way to weight the steps.

References added: INT-23, INT-28, INT-94.

## Two-checker pass, 23 December 2026

- **INT-01**: "the most common gap in shipped UI" had no source.
- **INT-07**: a transform changes what is painted and not the layout size, so the rule now says layout size.
- **INT-25**: a gesture that is essential, such as a signature, is exempt under WCAG 2.5.1 and 2.5.7.
- **INT-29**: the exceptions for boundaries (INT-31) and a locked axis (INT-26) were missing.
- **INT-32**: the browser releases capture itself, and a reset on pointer count contradicted INT-27. "Only on real devices" had no source.
- **INT-42**: visibility: hidden leaves the button without a name, so it left the values.
- **INT-43**: the check failed the rule's own error summary. It now accepts the summary and holds only the inline messages still.
- **INT-58**: 140ms for the release was in no source.
- **INT-64**: after a click on another control, focus stays there.
- **INT-68**: APG does not mention typed entry and marks Page Up and Page Down as optional.
- **INT-71**: Apple's guidance backs the visible counterpart, so the basis is now `std`. "On the same frame" is not in it.
- **INT-75**: a ramp without an anchor does not always click, so the reason now says what the anchor does.
- **INT-89**: HTML allows several submit buttons in one form.
- **INT-111**: only self-closing content fails WCAG 1.4.13, and "never reaches touch users" was too strong.
- **INT-127**: a summary element has no aria-expanded, so the check also accepts open on details.

References added: INT-05, INT-18, INT-37, INT-39, INT-71, INT-78.

## Third check, 23 December 2026

- **INT-07**: a transparent outline at rest turns solid in forced colours, and an outline reserves no space, so it left the values.
- **INT-18**: WCAG's test accepts a maximum-scale of 2 or more, so the check only fails values below 2. It also looks for user-scalable=0.
- **INT-32**: lostpointercapture also follows a normal release, so the old wording cancelled ordinary taps.
- **INT-35**: "not reliably announced" was cut, as in A11-19.
- **INT-43**: no standard puts the message below the field, and GOV.UK puts it above the input. The rule now says next to it.

References added: INT-18, INT-32.

## Second round, 23 December 2026

- **INT-08**: "darker" is wrong on dark themes, and the part on neutral surfaces contradicted COL-71.
- **INT-13**: a page may have no main action, so "exactly one" became "at most one".
- **INT-19**: touch-action has no effect on an inline element, so the check leaves out links inside a sentence.
- **INT-22**: "half the screen" was nobody's number.
- **INT-34**: the shared frame, the medium impact for heavy actions and two reasons are not in Apple's guidelines.
- **INT-36**: an error below the input cannot replace a hint above it. The values now name both places and who uses them.
- **INT-40**: NN/g checks a new password while it is typed, and GOV.UK waits for the submit.
- **INT-41**: Apple makes the button available only once the required data is entered.
- **INT-47**: Baymard limits its finding to checkout and long account forms.
- **INT-51**: the delay now matches the rule. The limit after 10s has the same exception as MOT-133.
- **INT-82**: the 1px line came from one practitioner, not from Apple.
- **INT-83**: the handle on hover came from one practitioner, and touch has no hover.
- **INT-84**: Apple's own condition was missing.
- **INT-86**: Apple sets no maximum of three heights.
- **INT-90**: free text is often simpler than a list, and INT-118 asks for typed dates.
- **INT-92**: no source compares showing the password with typing it twice.
- **INT-93**: GOV.UK shows the count from the start and hides it only when few users reach the limit.
- **INT-96**: two vetted voices, so the basis is `practice`.
- **INT-112**: the check named a table that is not there.
- **INT-113**: checkbox and action columns have nothing to do with sorting.
- **INT-116**: WCAG also exempts user settings, and only the pointer query is limited to the primary pointer.
- **INT-119**: nobody says that people read the width before the label.
- **INT-121**: browsers do tell a repeated address apart, so the reason was false. The check now reads the markup.
- **INT-122**: NIST asks for 15 characters when the password is the only factor. No page says that a length limit blocks password managers.
- **INT-128**: the old reason was too wide. A test showed what showPopover() leaves out.

References added: INT-34, INT-36, INT-40, INT-41, INT-46, INT-51, INT-66, INT-116, INT-117, INT-118, INT-122, INT-126.

## Second round, third check, 23 December 2026

- **INT-13**: Apple limits buttons in a row on watchOS only, and as written a normal toolbar failed.
- **INT-46**: "looks broken" had no source. The reason is now Vercel's: people get no explanation.
- **INT-84**: a copied item does not return to its source, so the check covers a move only.
- **INT-117**: in a test the value changed on scroll only while the field had focus.
- **INT-126**: a native `select multiple` does not work this way. Only the single one does.

References added: INT-46.

## Second round, confirmation, 23 December 2026

- **INT-43**: WCAG 3.3.1 requires neither a summary nor a focus move. Both stay in WRI-106 and A11-67. The limit of three errors is one practitioner's default. The check now asks for a visible, linked message.
- **INT-51**: the check demanded a loader at 400ms and failed a product that waits 1 second. It now tests the first 300ms and the hold.

## Third round, 23 December 2026

- **INT-02**: a busy or pressed control must keep its focus ring for keyboard users.
- **INT-62**: flags derived from one status are fine, and a refetch keeps the old rows on screen (INT-53).
- **INT-74**: Chrome's cap on audio contexts ended with version 66.
- **INT-88**: a drag from the canvas to a link does not click the link; one that starts and ends on it does.
- **INT-95**: at load only empty required fields match `:invalid`.

References added: INT-02, INT-53, INT-62, INT-74, INT-88.

## Fourth round, 23 December 2026

- **INT-20**: Safari on iOS ignores `:active` without a touchstart listener. Read in MDN's data, not run on an iPhone.
- **INT-33**: in a run, pressing a textarea or a select still started the drag.
- **INT-65**: the vetted sources say 300ms; 350 stood in one unvetted file.
- **INT-103**: the check removed the toast that carries the Undo, which INT-50 and INT-57 ask for.

References added: INT-20.

## Fifth round, 23 December 2026

- **INT-15**: `getBoundingClientRect` leaves out pseudo-elements, so the check failed the rule's own sample. That sample also needed `position: relative`, and WCAG 2.5.8 has more exceptions than two.
- **INT-27**: a drag on document listeners also works, except over an iframe, and a pinch needs the second pointer.
- **INT-49**: Nielsen Norman Group asks for no feedback between 0.1 and 1 second, and a visible result is an answer (INT-103).
- **INT-61**: a finished list, or a view the person cannot fill, needs no action. It still needs a line.
- **INT-63**: a question mark needs Shift, so an exact match never fired it.
- **INT-115**: a video the person started from a clear label may play with sound.
- **INT-124**: the pattern marks these keys as optional.

References added: INT-27, INT-115.

## Fifth round, confirmation, 23 December 2026

- **INT-27**: the browser captures a touch by itself, so a drag without `setPointerCapture` passed on a touch screen. The check now asks for a mouse.
- **INT-115**: W3C's sentence is about sound, so it cannot lift the pause control.
