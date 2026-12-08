# Verification log: writing

Checked 101 rules against WCAG 2.2 Understanding documents (1.3.3, 2.4.4, 2.4.6, 2.5.3, 3.1.5, 3.2.4, 3.3.1, 3.3.2, 3.3.3), Apple HIG (Writing, Alerts, Buttons, Menus, Keyboards, Notifications, Offering help), Google's Material communication codelab, the Microsoft Writing Style Guide (top 10 tips, capitalization), the Mailchimp Content Style Guide, GOV.UK content guidance (clear language, clear structure, links, titles, A to Z style guide) and Design System (error message, validation), Nielsen Norman Group, Digital.gov plain language guide (the successor of plainlanguage.gov), W3C Internationalization articles, MDN, Google Search Central, the FTC, Baymard and IANA. Result: 115 rules (101 kept, 14 added). Basis: research 30, standard 29, practice 27, consensus 22, opinion 7. The script that applies every change is scripts/verify_writing.py; it rebuilds from canon_v2/writing.json.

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
- WRI-08: Microsoft and GOV.UK use sentence case everywhere; Apple uses title-style capitals on buttons, menus and notification titles and asks only for consistency.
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
