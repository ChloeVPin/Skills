# Verification log: ux

Checked 110 rules against Nielsen Norman Group (ten heuristics, five-user testing and sample sizes, card sorting, tree testing, progressive disclosure, information scent, response times, short-term memory, hamburger menus, icons, confirmation and modal dialogs, empty states, permission requests, heuristic evaluation), Laws of UX (Hick, Miller, Fitts, Jakob, Doherty, serial position, peak-end and the index of laws), Cowan 2001, MeasuringU on SUS, the ISO 9241-11:2018 definition as quoted by NIST, Baymard, the GOV.UK Service Manual and Design System, WCAG 2.2 (2.2.1, 2.4.5, 3.2.3, 3.2.4, 3.3.7), Apple HIG (tab bars, notifications, managing notifications, menus, alerts, buttons, offering help), Android Developers (Material 3 navigation), GDPR Recital 32, the FTC and Apple's account deletion requirement. Result: 122 rules (110 kept, 12 added). Basis at the time: research 42, practice 34, consensus 29, standard 16, opinion 1.

## (a) Corrections

| Rule | Was | Now | Source |
|---|---|---|---|
| UXF-11 | "Limit the options a user must weigh at one decision point to four"; values "4 or fewer fine; 5 to 7 strained; 8 or more overloaded (Cowan 2001)" | No fixed count: keep compared options few, highlight a recommended one, group or disclose the rest. Cowan's 4 chunks limit what users must remember, not what a menu shows; Hick-Hyman is a logarithmic rise for simple practised choices | https://www.nngroup.com/articles/short-term-memory-and-web-usability/ and https://lawsofux.com/millers-law/ and https://lawsofux.com/hicks-law/ |
| UXF-63 | "5 to 8 participants per segment"; "SUS: 68 average, above 80 good" | About 5 per user group (3 to 4 per group when groups differ); 85% figure tied to Nielsen's model with L = 31%; SUS 68 is the mean of about 500 studies and a 50th percentile, 80.3 is the top 10%; benchmarks need about 20 users | https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/ and https://www.nngroup.com/articles/how-many-test-users/ and https://measuringu.com/sus/ |
| UXF-64 | "first-click test: 20 to 50 participants, above 65% first-click success indicates good findability" | Removed as unsupported; added card sort sample of at least 15 per user group (0.90 correlation; 30 give 0.95) | https://www.nngroup.com/articles/card-sorting-how-many-users-to-test/ |
| UXF-67 | "9 of 10 said they would use it weekly; measured weekly use was 4%" read as a finding | Labelled as an illustration, not a study | no source exists |
| UXF-101 | "marketing never rises above passive" | "marketing never uses time-sensitive and needs explicit opt-in"; critical needs an entitlement | https://developer.apple.com/design/human-interface-guidelines/managing-notifications |
| UXF-54 | Level must | Level should (one credible voice, conversion practice) | none exists |
| UXF-109 | Level should, credible_voices 0 | Basis opinion, level consider; noted that GOV.UK advises against FAQs | https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/ |

Overstated cognitive-law claims, corrected by a note in "conflict", "values" or "unless" (rule text unchanged):

