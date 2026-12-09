# Evidence additions

One entry per changed or flagged rule: ID, source title, URL, and the supporting sentence as recorded in this pass's notes. Dates are all 2026-12-08 unless noted. Notes files: `notes/self-verification.md`, `notes/wp1-verdicts.md`, `notes/wp3a-web-standards.md`, `notes/wp3b-platform-guidance.md`, `notes/wp4-source-audit.md`.

## A. Reference-URL patches for docs/evidence.md (dead links found this pass)

The three.js manual's `/manual/en/<name>.html` links now 404. Each page is still served directly at `/manual/pages/<name>.html` (the same file as `manual/pages/` in mrdoob/three.js); all three were read on 2026-12-08 and support the rules (open-questions.md, second round). Replacements, also in `patches/evidence.md.diff`:

| Rule | Dead URL in evidence.md | Live route |
|---|---|---|
| VIS-48 | https://threejs.org/manual/en/color-management.html | https://threejs.org/manual/pages/color-management.html |
| VIS-49 (second ref) | https://threejs.org/manual/en/color-management.html | https://threejs.org/manual/pages/color-management.html |
| VIS-67 | https://threejs.org/manual/en/responsive.html | https://threejs.org/manual/pages/responsive.html |
| VIS-74 | https://threejs.org/manual/en/how-to-dispose-of-objects.html | https://threejs.org/manual/pages/how-to-dispose-of-objects.html |
| VIS-75 | https://threejs.org/manual/en/color-management.html | https://threejs.org/manual/pages/color-management.html |

Checked: https://threejs.org/docs/pages/OutputPass.html (VIS-49's first ref) still returns 200. The old `/manual/en/` links return 404; the `/manual/pages/` URLs return 200 with the full page.

## B. Rules whose `std` reference status changed the verdict (flags, no rule-text change)

| Rule | Source title | URL | Supporting sentence (from notes) | Verdict |
|---|---|---|---|---|
| SYS-73, SYS-111, SYS-112, SYS-113, SYS-114 | Design Tokens Format Module 2025.10 (Draft Community Group Report, 08 Sep 2026) | https://www.designtokens.org/tr/drafts/format/ | "It is not a W3C Standard nor is it on the W3C Standards Track ... Do not reference this version as authoritative in any way." Content matches: "token and group names MUST NOT begin with the `$` character"; "Tools MUST detect and throw an error on circular references"; "$deprecated property MAY be used to mark a token as deprecated" | partly supported — draft-status flag (open-questions.md item 2) |
| INT-98 (must) | The Idempotency-Key HTTP Header Field, draft-ietf-httpapi-idempotency-key-header-07 | https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-07.html | "the request timed out. The client is left uncertain about the status of the resource." Status block: "Expires: 18 April 2026"; "It is inappropriate to use Internet-Drafts as reference material or to cite them other than as 'work in progress.'" | partly supported — expired-draft flag (open-questions.md item 1) |
| UXF-98 | App Review Guideline 5.1.1(v) - Offering account deletion in your app | https://developer.apple.com/support/offering-account-deletion-in-your-app | "Apps submitted to the App Store that support account creation must also let people initiate deletion of their account within the app."; "apps that make it unnecessarily difficult for someone to delete their account will not pass review." | supported (core); the "no more steps than sign-up" test stays a practitioner yardstick (already recorded in disagreements.md) |
| UXF-107, WRI-43 | FTC Announces Final Rule Banning Fake Reviews and Testimonials (14 Aug 2024) | https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials | "The Federal Trade Commission today announced a final rule ... prohibiting their sale or purchase and allow the agency to seek civil penalties against knowing violators." | supported (binding rule, 16 CFR Part 465) |
| UXF-98 (second ref) | FTC Report Shows Rise in Sophisticated Dark Patterns (2022) | https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers | Page title confirmed live via fetch tool (curl is bot-blocked with a misleading 404; the fetch tool loads it) | supported |
| SYS-105, SYS-124 | The Open Graph protocol | https://ogp.me/ | "The four required properties for every page are: og:title, og:type, og:image, og:url"; "If the page specifies an og:image it should specify og:image:alt."; "originally created at Facebook" | supported; community-protocol flag (not a W3C/IETF standard) |

