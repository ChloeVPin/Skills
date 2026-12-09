# WP3A — Web standards verification log

Verifier: research subagent (design-rules canon numeric/behavioral claim check).
Date checked for every item: **2026-12-08** (all sources fetched live on this date; browser-compat-data pulled from the `mdn/browser-compat-data` `main` branch, which is the data source MDN renders).

Method note: WCAG claims were checked against the normative text of the fetched W3C Recommendation (tags stripped, sentences verbatim). Baseline/support claims were cross-checked between MDN page banners and BCD JSON. Computed values (contrast ratios, APCA) are marked as computed, with the computation shown.

## Summary table

| # | Claim ID | Verdict | One-line note |
|---|----------|---------|---------------|
| 1 | A11-38 | confirmed | 1.4.3 = 4.5:1 / 3:1 (AA); 1.4.6 = 7:1 / 4.5:1 (AAA) |
| 2 | large-scale dfn | corrected (partial) | dfn says 18 point / 14 point bold only; no px values, no "18.5" rounding in WCAG |
| 3 | COL-23 / A11-41 | confirmed | 1.4.11 (AA) 3:1; inactive components exempt |
| 4 | COL-79 | confirmed | 1.4.6 (AAA) 7:1 / 4.5:1; same exemption structure as 1.4.3 |
| 5 | 2.4.11, 2.4.12, 2.4.13, 2.5.8, 2.5.5, 3.2.6, 3.3.8, 3.3.9 | confirmed | all canon numbers match WCAG 2.2 text (4px-gap example is correct inferred arithmetic) |
| 6 | Core Web Vitals | confirmed | LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at p75; INP successor to FID (2024) |
| 7 | COL-35 (oklch) | confirmed | Chrome 111, Firefox 113, Safari 15.4; Baseline widely available since May 2023 |
| 8 | TYP-34 (text-wrap: pretty) | confirmed | Chrome 117, Safari 26, Firefox none; MDN does warn of negative performance effect |
| 9 | TYP-54 (text-box: trim-both) | confirmed | Chrome 133, Safari 18.2, Firefox 154; Baseline 2026 newly available (since Aug 2026) |
| 10 | COL-27 (contrast-color()) | confirmed | Chrome 147, Firefox 146, Safari 26; Baseline 2026 (since Apr 2026); MDN page itself shows the #2277d3 black-text warning |
| 11 | APCA Lc 58 / WCAG 2.8:1 | confirmed | computed WCAG = 2.8031:1; official apca-w3.js gives Lc −58.41 (magnitude 58; minus = light-on-dark convention) |
| 12 | A11-45 (forced-colors) | confirmed | MDN: box-shadow and text-shadow forced to 'none'; non-url background-image (gradients) forced to 'none' |
| 13 | A11-46 (prefers-contrast / prefers-reduced-transparency) | confirmed | reduced-transparency: Chrome 118, Firefox 113, Safari unsupported; MDN banner "Limited availability" |
| 14 | COL-48 (@supports feature query) | confirmed (syntax) | `(color: oklch(0 0 0))` conforms to MDN's documented declaration syntax; exact example not on MDN page (inferred-valid) |
| 15 | TYP-104 (preload crossorigin) | confirmed | web.dev: preload of fonts requires crossorigin or resource "is downloaded by the browser twice" |
| 16 | 1.4.4 / 1.4.10 canon usage | confirmed | 200% resize; 320 CSS px width / 256 CSS px height reflow; 320px ≡ 400% zoom note |

No version drift: every browser version the canon states still matches the live primary sources as of 2026-12-08.

---

## 1. A11-38 — WCAG contrast ratios

