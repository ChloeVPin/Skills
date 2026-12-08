# Verification log: ux

Checked 110 rules against Nielsen Norman Group (ten heuristics, five-user testing and sample sizes, card sorting, tree testing, progressive disclosure, information scent, response times, short-term memory, hamburger menus, icons, confirmation and modal dialogs, empty states, permission requests, heuristic evaluation), Laws of UX (Hick, Miller, Fitts, Jakob, Doherty, serial position, peak-end and the index of laws), Cowan 2001, MeasuringU on SUS, the ISO 9241-11:2018 definition as quoted by NIST, Baymard, the GOV.UK Service Manual and Design System, WCAG 2.2 (2.2.1, 2.4.5, 3.2.3, 3.2.4, 3.3.7), Apple HIG (tab bars, notifications, managing notifications, menus, alerts, buttons, offering help), Android Developers (Material 3 navigation), GDPR Recital 32, the FTC and Apple's account deletion requirement. Result: 122 rules (110 kept, 12 added). Basis: research 42, practice 34, consensus 29, standard 16, opinion 1. The script is scripts/verify_ux.py; it rebuilds from canon_v2/ux.json.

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