- UXF-02: the "four-item working memory limit" behind three visible actions is an analogy; no research sets the count.
- UXF-04: the five-second test proper is a recall test with participants; the blur check is a proxy.
- UXF-13: group sizes of 3 to 5 are convention; NN/g says long menus work when labels are clear. Exception added for lists scanned in a known order.
- UXF-19: serial position describes recall of a sequence and is a weak guide for visible menus; the position numbers are illustrative.
- UXF-25: bottom bar of 3 to 5 confirmed (Material; Apple suggests five or fewer). The desktop ceiling of 7 is convention; NN/g calls a 7-item menu cap a misreading of Miller.
- UXF-41: peak-end comes from a 1993 pain study; its use for interface flows is an extrapolation.
- UXF-57: Nielsen's 0 to 4 scale rates the severity of single problems; the per-heuristic score and bands out of 40 are a house convention.
- UXF-72: its conflict note referred to the old cap of four in UXF-11; updated.
- UXF-74: exception added for user-chosen customisation, which Apple HIG supports on iPad.
- UXF-98: Apple's in-app deletion requirement confirmed; "no more steps than sign-up" is a practitioner yardstick.
- New rule UXF-112 states the Doherty threshold accurately: 400 ms is a 1982 IBM productivity target, while the perceptual limits are 0.1 s, 1 s and 10 s.
- New rule UXF-121 gives the modern reading of Miller: 7 plus or minus 2 (and Cowan's 4) describe recall, so they justify chunking and never a cap on menu length.

Values confirmed and now cited: UXF-27 (hidden navigation: 27% against 48% of desktop tasks, at least 39% longer), UXF-39 (0.1 s, 1 s, 10 s), UXF-45 (Baymard: 23.48 form elements on average, 12 to 14 possible), UXF-47 (18% abandon over forced accounts), UXF-80 (one submenu level, about five items), UXF-88 (WCAG 2.2.1: 20 seconds, extend ten times), UXF-90 (GOV.UK one thing per page, "Not provided"), UXF-92 (tips: one or two sentences, three actions, once per 24 hours), UXF-96 (GDPR Recital 32), UXF-100, 102, 103 (Apple notifications), UXF-68 (385 responses is the standard formula result for a 5% margin at 95%).

Rules added (UXF-111 to UXF-122): ISO 9241-11 definition; response-time limits; Fitts's law; SUS scoring; five-user caveats; 3 to 5 evaluators for heuristic review; information scent; WCAG 3.3.7 Redundant Entry (A); WCAG 2.4.5 Multiple Ways (AA); Jakob's law on redesigns; chunking and the correct reading of Miller; GOV.UK user-need format.

## (b) Not verified

- Original papers (Hick 1952, Hyman 1953, Fitts 1954, Miller 1956, Doherty and Thadani 1982, Kahneman 1993) were not read; claims rest on Laws of UX and NN/g summaries. The Hick-Hyman and Fitts formulas are not on the Laws of UX pages; the Hick-Hyman formula in UXF-11 was already in the canon and matches the standard form.
- Cowan 2001: PubMed blocked the fetch; only the title and the Cambridge link were seen. "About 4 chunks" is the paper's well-known conclusion.
- ISO 9241-11 itself is paywalled; the definition comes from the NIST glossary, which quotes the 2018 edition.
- Tree testing sample size: the NN/g page gives no number, so none is stated.
- First-click testing (Bailey and Wolfson) could not be found in a primary source; the numbers were removed from UXF-64.
- Baymard research beyond the public cart-abandonment page is paywalled.
- UXF-104 to UXF-106 (AI features): no primary guideline was checked (Google PAIR and Microsoft HAX were not fetched); practice.
- UXF-85 and UXF-86 (retry rules, If-Match and 412): HTTP semantics were not checked against RFC 9110.
- UXF-76 (Back control in installed web apps), UXF-31 (three levels, breadcrumbs), UXF-49 (tour limits), UXF-56 (three plans), UXF-69 (A/B test settings): no primary source checked.
- The FTC click-to-cancel rule was not cited because its legal status changed after issue; UXF-98 rests on Apple's requirement and the FTC dark patterns report.
- GDPR Recital 32 was read on gdpr-info.eu, a reprint, not on EUR-Lex.

## (c) Weakest rules

- UXF-109 (FAQ of five to eight questions, answers open): no credible voice; GOV.UK advises against FAQs. Opinion.
- UXF-19 (serial position for menu order) and UXF-41 (peak-end for flow endings): real effects, loose application.
- UXF-25 and UXF-26 desktop counts (4 to 7, sidebar from 8): convention with a Miller pedigree that does not hold.
- UXF-13 (groups of three to five from ten items) and UXF-02 (one primary plus two secondary): numbers without research.
- UXF-57 (score bands out of 40) and UXF-58 (archetype walk-throughs): useful review habits, invented scales.
- UXF-04 (8px blur, five seconds): a proxy with arbitrary constants.
- UXF-56 (three plans), UXF-49 (five tour steps, three concepts), UXF-53 (two reminders): house numbers.
- UXF-104 to UXF-106: sound but unsourced.

## Second pass, 8 December 2026

11 `std` rules whose own text names no standard were read sentence by sentence against their references: 7 supported, 4 partly supported, none unsupported. The `must` rules only partly supported are UXF-74, UXF-96. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **UXF-96**: cited to the law itself in place of a consultancy's copy of the GDPR.

### Checks added

UXF-116, UXF-120, UXF-122.

### Detail added

The level and basis did not change unless listed above.

- Apple HIG: UXF-12, UXF-35, UXF-72, UXF-73, UXF-75, UXF-81, UXF-91, UXF-98, UXF-99, UXF-100, UXF-104, UXF-105, UXF-106.
- Apple HIG, fluid-functionalism: UXF-31.
- Meng To: UXF-109.
- fluid-functionalism: UXF-78.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| UXF-25 | mobile bottom bar 3 to 5; Apple suggests five or fewer tabs (disagreements note) | Android "Layouts and navigation patterns" (the cited reference): "The navigation bar can hold three to five navigation destinations across the same hierarchy level."; Apple HIG Tab bars: "aim for a default list of five or fewer" (in the customisable-tab-bar paragraph). The desktop 7 stays convention, as the rule says |
| UXF-63 | about 5 participants per user group; 3 to 4 per group when groups overlap | NN/g How Many Test Users (the rule's second reference): "you'll need close to 5 users per group. Typically, you can get away with 3–4 users per group because the user experience will overlap somewhat between the two groups." |
| UXF-98 | account deletion inside the product, easy to find, completion time stated | Apple Developer 5.1.1(v): "Apps ... that support account creation must also let people initiate deletion of their account within the app."; "Make the account deletion option easy to find in your app."; "If your process ... takes a reasonable amount of time ... Inform the person how long it will take"; "apps that make it unnecessarily difficult ... will not pass review." The "no more steps than sign-up" test stays a practitioner yardstick (already recorded in disagreements.md) |
| UXF-98 (second ref) | FTC dark patterns report | This pass read only the press release. The [staff report](https://www.ftc.gov/system/files/ftc_gov/pdf/P214800%20Dark%20Patterns%20Report%209.14.2022%20-%20FINAL.pdf), pages 14 and 15, is cited since 22 December 2026 |
| UXF-101 | marketing barred from Time Sensitive only | Apple HIG Managing notifications: "Never use the Time Sensitive interruption level to send a marketing notification." |
| UXF-107 | real materials only for logos, testimonials, stats, screenshots | FTC final rule (14 Aug 2024, 16 CFR Part 465): "announced a final rule ... prohibiting their sale or purchase and allow the agency to seek civil penalties against knowing violators." |
| UXF-116 | 3-5 evaluators, 1-2 hours each, independent | NN/g Heuristic Evaluations: "Ideally, three to five people should independently evaluate the same interface."; "We recommend reserving about 1–2 hours."; corroborated by Nielsen 1994: "My recommendation is normally to use three to five evaluators" |
| UXF-120 | Jakob's law wording | NN/g End of Web Design: "Users spend most of their time on other sites. This means that users prefer your site to work the same way as all the other sites they already know." (note: https://www.nngroup.com/articles/jakobs-law/ 404s; the wording lives on end-of-web-design and related pages) |
| UXF-122 | user needs as "I need/want/expect to … so that …" | GOV.UK Service Manual: "User needs are usually written in the format: I need/want/expect to… [what does the user want to do?] So that… [why does the user want to do this?]" |

## Fact check, 22 December 2026

- **UXF-35, UXF-104**: the Apple pages behind the detail are now cited.

Added: UXF-125, UXF-133, UXF-140, UXF-144, UXF-145, UXF-147, UXF-148.

## Second check, 22 December 2026

- **UXF-12**: the definition of a disclosure button was wrong, and the check counted the wrong control.
- **UXF-31**: the example of an accessible name was misquoted.
- **UXF-73**: a condition credited to Apple is not on its page.
- **UXF-75, UXF-106**: the checks failed cases the rules allow.
- **UXF-91**: Apple's line on resuming video is about playback the person has just started, not about a relaunch.
- **UXF-94, UXF-95, UXF-97, UXF-98**: the FTC's staff report is cited in place of the press release. UXF-94 cites GDPR Art. 7(3) for withdrawing consent.

## Two-checker pass, 23 December 2026

- **UXF-06**: neither source asks for the first viewport, and a ban on scrolling fails every long form.
- **UXF-16**: the reason now follows NN/g: a broken habit makes people learn something new.
- **UXF-22**: only one practitioner was found, but NN/g's studies carry the rule, so the basis is now `research`.
- **UXF-29**: aria-current="true" may mark the section when the page has no link of its own, and the check skips routes that no navigation lists.
- **UXF-30**: separate components for navigation levels are in no source.
- **UXF-37**: the check forced four conditions and expected five renders. The partial one was missing.
- **UXF-48**: a step the product cannot run without may stay required.
- **UXF-51**: creating the first item fits first use only, and a cleared list may go without an action.
- **UXF-74**: Apple keeps tab badges for critical information and asks for one word "whenever possible".
- **UXF-88**: keeping input after a new sign-in is WCAG 2.2.5, Level AAA, and the values now say so.
- **UXF-101**: Apple bans marketing from Time Sensitive and does not ask for passive. The check now also catches a message that is not about now or the next hour.

References added: UXF-22, UXF-24, UXF-29, UXF-30, UXF-39, UXF-48, UXF-88.

## Third check, 23 December 2026

- **UXF-30**: WCAG covers navigation that is repeated across pages, so the check compares only that.
- **UXF-88**: WCAG also exempts real-time events and essential limits from the extension.

## Second round, 23 December 2026

- **UXF-11**: the formula had no source we opened. The review argues its point and does not prove it.
- **UXF-15**: WCAG 3.3.7 now starts its own sentence.
- **UXF-18**: the effect is about memory, not about noticing.
- **UXF-27**: people did not see the menu icon, which is not the same as forgetting it.
- **UXF-28**: NN/g says not to rely on hover to show labels, so tooltips no longer pass.
- **UXF-38**: many items can be archived and restored, so their number is no reason to confirm. NN/g speaks of serious consequences.
- **UXF-39**: the limit after 10s has the same exception as MOT-133.
- **UXF-40**: the reason now says what the source says. GOV.UK tells services to test without an indicator first.
- **UXF-41**: a silent redirect can spoil only the ending.
- **UXF-44**: "costs nothing" and "costs time" had no source. NN/g's own reason replaces them.
- **UXF-45**: "remove every optional field" contradicted INT-47 and the rule's own check.
- **UXF-47**: Baymard's figure now starts its own sentence.
- **UXF-92**: 24 hours is Apple's example, not a limit.
- **UXF-102**: Apple's sentence is about the app icon.
- **UXF-112**: the copy of the 1982 paper that both checkers read does not give 400 ms as a limit. The limit after 10 s has the same exception as MOT-133.

References added: UXF-11, UXF-15, UXF-18, UXF-40, UXF-41, UXF-47, UXF-92, UXF-111, UXF-112.

## Second round, third check, 23 December 2026

- **UXF-11**: "count" gave no pass or fail.
- **UXF-13**: repeated the 3 to 5 phases that UXF-40 lost.
- **UXF-26**: repeated the 1024px that UXF-27 lost.
- **UXF-27**: the study compares phones with desktops and names no width.
- **UXF-38**: Apple drops the alert only when people can undo the action. As written the rule dropped it for deleting an account too.
- **UXF-40**: one practitioner gives 3 to 5 phases, and the same file says structure matters more than the number.
- **UXF-63**: repeated the 20 users that PRO-137 lost.
- **UXF-74**: Apple lets the bar minimise on scroll, as LAY-109 now says.
- **UXF-115**: repeated the 20 users that PRO-137 lost.

References added: UXF-115.

## Second round, confirmation, 23 December 2026

- **UXF-63**: MeasuringU says that a SUS score from few users is imprecise, not that it needs a quantitative study. The site refuses scripts, so the Internet Archive's copy was read.

References added: UXF-74.

## Third round, 23 December 2026

- **UXF-02**: no source says how many actions people need.
- **UXF-13**: nothing shows that a long flat list never allows scanning.
- **UXF-25**: the real reason is room for touch targets, not one glance.
- **UXF-42**: two voices, so the basis is `practice`.
- **UXF-43**: nobody measured how often lost input is typed again.
- **UXF-53**: one voice, so the basis is `practice`. The study shows a tendency to resume, and none of the conditions.
- **UXF-55**: the check failed good pages whose image runs past the fold.
- **UXF-56**: "3 to 6 inclusions" and "the hardest part of the choice" had no source.
- **UXF-57**: "between 20 and 32" had no data behind it.
- **UXF-63**: Nielsen Norman Group asks for 3 to 4 people only with two groups, and 3 each with more.
- **UXF-64**: after a wrong first click 46% still succeed, which is no "usually". Tree tests replace the closed sort.
- **UXF-65**: people do not recall the past accurately, though asking for one occasion helps.
- **UXF-70**: one voice, so the basis is `practice`.
- **UXF-76**: the entry screen needs no Back control.
- **UXF-77**: an entry point can arrive in these states; how often is unknown.
- **UXF-79**: browsers often hold the scroll position by themselves.
- **UXF-85**: a request may also be repeated after a 408.
- **UXF-93**: Joe Bell names a second trigger, a meaningful interaction.
- **UXF-110**: nobody ranked the failures of local sites.

References added: UXF-02, UXF-13, UXF-25, UXF-49, UXF-53, UXF-55, UXF-56, UXF-57, UXF-63, UXF-64, UXF-65, UXF-70, UXF-76, UXF-79, UXF-85, UXF-93.

## Third round, confirmation, 23 December 2026

- **UXF-56**: Meng To's pricing page gives "3–6 max" for the included items, so 3 to 6 inclusions are back.

## Fifth round, 23 December 2026

- **UXF-01**: a screen that asks for no action needs no primary button, and Apple allows two.
- **UXF-46**: no study shows that new users stay.
- **UXF-82**: a full stop was missing.
- **UXF-95**: the timeline and the paywall advice are one practitioner's. Apple asks for the length of the trial and the price after it.

References added: UXF-33, UXF-95.
