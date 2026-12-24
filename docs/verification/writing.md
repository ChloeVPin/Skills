# Verification log: writing

Checked 101 rules against WCAG 2.2 Understanding documents (1.3.3, 2.4.4, 2.4.6, 2.5.3, 3.1.5, 3.2.4, 3.3.1, 3.3.2, 3.3.3), Apple HIG (Writing, Alerts, Buttons, Menus, Keyboards, Notifications, Offering help), Google's Material communication codelab, the Microsoft Writing Style Guide (top 10 tips, capitalization), the Mailchimp Content Style Guide, GOV.UK content guidance (clear language, clear structure, links, titles, A to Z style guide) and Design System (error message, validation), Nielsen Norman Group, Digital.gov plain language guide (the successor of plainlanguage.gov), W3C Internationalization articles, MDN, Google Search Central, the FTC, Baymard and IANA. Result: 115 rules (101 kept, 14 added). Basis at the time: research 30, standard 29, practice 27, consensus 22, opinion 7.

## (a) Corrections

| Rule | Was | Now | Source |
|---|---|---|---|
| WRI-76 | Tooltip "of about 60 to 75 characters" (read as a target) | "at most 60 to 75 characters"; scope noted as macOS and visionOS | https://developer.apple.com/design/human-interface-guidelines/offering-help |
| WRI-38 | "Leave room for text 30% longer than English" | 30% for long text, double or triple for short labels; full W3C/IBM table in values (up to 10 characters: 200 to 300%; over 70: 130%) | https://www.w3.org/International/articles/article-text-size |
| WRI-39 | Currency "with either 0 or 2 decimals" | Whole units or the currency's full minor units (ISO 4217 via Intl.NumberFormat; 3 for KWD, 0 for JPY) | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat |
| WRI-41 | Detect language from Accept-Language and navigator.languages | The header is only the first guess; the user can change the language and the choice is stored | https://www.w3.org/International/questions/qa-accept-lang-locales |
| WRI-84 | "Aim page titles at 50 to 60 characters and meta descriptions at 150 to 160" | Lengths are lint hints only; Google states no limit for either and truncates to device width; GOV.UK caps titles at 65 | https://developers.google.com/search/docs/appearance/title-link and https://developers.google.com/search/docs/appearance/snippet |
| WRI-47 | "invent none that could belong to someone" (no credible backing) | Use reserved example domains (example.com, example.org; RFC 2606, RFC 6761); basis standard | https://www.iana.org/help/example-domains |
| WRI-13 | Conflict note implied WCAG requires link text to stand alone | Note added: 2.4.4 (A) accepts link text plus its sentence, list item or cell; link text alone is 2.4.9 (AAA). Rule unchanged, since NN/g and GOV.UK ask for the stricter form | https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context.html |
| WRI-55, 57, 58, 86, 87, 94, 99, 101 | Level must | Level should. Tells of generated copy have no standard behind them | none exists |
| WRI-54, WRI-82, WRI-100 | Level should, credible_voices 0 | Basis opinion, level consider | none exists |

Clarifications added without changing the position:

- WRI-05: Apple HIG avoids "we" altogether; GOV.UK and Digital.gov accept some passives.
- WRI-08: Microsoft and GOV.UK use sentence case everywhere; Apple uses title-style capitals on buttons, menus and notification titles, and asks for one style per element type.
- WRI-11: NN/g uses digits even at the start of a sentence; vague quantities stay as words.
- WRI-16: Apple HIG backs the ellipsis both for "needs more input" and for an in-progress button label ("Checking out…").
- WRI-22, WRI-23: WCAG 3.3.1 is level A and 3.3.3 is AA; both now named in values.
- WRI-80: W3C recommends month names with 4-digit years or ISO 8601; exception added for dates Intl formats in the reader's known locale.
- WRI-43: FTC rule of 2024 on fake reviews and testimonials cited (US scope).
- WRI-53: the word budgets are house numbers; only "5 sentences per paragraph" (GOV.UK) and "half the words of print" (NN/g) have a primary source.
- Section "Tells of generated copy": intro now says no standard defines these. Every tell rule is consensus, practice or opinion, and 23 of them gained an "unless" that names the case where the pattern is ordinary good writing (em dashes, lists of three, closing lines, signposting, bold run-in terms, contrasts, abstract subjects).

