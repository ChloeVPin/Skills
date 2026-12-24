# Verification log: typography

Checked 95 rules against WCAG 2.2 Understanding documents and failure techniques, MDN (pages and browser-compat-data), web.dev, Chrome for Developers, Apple HIG Typography, Android Developers (Material Design 3 in Compose), USWDS, GOV.UK Design System, Butterick's Practical Typography, Baymard and Nielsen Norman Group. Result: 107 rules (95 kept, 12 added). Basis at the time: consensus 37, standard 23, practice 23, research 15, opinion 9.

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

## Second pass, 8 December 2026

16 `std` rules whose own text names no standard were read sentence by sentence against their references: 6 supported, 10 partly supported, none unsupported. The `must` rules only partly supported are TYP-39, TYP-69, TYP-92, TYP-93, TYP-99. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **TYP-18**: a display heading of up to two lines may keep TYP-17's 1.0-1.1 line height, matching Apple's advice on three or more lines.
- **TYP-61**: `font-display: swap` has a very short block period, 100ms or less, not none (CSS Fonts 4).
- **TYP-99**: measured in a browser at 1280px wide, `calc(1rem + 1vw)` grows 1.556x at 200% zoom and 2.11x at 300%. The vw term is now no larger than the rem term, and the check tests at 300%.

### Level and basis

- TYP-104: `std` to `practice`, because the reference behind it is not a standard.

### Checks added

TYP-06, TYP-09, TYP-19, TYP-27, TYP-29, TYP-32, TYP-34, TYP-36, TYP-38, TYP-41, TYP-45, TYP-46, TYP-50, TYP-54, TYP-56, TYP-59, TYP-64, TYP-67, TYP-77, TYP-95, TYP-98, TYP-100, TYP-101, TYP-104, TYP-106, TYP-107.

### Detail added

The level and basis did not change unless listed above.

- Apple HIG: TYP-94.
- Meng To: TYP-10, TYP-51.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| TYP-01 | M3 defines a type scale of named roles (display, headline, title, body, label × large/medium/small) | developer.android.com Material Design 3 in Compose: "The naming and grouping have been simplified to: display, headline, title, body, and label, with large, medium, and small sizes for each." |
| TYP-14 | Material label small is 11sp | same page, type-scale table: "labelSmall New Roboto Medium, 11/16" |
| TYP-34 | text-wrap: pretty Chrome 117, Safari 26, Firefox none; MDN warns of a performance cost | BCD text-wrap.pretty: chrome 117, firefox false, safari 26; MDN: "pretty has a negative effect on performance, so it should be only used for longer blocks of text when the layout is more important than speed." |
| TYP-54 | text-box: trim-both Chrome 133, Safari 18.2, Firefox 154; Baseline newly available 2026 | MDN banner: Baseline 2026, newly available since August 2026; BCD matches all three versions |
| TYP-62 | metric-override fallbacks: size-adjust widely available; ascent-override limited | MDN: size-adjust "Baseline Widely available"; ascent-override "Limited availability" |
| TYP-72 | at least 1.5x whitespace above a heading as below | USWDS Typography: "Use at least 1.5 times the amount of whitespace above the heading as below it." |
| TYP-95 | macOS ramp 26/32, 22/26, 17/22, 15/20, 13/16 bold, 13/16, 12/15, 11/14, 10/13; tvOS 76/96, 57/66, 48/56, 38/46, 29/36, 25/32 | Apple HIG Typography: every pair matches the macOS and tvOS built-in text-style tables exactly (nuance: current tvOS default weight is Medium) |
| TYP-101 | condensed text 11.2% slower at a glance; single uppercase words read faster | NN/g Glanceable Reading: "Lowercase lettering required 26% more time for accurate reading than uppercase, and condensed text required 11.2% more time than regular." Caveat the rule already keeps: single words only, "don't necessarily apply to scanning or reading longer text" |
| TYP-106 | enlarge important content first; keep primary elements toward the top | Apple HIG Typography: "Prioritize important content when responding to text-size changes."; "keep primary elements toward the top of a view even when the font size is very large" |
| TYP-107 | avoid Ultralight/Thin/Light for interface text; prefer Regular/Medium/Semibold/Bold | Apple HIG Typography: "avoid Ultralight, Thin, and Light font weights, which can be difficult to see, especially when text is small." |