## C. Re-verifications that strengthen existing evidence entries (no change needed)

Selected entries where this pass fetched the primary source and the canon's number or behaviour matches. Full list with verbatim sentences is in notes/wp3a-web-standards.md and notes/wp3b-platform-guidance.md.

| Rule | Source | URL | Sentence (abridged; full in notes) | Verdict |
|---|---|---|---|---|
| A11-38, COL-22, COL-79 | WCAG 2.2 SC 1.4.3 / 1.4.6 | https://www.w3.org/TR/WCAG22/#contrast-minimum | "at least 4.5:1 ... Large-scale text ... at least 3:1"; "at least 7:1 ... at least 4.5:1" | confirmed |
| A11-39 | WCAG 2.2 dfn + Understanding 1.4.3 | https://www.w3.org/TR/WCAG22/#dfn-largescale ; https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html | dfn: "at least 18 point or 14 point bold"; Understanding: "1pt = 1.333px, therefore 14pt and 18pt are equivalent to approximately 18.5px and 24px" | confirmed (the "about 18.5" rounding is WCAG's own, in the Understanding doc) |
| A11-41, COL-23 | WCAG 2.2 SC 1.4.11 | https://www.w3.org/TR/WCAG22/#non-text-contrast | "at least 3:1 against adjacent color(s) ... except for inactive components" | confirmed |
| INT-15, A11-48, A11-49 | WCAG 2.2 SC 2.5.8 / 2.5.5 | https://www.w3.org/TR/WCAG22/#target-size-minimum | "at least 24 by 24 CSS pixels" (AA); "at least 44 by 44 CSS pixels" (AAA) | confirmed |
| LAY-93, A11-52 | WCAG 2.2 SC 1.4.10 | https://www.w3.org/TR/WCAG22/#reflow | "width equivalent to 320 CSS pixels"; Note 1: "equivalent to a starting viewport width of 1280 CSS pixels wide at 400% zoom" | confirmed |
| MOT-117, A11-61 | WCAG 2.2 SC 2.2.2 | https://www.w3.org/TR/WCAG22/#pause-stop-hide | "lasts more than five seconds ... unless the movement [is essential]" | confirmed |
| MOT-73, MOT-125, A11-57 | WCAG 2.2 SC 2.3.3 | https://www.w3.org/TR/WCAG22/ | "Animation from Interactions (Level AAA)" | confirmed (definition-exclusion sentence not re-found this pass — open-questions.md item 7) |
| PRF-01 | web.dev Web Vitals | https://web.dev/articles/vitals | "LCP should occur within 2.5 seconds ... INP of 200 milliseconds or less ... CLS of 0.1. or less ... 75th percentile" | confirmed |
| COL-35 | MDN oklch() | https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch | "available across browsers since May 2023"; BCD Chrome 111 / Firefox 113 / Safari 15.4 | confirmed |
| TYP-34 | MDN text-wrap + BCD | https://developer.mozilla.org/en-US/docs/Web/CSS/text-wrap | "pretty has a negative effect on performance"; BCD pretty: Chrome 117, Firefox false, Safari 26 | confirmed |
| TYP-54 | MDN text-box + BCD | https://developer.mozilla.org/en-US/docs/Web/CSS/text-box | "Baseline 2026 — Newly available. Since August 2026"; BCD Chrome 133 / Safari 18.2 / Firefox 154 | confirmed |
| COL-27 | MDN contrast-color() + BCD + computation | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/contrast-color | "Baseline 2026 — Newly available. Since April 2026"; "contrast-color() on a royal bluish (#2277d3) background produces black text, which is not readable for small text"; computed WCAG white-on-#f97316 = 2.8031:1; APCA apca-w3.js = −58.41 | confirmed (sign-convention note in open-questions.md item 3) |
| A11-45 | MDN forced-colors | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors | "box-shadow is forced to 'none' — text-shadow is forced to 'none' — background-image is forced to 'none' for values that are not url-based" | confirmed |
| A11-46 | MDN prefers-reduced-transparency / prefers-contrast + BCD | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency | "Limited availability — This feature is not Baseline"; BCD: Safari unsupported for reduced-transparency; prefers-contrast Chrome 96 / Firefox 101 / Safari 14.1 | confirmed |
| INT-108 | BCD dialog closedby + caniuse + MDN | https://raw.githubusercontent.com/mdn/browser-compat-data/main/html/elements/dialog.json ; https://caniuse.com/mdn-html_elements_dialog_closedby | BCD Safari "27.3"; caniuse "27.3 - TP: Supported"; MDN closedBy "Limited availability" | confirmed for stable Safari ≤ 27.2; dated re-check note proposed (open-questions.md item 5) |
| MOT-105, MOT-108 | MDN animation-timeline | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline | "Baseline 2026 Newly available" | confirmed (month unverified) |
| MOT-33, MOT-35, PRF-39 | MDN transition-behavior / interpolate-size + BCD | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interpolate-size | interpolate-size: "Limited availability"; BCD Chrome 129, Firefox false, Safari preview; transition-behavior still not Baseline | confirmed |
| LAY-43 | MDN anchor-name + BCD | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/anchor-name | "Baseline 2026"; BCD Chrome 125 / Firefox 147 / Safari 26 | confirmed (Firefox 147 exact; month unverified) |
| TYP-62 | MDN size-adjust / ascent-override | https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/size-adjust | size-adjust "Baseline Widely available"; ascent-override "Limited availability" | confirmed |
| COL-88 | Apple HIG Color | https://developer.apple.com/design/human-interface-guidelines/color.md | "Avoid hard-coding system color values in your app. Documented color values are for your reference ... may fluctuate from release to release" | confirmed |
| TYP-95 | Apple HIG Typography (macOS/tvOS tables) | https://developer.apple.com/design/human-interface-guidelines/typography.md | every size/leading pair in the canon matches the tables exactly | confirmed |
| TYP-106 | Apple HIG Typography | same | "Prioritize important content when responding to text-size changes"; "keep primary elements toward the top of a view" | confirmed |
| TYP-107 | Apple HIG Typography | same | "avoid Ultralight, Thin, and Light font weights, which can be difficult to see" | confirmed |
| COL-91 | Apple HIG Color | https://developer.apple.com/design/human-interface-guidelines/color.md | "In bright surroundings, colors look darker and more muted. In dark environments, colors appear bright and saturated."; "Gradients that use P3 colors can also sometimes appear clipped on sRGB displays." | confirmed |
| COL-89 | Apple HIG Color (Liquid Glass) | same | "To emphasize primary actions, apply color to the background rather than to symbols or text ... Refrain from adding color to the background of multiple controls."; "prefer a monochromatic appearance for toolbars and tab bars" over colourful content | confirmed |
| SUR-74 | Apple HIG Icons | https://developer.apple.com/design/human-interface-guidelines/icons.md | 80%/10% margin sentence is in the macOS document-icons section, not general interface icons; visual-weight resizing is general | confirmed with scope correction (recorded, no rule change proposed) |
| INT-13, INT-14 | Apple HIG Buttons / Alerts | https://developer.apple.com/design/human-interface-guidelines/buttons.md ; .../alerts.md | "Keep the number of prominent buttons to one or two per view."; "Use the destructive style to identify a button that performs a destructive action people didn't deliberately choose." | confirmed |
| WRI-16 | Apple HIG Menus / Buttons | https://developer.apple.com/design/human-interface-guidelines/menus.md | "Append an ellipsis to a menu item's label when the action requires more information"; "'Checkout' could change to 'Checking out…'" | confirmed |
| UXF-101 | Apple HIG Managing notifications | https://developer.apple.com/design/human-interface-guidelines/managing-notifications.md | "Never use the Time Sensitive interruption level to send a marketing notification." | confirmed |
| PRF-81 | WWDC 2019 session 423 + Apple HIG Launching | https://developer.apple.com/videos/play/wwdc2019/423/ ; https://developer.apple.com/design/human-interface-guidelines/launching.md | "rendering our first frame within 400 milliseconds"; "don't include logos or other branding elements unless they're a fixed part of your app's first screen" | confirmed (400ms is a WWDC stated goal for the first frame) |
| MOT-08 | Apple HIG Motion | https://developer.apple.com/design/human-interface-guidelines/motion.md | "avoid showing an oscillation that has a frequency of around 0.2 Hz" | confirmed (visionOS section; scope note, open-questions.md item 12) |
| MOT-50 | Animate with springs (WWDC23 session 10158) | https://developer.apple.com/videos/play/wwdc2023/10158/ | "When you're not sure, use a spring with bounce 0"; "you should be cautious about using values higher than around 0.4" | confirmed (the canon already cites this session) |
| MOT-132 | Material Components for Android: Motion.md | https://github.com/material-components/material-components-android/blob/master/docs/theming/Motion.md | "motionEasingStandardInterpolator \| cubic-bezier: 0.2, 0, 0, 1"; decelerate "0, 0, 0, 1"; accelerate "0.3, 0, 1, 1"; emphasized decelerate "0.05, 0.7, 0.1, 1"; emphasized accelerate "0.3, 0, 0.8, 0.15" | confirmed, all values exact |
| MOT-104 | WAI-ARIA APG: Carousel pattern | https://www.w3.org/WAI/ARIA/apg/patterns/carousel/ | "If the carousel can automatically rotate, it also: Has a button for stopping and restarting rotation." | confirmed |
| UXF-25, LAY-96 | Android Developers: Layouts and navigation patterns | https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns | "The navigation bar can hold three to five navigation destinations across the same hierarchy level." | confirmed (both bounds, first-party) |
| UXF-25, LAY-96 | Apple HIG Tab bars | https://developer.apple.com/design/human-interface-guidelines/tab-bars.md | "aim for a default list of five or fewer"; the More tab "makes it harder for people to reach and notice content" | confirmed |
| UXF-63 | NN/g: How Many Test Users in a Usability Study? | https://www.nngroup.com/articles/how-many-test-users/ | "you'll need close to 5 users per group. Typically, you can get away with 3–4 users per group" | confirmed |
| LAY-104 | Android Developers: Use window size classes | https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes | breakpoint table: compact < 600dp, medium 600–840, expanded 840–1200, large 1200–1600, extra-large ≥ 1600dp | confirmed; cited URL live |
| LAY-20, LAY-22 | GOV.UK Design System: Layout / Table | https://design-system.service.gov.uk/styles/layout/ ; https://design-system.service.gov.uk/components/table/ | "This would usually mean no more than 75 characters per line."; "align the numbers to the right in table cells" | confirmed |
| INT-09 | GOV.UK Design System: Button | https://design-system.service.gov.uk/components/button/ | "Disabled buttons have poor contrast and can confuse some users, so avoid them if possible." | confirmed |
| INT-41 | Apple HIG Entering data / Sheets | https://developer.apple.com/design/human-interface-guidelines/entering-data.md ; .../sheets.md | "make the button available only after people enter the data you require"; Sheets illustrates "an inactive Done button" on the first and middle steps | confirmed for Continue; Done by illustration only (open-questions.md item 13) |
| INT-68 | WAI-ARIA APG: Slider pattern | https://www.w3.org/WAI/ARIA/apg/patterns/slider/ | "Page Up (Optional)"; "Page Down (Optional)" | confirmed |
| INT-90, INT-120 | GOV.UK Design System: Select / Radios | https://design-system.service.gov.uk/components/select/ ; .../radios/ | "should only be used as a last resort in public-facing services"; "Do not pre-select radio options" | confirmed |
| INT-111 | WAI-ARIA APG: Tooltip pattern | https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/ | "This design pattern is work in progress; it does not yet have task force consensus." | confirmed |
| INT-112 | WAI-ARIA APG: Menu pattern | https://www.w3.org/WAI/ARIA/apg/patterns/menu/ | "keyboard focus is placed on the first item"; "Disabled menu items are focusable but cannot be activated." | confirmed |
| INT-43, WRI-26 | GOV.UK Design System: Error summary | https://design-system.service.gov.uk/components/error-summary/ | "You must: move keyboard focus to the error summary" | confirmed |
| A11-29 | WAI-ARIA APG: Tabs pattern | https://www.w3.org/WAI/ARIA/apg/patterns/tabs/ | "tabs activate automatically when they receive focus as long as their associated tab panels are displayed without noticeable latency" | confirmed |
| INT-51, PRF-09 | NN/g: Response Times, The 3 Important Limits | https://www.nngroup.com/articles/response-times-3-important-limits/ | "percent-done progress indicators should be used for operations taking more than about 10 seconds" | confirmed (0.1 / 1 / 10 s limits) |
| PRO-68 | NN/g: Parallel and Iterative Design | https://www.nngroup.com/articles/parallel-and-iterative-design/ | merged design "measured usability was 70% higher"; picking the best "56% higher" | confirmed |
| SUR-17 | Android Developers: Material Design 3 in Compose | https://developer.android.com/develop/ui/compose/designsystems/material3 | "Elevation overlays in dark themes have also changed to tonal color overlays in Material 3." | confirmed |

