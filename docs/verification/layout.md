# Layout: verification log

112 rules (98 checked, 14 added). Basis at the time: standard 34, research 13, consensus 37, practice 25, opinion 3.
Sources fetched in this pass: WCAG 2.2 Understanding docs (1.3.2, 1.3.4, 1.4.4, 1.4.8, 1.4.10, 1.4.12, 2.4.11, 2.5.8), W3C CSS Overflow 3, MDN (scrollbar-gutter, env(), viewport meta, position, container queries, container-type, anchor positioning, logical properties), web.dev (viewport units, CLS, subgrid, January 2026 platform notes), Apple HIG (Layout, Tab bars, Right to left), Android Developers (window size classes, navigation patterns, foldables), Material bidirectionality, GOV.UK Design System (Layout, Table, Text input, Button), Nielsen Norman Group (proximity, F-pattern, scrolling), W3C Internationalization (text size, dir), Every Layout (Axioms, Stack, Sidebar), caniuse (interactive-widget).

## (a) Corrections

| Rule | Old | New | Source |
|---|---|---|---|
| LAY-69 | "short labels can grow up to 4x"; why: "German and Finnish strings run 30 to 40% longer" | labels of up to 10 characters grow to 200 to 300%; strings over 70 characters about 130% | https://www.w3.org/International/articles/article-text-size |
| LAY-39 | why: "Translations run 30 to 40% longer" | "Translated strings run 30% to 200% longer" | https://www.w3.org/International/articles/article-text-size |
| LAY-96 | "iOS: tab bar for 2 to 5 top-level sections" | five or fewer tabs so no More tab appears; no lower bound. Android line now names the navigation rail and the no-bottom-bar rule for large screens | https://developer.apple.com/design/human-interface-guidelines/tab-bars , https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns |
| LAY-93 | read as if WCAG set the bar-height limit | note added: WCAG 1.4.10 (AA) sets only the 320 CSS px reflow width; the quarter-height limit is our practice | https://www.w3.org/WAI/WCAG22/Understanding/reflow.html |
| LAY-17 | conflict text said 12/8/4 "matches the Material grid" | note: that grid is Material 2; Material 3 and Android use window size classes (new LAY-104) | https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes |
| LAY-43 | anchor positioning treated as partial support | note: Baseline Newly available since January 2026 (Firefox 147); @supports guard kept | https://web.dev/blog/web-platform-01-2026 |
| LAY-51 | no support data | values: Baseline since December 2024; no effect with overlay scrollbars | https://developer.mozilla.org/en-US/docs/Web/CSS/scrollbar-gutter |
| LAY-54 | no zoom limits | values: never user-scalable=no; WCAG needs 2x, 5x best practice | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta/name/viewport |
| LAY-61 | no support data | values: Chrome 108, Firefox 101, Safari 15.4 | https://web.dev/blog/viewport-units |
| LAY-68 | progress bars mirror, no exception | values: media scrubbers stay left-to-right | https://m1.material.io/usability/bidirectionality.html |
| LAY-90 | no support data | values: interactive-widget works in Chrome and Firefox on Android, not in iOS Safari | https://caniuse.com/mdn-html_elements_meta_name_viewport_interactive-widget |
| LAY-81, LAY-83 | level should | level consider, basis opinion (zero credible voices, no primary source) | count of vetted voices |

No rule was found plainly false. Confirmed as stated: 320x256 CSS px at 400% (LAY-93), 100vw includes classic scrollbars (LAY-42), overflow: clip is no scroll container while hidden stays script-scrollable (LAY-80), sticky pins to the nearest overflow ancestor (LAY-80, LAY-105), scroll-padding as WCAG technique C43 (LAY-53), size classes over device type (LAY-64, HIG wording), same functions at every size (LAY-94, HIG wording), RTL mirroring list (LAY-68), dir="auto" (LAY-98), numbers right-aligned (LAY-22), one default button (LAY-26), field width as affordance (LAY-77), 75-character lines (LAY-20), container-type containment (LAY-57), subgrid Baseline September 2023 (LAY-76).