- **Claim as stated:** "WCAG 1.4.3 (AA) requires 4.5:1 for normal text and 3:1 for large text; AAA 1.4.6 is 7:1 and 4.5:1." (canon values line: "WCAG 1.4.3 (AA): 4.5:1 and 3:1. 1.4.6 (AAA): 7:1 and 4.5:1.")
- **Source title:** WCAG 2.2 — Success Criterion 1.4.3 Contrast (Minimum); Success Criterion 1.4.6 Contrast (Enhanced)
- **URL:** https://www.w3.org/TR/WCAG22/#contrast-minimum (and #contrast-enhanced)
- **Supporting sentence (1.4.3):** "The visual presentation of text and images of text has a contrast ratio of at least 4.5:1, except for the following: Large Text — Large-scale text and images of large-scale text have a contrast ratio of at least 3:1"
- **Supporting sentence (1.4.6):** "The visual presentation of text and images of text has a contrast ratio of at least 7:1, except for the following: Large Text — Large-scale text and images of large-scale text have a contrast ratio of at least 4.5:1"
- **Verdict:** confirmed
- **Date checked:** 2026-12-08

## 2. WCAG "large scale" definition (claim 2)

- **Claim as stated:** "WCAG 'large scale' = 18 point (24 CSS px) or 14 point bold (18.66 px, WCAG rounds to about 18.5)."
- **Source title:** WCAG 2.2 — definition "large scale (text)" (dfn-largescale)
- **URL:** https://www.w3.org/TR/WCAG22/#dfn-largescale
- **Supporting sentence:** "with at least 18 point or 14 point bold or font size that would yield equivalent size for Chinese, Japanese and Korean (CJK) fonts"
- **Verdict:** corrected from "18 point (24 CSS px) or 14 point bold (18.66 px, WCAG rounds to about 18.5)" to "the WCAG dfn is stated purely in points — 18 point or 14 point bold (or CJK equivalents)". The CSS conversions are correct arithmetic (1pt = 4/3 px, so 18pt = 24px and 14pt ≈ 18.67px), but they do not appear anywhere in the WCAG 2.2 text — a grep of the full spec for "18.5", "24 pixel", "18.66" returns no matches — and 18.67px rounds to ~18.7, not "about 18.5". The "WCAG rounds to about 18.5" attribution is unsupported.
- **Date checked:** 2026-12-08

## 3. COL-23 / A11-41 — Non-text contrast 3:1