Rules added (WRI-102 to WRI-115): front-loading (NN/g, GOV.UK); 25-word sentences and 5-sentence paragraphs (GOV.UK); reading level, WCAG 3.1.5 AAA; concise, scannable, objective copy with Nielsen's 1997 figures; error summary with identical wording (GOV.UK); distinct link text and file or new-tab notices (GOV.UK); no end punctuation on labels (Microsoft, Apple); numbered steps and bullets with lead-in (GOV.UK); must, need to, can (GOV.UK); unique page titles (GOV.UK, Google); eg and ie (GOV.UK); contractions (Microsoft against GOV.UK, conflict recorded); ranges with "to" and clock times (GOV.UK); goal first in instructions (Material).

## (b) Not verified

- Material Design 3 site (m3.material.io) needs JavaScript and returned nothing. Material claims rest on Google's own codelab "Material's Communication Principles", which does not cover sentence case, punctuation or "please".
- Microsoft "Describing interactions with UI" failed to load, so the select, click and tap wording in WRI-10 rests on Apple HIG and GOV.UK only.
- NN/g "Passive voice is redeemed for web headings" failed to load; no claim relies on it.
- plainlanguage.gov now lives at digital.gov/guides/plain-language; the page read gives no numeric limits.
- WRI-36 (relative time up to 7 days, "just now" under a minute): no primary source; consensus of five voices.
- WRI-33 (name the real operation in loading text), WRI-28, WRI-19, WRI-34: no primary source checked.
- WRI-37: ICU MessageFormat syntax and CLDR plural categories were not fetched; the rule rests on the W3C composite messages article and MDN Intl.
- WRI-40: MDN says translate is widely available since 2023 but that not every tool honours it.
- WRI-45, WRI-46, WRI-83, WRI-89 (honesty rules) have no formal standard; they stay must or should as practice.
- WRI-71 (Create, Add, Delete, Remove): no platform guideline was fetched that fixes these four verbs; kept as practice at must.
- ISO 4217 digit counts for JPY and KWD in WRI-39 come from general knowledge; MDN confirms only that Intl reads the ISO list.

## (c) Weakest rules

- WRI-65 (stock placeholder names), WRI-90 (coined labels), WRI-91 (performed-wit metaphor): one author's taste; opinion.
- WRI-79 (no lone dash for a missing value), WRI-82 (40-word testimonial), WRI-54, WRI-100: no credible voice; opinion at consider.
- WRI-60 (em dash density): a real consensus among tell lists, but the em dash is standard punctuation and the thresholds (8 per page, one per 500 words) are arbitrary.
- WRI-53 and WRI-50 (word budgets, 2 to 8 word h1): numbers differ in every source and none is tested.
- WRI-57 (hype word list): the direction is backed by research on promotional language; the specific word list is fashion and will date.
- WRI-84: kept only as a lint hint.

## Second pass, 8 December 2026

21 `std` rules whose own text names no standard were read sentence by sentence against their references: 14 supported, 7 partly supported, none unsupported. The `must` rules only partly supported are WRI-12, WRI-13, WRI-29, WRI-35, WRI-37. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Level and basis

- WRI-29: `must` `std` to `should` `practice`, because the reference behind it is not a standard.

### Checks added

WRI-03, WRI-04, WRI-05, WRI-06, WRI-07, WRI-10, WRI-11, WRI-15, WRI-18, WRI-19, WRI-20, WRI-21, WRI-24, WRI-26, WRI-28, WRI-30, WRI-32, WRI-33, WRI-34, WRI-36, WRI-39, WRI-44, WRI-45, WRI-46, WRI-47, WRI-51, WRI-52, WRI-54, WRI-55, WRI-62, WRI-63, WRI-69, WRI-70, WRI-88, WRI-91, WRI-94, WRI-100, WRI-101, WRI-110, WRI-113, WRI-115.

### Detail added

The level and basis did not change unless listed above.