## (b) Not verified, and why

- LAY-62: "insets are zero unless viewport-fit=cover is set". MDN documents env() and recommends the insets with cover, but does not state the zero-without-opt-in behaviour; WebKit's own post was not fetched.
- LAY-17: Material 2's 12/8/4 column counts. m3.material.io and m2 pages need JavaScript and did not load; only the Android window size class page was read.
- LAY-58: "bottom sheets below 600px" matches the Android compact class boundary, but the Material 3 sheets page could not be loaded.
- LAY-37: the flexbox automatic-minimum-size section. The W3C spec page was fetched but truncated before section 4.5; the ref points at the spec and rests on my knowledge of it.
- LAY-35: the flexbox spec's "Reordering and Accessibility" section was truncated the same way; WCAG 1.3.2 (technique C27, failure F1) was read and carries the rule.
- LAY-81: Every Layout's Grid chapter, the likely source of minmax(min(100%, x), 1fr), is behind a paywall; Chrome's layout guide does not mention it.
- LAY-84: NN/g's scrolling article does not cover nested scrollers; the Baymard article was seen by title only in search results.
- LAY-97: Android asks for state continuity across folds; scroll position is not named.
- LAY-66, LAY-91: rem media queries and range syntax were not fetched; left as practice.
- All spacing numbers (LAY-01 to LAY-13, LAY-70, LAY-71): no standard sets them; they stand on practitioner agreement only.
- Material 3 layout margins and spacing: site did not load, so LAY-18 has no Material ref.

## (c) Weakest rules

- LAY-78 (1px-gap hairline grid), LAY-81 (min() in auto-fit), LAY-83 (few-pixel scroll): zero credible voices, no primary source; now opinion and consider.
- LAY-12: 12px and 24px control spacing. WCAG 2.5.8 only asks for a 24px spacing circle on undersized targets; the two numbers are house values.
- LAY-32: the 35% and 50% void thresholds and "10 of 12 columns" are invented precision.
- LAY-33: "8 sections use at least 4 families" is anti-template taste written as a number.
- LAY-79: nav height 56 to 80px and three to five links, one voice.
- LAY-93: second half (64px of bars, unpin under 480px) is one voice attached to a real WCAG criterion.
- LAY-16, LAY-59, LAY-89: level must with one or two voices and no standard behind the "must"; candidates to lower to should.
- LAY-09, LAY-71: equal padding on four sides and 1.4x per nesting level, single-author heuristics.

## Second pass, 8 December 2026

28 `std` rules whose own text names no standard were read sentence by sentence against their references: 17 supported, 11 partly supported, none unsupported. The `must` rules only partly supported are LAY-37, LAY-39, LAY-53, LAY-61, LAY-62, LAY-93. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **LAY-107**: scoped to Apple platforms. On the web, LAY-98 and W3C's advice on `dir="auto"` win.

### Level and basis

- LAY-86: `practice` to `std`, now cited to Apple HIG, Split views.

### Checks added

LAY-78, LAY-96.

### Detail added

The level and basis did not change unless listed above.

