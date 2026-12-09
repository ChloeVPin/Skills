# Self-verified claims (owner agent), December 8 2026

Every verdict below was checked by me directly against the cited URL on 2026-12-08.
Quotations are verbatim from the fetched page (whitespace normalised).

## A. Contrast-ratio arithmetic (recomputed from the WCAG 2 formula, primary source https://www.w3.org/TR/WCAG22/#contrast-ratiodef)

Computed in Python with the sRGB relative-luminance formula from WCAG 2:

| Canon claim | My computation | Verdict |
|---|---|---|
| COL-22/27: white on #f97316 = 2.8:1 (COL-27 values) | 2.803:1 | confirmed |
| COL-22 values: #999 on white is 2.85:1 | 2.849:1 | confirmed |
| COL-23 values: #e5e5e5 on white is 1.26:1 | 1.260:1 | confirmed |
| COL-28 why: white on #3b82f6 measures 3.68:1 | 3.678:1 | confirmed |
| COL-27 values: oklch(65% 0 0) black 6.49:1, white 3.23:1 | oklch(0.65 0 0) converts to linear grey 0.274625 (sRGB #8F8F8F); (0.2746+0.05)/0.05 = 6.4925; 1.05/0.3246 = 3.2345 | confirmed |
| COL-27 values: WCAG 2 neutral crossover near L 0.56 | black/white contrast equal when (L+0.05)^2 = 0.0525, L = 0.1791; oklch L 0.56 -> Y = 0.56^3 = 0.1756, adjacent | confirmed (consistent) |

## B. WCAG 2.2 specification text (https://www.w3.org/TR/WCAG22/, fetched 2026-12-08)

- 1.4.3 Contrast (Minimum) **(Level AA)**: "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1 ... Large-scale text and images of large-scale text have a contrast ratio of at least 3:1" — confirmed (A11-38, COL-22).
- 1.4.6 Contrast (Enhanced) **(Level AAA)**: "at least 7:1 ... Large-scale text ... at least 4.5:1" — confirmed (COL-79, A11-38 values).
- Large scale dfn: "18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts" — confirmed (A11-39: 18pt = 24 CSS px, 14pt bold = 18.66 px).
- 1.4.11 (AA) found in page: 3:1 for non-text (canon A11-41/COL-23 wording matches the criterion; boundary-when-identifying nuance comes from the Understanding doc, previously verified by the repo's own log).
- 2.5.8 Target Size (Minimum) **(Level AA)**: "The size of the target for pointer inputs is at least 24 by 24 CSS pixels" — confirmed (INT-15, A11-48).
- 2.5.5 Target Size (Enhanced) **(Level AAA)**: "at least 44 by 44 CSS pixels" — confirmed (INT-15 correction entry).
- 1.4.10 Reflow (AA): "Vertical scrolling content at a width equivalent to 320 CSS pixels" — confirmed (LAY-93, A11 rules).
- 1.4.4 Resize Text (AA): "text can be resized without assistive technology up to 200 percent" — confirmed (TYP-98 values).
- 2.2.2 Pause, Stop, Hide **(Level A)**: "Moving, blinking, scrolling ... (1) starts automatically, (2) lasts more than five seconds, and (3) is presented in parallel with other content ... unless the movement [is essential]" — confirmed (MOT-117, A11-61).
- 2.3.3 Animation from Interactions **(Level AAA)**: "Motion animation triggered by interaction can be disabled, unless the animation is essential to the functionality or the information being conveyed" — confirmed (MOT-73, MOT-125, A11-57). The claim that the *definition* of motion animation excludes colour and opacity changes was NOT found on the WCAG22 page itself; the dfn lives in the Understanding document. Marked unverified-this-session (was verified by the repo's earlier log per docs/verification/motion.md line 22).
- 2.4.11 Focus Not Obscured (Minimum) **(Level AA)**: "When a user interface component receives keyboard focus, the component is not entirely hidden due to author-created content." — confirmed.

## C. Core Web Vitals (https://web.dev/articles/vitals, fetched 2026-12-08)

Page contains "2.5 seconds" (LCP), "INP of 200" (milliseconds), "CLS of 0.1", "75th percentile" — confirmed (PRF-01 thresholds).

## D. Browser-support / Baseline status claims

- **animation-timeline** (MOT-105, MOT-108): MDN https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline shows "Baseline 2026 Newly available"; BCD versions Chrome 115, Firefox 159, Safari 26. Canon claim "Baseline newly available since Oct 2026" — status confirmed; the exact month (Oct 2026) not separately confirmable from the badge. Confirmed with minor date caveat.
- **text-box** (TYP-54): MDN badge "Baseline 2026"; BCD Chrome 133, Firefox 154, Safari 18.2 — matches the canon's exact version list. Confirmed.
- **text-wrap: pretty** (TYP-34): BCD value-level: Chrome 117, Firefox false (no support), Safari 26 — matches canon exactly. Confirmed.
- **contrast-color()** (COL-27): MDN https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/contrast-color badge "Baseline 2026 Newly available Since April 2026"; page states "contrast-color() on a royal bluish ( #2277d3 ) background produces black text, which is not readable for small text" — both canon claims confirmed (the canon's exact per-browser versions Chrome 147/Firefox 146/Safari 26 were not extractable from the rendered compat table; marked confirmed-for-status, versions unverified).
- **interpolate-size** (MOT-35, PRF-39): MDN "Limited availability ... not Baseline"; BCD Chrome 129, Firefox false, Safari preview — matches canon "experimental with limited availability". Confirmed.
- **transition-behavior** (MOT-33): MDN badge still "not Baseline because it does not work in some of the most widely-used browsers" — matches canon "limited availability". Confirmed. (BCD lists Chrome 117, Firefox 129, Safari 17.4; MDN's label presumably reflects partial implementation. Noted, no action.)
- **@starting-style** (MOT-33): BCD Chrome 117, Firefox 129, Safari 17.5; MDN repo log says Baseline Aug 2024 — all stable browsers now support; consistent. Confirmed.
- **anchor-name / anchor positioning** (LAY-43): MDN badge "Baseline 2026"; BCD Chrome 125, Firefox 147, Safari 26 — matches canon "Baseline Newly available in January 2026 with Firefox 147" (Firefox 147 confirmed; month Jan 2026 plausible, badge says only 2026). Confirmed with minor date caveat.
- **prefers-reduced-transparency** (A11-46): MDN "Limited availability This feature is not Baseline because it does not work in some of the most widely-used browsers." — matches canon. Confirmed.
- **prefers-contrast** (A11-46, COL-76): MDN "Baseline Widely available ... available across browsers since May 2022." Confirmed.
- **forced-colors** (A11-45): MDN "Baseline Widely available"; the page states "box-shadow is forced to 'none' text-shadow is forced to 'none' background-image is forced to 'none' for values that are not url-based" — matches the canon's correction entry (url() backgrounds survive; shadows dropped). Confirmed.
- **color-scheme** (SYS-21): MDN "Baseline Widely available"; BCD Chrome 81, Firefox 96, Safari 13. Canon says "Baseline since January 2022" — status confirmed; the exact date not re-verified (plausible: last browser Safari 13 Sep 2019 + 30 months = Mar 2022 window; Jan 2022 is within range). Confirmed with date caveat.
- **mask-image** (SUR-28): MDN "Baseline Widely available" today. Canon/disagreement entry says "Baseline since December 2023". Status confirmed; the December 2023 date could not be confirmed from the badge and BCD property-level data showed only Firefox 53 (Chrome/Safari unprefixed support recorded elsewhere). Marked partly verified — date unverified.
- **oklch()** (COL-35): MDN "Baseline Widely available" today. Canon says "Baseline since May 2023" (Chrome 111, Firefox 113, Safari 15.4). Status confirmed; date plausible (Firefox 113 shipped May 2023 = last of the three). Confirmed with date caveat.
- **closedby** (INT-108): BCD html/elements/dialog closedby: Chrome 134, Firefox 141, Opera 119, **Safari 27.3** (version_added, no notes). caniuse.com/mdn-html_elements_dialog_closedby: Safari "27.3 - TP: Supported", 27.2 and below not supported; Safari on iOS no support listed. web-platform-dx explorer: "Safari Not supported ... Baseline availability blocked since July 2025 by Safari". MDN closedBy property page: "Limited availability". WebKit commit 5c29ff6 "Enable Close Watcher API and dialog closedby in stable" (Tim Nguyen). **Finding: the canon's "Safari does not support it" remains true for shipped stable Safari (<= 27.2) as of Dec 2026, but Safari 27.3 TP/beta adds it (GA expected around December 2026 per third-party reporting, unconfirmed by Apple). Patch: add a dated note; re-check when 27.3 goes stable.**
- **size-adjust** (TYP-62): MDN "Baseline Widely available". ascent-override: MDN "Limited availability ... not Baseline" — matches the repo log's Safari note. Confirmed.

## E. Notes for the owner (not rule changes)

1. The brief's `source/canon/*.json`, `source/cred/sources.json` and `source/scripts/` do not exist in the public repo (checked `git ls-files` on origin/main: 136 files, no `source/`). All patches here are written as complete rule objects keyed by topic, ready for the owner's private canon JSON. The generated Markdown was not hand-edited.
2. INT-108 note above is the only support-status correction found so far that changes rule text (a dated caveat), everything else confirmed.
3. WCAG 2.3.3 "motion animation excludes colour and opacity" dfn: verify against the Understanding doc next session (low risk; already recorded in docs/verification/motion.md).