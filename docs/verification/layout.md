# Layout: verification log

112 rules (98 checked, 14 added). Basis: standard 34, research 13, consensus 37, practice 25, opinion 3.
Sources fetched this session: WCAG 2.2 Understanding docs (1.3.2, 1.3.4, 1.4.4, 1.4.8, 1.4.10, 1.4.12, 2.4.11, 2.5.8), W3C CSS Overflow 3, MDN (scrollbar-gutter, env(), viewport meta, position, container queries, container-type, anchor positioning, logical properties), web.dev (viewport units, CLS, subgrid, January 2026 platform notes), Apple HIG (Layout, Tab bars, Right to left), Android Developers (window size classes, navigation patterns, foldables), Material bidirectionality, GOV.UK Design System (Layout, Table, Text input, Button), Nielsen Norman Group (proximity, F-pattern, scrolling), W3C Internationalization (text size, dir), Every Layout (Axioms, Stack, Sidebar), caniuse (interactive-widget).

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
| LAY-81, LAY-83 | level should | level consider, basis opinion (zero credible voices, no primary source) | verify/backing_layout.json |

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