- Apple HIG: LAY-34, LAY-58, LAY-86, LAY-95.
- Hallmark: LAY-60.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| LAY-28 | important content at top and leading edge | Apple HIG Layout + NN/g F-shaped pattern (both 200 OK) |
| LAY-41 | no horizontal page scroll; WCAG 1.4.10 exemption for two-dimensional content | WCAG 2.2 1.4.10 Understanding + Note 2 (fetched) |
| LAY-43 | CSS anchor positioning Baseline Newly available January 2026 with Firefox 147 | MDN anchor-name banner "Baseline 2026"; BCD Chrome 125 / Firefox 147 / Safari 26 (Firefox 147 exact; month unverified) |
| LAY-93 | 320 CSS px reflow = 400% zoom at 1280px start | WCAG 2.2 1.4.10 Note 1 (fetched verbatim) |
| LAY-17 | Material 3 / Android fix no column count (disagreements note) | Android "Use window size classes": breakpoints only, no column counts; "fix no column count" is the docs' silence, as the disagreements note implies |
| LAY-20 | 55-75 characters per line | GOV.UK Layout: "This would usually mean no more than 75 characters per line." (a "usually" tied to the two-thirds layout) |
| LAY-22 | right-align columns of numbers | GOV.UK Table: "When comparing columns of numbers, align the numbers to the right in table cells." |
| LAY-96 | Android navigation bar 3 to 5 destinations; iOS avoids a More tab | Android "Layouts and navigation patterns" (the cited reference): "The navigation bar can hold three to five navigation destinations across the same hierarchy level."; Apple HIG Tab bars: the trailing tab "becomes a More tab ... so limit scenarios in your app where this can happen"; "aim for a default list of five or fewer" (customisable tab bars) |
| LAY-104 | window size classes at 600 / 840 / 1200 / 1600dp | Android "Use window size classes" breakpoint table (fetched); the cited URL is live, and the older .../window-size-classes path redirects to it |

## Fact check, 22 December 2026

- **LAY-34**: the search-field advice is on Apple's Search fields page, now cited.

Added: LAY-115, LAY-116, LAY-121, LAY-124, LAY-125.

## Two-checker pass, 23 December 2026

- **LAY-02**: two voices give the 2x ratio and the cited page gives none, so the rule is now `should` and `practice`. LAY-01 takes its place in the floor.
- **LAY-03**: the check passed a heading with less space above than below. It now fails that.
- **LAY-04**: "at least double" and the hint gap had no source.
- **LAY-06**: "identical size" is contested and the field order contradicts GOV.UK, so the rule is now `should` and `practice`, without that order.
- **LAY-08**: the rule said 12px, its check 8px. 8px has three voices, so the rule now says 8px.
- **LAY-15**: "at least 8px" came from one person. The rule now bans offsets of 1 to 3px and leaves deliberate ones alone.
- **LAY-20**: 65ch became 55ch, to agree with TYP-16.
- **LAY-22**: numbers are right-aligned, as GOV.UK says. End alignment breaks the units in right-to-left pages. "Dates end-aligned" had no source.
- **LAY-26**: the reason now follows GOV.UK, and native Apple apps may use two prominent buttons.
- **LAY-37**: the check measured the container, which keeps its width while the child bursts out. It now measures the child.
- **LAY-40**: the clamp and ellipsis recipes lacked properties they do not work without.
- **LAY-43**: position: fixed and a bare dialog were clipped in a test, so they left the values. A portal stays.
- **LAY-49**: a sticky banner that arrives late moves the page by its own height, so it left the values.
- **LAY-53**: a sticky bar already takes its own space, so page content needs an offset only under a fixed one.
- **LAY-54**: viewport-fit=cover belongs with safe-area insets, which LAY-62 covers. Alone it puts content under the notch.
- **LAY-63**: dvh ignores the on-screen keyboard by default, so the action row also needs LAY-90.
- **LAY-93**: the limits on bar height (a quarter, 64px, 480px) are one practitioner's and not WCAG's.

References added: LAY-02, LAY-03, LAY-04, LAY-26, LAY-37, LAY-43, LAY-48, LAY-53, LAY-93.

## Third check, 23 December 2026

- **LAY-20**: 50ch, to agree with TYP-16.
- **LAY-22**: "centre only single-glyph columns" was one voice. PatternFly backs actions in the last column and NN/g the identifying column first.
- **LAY-48**: web.dev is not a standard and four practitioners hold the rule, so the basis is now `consensus`.
- **LAY-49**: the same, on three practitioners.
- **LAY-54**: user-scalable=0 blocks zoom as well, so the check looks for it.
- **LAY-63**: of two maximum heights, the one that scrolled the action row off screen was cut.

References added: LAY-22.

## Second round, 23 December 2026

