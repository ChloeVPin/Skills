# Verification log: accessibility

Checked 96 rules against WCAG 2.2 (spec and Understanding documents), WAI-ARIA APG, W3C WAI tutorials, MDN, Apple HIG, Android accessibility documentation, GOV.UK Design System, WebAIM and published research. Result: 111 rules (96 kept, 15 added). Basis at the time: standard 80, practice 15, consensus 12, research 3, opinion 1.

Every success criterion number in the file now carries its conformance level (A, AA or AAA). All levels that were already stated were correct.

## (a) Corrections

| Rule | Was | Now | Source |
|---|---|---|---|
| A11-05 | Level must; cited WCAG 1.3.1 and 2.4.6 as requiring one h1 and no skipped levels | Level should; values state that 1.3.1 (A) requires real heading elements, while one h1 and unskipped levels are W3C WAI advice | https://www.w3.org/WAI/tutorials/page-structure/headings/ |
| A11-06 | Worded as if 2.4.1 required a skip link | 2.4.1 (A) requires a bypass mechanism; skip link (G1) is one sufficient technique beside landmarks and headings. Level must kept | https://www.w3.org/WAI/WCAG22/Understanding/bypass-blocks.html |
| A11-15 | aria-current takes "page" or "step" | page, step, location, date, time or true | https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-current |
| A11-24 | 1.4.2 cited for "never autoplay sound" with no threshold | Added the 3-second threshold and marked the outright ban as our stricter rule | https://www.w3.org/TR/WCAG22/#audio-control |
| A11-32 | "The browser default ring counts as 1px" | An unmodified browser default ring is exempt from 1.4.11 and 2.4.13 but must stay visible; 2.4.13 labelled AAA | https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html and https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html |
| A11-39 | "bold meaning weight 700 or more" presented as WCAG; 18.66px | WCAG gives bold no numeric weight (700 is our reading); 14pt = 18.67 CSS px, which WCAG rounds to about 18.5 | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| A11-44 | Hover and focus cue presented as part of technique G183 | G183 as now published asks only for 3:1 against surrounding text; the cue is kept as our default | https://www.w3.org/WAI/WCAG22/Techniques/general/G183 |
| A11-45 | "Backgrounds and box-shadows are dropped" | Colours are replaced with system colours, box-shadow and text-shadow are forced to none, gradient backgrounds are removed (url images stay) | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors |
| A11-49 | Why: "A fingertip covers about 44px"; "Material 48dp" | Why cites Apple 44pt and Android 48dp, about 9mm; values add 8dp between targets | https://support.google.com/accessibility/android/answer/7101858?hl=en |
| A11-53 | Worded as if 1.4.4 required rem or em | 1.4.4 (AA) requires 200% resize; browser zoom can meet it and relative units are a sufficient technique. Level must kept on usability grounds | https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html |
| A11-56 | "same relative position" | "same order relative to other content"; criterion does not require offering help | https://www.w3.org/WAI/WCAG22/Understanding/consistent-help.html |
| A11-57 | "WCAG 2.3.3" with no level on a must rule | Marked Level AAA; must kept on consensus of 12 sources plus Apple HIG, and the note says so | https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html |
| A11-61 | 5-second threshold applied to auto-updating content | Threshold covers moving, blinking, scrolling only; auto-updating content has no 5-second allowance. Loading exception narrowed | https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html |
| A11-62 | "near 0.2 Hz", "about one cycle per 5 seconds is the worst band" | 0.2 to 0.4 Hz, one cycle every 2.5 to 5 seconds | https://repository.lboro.ac.uk/articles/journal_contribution/Frequency_characteristics_of_visually_induced_motion_sickness/9346865 |
| A11-68 | Minimum Windows pairing NVDA with Firefox | Pairings by survey share: JAWS with Chrome 24.7%, NVDA with Chrome 21.3%, NVDA with Firefox 10.0%, VoiceOver with Safari 7.0% | https://webaim.org/projects/screenreadersurvey10/ |
| A11-69 | "Scanners find roughly 30 to 40 percent of issues" | Best tool about 40 percent, worst 17 percent, of 143 known barriers | https://accessibility.blog.gov.uk/2017/02/24/what-we-found-when-we-tested-tools-on-the-worlds-least-accessible-webpage/ |
| A11-74 | until-found fails with display: none | Fails with display: none, contents or inline | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden |

Smaller clarifications with no change of position (not counted as corrections): A11-31 (2.4.13 wording: area equal to a 2 CSS px perimeter), A11-33 (2.4.11 means "not entirely hidden"), A11-41 (border needs 3:1 only where it identifies the control; inactive and default controls exempt), A11-43 (1 in 12 applies to men of Northern European descent, per MedlinePlus), A11-46 (prefers-reduced-transparency has limited availability), A11-48 (all exceptions listed), A11-52 (256 CSS px height case added), A11-54 (object recognition passes AA, fails 3.3.9 AAA), A11-55 (security and no-longer-valid exceptions), A11-85 (10x and 20-second figures added).

Confirmed exact with no change: 1.4.3 4.5:1 and 3:1; 1.4.6 7:1 and 4.5:1; no rounding of ratios; placeholder text held to 1.4.3; 1.4.11 3:1; 2.5.8 24 by 24 CSS px and the 20px plus 4px spacing example; 2.5.5 44 by 44; Apple control size table for all platforms and the 12pt and 24pt padding figures; Apple 200% and 140% text enlargement; 1.4.12 spacing values; 2.3.1 three flashes; 1.4.10 320 CSS px; the nine criteria added in WCAG 2.2 with their levels, and the removal of 4.1.1; APG tab activation, dialog focus and landmark labelling; role="status" polite and atomic; live regions present and empty before update; outline radius support (Chrome 94, Firefox 88, Safari 16.4).

## (b) Rules not verified by fetch

- A11-10, A11-75, A11-90: logical properties, translate="no" and the semantics of kbd, samp, data and output. Behaviour is known from the HTML and CSS specs but no page was fetched in this pass, so basis is practice with no refs. The claim in A11-90 that output is a polite live region was not confirmed on the MDN pages fetched.
- A11-11: Apple HIG confirms logos, checkmarks and clocks stay unflipped. Media controls are not mentioned there; Material's bidirectionality page was not reachable.
- A11-46: the Bold Text, Button Shapes and Smart Invert guidance no longer appears on the HIG Accessibility page (reorganised March 2025). The 0.15 OKLCH L figure is a practitioner value.
- A11-47: APCA thresholds (Lc 75 to 90, 36px and 24px bold large text) come from practitioners and the APCA author; APCA is not part of WCAG 2.2. HIG only names APCA as a popular measure.
- A11-49: Material Design 3 pages render with script and could not be read; the 48dp and 8dp figures were confirmed on Google's Android Accessibility Help instead.
- A11-51: the iOS 16px input zoom behaviour and touch-action advice were not checked.
- A11-78: scrollable region focus (axe rule, browser behaviour) not fetched; the 2.1.1 basis is direct.
- A11-93, A11-88: Compose semantics confirmed on Android Developers; the SwiftUI and UIKit specifics were not fetched.
- A11-60: View Transitions and GSAP idioms not checked against their documentation.
- A11-34: accessibilityViewIsModal and the scrub gesture not checked.
- developer.apple.com and w3.org were readable only through WebFetch summaries; quoted thresholds were cross-checked against the spec text returned.

## (c) Weakest rules

- A11-96 (opinion, consider): a fixed order for fixing findings is one author's triage habit.
- A11-47 (practice, consider): APCA as a second reading has no standing in conformance and its thresholds are still in flux.
- A11-62 (research, should): rests on one lab study of simulated fore-and-aft motion; the link to interface backgrounds is an extrapolation.
- A11-57 (must on a Level AAA criterion): the strongest gap between the stated AA floor and the level given. Defensible on consensus and Apple HIG, but an auditor would not fail AA for it.
- A11-53 (must): px font sizes do not fail WCAG 1.4.4 when browser zoom works; the must rests on respecting the default font-size setting.
- A11-05 (now should): one h1 per page is convention, not in WCAG or the WAI tutorial.
- A11-81 and A11-25 (practice): role="slider" with aria-roledescription on charts, and aria-label over split text, behave unevenly across screen readers.
- A11-84 (consensus): new-tab warnings rest on advisory technique G201 only.
- A11-70: the 32px default font test is one practitioner's proxy for text-only zoom.
- A11-95: "five swipes where a sighted user needs one is a defect" has no published threshold behind it.

## Rules added (A11-97 to A11-111), all basis standard

