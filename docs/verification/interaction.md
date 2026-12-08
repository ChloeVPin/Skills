# Verification log: interaction

Checked 115 rules against WCAG 2.2 Understanding documents, WAI-ARIA APG patterns, MDN, Apple HIG, Microsoft Windows dialog guidance, GOV.UK Design System, Nielsen Norman Group, Baymard, web.dev, Android Accessibility Help and the IETF Idempotency-Key draft. Result: 129 rules (115 kept, 14 added). Basis: consensus 45, standard 43, research 21, practice 18, opinion 2. The script that applies every change is scripts/verify_interaction.py; it rebuilds from canon_v2/interaction.json and validates on each run.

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
| INT-30 | "0.11 px/ms (about 500 px/s)" | 0.11 px/ms is 110 px/s; 500 px/s is a separate threshold from another source | arithmetic; source rows in bytopic/interaction.jsonl |
| INT-44 | No exception | Unless: the password after a failed sign-in, which GOV.UK says to clear | https://design-system.service.gov.uk/patterns/passwords/ |
| INT-02 | Level should | Level consider, basis opinion (0 credible voices, no primary source for a state precedence) | backing_interaction.json |
| INT-104 | Level must | Level consider, basis opinion (0 credible voices, no primary source) | backing_interaction.json |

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

WCAG 3.3.7, 3.3.8, 2.5.4 and 3.3.4 were not added here because accessibility.json already holds them as A11-55, A11-54, A11-108 and A11-111.