- **LAY-10**: "for the whole product" contradicted the rule's own check. Section spacing belongs to LAY-05, and the dashboard line had no vetted source.
- **LAY-19**: one practitioner holds the rule, so the basis is `practice`. The value for phones had no source.
- **LAY-20**: no cited page gives a floor of 55 or full width for tables. In a 12-column grid, 6 or 7 columns run past the cap.
- **LAY-29**: the limit of 3 lines rested on one tier C voice, and 6rem on none.
- **LAY-32**: 35% and 50% had no vetted source.
- **LAY-33**: "clearest" ranks what nobody ranked, and the count of four families had no vetted source.
- **LAY-45**: the check flagged a negative margin that cancels padding, which is sound CSS.
- **LAY-46**: Apple says that most people try scrolling, so "nobody" was false. 16 to 32px is one voice and stays in the values.
- **LAY-65**: nobody counted where layouts fail most.
- **LAY-76**: in a test, margin-top: auto lined up the buttons and left the prices uneven.
- **LAY-77**: 6ch clips a UK postcode. "Optional ones last" and the shared height had no source.
- **LAY-84**: the page names no number of items. PRF-53 covers long lists.
- **LAY-103**: WCAG's list is longer and open, and the old check failed carousels and code blocks that pass.
- **LAY-109**: Apple says that people can lose their place when the bar is hidden. It does not say so of a bar that changes.
- **LAY-112**: the numbers are for tvOS. Android TV asks for others.

References added: LAY-12, LAY-17, LAY-46, LAY-55, LAY-69, LAY-72, LAY-77.

## Second round, third check, 23 December 2026

- **LAY-19**: the check failed a horizontal scroller and a picture that bleeds off its outer edge.
- **LAY-33**: a ban on repeats in adjacent sections and two alternating splits in a row could not both hold. The splits are now the exception.
- **LAY-67**: repeated the selector that A11-11 lost.
- **LAY-72**: the check flagged auto margins, which align an item and add no fixed space.
- **LAY-76**: the source is a web.dev article, not a standard, so the basis is `practice`. In a test with `span 4`, a card that lacks a part moved the rest up.
- **LAY-109**: Apple lets the bar minimise on scroll and lets people customise it. The rule did not say that it is Apple's.

References added: LAY-77.

## Second round, confirmation, 23 December 2026

- **LAY-58**: an unlabelled icon rail went against UXF-28. Nielsen Norman Group and Material both put a label with each icon.

References added: LAY-109.

## Third round, 23 December 2026

- **LAY-25**: two voices at most, so the basis is `practice`.
- **LAY-52**: 72px and 56px had no vetted source.
- **LAY-59**: 640 to 1023px had no vetted source, and "rarely found" is more than Nielsen Norman Group says.
- **LAY-75**: the smeared border looks different in WebKit, and `translate` can smear even at whole numbers.
- **LAY-79**: the link count, the 64 to 72px default and the tenth of the screen had no vetted source.
- **LAY-85**: the header sticks only if its scroll box has a height limit, and its layers must stay inside the table.
- **LAY-89**: header cells side by side share `top: 0` and hide nothing.
- **LAY-90**: Safari supports `interactive-widget` from 27.3.
- **LAY-92**: LAY-16 sets the same wrapper to another width.
- **LAY-97**: Apple and Android keep controls and dialogs off the fold; a photo or a map may cross it.

References added: LAY-59, LAY-90, LAY-97.

## Fourth round, 23 December 2026

- **LAY-16**: the check compared the first content, so a centred heading failed in the right wrapper.
- **LAY-23**: no source sets a maximum, and a play triangle shifts in proportion to its width (SUR-52).
- **LAY-30**: the check failed a button in a card on a tinted section. It now counts cards and panels only.
- **LAY-36**: three items cannot be "four to six tiles".
- **LAY-82**: at 200% text a label that may not wrap runs off a 320px screen.

References added: LAY-91.

## Fifth round, 23 December 2026

- **LAY-14**: a centred block has several left edges and one centre. No source gives two or three anchors.
- **LAY-41**: `overflow-x: hidden` on both `html` and `body` made the check pass a broken page.
- **LAY-78**: a last row that is not full leaves a block of line colour.

References added: LAY-61.