## Fact check, 22 December 2026

- **TYP-41**: the check now shows the characters themselves, not placeholders.

Added: TYP-111.

## Second check, 22 December 2026

- **TYP-10**: the first clamp() example had no rem term and failed TYP-99's zoom check.
- **TYP-51**: the Meng To example was removed. In Chromium its text could still be selected.
- **TYP-68**: the alignment line was Apple's advice for Apple platforms, which LAY-107 holds.

References added: TYP-61.

## Two-checker pass, 23 December 2026

- **TYP-01**: "more than 6 distinct sizes is a defect" was cut. No source has the number, and Apple's own default scale has more than 6 sizes.
- **TYP-13**: "fails many readers" had no source. Page zoom scales px text too, so only the browser font-size setting is a reason for rem.
- **TYP-15**: the 640px breakpoint was cut. WebKit's source tests no such width, so 14px text on a wide landscape phone still zooms.
- **TYP-16**: 65ch was cut to 55ch. In Chrome at 16px a 65ch line holds 77 to 89 characters in seven common faces.
- **TYP-25**: only two voices give -0.04em, so the rule is now `should` and `practice`.
- **TYP-31**: "more so on low-density screens" had no source.
- **TYP-44**: the 480ms count animation was cut, since no source has it.
- **TYP-53**: alt text is read aloud, so the reason now names the reader's own size, colour and typeface. The check no longer passes an image of text that has alt text, nor fails a product screenshot.
- **TYP-63**: document.fonts.check() returns true for a font that was never declared, so it left the check.
- **TYP-69**: "nothing critical under 12pt" contradicts Apple's table, which gives 11pt as the iOS minimum.
- **TYP-92**: "truncates every label" was more than Apple says. The reason now follows Apple's wording.
- **TYP-96**: the check asked for 200% zoom and a 32px default size together, which is 400%. They are now two separate tests.

References added: TYP-13, TYP-15, TYP-16, TYP-63, TYP-96.

## Third check, 23 December 2026

- **TYP-13**: the check failed 14px text in a table cell, which the values allow.
- **TYP-16**: 55ch became 50ch. In ten faces 43 of 533 lines at 55ch ran past 75 characters, against 1 of 595 at 50ch. The ranges for captions and phones had no source and went under the rule's own floor of 45.
- **TYP-92**: Apple asks for as much useful text as at the largest standard size, not for no truncation at all.

## Second round, 23 December 2026

- **TYP-22**: the clause on headings had one voice, and Butterick centres major headings over body text that is not centred.
- **TYP-47**: a raw tag works on any font that has the feature, so "fail silently" was false. MDN gives the reason that now stands there.
- **TYP-49**: foot and inch marks stay straight, as TYP-87 says, so the check leaves them out.
- **TYP-52**: "most recognized" ranks what nobody ranked, as in PRO-19.
- **TYP-62**: Safari 27.3 supports the three override descriptors. The numbers were computed again from the font files.
- **TYP-75**: the pixel values came from one component, and 4px goes against the USWDS page the rule cites.
- **TYP-87**: the source calls the marks straight quotes. The check flagged a correct closing quote after a digit.
- **TYP-103**: the source says a CJK font may have over 10,000 characters.

References added: TYP-22, TYP-47, TYP-48, TYP-49, TYP-62, TYP-75, TYP-80, TYP-87, TYP-88.

## Second round, third check, 23 December 2026

- **TYP-87**: a quotation may open right before a digit, and the check flagged that mark too.
- **TYP-88**: G183 is the page that accepts 3:1 contrast in place of an underline. A full stop was missing.

References added: TYP-88.

## Third round, 23 December 2026