97 data table headers (1.3.1 A); 98 fieldset and legend (1.3.1 A, 3.3.2 A); 99 consistent navigation and identification (3.2.3 AA, 3.2.4 AA); 100 multiple ways (2.4.5 AA); 101 images of text (1.4.5 AA); 102 audio description and live captions (1.2.5 AA, 1.2.4 AA); 103 sensory characteristics (1.3.3 A); 104 character key shortcuts (2.1.4 A); 105 on focus and on input (3.2.1 A, 3.2.2 A); 106 orientation (1.3.4 AA); 107 pointer cancellation (2.5.2 A); 108 motion actuation (2.5.4 A); 109 input purpose (1.3.5 AA); 110 error suggestion (3.3.3 AA); 111 error prevention (3.3.4 AA).

## Second pass, 8 December 2026

6 `std` rules whose own text names no standard were read sentence by sentence against their references: 1 supported, 5 partly supported, none unsupported. The `must` rules only partly supported are A11-58, A11-93. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **A11-85**: controls that fade during playback are allowed when pointer movement, a tap, a key press or focus brings them back (Apple HIG, Pointing devices).

### Checks added

A11-96.

### Detail added

The level and basis did not change unless listed above.

- Apple HIG: A11-15, A11-20.
- Apple HIG, Hallmark: A11-31.
- Apple HIG, Meng To: A11-81.
- Meng To: A11-25, A11-35, A11-42, A11-45, A11-63, A11-64, A11-89, A11-94.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| A11-29 | tabs activate on focus only when panels show without latency (disagreements note) | APG Tabs: "It is recommended that tabs activate automatically when they receive focus as long as their associated tab panels are displayed without noticeable latency." Both automatic and manual activation are defined |
| A11-38 | 1.4.3 (AA) 4.5:1 / 3:1 large; 1.4.6 (AAA) 7:1 / 4.5:1 | WCAG 2.2 https://www.w3.org/TR/WCAG22/#contrast-minimum |
| A11-39 | large scale = 18pt (24px) or 14pt bold (18.66px, ~18.5 per Understanding) | WCAG 2.2 dfn + Understanding 1.4.3 |
| A11-41 | 1.4.11 (AA) 3:1; inactive components and unmodified user-agent appearance exempt | WCAG 2.2 https://www.w3.org/TR/WCAG22/#non-text-contrast |
| A11-31/32/33 | 2.4.11 (AA) not entirely hidden; 2.4.12 (AAA) no part hidden; 2.4.13 (AAA) 2px-perimeter area and 3:1 state change | WCAG 2.2 |
| A11-45 | forced-colors: box-shadow/text-shadow forced to 'none'; non-url background-image forced to 'none' | MDN https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors |
| A11-46 | prefers-reduced-transparency "Limited availability" (Safari unsupported); prefers-contrast broadly available (Chrome 96, Firefox 101, Safari 14.1) | MDN + BCD |
| A11-48/49 | 2.5.8 (AA) 24x24 CSS px with the 24px-circle spacing exception; 2.5.5 (AAA) 44x44 | WCAG 2.2 |
| A11-52/53 | 1.4.10 (AA) 320 CSS px width / 256 px height; 320px = 1280px at 400% zoom (Note 1); 1.4.4 (AA) 200% resize | WCAG 2.2 |
| A11-54 | 3.3.8 (AA) object-recognition and personal-content exceptions; 3.3.9 (AAA) omits both | WCAG 2.2 |
| A11-56 | 3.2.6 (A) consistent help order; four mechanism names match | WCAG 2.2 |
| A11-57 | 2.3.3 is Level AAA | WCAG 2.2 |
| A11-61 | 2.2.2 (A): automatic, >5 seconds, parallel with other content; essential-motion exemption | WCAG 2.2 |
| A11-63/64 | role=status implicit aria-live=polite, aria-atomic=true; role=alert assertive/atomic; alerts do not move focus; screen readers do not announce pre-load alerts | WAI-ARIA 1.2 https://www.w3.org/TR/wai-aria-1.2/ + APG Alert pattern |
| A11-01/02/03 | native-element position consistent with APG; note: the APG's explicit "strongly encouraged to use a native host language" sentence exists for links, not buttons; the rule cites WCAG 4.1.2/2.1.1 here, not the APG | APG button/link patterns |

## Fact check, 22 December 2026

- **A11-31**: Hallmark's four themes drop the outline on their text fields only.
- **A11-85**: the exception for controls that fade is Apple's (Going full screen), and essential controls stay visible.

Added: A11-112, A11-113, A11-115, A11-118.

## Second check, 22 December 2026

- **A11-42**: a claim about every contrast tool had no source and was removed.

References added: A11-15.

## Two-checker pass, 23 December 2026