## D. The 97 check additions (WP2)

No new sources: these patches fill missing `check:` lines on existing rules (six `must`: COL-88, COL-90, TYP-29, WRI-03, WRI-07, WRI-24; plus 91 others). Each check tests the rule as written, in the house style (grep, query, measurement or rendered-state test). The complete rule objects with `change: "corrected"` and per-rule reasons are in `patches/<topic>.json`. Evidence for the two `must/std` colour rules among them: COL-88 (Apple HIG Color, row above) and COL-90 (Material 3 colour system, pending WP3b's developer.android.com verdict — see notes/wp3b-platform-guidance.md).

## E. WP1 full pass (2026-12-08): sources

### E1. Evidence for the six value corrections

| Rule | Source | URL | Supporting text | Patch |
|---|---|---|---|---|
| SYS-108 (must) | MDN browser-compat-data, manifest members | https://raw.githubusercontent.com/mdn/browser-compat-data/main/manifests/webapp/theme_color.json | theme_color: safari_ios `version_added` "15". background_color and orientation: safari false, safari_ios mirrors it. icons, safari_ios note: "Only used when no apple-touch-icon is present and either \"purpose\" is set to \"any\" or \"purpose\" is not specified." | patches/systems.json |
| TYP-61 | CSS Fonts Module Level 4, font-display | https://www.w3.org/TR/css-fonts-4/ | "swap Gives the font face an extremely small block period (100ms or less is recommended in most cases) and an infinite swap period." | patches/typography.json |
| VIS-64 | web.dev, Largest Contentful Paint (updated 4 Sep 2025) | https://web.dev/articles/lcp | "<video> elements (the poster image load time or first frame presentation time for videos is used—whichever is earlier)" | patches/visual.json |
| VIS-64 (check) | Lighthouse docs, Use video formats for animated content | https://developer.chrome.com/docs/lighthouse/performance/efficient-animated-content | "Warning: This audit has moved into the Improve image delivery insight as of Lighthouse 13." | patches/visual.json |
| PRF-93, PRF-53 | Lighthouse docs, Avoid an excessive DOM size; DevTools source | https://developer.chrome.com/docs/lighthouse/performance/dom-size ; https://raw.githubusercontent.com/ChromeDevTools/devtools-frontend/main/front_end/models/trace/insights/DOMSize.ts | "Warning: This audit has moved into the Optimize DOM size insight as of Lighthouse 13." DOMSize.ts thresholds: 40ms duration, 100 layout objects, 300 style-recalc elements; no node count. | patches/performance.json |
| PRF-97 | Lighthouse docs, Enable text compression; DevTools source | https://developer.chrome.com/docs/lighthouse/performance/uses-text-compression ; https://raw.githubusercontent.com/ChromeDevTools/devtools-frontend/main/front_end/models/trace/insights/DocumentLatency.ts | "Warning: This audit has moved into the Document request latency insight as of Lighthouse 13." DocumentLatency.ts: `IGNORE_THRESHOLD_IN_BYTES = 1400`; "the estimated gzip savings are always more than 10%, so there is no percent threshold"; computed for the document request only. | patches/performance.json |

### E2. Uncited primary sources that settled a verdict (candidates for docs/evidence.md)

Each was read on 2026-12-08 and is quoted in the named batch notes. Library and practitioner pages the readers also opened (ICU user guide, Lighthouse variability doc, WWDC 2019 session 423) are left out: they are not std-grade.

| Rules | Source | URL |
|---|---|---|
| INT-35 | HTML Standard, the input element: "The placeholder attribute should not be used as an alternative to a label." | https://html.spec.whatwg.org/multipage/input.html |
| PRF-19 | HTML Standard, rendering (width/height map to aspect-ratio for img and video) | https://html.spec.whatwg.org/multipage/rendering.html |
| PRF-42 | CSS Will Change Module Level 1 | https://www.w3.org/TR/css-will-change-1/ |
| LAY-42 | CSS Values and Units Level 4 | https://www.w3.org/TR/css-values-4/ |
| MOT-106 | Scroll-driven Animations (editor's draft) | https://drafts.csswg.org/scroll-animations-1/ |
| SUR-93 | Web Application Manifest (maskable safe zone) | https://www.w3.org/TR/appmanifest/ |
| WRI-13 | WCAG 2.2, SC 2.4.9 Link Purpose (Link Only), Level AAA | https://www.w3.org/TR/WCAG22/#link-purpose-link-only |
| COL-32 | WCAG technique G18 | https://www.w3.org/WAI/WCAG22/Techniques/general/G18 |
| WRI-16 | WAI-ARIA APG menubar pattern | https://www.w3.org/WAI/ARIA/apg/patterns/menubar/ |
| WRI-16, WRI-108 | Microsoft, Windows desktop text guidelines ("Searching..." in-progress ellipsis) | https://learn.microsoft.com/en-us/windows/win32/uxguide/text-ui |
| WRI-08 | Apple Style Guide, capitalization | https://support.apple.com/guide/applestyleguide/c-apsgb744e4a3/web |
| INT-23 | Android Developers: gesture navigation; predictive back | https://developer.android.com/develop/ui/views/touch-and-input/gestures/gesturenav ; https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture |
| TYP-93 | Android Developers: screen densities (sp) | https://developer.android.com/training/multiscreen/screendensities |
| INT-101, INT-114, WRI-08, WRI-12 | Apple HIG Menus | https://developer.apple.com/design/human-interface-guidelines/menus |
| SUR-57 | Apple HIG Inclusion | https://developer.apple.com/design/human-interface-guidelines/inclusion |
| UXF-75, UXF-80 | Apple HIG Segmented controls; Sidebars | https://developer.apple.com/design/human-interface-guidelines/segmented-controls ; https://developer.apple.com/design/human-interface-guidelines/sidebars |
| WRI-08, WRI-108 | Apple HIG Alerts, Buttons, Notifications | https://developer.apple.com/design/human-interface-guidelines/alerts ; …/buttons ; …/notifications |
| TYP-37 | MDN text-overflow | https://developer.mozilla.org/en-US/docs/Web/CSS/text-overflow |
| COL-83 | MDN system colours | https://developer.mozilla.org/en-US/docs/Web/CSS/system-color |
| PRF-28 | MDN `<picture>` | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/picture |
| PRF-47 | MDN CSS and JavaScript animation performance | https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/CSS_JavaScript_animation_performance |
| WRI-35 | MDN Intl.ListFormat constructor | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/ListFormat/ListFormat |
| PRF-01, PRF-37, PRF-72 | web.dev LCP, INP, CLS and Optimize CLS (std-grade Chrome metric pages; cited elsewhere, not for these rules) | https://web.dev/articles/lcp ; https://web.dev/articles/inp ; https://web.dev/articles/cls ; https://web.dev/articles/optimize-cls |
| PRF-50, PRF-77, PRF-78, PRF-99, LAY-61, A11-74, SYS-108 | MDN browser-compat-data raw JSON (support versions) | https://github.com/mdn/browser-compat-data |
| UXF-96 | EU Consumer Rights Directive 2011/83/EU, Art. 22 (pre-ticked extra payments) | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32011L0083 |

### E3. Cited references that now redirect (still resolve; update when convenient)

| Rules | Cited URL | Now |
|---|---|---|
| SUR-96 | https://developer.mozilla.org/en-US/docs/Web/CSS/::backdrop | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::backdrop |
| TYP-61 | https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-display | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-face/font-display |
| COL-83, SUR-86, SUR-97 | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/forced-colors |
| COL-83 | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-contrast |
| MOT-125, MOT-126, MOT-73 | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion |
| SYS-117, SYS-77 | https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_cascading_variables/Using_CSS_custom_properties | https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties |
| COL-85 | https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_colors/Relative_colors | https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors/Using_relative_colors |
| LAY-106 | https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_containment/Container_queries | https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries |
| SUR-97 | https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_scrollbars_styling | https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scrollbars_styling |
| LAY-35 | https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout/Ordering_flex_items | https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout/Ordering_items |
| MOT-106 | https://developer.mozilla.org/en-US/docs/Web/CSS/animation-timeline | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline |
| SUR-94 | https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter |
| COL-59, COL-86, SYS-119, SYS-81 | https://developer.mozilla.org/en-US/docs/Web/CSS/color-scheme | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-scheme |
| COL-86, SYS-81 | https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/light-dark | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/light-dark |
| COL-84, COL-85 | https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/oklch |
| LAY-106 | https://developer.mozilla.org/en-US/docs/Web/CSS/container-type | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-type |
| PRF-54 | https://developer.mozilla.org/en-US/docs/Web/CSS/content-visibility | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/content-visibility |
| LAY-62 | https://developer.mozilla.org/en-US/docs/Web/CSS/env | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/env |
| TYP-102, TYP-68 | https://developer.mozilla.org/en-US/docs/Web/CSS/hyphens | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/hyphens |
| TYP-37 | https://developer.mozilla.org/en-US/docs/Web/CSS/line-clamp | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/line-clamp |
| TYP-39 | https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-wrap | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overflow-wrap |
| LAY-105, LAY-80 | https://developer.mozilla.org/en-US/docs/Web/CSS/position | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position |
| MOT-37 | https://developer.mozilla.org/en-US/docs/Web/CSS/view-transition-name | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-name |
| MOT-128, PRF-42 | https://developer.mozilla.org/en-US/docs/Web/CSS/will-change | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/will-change |
| SYS-115 | https://carbondesignsystem.com/elements/color/tokens/ | https://www.carbondesignsystem.com/building-blocks/foundations/color/tokens |
| INT-109 | https://learn.microsoft.com/en-us/windows/apps/design/controls/dialogs-and-flyouts/dialogs | https://learn.microsoft.com/en-us/windows/apps/develop/ui/controls/dialogs-and-flyouts/dialogs |
