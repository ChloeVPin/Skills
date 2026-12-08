# Verification log: typography

Checked 95 rules against WCAG 2.2 Understanding documents and failure techniques, MDN (pages and browser-compat-data), web.dev, Chrome for Developers, Apple HIG Typography, Android Developers (Material Design 3 in Compose), USWDS, GOV.UK Design System, Butterick's Practical Typography, Baymard and Nielsen Norman Group. Result: 107 rules (95 kept, 12 added). Basis: consensus 37, standard 23, practice 23, research 15, opinion 9. The script that applies every change is scripts/verify_typography.py; it rebuilds from canon_v2/typography.json.

## (a) Corrections

| Rule | Was | Now | Source |
|---|---|---|---|
| TYP-02 | Level must (one ratio for the whole scale) | Level should. Apple and Material ramps are hand-tuned and follow no single ratio | https://developer.apple.com/design/human-interface-guidelines/typography |
| TYP-14 | Level must; "Floor 12px; native apps 12pt" | Level should; 12px kept as web default; native floors stated per platform (iOS 11pt, macOS 10pt, visionOS and watchOS 12pt, tvOS 23pt; Material label small 11sp) | https://developer.apple.com/design/human-interface-guidelines/typography and https://developer.android.com/develop/ui/compose/designsystems/material3 |
| TYP-38 | Values: "title attribute, tooltip, expand control or a detail view" | Tooltip that opens on focus, expand control or detail view; title attribute alone called insufficient. Basis standard (WCAG 1.4.4 accepts truncation only when full text is available on focus or activation) | https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html |
| TYP-54 | text-box-trim support "Chromium 133+, Safari 18.2+" | Chrome 133, Safari 18.2, Firefox 154; Baseline newly available 2026 | https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim |
| TYP-64 | "Variable fonts accept any weight from 100 to 900" | font-weight accepts 1 to 1000; the font renders what its wght axis covers | https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight |
| TYP-77 | Print minimum 12pt | Print body 10 to 12pt (rule text now says 10pt) | https://practicaltypography.com/point-size.html |
| TYP-85 | "Size a line that must span the screen in vw" | Limited to decorative lines; readable text never sized in vw alone (fails 1.4.4, F94). Basis opinion | https://www.w3.org/WAI/WCAG22/Techniques/failures/F94 |

Clarifications added without changing the position (in values, unless or conflict):

- TYP-10: bare viewport-unit font sizes fail WCAG 1.4.4 (F94).
- TYP-13: WCAG sets no minimum font size; 16px rests on USWDS, GOV.UK (19px) and Butterick (15 to 25px).
- TYP-16: primary ranges recorded (Butterick and USWDS 45 to 90, Baymard 50 to 75, WCAG 1.4.8 AAA max 80, 40 for CJK).
- TYP-17: USWDS 1.5 minimum for long text, Butterick 1.2 to 1.45, WCAG 1.4.8 AAA 1.5; 1.4.12 AA only requires surviving an override.
- TYP-21: WCAG 1.4.8 (AAA) asks for no justification; hyphens: auto needs lang.
- TYP-24: exception for faces with optical sizes. Apple's own SF Pro table tracks positive from 24pt upward.
- TYP-33, TYP-34: support versions added (balance: Chrome 114, Firefox 121, Safari 17.5; pretty: Chrome 117, Safari 26, no Firefox). The 6-line and 10-line balance limits are confirmed by MDN.
- TYP-53: initial-letter support is Chrome 110, Safari prefixed, no Firefox.
- TYP-61: block and swap periods per value added from web.dev.
- TYP-62: Safari supports size-adjust (17) but has not shipped ascent-override, descent-override or line-gap-override.
- TYP-65: both smoothing properties are non-standard and macOS only (MDN).
- TYP-88: F73 detail added (3:1 against surrounding text; hover-only underline still fails).
- TYP-93: Material 3 default sizes added. TYP-69 and TYP-95: every Apple value matched the HIG tables.

## (b) Not verified

- TYP-15 (iOS zoom under 16px): no Apple or WebKit document found; rests on practitioner reports (CSS-Tricks link seen in search, not fetched in full).
- TYP-76 (140 words per minute for timed text): the BBC subtitle guidelines were blocked; no captioning standard was checked. Marked opinion.
- TYP-60 ("at most 4 font files; warn above 160 KiB"): no primary source for the numbers. web.dev only says fewer fonts are faster.
- TYP-67 (Arabic, Hebrew and CJK sizes and leading): W3C language requirement documents were not checked.
- TYP-79 (percent tracking to em): not checked against the CSS Text spec, which is adding percentage letter-spacing.
- TYP-93: m3.material.io needs JavaScript and returned nothing; values come from Android Developers. The sp requirement itself was not found on a fetched page.
- TYP-41, TYP-43, TYP-50, TYP-51, TYP-63, TYP-86, TYP-89, TYP-91: implementation techniques with no primary source; left as consensus or practice.
- Butterick, USWDS and Baymard give ranges without citing controlled studies on those pages, so "research" here means recognised reference text.

## (c) Weakest rules

- TYP-07, TYP-32, TYP-57, TYP-70, TYP-71, TYP-74, TYP-82: taste. Sources disagree in the conflict notes; marked opinion.
- TYP-02: a single ratio is contradicted by both platform ramps.
- TYP-14: 12px floor is below nothing in the standards; Apple and Material both ship 11.
- TYP-24, TYP-25: tracking numbers depend on the face; Apple tracks SF Pro positive at display sizes.
- TYP-40 (nowrap on button labels) pulls against TYP-83 and against WCAG 1.4.4 and 1.4.10 when labels are long or text is enlarged.
- TYP-65: non-standard, one platform, and MDN advises against production use.
- TYP-23, TYP-59, TYP-78, TYP-79, TYP-86: level must on one or two voices.
- TYP-29: NN/g reports uppercase single words read faster at a glance, so the rule holds only for sentence-length text, as written.