- **Claim as stated:** "WCAG 1.4.11 Non-text Contrast (AA) requires 3:1 for UI component visual boundaries and graphical objects needed to understand content; inactive/disabled controls exempt." (canon: "A border needs 3:1 only where it is what identifies the control. Inactive controls and unmodified browser defaults are exempt.")
- **Source title:** WCAG 2.2 — Success Criterion 1.4.11 Non-text Contrast
- **URL:** https://www.w3.org/TR/WCAG22/#non-text-contrast
- **Supporting sentence:** "The visual presentation of the following have a contrast ratio of at least 3:1 against adjacent color(s): User Interface Components — Visual information required to identify user interface components and states, except for inactive components or where the appearance of the component is determined by the user agent and not modified by the author; Graphical Objects — Parts of graphics required to understand the content, except when a particular presentation of graphics is essential to the information being conveyed."
- **Verdict:** confirmed (canon's "unmodified browser defaults are exempt" matches the "determined by the user agent and not modified by the author" clause)
- **Date checked:** 2026-12-08

## 4. COL-79 — AAA contrast 7:1 / 4.5:1, same exemptions

- **Claim as stated:** "AAA contrast 7:1 normal / 4.5:1 large (1.4.6), same exemptions as 1.4.3." (canon values: "7:1 normal text; 4.5:1 for 18pt or 14pt bold and larger; same exemptions as 1.4.3")
- **Source title:** WCAG 2.2 — Success Criterion 1.4.6 Contrast (Enhanced)
- **URL:** https://www.w3.org/TR/WCAG22/#contrast-enhanced
- **Supporting sentence:** "The visual presentation of text and images of text has a contrast ratio of at least 7:1, except for the following: Large Text — Large-scale text and images of large-scale text have a contrast ratio of at least 4.5:1; Incidental — Text or images of text that are part of an inactive user interface component, that are pure decoration, that are not visible to anyone, or that are part of a picture that contains significant other visual content, have no contrast requirement. Logotypes — Text that is part of a logo or brand name has no contrast requirement."
- **Verdict:** confirmed — 1.4.6 carries the identical three-exemption structure as 1.4.3 (Large Text, Incidental incl. inactive components, Logotypes)
- **Date checked:** 2026-12-08

## 5. WCAG 2.2 criteria as claimed in the canon accessibility rule files

Canon sources read: `research-workspace/skills/plumb/rules/accessibility/keyboard-and-focus.md` (A11-31, A11-32, A11-33) and `pointer-zoom-and-input.md` (A11-48, A11-49, A11-54, A11-56). Verification source for all: WCAG 2.2, https://www.w3.org/TR/WCAG22/

### 5a. 2.4.11 Focus Not Obscured (Minimum) (AA) — canon A11-33

- **Claim as stated:** "WCAG 2.4.11 (AA): the focused element must not be entirely hidden by author-created content."
- **Supporting sentence:** "When a user interface component receives keyboard focus, the component is not entirely hidden due to author-created content."
- **URL:** https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum
- **Verdict:** confirmed

### 5b. 2.4.12 Focus Not Obscured (Enhanced) (AAA) — canon A11-33

- **Claim as stated:** "2.4.12 (AAA) asks that no part of the focused element is hidden."
- **Supporting sentence:** "When a user interface component receives keyboard focus, no part of the component is hidden by author-created content."
- **URL:** https://www.w3.org/TR/WCAG22/#focus-not-obscured-enhanced
- **Verdict:** confirmed

### 5c. 2.4.13 Focus Appearance (AAA) — canon A11-31 / A11-32

- **Claim as stated:** "WCAG 2.4.13 (AAA) asks for an indicator area at least equal to a 2 CSS px thick perimeter of the component" and "2.4.13 (AAA): 3:1 change between the focused and unfocused states."
- **Supporting sentence:** "When the keyboard focus indicator is visible, an area of the focus indicator meets all the following: is at least as large as the area of a 2 CSS pixel thick perimeter of the unfocused component or sub-component, and has a contrast ratio of at least 3:1 between the same pixels in the focused and unfocused states."
- **URL:** https://www.w3.org/TR/WCAG22/#focus-appearance
- **Verdict:** confirmed (both the 2px-perimeter area and the 3:1 state-change contrast)

### 5d. 2.5.8 Target Size (Minimum) (AA) — canon A11-48

- **Claim as stated:** "Make every pointer target at least 24 by 24 CSS px, or keep a 24px clear circle around smaller ones… a 24px circle centred on each undersized target must not touch another target or its circle, so 20px targets need a 4px gap."
- **Supporting sentence:** "The size of the target for pointer inputs is at least 24 by 24 CSS pixels, except when: Spacing — Undersized targets (those less than 24 by 24 CSS pixels) are positioned so that if a 24 CSS pixel diameter circle is centered on the bounding box of each, the circles do not intersect another target or the circle for another undersized target"
- **URL:** https://www.w3.org/TR/WCAG22/#target-size-minimum
- **Verdict:** confirmed. The "20px targets need a 4px gap" figure is not in the spec text but is correct inferred arithmetic: a 24px circle around a 20px target extends 2px beyond each edge, so adjacent circles touch at a 4px inter-target gap. (Exceptions list also matches canon's "unless" line: inline, user-agent control, equivalent, essential.)

### 5e. 2.5.5 Target Size (Enhanced) (AAA) — canon A11-49

- **Claim as stated:** "WCAG 2.5.5 (AAA) 44x44 CSS px"
- **Supporting sentence:** "The size of the target for pointer inputs is at least 44 by 44 CSS pixels except when:"
- **URL:** https://www.w3.org/TR/WCAG22/#target-size-enhanced
- **Verdict:** confirmed

### 5f. 3.2.6 Consistent Help (A) — canon A11-56

- **Claim as stated:** "WCAG 3.2.6 (A). Applies when a help mechanism repeats across pages… The criterion does not require offering help."
- **Supporting sentence:** "If a web page contains any of the following help mechanisms, and those mechanisms are repeated on multiple web pages within a set of web pages, they occur in the same order relative to other page content, unless a change is initiated by the user"
- **URL:** https://www.w3.org/TR/WCAG22/#consistent-help
- **Verdict:** confirmed (Level A, "New" in 2.2; canon's four mechanism names match: human contact details, human contact mechanism, self-help option, fully automated contact mechanism)

### 5g. 3.3.8 Accessible Authentication (Minimum) (AA) and 3.3.9 (Enhanced) (AAA) — canon A11-54

- **Claim as stated:** "WCAG 3.3.8 (AA). Object-recognition and personal-content tests pass at AA and fail 3.3.9 (AAA)."
- **Supporting sentence (3.3.8):** "A cognitive function test (such as remembering a password or solving a puzzle) is not required for any step in an authentication process unless that step provides at least one of the following: Alternative… Mechanism… Object Recognition — The cognitive function test is to recognize objects. Personal Content — The cognitive function test is to identify non-text content the user provided to the website."
- **Supporting sentence (3.3.9):** same opening, but the exception list contains only "Alternative" and "Mechanism" (object recognition and personal content are not exempted at AAA).
- **URL:** https://www.w3.org/TR/WCAG22/#accessible-authentication-minimum and #accessible-authentication-enhanced
- **Verdict:** confirmed (3.3.8 Note 2 also cites password managers and copy/paste, matching the canon's guidance)

## 6. Core Web Vitals thresholds

- **Claim as stated:** "LCP ≤ 2.5 s, INP ≤ 200 ms (replacing FID), CLS ≤ 0.1 at the 75th percentile."
- **Source title:** Web Vitals (web.dev, Philip Walton; last updated October 31, 2024)
- **URL:** https://web.dev/articles/vitals
- **Supporting sentence:** "To provide a good user experience, LCP should occur within 2.5 seconds of when the page first starts loading… pages should have a INP of 200 milliseconds or less… pages should maintain a CLS of 0.1. or less." plus "a good threshold to measure is the 75th percentile of page loads, segmented across mobile and desktop devices."
- **FID replacement, same page:** "This is exactly what happened to FID as INP became a stable Core Web Vital metric in 2024."
- **Source title (corroborating):** Interaction to Next Paint (INP) (web.dev)
- **URL:** https://web.dev/articles/inp
- **Supporting sentence:** "INP is the successor metric to First Input Delay (FID)."
- **Verdict:** confirmed
- **Date checked:** 2026-12-08

## 7. COL-35 — oklch() support and Baseline

- **Claim as stated:** "oklch() support Chrome 111, Firefox 113, Safari 15.4, Baseline since May 2023."
- **Source title:** MDN — oklch() (CSS function), Baseline banner + browser compatibility data
- **URL:** https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch
- **Supporting sentence (MDN Baseline banner):** "Baseline — Widely available. This feature is well established and works across many devices and browser versions. It's been available across browsers since May 2023."
- **Supporting data (browser-compat-data, css/types/color.json → oklch):** chrome "111", firefox "113", safari "15.4" (edge/opera mirror). Raw data URL fetched: https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/color.json
- **Verdict:** confirmed (all four versions match live sources as of 2026-12-08)
- **Date checked:** 2026-12-08

## 8. TYP-34 — text-wrap: pretty support and MDN performance warning

- **Claim as stated:** "Chrome 117, Safari 26, Firefox no support… MDN warns pretty is slower than normal wrapping." (canon: "MDN warns that pretty is slower than the default algorithm.")
- **Source title:** MDN — text-wrap (browser compatibility data + usage notes)
- **URL:** https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap ; data: https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/text-wrap.json
- **Supporting data (BCD, css.properties.text-wrap.pretty):** chrome "117", firefox false, safari "26". (For contrast, the `balance` value is safari "17.5" — the canon's Safari 26 figure is specific to `pretty` and correct.)
- **Supporting sentence (MDN):** "For longer sections of text, text-wrap: pretty can be used. Note that pretty has a negative effect on performance, so it should be only used for longer blocks of text when the layout is more important than speed."
- **Verdict:** confirmed — all three version claims and the MDN warning check out (MDN's wording is "negative effect on performance", i.e., slower than the default algorithm)
- **Date checked:** 2026-12-08

## 9. TYP-54 — text-box: trim-both support and Baseline

- **Claim as stated:** "text-box: trim-both… (Chrome 133, Safari 18.2, Firefox 154; Baseline newly available in 2026)."
- **Source title:** MDN — text-box (CSS property), Baseline banner + browser compatibility data
- **URL:** https://developer.mozilla.org/en-US/docs/Web/CSS/text-box ; data: https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/properties/text-box.json
- **Supporting sentence (MDN Baseline banner):** "Baseline 2026 — Newly available. Since August 2026, this feature works across the latest devices and browser versions. This feature might not work in older devices or browsers."
- **Supporting data (BCD, css.properties.text-box.trim-both):** chrome "133", safari "18.2", firefox "154".
- **Verdict:** confirmed (Baseline "newly available in 2026" is precise: since August 2026)
- **Date checked:** 2026-12-08

## 10. COL-27 — contrast-color() Baseline and the #2277d3 example

- **Claim as stated:** "contrast-color()… is Baseline 2026 (Chrome 147, Firefox 146, Safari 26); MDN shows it picking unreadable black on #2277d3."
- **Source title:** MDN — contrast-color() (CSS function), Baseline banner, warning text + browser compatibility data
- **URL:** https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/contrast-color ; data: https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/types/color.json
- **Supporting sentence (MDN Baseline banner):** "Baseline 2026 — Newly available. Since April 2026, this feature works across the latest devices and browser versions."
- **Supporting data (BCD, css.types.color.contrast-color):** chrome "147", firefox "146", safari "26".
- **Supporting sentence (MDN warning — the example is on the page, not inferred):** "Warning: WCAG AA (4.5:1) contrast is not capable of producing clearly readable text in all cases. Mid-tone background colors generally don't provide enough contrast with either black or white foreground. For example, contrast-color() on a royal bluish (#2277d3) background produces black text, which is not readable for small text."
- **Corroborating computation (verifier-computed, WCAG relative-luminance formula):** #2277d3 → linear RGB (0.01600, 0.18447, 0.65141), L = 0.18237; contrast with black = (0.18237+0.05)/0.05 = 4.6474:1; with white = 1.05/(0.18237+0.05) = 4.5187:1. Black wins by a hair, so contrast-color() indeed returns black on this fill — consistent with MDN's statement.
- **Extra canon numbers in the same COL-27 values line (also verifier-computed, exact matches):** oklch(65% 0 0) is a neutral gray whose linear RGB = 0.65³ = 0.274625 = WCAG luminance; black = 6.4925:1 ("black 6.49:1" ✓), white = 3.2345:1 ("white 3.23:1" ✓). Neutral crossover where both equal: (Y+0.05)² = 0.0525 → Y = 0.179129 → OKLCH L = Y^(1/3) = 0.5637 ("near L 0.56" ✓).
- **Verdict:** confirmed
- **Date checked:** 2026-12-08

## 11. COL-27 — APCA claim: white on #f97316 is Lc 58 but WCAG 2.8:1

- **Claim as stated:** "APCA Lc is a second reading, never a pass on its own: white on #f97316 is Lc 58 but 2.8:1."
- **WCAG part (verifier-computed from the WCAG 2.x relative-luminance formula):** #f97316 → sRGB (249, 115, 22) → linear (0.94731, 0.17144, 0.00802) → L = 0.2126·0.94731 + 0.7152·0.17144 + 0.0722·0.00802 = 0.32459. Contrast vs white (L=1.0): (1.0+0.05)/(0.32459+0.05) = **2.8031:1** ≈ the canon's 2.8:1. ✓
- **APCA part (computed with the official algorithm):** fetched the APCA W3 implementation served by the official site, https://apcacontrast.com/JS/apca-w3.js, and ran it in node: `sRGBtoY([255,255,255])` = 1.00000, `sRGBtoY([249,115,22])` = 0.30684, `APCAcontrast(1.0, 0.30684)` = **−58.41**.
- **Source title:** APCA Contrast Calculator / apca-w3.js (Myndex Research)
- **URL:** https://apcacontrast.com/ (script: https://apcacontrast.com/JS/apca-w3.js)
- **Supporting sentence (apcacontrast.com):** "APCA reports lightness contrast as an Lc value from Lc 0 to Lc 106 for dark text on a light background, and Lc 0 to Lc -108 for light text on a dark background (dark mode). The minus sign merely indicates negative contrast, which means light text on a dark background."
- **Verdict:** confirmed, with one precision note — the algorithm's signed output for white-on-orange is **−58.4** (light text on darker background), so the canon's "Lc 58" is correct as a magnitude; if the canon ever needs signed values, the sign convention should be stated. The fetched script's own header also says "Public Beta", consistent with the canon's "Its own documentation calls it beta".
- **Date checked:** 2026-12-08

## 12. A11-45 — forced-colors mode behavior

- **Claim as stated:** "Colours are replaced with system colours, box-shadow and text-shadow are forced to none, and gradient backgrounds are removed, so state needs a border or outline."
- **Source title:** MDN — @media: forced-colors (CSS media feature), "Properties affected by forced-color mode"
- **URL:** https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors
- **Supporting sentence:** "Additionally the following properties have special behavior in forced colors mode: box-shadow is forced to 'none' — text-shadow is forced to 'none' — background-image is forced to 'none' for values that are not url-based" (gradients are not url-based, hence removed; and separately, "In forced colors mode, the values of the following properties are treated as if they have no author-level values specified" — color, background-color, border-color, outline-color, etc., selected "from the set of system colors").
- **Verdict:** confirmed
- **Date checked:** 2026-12-08

## 13. A11-46 — prefers-contrast / prefers-reduced-transparency availability

- **Claim as stated:** "Under prefers-reduced-transparency: reduce, make translucent surfaces solid and drop backdrop-filter; the query has limited browser availability, so treat it as an enhancement." (Canon also says to honour prefers-contrast: more.)
- **Source title:** MDN — @media: prefers-reduced-transparency (Baseline banner) + browser compatibility data
- **URL:** https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency ; data: https://raw.githubusercontent.com/mdn/browser-compat-data/main/css/at-rules/media.json
- **Supporting sentence (MDN banner):** "Limited availability — This feature is not Baseline because it does not work in some of the most widely-used browsers."
- **Supporting data (BCD):** prefers-reduced-transparency — chrome "118", firefox "113", safari false (unsupported). prefers-contrast — chrome "96", firefox "101", safari "14.1" (broadly available, so the canon's "honour prefers-contrast: more" is safe everywhere; the limited-availability caveat applies only to reduced-transparency, exactly as the canon scopes it).
- **Verdict:** confirmed (as of 2026-12-08 Safari still lacks prefers-reduced-transparency)
- **Date checked:** 2026-12-08

## 14. COL-48 — "@supports (color: oklch(0 0 0))" syntax

- **Claim as stated:** "@supports (color: oklch(0 0 0)) { ... }" as a valid feature query for oklch support detection.
- **Source title:** MDN — @supports (CSS at-rule), "Syntax" / "Declaration syntax"
- **URL:** https://developer.mozilla.org/en-US/docs/Web/CSS/@supports
- **Supporting sentence:** "Supports conditions can use either a <property>: <value> declaration syntax or a <function()> syntax." and "The declaration syntax checks if a browser supports the specified <property>: <value> declaration. The declaration must be surrounded by parentheses." (MDN's own example is `@supports (transform-origin: 5% 5%)`.)
- **Verdict:** confirmed — the query is a well-formed `<property>: <value>` declaration (`color` property, `oklch(0 0 0)` value, which is valid per the oklch() page's syntax: L number/percentage, C number, H number/none). Note: this exact oklch example does not appear on MDN's @supports page (0 matches for "oklch" in the fetched text), so the specific instance is inferred-valid from the documented grammar rather than quoted from MDN.
- **Date checked:** 2026-12-08

## 15. TYP-104 — font preload requires crossorigin

- **Claim as stated:** "<link rel=preload as=font> must carry crossorigin to actually preload a font (otherwise double-fetch)." (canon values line shows `crossorigin` on both the preload and the preconnect hints.)
- **Source title:** web.dev Learn — Assist the browser with resource hints
- **URL:** https://web.dev/learn/performance/resource-hints
- **Supporting sentence:** "Similarly to preconnect, the preload directive requires the crossorigin attribute if you are preloading a CORS resource—such as fonts. If you don't add the crossorigin attribute—or add it for non-CORS requests—then the resource is downloaded by the browser twice, wasting bandwidth that could have been better spent on other resources."
- **Corroborating source:** MDN — rel=preload (HTML attribute), https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/rel/preload — "one interesting case where this applies is font files. Because of various reasons, these have to be fetched using anonymous-mode CORS", and its font example carries `crossorigin` on every font preload link: "we are also providing the crossorigin attribute to make sure the preload's CORS mode matches the eventual font resource request." (Note: the standalone MDN `crossorigin` attribute page no longer carries the font note; the preload page and web.dev do.)
- **Verdict:** confirmed
- **Date checked:** 2026-12-08

## 16. WCAG 1.4.4 Resize Text and 1.4.10 Reflow as used by the canon

Canon sources: `pointer-zoom-and-input.md` A11-51 ("WCAG 1.4.4 (AA)" for not disabling zoom), A11-52 ("Make the page reflow at 320 CSS px wide and at 400% zoom… WCAG 1.4.10 (AA): no two-dimensional scrolling at a width of 320 CSS px, or at a height of 256 CSS px"), A11-53 ("WCAG 1.4.4 (AA) requires text to resize to 200% without loss").

- **Source title:** WCAG 2.2 — Success Criterion 1.4.4 Resize Text; Success Criterion 1.4.10 Reflow
- **URL:** https://www.w3.org/TR/WCAG22/#resize-text and #reflow
- **Supporting sentence (1.4.4):** "Except for captions and images of text, text can be resized without assistive technology up to 200 percent without loss of content or functionality."
- **Supporting sentence (1.4.10):** "Content can be presented without loss of information or functionality, and without requiring scrolling in two dimensions for: Vertical scrolling content at a width equivalent to 320 CSS pixels; Horizontal scrolling content at a height equivalent to 256 CSS pixels." plus Note 1: "320 CSS pixels is equivalent to a starting viewport width of 1280 CSS pixels wide at 400% zoom."
- **Verdict:** confirmed — the canon's 200% resize figure, the 320 CSS px / 256 CSS px reflow figures, and its 400%-zoom equivalence all match the spec (1.4.10 Note 2 also matches the canon's "Tables, maps and code may scroll inside their own container" exception for two-dimensional-layout content)
- **Date checked:** 2026-12-08

---

## Unresolved / caveats

- Nothing came back unverified. The only corrections/nuances: claim 2's px attributions (WCAG dfn is points-only; "about 18.5" is not WCAG's), and claim 11's APCA sign convention (official algorithm outputs −58.4 for white-on-#f97316; canon's "58" is the magnitude).
- BCD `main`-branch data and MDN banners were fetched live on 2026-12-08; if the canon is re-checked later, Safari's missing prefers-reduced-transparency support and the Firefox 154 / Chrome 147 / Safari 26 floor versions are the items most likely to have moved.

---

## Addendum (owner agent, 2026-12-08): claim 2 verdict revised — A11-39 CONFIRMED, not corrected

The subagent grepped only the normative WCAG 2.2 spec, which is points-only. The
Understanding document for 1.4.3 (non-normative, but it is the document WCAG points
readers to for exactly this conversion) states verbatim:

"Point sizes are based on the CSS pt size as defined in CSS3 Values. The ratio between
sizes in points and CSS pixels is 1pt = 1.333px, therefore 14pt and 18pt are equivalent
to approximately 18.5px and 24px."

URL: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html (fetched 2026-12-08)

So the canon's "14pt bold = 18.67 CSS px, which WCAG rounds to about 18.5" is supported:
18.67 is the exact 14 x 4/3 conversion, and "about 18.5" is WCAG's own rounding in the
Understanding doc. Verdict: confirmed, with the note that the px figures come from the
Understanding document, not the normative text. No patch to A11-39.

## Addendum: COL-48 tested (2026-12-08)

The inferred-valid verdict for `@supports (color: oklch(0 0 0))` was tested in the browser pane (Chromium): `CSS.supports('color: oklch(0 0 0)')` returns true, the stylesheet keeps the condition text "(color: oklch(0 0 0))", and a rule inside the block applies. A malformed form, `oklch(0 0 0 0)`, does not match. Verdict: confirmed by test.