- Apple HIG: WRI-21, WRI-108.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| WRI-04 | grade 6-8 for general audiences | NN/g UX Writing FAQs: "Aim for a 6th – 8th grade reading level for general audiences." |
| WRI-10 | write "select", never "click" | GOV.UK A-to-Z style guide (guidance.publishing.service.gov.uk, fetched in full) |
| WRI-13 | link text names its destination | WCAG 2.4.4 Understanding + NN/g better-link-labels (both 200 OK) |
| WRI-16 | ellipsis for items needing more input; "Checking out…" progress label | Apple HIG Menus: "Append an ellipsis to a menu item's label when the action requires more information before it can complete."; HIG Buttons: "the label 'Checkout' could change to 'Checking out…' while the activity indicator is visible." |
| WRI-18 | state requirements positively before typing | WCAG 3.3.2 Understanding + Apple HIG (200 OK) |
| WRI-20 | link straight to a setting | Apple HIG Writing (200 OK); page read, exact sentence not confirmed |
| WRI-21 | permission formula shown when the user picks the feature | NN/g Permission Requests: "[app] would like to access your [resource] so that you can [benefit/task]."; context-related timing sentence. Terminology note: NN/g says "permission request", and its advice for unexpected requests is to design screens that communicate rationale before the dialog appears |
| WRI-26 | error summary at top repeating each message | GOV.UK error-summary component (fetched): "you must show both an error summary and an Error message component next to each answer that contains an error." |
| WRI-27/29 | empty states and destructive confirmations | Apple HIG Writing/Alerts + NN/g empty-state and confirmation-dialog articles (all 200 OK) |
| WRI-39 | currency whole units or full minor units | GOV.UK A-to-Z money entry (fetched in full) |
| WRI-43 | never invent proof | FTC final rule 2024 (see [UX](ux.md)) |
| WRI-51 | headings name the thing; no generic or question headings | GOV.UK clear-structure guidance (fetched) |
| WRI-52 | objective wording 27% more usable (1997) | NN/g How Users Read on the Web: "usability was improved by a good deal in the objective language version (27% better)." |
| WRI-108/110/113 | no full stop on labels; must/need/can; contractions | Microsoft style guide + GOV.UK clear-language and A-to-Z (fetched) |

## Fact check, 22 December 2026

- **WRI-30**: the check uses the ellipsis character.
- **WRI-47**: RFC 2606 also reserves example.net and .example.
- **WRI-108**: Apple's Sliders page is now cited.

Added: WRI-117, WRI-121, WRI-122.

## Second check, 22 December 2026

- **WRI-08**: the list of words to lowercase left out some that Apple and Microsoft lowercase, and was removed. Alert buttons take title-style capitals like other buttons.
- **WRI-21**: the check demanded one literal sentence, which Apple's own example would fail.
- **WRI-47**: the two RFCs cover domain names, not phone numbers or addresses.
- **WRI-108**: the clause on box titles was removed, because the rule's own check failed them.
- **WRI-49**: the FTC's staff report is cited in place of the press release.

References added: WRI-08.

## Two-checker pass, 23 December 2026

- **WRI-01**: "one destination, one label" goes against WCAG 3.2.4's own example. Shared wording for repeated buttons is now advice.
- **WRI-12**: Apple asks for a verb and short titles, not a verb and object each time. The rule is now `should`, and its check no longer fails Continue. WRI-43 takes its place in the floor.
- **WRI-25**: "fear of lost work is the first question" had no source.
- **WRI-27**: a finished list needs no action, and "one button" was unproven.
- **WRI-43**: the FTC rule bans fake indicators of influence, not all bought counts.
- **WRI-75**: tooltips fail keyboard users only when they open on mouse hover alone.
- **WRI-80**: dateStyle: 'medium' prints numeric dates in several locales, which breaks the rule.

References added: WRI-12, WRI-22, WRI-25, WRI-37, WRI-43.

## Third check, 23 December 2026


References added: WRI-43.

## Second round, 23 December 2026