- **A11-01**: the check failed custom widgets that A11-03 allows.
- **A11-02**: "appearance is free" is the opposite of what the APG says. "Screen readers announce where each control leads" had no source.
- **A11-03**: only modal dialogs need focus containment. Outside click and scroll lock are not in the APG. datalist was cut because of a screen reader fault MDN names.
- **A11-06**: technique ARIA11 contradicts "only the link serves sighted keyboard users".
- **A11-13**: the old selector missed an element that carries aria-hidden itself. The ACT rule behind it maps to 4.1.2 only.
- **A11-17**: both engines tested read the text inside an unnamed svg, so it is not always skipped.
- **A11-19**: "often not announced" rested on a page that dates itself.
- **A11-22**: both engines tested expose svg text, so only canvas hides everything. The label goes on a figure element, since a plain div cannot be named.
- **A11-24**: captions in the picture also pass, and a labelled media alternative needs no captions.
- **A11-26**: input that depends on the path of the movement is exempt from the keyboard rule, though not from the focus trap ban.
- **A11-27**: hover is unreliable on touch screens, which is not the same as absent.
- **A11-28**: the old pattern caught two of five ways to write a positive tabindex. The new one catches all five.
- **A11-32**: an outer ring need not contrast with the control. currentColor as a safe default was cut, because it gives a white ring on a white page for a button with white text.
- **A11-34**: "after the frame paints" and the scroll lock were unproven. In a native dialog Tab may leave for the browser, so the check only asks that it never reaches the page behind.
- **A11-38**: WCAG's own exceptions were missing, and "unreadable" was too strong.
- **A11-43**: forced colours mode replaces colours with the user's palette, so colour is not absent there.
- **A11-48**: circles that touch pass, so the values say overlap.
- **A11-50**: essential gestures are exempt, and "all switch users" had no source.
- **A11-51**: the old pattern missed maximum-scale=5. "Their only way to read small text" was false.
- **A11-57**: motion that is essential or follows the user's gesture is exempt, and "triggers" became "can trigger".
- **A11-60**: a media query does reach view transitions when it names their pseudo-elements. The check now accepts one global setting per library.
- **A11-61**: "stop loops off screen" is MOT-71's advice. The reason now follows WCAG 2.2.2.
- **A11-76**: Apple has a setting that dims flashing lights, so "no user setting protects against it" was false. A flash is a pair of changes.
- **A11-78**: the check now asks for the tabindex, role and name that the rule asks for, and the example without them is gone.
- **A11-97**: WAI asks for scope only when a table has both row and column headers, and does not require a caption in every case.
- **A11-98**: role="radiogroup" is the ARIA pattern for radio buttons, so the check accepts it.
- **A11-99**: WCAG 3.2.4 asks for consistent names and says they need not be identical.
- **A11-100**: "cannot spell a search term" had no source.
- **A11-101**: WCAG's exception for pictures with other significant content was missing.
- **A11-102**: neither criterion has the media alternative exception. No description is needed when the soundtrack already says it all. Browsers do not support the descriptions track.
- **A11-104**: only some speech software turns speech into key presses.
- **A11-105**: the exception exists for a changed value and never for focus alone.

References added: A11-02, A11-03, A11-06, A11-07, A11-08, A11-09, A11-12, A11-13, A11-17, A11-19, A11-22, A11-23, A11-24, A11-26, A11-27, A11-28, A11-30, A11-32, A11-33, A11-34, A11-36, A11-38, A11-40, A11-43, A11-50, A11-51, A11-53, A11-60, A11-61, A11-66, A11-78, A11-92, A11-93, A11-97, A11-98, A11-99, A11-100, A11-101, A11-102.

## Third check, 23 December 2026

- **A11-01**: HTML allows an a without href as a placeholder for a link.
- **A11-02**: submitting a search form changes the URL, yet its control is a button. The rule now asks what the control is for.
- **A11-06**: a working skip link may leave the focus on the page body, so the check looks at where the next Tab lands.
- **A11-08**: WCAG's exception for names, technical terms and borrowed words was missing.
- **A11-17**: an interactive chart cannot take role="img", so the check leaves it out.
- **A11-28**: a click can focus an element with tabindex="-1" too.
- **A11-32**: 2.4.13 exempts a browser default ring only while its background colour is unmodified too.
- **A11-36**: two limits in WCAG 1.4.13 were missing: input errors, and information that is no longer valid.
- **A11-53**: viewport units are relative too and do not follow the user's font size, so the values name rem and em.
- **A11-60**: the GSAP example never ran for people without the reduced-motion preference. It now covers both cases.
- **A11-93**: contentDescription = null suits any decoration, and the iPhone rotor moves through headings and does not list them.
- **A11-101**: images of text do scale, only worse.
- **A11-104**: a shortcut that works only while its component has focus passes WCAG, so the check accepts it.