- **TYP-05**: "700 only at 32px and above" had no vetted source here; TYP-07 keeps it as opinion.
- **TYP-11**: a page that never shrank its headline passed. The check now compares two widths.
- **TYP-12**: two voices, so the basis is `practice`. "A size error" contradicted cutting words first.
- **TYP-14**: one vetted person names 12px, others allow 11px, so the basis is `practice`.
- **TYP-23**: the line count and the 14px floor had no vetted source, and small muted text can still be read.
- **TYP-24**: two limits applied to the same headline, and +0.01em had no vetted source.
- **TYP-26**: we read letters, not word shapes, and the study says wide spacing can slow reading.
- **TYP-28**: "most common" was never measured.
- **TYP-29**: the reason about word shapes is disproven. The rule itself holds.
- **TYP-30**: two voices, so the basis is `practice`. Screen readers dropped out for want of proof.
- **TYP-40**: a long German label ran off a 320px screen.
- **TYP-60**: "4 files, 160 KiB" had no vetted source, and `font-synthesis: none` also stops fake small caps.
- **TYP-66**: nothing opened names ligatures.
- **TYP-70**: the reference sizes had no vetted source.
- **TYP-73**: a computed max-width is always in px, so no page could pass. 14ch had no source.
- **TYP-74**: `blockquote` is for quotes from another source, so a pull quote belongs in an `aside`.
- **TYP-76**: the BBC advises 160 to 180 words a minute for subtitles.
- **TYP-78**: plain capitals first touch at about 0.75. Accented ones can touch just below 1.0.
- **TYP-79**: current browsers read -2% as -0.02em. The trap is a percent line-height, which is inherited as a length.
- **TYP-81**: some system fonts do have small caps.
- **TYP-82**: measured, a diagonal letter has no such gap at its left.
- **TYP-89**: the 20 percent condition had no vetted source, and Courier New looks smaller, not larger.

References added: TYP-26, TYP-29, TYP-66, TYP-72, TYP-74, TYP-76.

## Third round, confirmation, 23 December 2026

- **TYP-60**: `font-synthesis: none` also stops fake super- and subscripts, so the list was not complete.
- **TYP-89**: two of six measured faces look larger than Helvetica and Arial, which is not "many".

## Fourth round, 23 December 2026

- **TYP-02**: 1.15 failed the 1.125 step that TYP-01 uses.
- **TYP-03**: Chromium leaves the computed `font` empty for tabular cells, so two sizes passed as one.
- **TYP-04**: three weights break the limit of two in TYP-05, and heavier text does take more room.
- **TYP-07**: the check allowed 700 for large headings, outside the rule's own range, and nobody gives the 32px line.
- **TYP-40**: at 200% text a label that may not wrap runs off a 320px screen.
- **TYP-43**: INT-07, a `must`, bans a weight change on hover.
- **TYP-58**: "aligned data" contradicted the values, which put numbers in the text face.
- **TYP-85**: with the old factors a line in wide capitals reached 193% of the width. The factor is now measured.
- **TYP-86**: a quoted attribute prints the backslash sequence too.
- **TYP-91**: of seven wide faces measured, none has capitals of 0.66em.

References added: TYP-86.

## Owner's decision, 23 December 2026

- **TYP-83**: shorten first, wrap second, as LAY-82 says. No source decides the order.
- **TYP-17**: line-height stays unitless everywhere, role tokens of a fixed-size scale included. The rule already said so; only Disagreements changed.

## Fifth round, 23 December 2026

- **TYP-06**: only Atlassian sets text beside icons at medium weight, and SUR-47 matches the icon to the text instead.
- **TYP-17**: a full stop was missing.
- **TYP-19**: serif faces and light text have one voice each, so the basis is `practice`.
- **TYP-27**: Butterick gives 5 to 12 percent. Neither 0.08em nor the line on display type had a source.
- **TYP-34**: MDN says that `pretty` costs more than `balance`, not less.
- **TYP-50**: the check failed underlines that skip descenders, which the rule asks for.
- **TYP-54**: in four of six faces measured the label sits high, not low.
- **TYP-56**: only system fonts need no download.
- **TYP-77**: a 12px caption failed the check, and TYP-13 allows more than 18px.
- **TYP-105**: macOS has no Dynamic Type, and the values did not say how to read the Bold Text setting.

References added: TYP-06, TYP-41, TYP-105.

## Fifth round, confirmation, 23 December 2026

- **TYP-13**: 16px/24px is a px pair, against TYP-17 and the rule's own rem units. The size stays the same.

## Sixth round, 23 December 2026

- **TYP-67**: the Chinese sizes came from one unvetted author, who calls them starting points. W3C gives a line gap of 50% to 100%, which is a line-height of 1.5 to 2, and names a single character on the last line as the fault.
- **TYP-100**: the check read `margin-top` only, so it failed the right space made with `margin-bottom` or `gap`.

References added: TYP-67.