- **WRI-38**: W3C's figures are the new length, not the growth, and it advises against abbreviating without banning it.
- **WRI-41**: W3C says that the header may lack a region.
- **WRI-72**: GOV.UK says nothing about running text. The check no longer fails a noun such as "Backup codes".
- **WRI-73**: NN/g says that people see about two words of each item.
- **WRI-76**: "half a second" had no source. Apple calls a tooltip a small, transient view.
- **WRI-78**: the icon always shows, the name only without a title.
- **WRI-95**: the guides do not have the longer list of phrases or the rule on openers.
- **WRI-103**: GOV.UK says to try to split a long sentence. The reason is now NN/g's.
- **WRI-106**: GOV.UK shows a summary even for one error. Nothing links it to zoom.
- **WRI-107**: WCAG speaks of consistent text, and of a new tab that can disorient.
- **WRI-109**: GOV.UK asks for a lead-in line before bullets, not before steps.

References added: WRI-41, WRI-72, WRI-73, WRI-95, WRI-106, WRI-107.

## Second round, third check, 23 December 2026

- **WRI-41**: Google advises against sending people to another language version on a guess, and the rule did not say so.

## Second round, confirmation, 23 December 2026

- **WRI-106**: names the case of one error and the choice of focus in A11-67.

## Third round, 23 December 2026

- **WRI-31**: Microsoft and Hallmark put a period after every full sentence.
- **WRI-53**: GOV.UK also gives a sentence length, and nobody measured cards or tiles.
- **WRI-56**: "the strongest" was one unverified author's view.
- **WRI-60**: both conditions must hold, not one of them.
- **WRI-61**: only one of the sentence shapes was measured. No shape has three voices, so the basis is `practice`.
- **WRI-64**: why models add detail is a guess.
- **WRI-79**: how a dash is read aloud had no source.
- **WRI-81**: most non-Latin names survive the cut; emoji and a few names do not.
- **WRI-97**: no vetted source for how rare they are by hand, so the basis is `practice`.
- **WRI-112**: GOV.UK says "ie" is not always understood, not that people confuse the two.
- **WRI-114**: the reasons are now GOV.UK's and NIST's own.

References added: WRI-61, WRI-71, WRI-81, WRI-114.

## Fourth round, 23 December 2026

- **WRI-32**: the check removed the message that carries the Undo.
- **WRI-84**: that there is no limit is proven for Google only.
- **WRI-98**: formatted email does take headings, as GOV.UK Notify shows.

References added: WRI-84.

## Fifth round, 23 December 2026

- **WRI-04**: GOV.UK does not explain abbreviations that are better known than their full wording, and "5 seconds" had no source.
- **WRI-06**: only practitioners give 3 to 5 traits, neither cited guide does, and the advice on registers is one unvetted author's.
- **WRI-11**: GOV.UK writes "one" as a word by default, and any number that starts a sentence.
- **WRI-14**: a button with no name at all passed the check.
- **WRI-27**: a finished list may go without the action, not without the text (UXF-51).
- **WRI-39**: both recipes mix precision, which the rule forbids. One voice, so the basis is `practice`.
- **WRI-49**: Baymard measured abandoned carts, not trust, and left out people who were just browsing. The check named only one fault.
- **WRI-51**: only one voice gives six words.
- **WRI-52**: the cited study is about neutral wording, not numbers. Three practitioners ask for them, so the basis is `consensus`.
- **WRI-110**: GOV.UK itself writes "must" for an input limit.

References added: WRI-04, WRI-14, WRI-49, WRI-110.

## Fifth round, confirmation, 23 December 2026

- **WRI-11**: GOV.UK exempts dates and headings from writing out a number that starts a sentence.

## Sixth round, 23 December 2026

- **WRI-03**: only the reference changed. The words about selling had none.
- **WRI-07**: only the reference changed. The words about money had none. A proposed exception for a total outage was turned down, because its source speaks of novelty and not of jokes.
- **WRI-15**: no source asks a label to state its scope or when it applies, and the check failed "Airplane Mode".
- **WRI-20**: a web page cannot link to a browser's own settings, so there the path is the only help.
- **WRI-24**: only the reference changed. The ban on exclamation marks had none.
- **WRI-32**: the check failed "Copied" where there is nothing to undo and no next step.
- **WRI-44**: a mark in the markup alone is invisible to visitors, who take the value as true.
- **WRI-69**: the two budgets came from one unvetted author, and the check passed "Built for teams!".

References added: WRI-03, WRI-07, WRI-24, WRI-69.