References added: A11-01, A11-93, A11-101.

## Second round, 23 December 2026

- **A11-05**: role="heading" with aria-level marks a heading too.
- **A11-14**: role="list" restores what some browsers drop when the markers are removed.
- **A11-29**: menubars and toolbars may start on the first item, and one Tab stop per item is not "dozens".
- **A11-44**: the check now asks for the cue on hover and focus, as the rule does.
- **A11-62**: no source ties brightness jumps to dizziness, and easing a theme switch contradicted MOT-79. The study shows a risk, not a certain effect.
- **A11-67**: an inline message is a sign that something failed, so the old words were false.
- **A11-68**: survey 11 replaces survey 10. A scan does find a missing name, so "fully" was added.
- **A11-87**: "S" named "Small" breaks A11-18 for voice control.
- **A11-88**: Tab skips static text, so only swiping counts.

References added: A11-05, A11-11, A11-14, A11-29, A11-46, A11-62, A11-67, A11-68, A11-70, A11-74, A11-88.

## Second round, third check, 23 December 2026

- **A11-11**: `[dir="rtl"]` also flipped an icon inside a left-to-right block. `:dir(rtl)` did not, in the same test.
- **A11-26**: the APG marks Home and End as optional, as in A11-29.
- **A11-29**: the APG accepts aria-activedescendant as well. Tab never moves into a menu, and Home and End are optional for tabs and toolbars.
- **A11-44**: F73 asks whether design and context show the link. It does not name lists and cards.
- **A11-70**: a 32px default does not enlarge text set in px, so it finds such text and does not replace a zoom test.
- **A11-87**: the check failed good names such as "Copy link" on a button.
- **A11-88**: the source speaks of a lot of interaction, not of multiplied effort.

References added: A11-46.

## Second round, confirmation, 23 December 2026

- **A11-67**: GOV.UK moves focus to the summary even for one error, and "on long forms" was in neither source.

## Third round, 23 December 2026

- **A11-04**: an `aside` inside an article or section is no landmark, and a label would turn it into one.
- **A11-21**: text in a box of zero size stays in Chromium's accessibility tree.
- **A11-47**: that APCA predicts readability better is its author's claim, and no independent study was opened.
- **A11-80**: in a run, Tab went on to the next button, not back to the start.
- **A11-82**: a live region has to be there, and empty, before the message arrives (ARIA22).
- **A11-86**: the rule left out the three cases where other rules move focus.
- **A11-90**: only `output` is proven to have a role that a span lacks; `dl` is not settled.
- **A11-91**: no page says when people change these settings, only that they can change while the page is open.
- **A11-95**: 3 to 1 had no source.

References added: A11-10, A11-37, A11-47, A11-65, A11-75, A11-80, A11-82, A11-86, A11-90, A11-91.

## Third round, confirmation, 23 December 2026

- **A11-86**: focus also moves when a menu, popover or dialog closes, as INT-64 requires.

## Fourth round, 23 December 2026

- **A11-71**: skipped headings and positive tabindex break no criterion, so the check failed good tickets.
- **A11-84**: the example hid the notice from people who can see the screen, and W3C's test (G201) asks for a visible one.

## Fifth round, 23 December 2026

- **A11-49**: without `position: relative` on the button, the sample stretched the hit area over the whole page.
- **A11-79**: other editors leave with another key, and WCAG 2.1.2 names none.
- **A11-107**: undo counts only where the action completes on the up-event. A menu may open on press, which is the owner's decision.

## Owner's decision, 23 December 2026

- **A11-107**: a menu or select may open on press. W3C has not settled it, so the rule calls it our reading. INT-76 and A11-107 now agree.

## Fifth round, confirmation, 23 December 2026

- **A11-24**: INT-115 allows sound the person started with a labelled button, and this check failed it. The exception covers autoplay only, so a podcast behind such a button still needs its transcript.
- **A11-48**: `getBoundingClientRect` leaves out pseudo-elements. The check failed a 16px icon extended to 24px and passed a 24px target half covered by its neighbour.
- **A11-52**: `overflow-x: hidden` on both `html` and `body` made the check pass a broken page, as in LAY-41.

## Sixth round, 23 December 2026

- **A11-04**: HTML allows a second `main` that is hidden, and the check failed it. It passed two navs with one name and different links.

References added: A11-04.
