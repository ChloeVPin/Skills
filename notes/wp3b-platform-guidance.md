# WP3B — Platform guidance verification

Date checked: 2026-12-08 (all fetches same day).
Method notes: Apple HIG pages and m3.material.io are JavaScript single-page apps; direct `curl` returned only an ~18KB shell with no prose (and the `webfetch` tool returned empty). Page content was retrieved through the `r.jina.ai` text-rendering proxy reading the public developer.apple.com / m3.material.io URLs — no paywall or login was bypassed. GOV.UK, W3C, developer.android.com and NN/g pages were fetched directly with `curl`; all NN/g articles checked were publicly readable (no paywall hit). Every URL fetched, including failures and redirects, is logged at the bottom.

Verdict key: **confirmed** / **corrected from X to Y** / **partially verified** / **unverified**.

---

## 1. COL-88 — Apple system colour values change between releases; use semantic colours via API

- **Claim as stated:** Apple HIG warns that documented RGB values of system colours change between releases and semantic colours should be used via API for their named purpose (e.g. UIColor.label, Color.blue).
- **Source title:** Color — Apple Human Interface Guidelines
- **URL:** https://developer.apple.com/design/human-interface-guidelines/color (note: `/colors` 404s; the page is singular `/color`)
- **Verbatim supporting sentence:** "Avoid hard-coding system color values in your app. Documented color values are for your reference during the app design process. The actual color values may fluctuate from release to release, based on a variety of environmental variables. Use APIs like [`Color`] to apply system colors."
- **Supporting sentences (semantic purpose):** "Each dynamic color is semantically defined by its purpose, rather than its appearance or color values." and "Avoid redefining the semantic meanings of dynamic system colors. To ensure a consistent experience and ensure your interface looks great when the appearance of the platform changes, use dynamic system colors as intended."
- **Verdict:** confirmed. (The claim's specific API examples — UIColor.label, Color.blue — are illustrative; HIG names the `Color` API and UIKit semantic colours such as `separator` and `secondaryLabel`.)

## 2. COL-90 — Material 3 colour system: scheme from key colour(s); 13 tonal palettes; containers pair with on-role

- **Claim as stated:** M3 colour system: scheme generated from key colour(s); tonal palettes of 13 tones (0,10,...,100); containers pair with their own on-role (primary with onPrimary, primaryContainer with onPrimaryContainer, surface with onSurface/onSurfaceVariant).
- **Source title:** Material Design 3 in Compose — Android Developers
- **URL:** https://developer.android.com/develop/ui/compose/designsystems/material3
- **Verbatim supporting sentence:** "The foundation of a color scheme is the set of five key colors. Each of these colors relate to a tonal palette of 13 tones, which are used by Material 3 components."
- **Verbatim supporting sentences (on-role pairing):** "However, if you are customizing components, make sure to use appropriate color roles and avoid mismatch. Use on-primary on top of primary, and on-primary-container on top of primary-container" and "Using surface, surface-variant and background alongside on-surface, on-surface-variants colors from the expanded M3 color system. For example, surface can be used with on-surface-variant and surface-variant can be used with on-surface to provide different levels of emphasis."
- **Secondary source:** Color — Material Design 3, https://m3.material.io/m3/pages/color/how-the-system-works (via render proxy): "The dynamic color process is automatic. A single source color is used to generate five key colors, which are used to make tonal palettes. Tones from the palettes are then assigned to color roles, which are in turn assigned to elements of the UI."
- **Verdict:** confirmed, with one correction. "13 tones", key-colour generation and container/on-role pairing are all confirmed verbatim. The parenthetical "(0,10,...,100)" is **corrected**: m3.material.io states tones are "given a number from 0 to 100 in increments of 10, as well as 95, 98, and 99. Some palettes include more values." — i.e. the 13 steps include intermediate tones (95/98/99), not only multiples of 10 (which would be 11). A figure caption on the same page reads "Primary, secondary, tertiary, neutral and neutral variant tonal palettes, consisting of 13 tonal steps."

## 3. TYP-95 — Apple text ramps (macOS and tvOS point sizes)

- **Claim as stated:** macOS: Large Title 26/32, Title1 22/26, Title2 17/22, Title3 15/20, Headline 13/16 bold, Body 13/16, Callout 12/15, Subheadline 11/14, Footnote 10/13; tvOS: Title1 76/96, Title2 57/66, Title3 48/56, Headline 38/46, Body 29/36, Caption1 25/32.
- **Source title:** Typography — Apple Human Interface Guidelines (Specifications > macOS built-in text styles; tvOS built-in text styles)
- **URL:** https://developer.apple.com/design/human-interface-guidelines/typography
- **Verbatim supporting sentence (tables; size/leading in points):** macOS rows: "| Large Title | Regular | 26 | 32 | Bold |", "| Title 1 | Regular | 22 | 26 | Bold |", "| Title 2 | Regular | 17 | 22 | Bold |", "| Title 3 | Regular | 15 | 20 | Semibold |", "| Headline | Bold | 13 | 16 | Heavy |", "| Body | Regular | 13 | 16 | Semibold |", "| Callout | Regular | 12 | 15 | Semibold |", "| Subheadline | Regular | 11 | 14 | Semibold |", "| Footnote | Regular | 10 | 13 | Semibold |". tvOS rows: "| Title 1 | Medium | 76 | 96 | Bold |", "| Title 2 | Medium | 57 | 66 | Bold |", "| Title 3 | Medium | 48 | 56 | Bold |", "| Headline | Medium | 38 | 46 | Bold |", "| Body | Medium | 29 | 36 | Bold |", "| Caption 1 | Medium | 25 | 32 | Bold |".
- **Verdict:** confirmed. Every listed size/leading pair matches the HIG tables exactly. Minor notes: tvOS styles use Medium weight (claim lists sizes only), and macOS includes Caption 1/Caption 2 (10/13) not mentioned in the claim. Tables were readable via the render proxy; the page also notes "Point size based on image resolution of 144 ppi for @2x designs" (macOS) and 72/144 ppi (tvOS).

## 4. TYP-106 — HIG Dynamic Type guidance: enlarge important content first; don't lose track when elements move

- **Claim as stated:** HIG notes people who enlarge text want important content enlarged first / lose track when primary elements move.
- **Source title:** Typography — Apple Human Interface Guidelines
- **URL:** https://developer.apple.com/design/human-interface-guidelines/typography
- **Verbatim supporting sentence:** "Prioritize important content when responding to text-size changes. Not all content is equally important. When someone chooses a larger text size, they typically want to make the content they care about easier to read; they don't always want to increase the size of every word on the screen."
- **Verbatim supporting sentence (lose track):** "Maintain a consistent information hierarchy regardless of the current font size. For example, keep primary elements toward the top of a view even when the font size is very large, so that people don't lose track of these elements."
- **Verdict:** confirmed. Both halves of the claim exist on the Typography page (first in "Conveying hierarchy", second under "Supporting Dynamic Type"). The second sentence is about keeping primary elements positioned so people don't lose track, which matches the claim's paraphrase.

## 5. TYP-107 — HIG: avoid Ultralight/Thin/Light weights for interface text

- **Claim as stated:** HIG advises avoiding Ultralight/Thin/Light weights for interface text, preferring Regular/Medium/Semibold/Bold.
- **Source title:** Typography — Apple Human Interface Guidelines
- **URL:** https://developer.apple.com/design/human-interface-guidelines/typography
- **Verbatim supporting sentence:** "In general, avoid light font weights. For example, if you're using system-provided fonts, prefer Regular, Medium, Semibold, or Bold font weights, and avoid Ultralight, Thin, and Light font weights, which can be difficult to see, especially when text is small."
- **Verdict:** confirmed.

## 6. COL-91 — Colours look darker/muted in bright light, brighter in dim light; can clip on sRGB; test P3 vs sRGB

- **Claim as stated:** HIG notes colours look darker/muted in bright light and brighter in dim light, and can clip on sRGB displays; guidance to test on P3 vs sRGB.
- **Source title:** Color — Apple Human Interface Guidelines
- **URL:** https://developer.apple.com/design/human-interface-guidelines/color
- **Verbatim supporting sentence:** "Test your app's color scheme under a variety of lighting conditions. Colors can look different when you view your app outside on a sunny day or in dim light. In bright surroundings, colors look darker and more muted. In dark environments, colors appear bright and saturated."
- **Verbatim supporting sentences (clipping / testing):** "Gradients that use P3 colors can also sometimes appear clipped on sRGB displays." and "You can also test the appearance of your app using different color profiles on a Mac — such as P3 and Standard RGB (sRGB) — by choosing a profile in System Settings > Displays."
- **Verdict:** confirmed. All three elements (bright/dim shift, sRGB clipping, P3-vs-sRGB testing) appear on the Color page.

## 7. COL-89 — Liquid Glass: tint one primary action's background, keep other bar controls monochrome; monochrome toolbars over colourful content; all-tinted toolbar shown incorrect

- **Claim as stated:** Liquid Glass guidance — tint the background of one primary action, leave other bar controls monochrome; over colourful content keep toolbars/tab bars monochrome; an all-tinted toolbar shown as incorrect.
- **Source title:** Color — Apple Human Interface Guidelines, "Liquid Glass color" section (not a separate Liquid Glass page; the Materials page contains no tinting guidance)
- **URL:** https://developer.apple.com/design/human-interface-guidelines/color
- **Verbatim supporting sentence:** "Apply color sparingly to the Liquid Glass material, and to symbols or text on the material. If you apply color, reserve it for elements that truly benefit from emphasis, such as status indicators or primary actions. To emphasize primary actions, apply color to the background rather than to symbols or text."
- **Verbatim supporting sentences:** "Refrain from adding color to the background of multiple controls." and "If your app features colorful backgrounds or visually rich content, prefer a monochromatic appearance for toolbars and tab bars, or choose an accent color with sufficient visual differentiation." and "By default, symbols and text on these elements follow a monochromatic color scheme, becoming darker when the underlying content is light, and lighter when it's dark."
- **Verdict:** confirmed. The incorrect/correct examples are figures on the page: the incorrect image (asset `colors-liquid-glass-usage-incorrect`) is captioned in alt text "A screenshot of the top half of an iPhone app that shows a toolbar with several buttons. All of the buttons in the toolbar use a blue accent color for their Liquid Glass background."; the correct image (`colors-liquid-glass-usage-correct`) shows "Only the Done button in the toolbar uses a blue accent color for its Liquid Glass background."

## 8. GOV.UK claims (a)–(h)

### 8a. WRI-10 — write "select", never "click"

- **Claim as stated:** GOV.UK: write "select", never "click".
- **Source title:** A to Z style guide — GOV.UK content and publishing guidance (entry: "click")
- **URL:** https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/ (the legacy https://www.gov.uk/guidance/style-guide now serves a hub page linking here)
- **Verbatim supporting sentence:** "Don't use 'click' when talking about user interfaces because not all users click. Use 'select'. You can use 'right-click' if the user needs to right-click to open up a list of options to progress through the user journey."
- **Verdict:** confirmed (with the documented "right-click" exception).

### 8b. WRI-110 — "must" for legal duty, "need" for administrative step, "can" for optional

- **Claim as stated:** GOV.UK: "must" for legal duty, "need" for administrative step, "can" for optional action.
- **Source title:** Use clear language — GOV.UK content and publishing guidance ("Make requirements clear")
- **URL:** https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language
- **Verbatim supporting sentence:** "If you're talking about a legal requirement, use 'must'. For example: 'Your employer must pay you the National Minimum Wage (NMW)'."
- **Verbatim supporting sentences:** "If a requirement is legal, but it's administrative or part of a process that will not have criminal repercussions, then use 'need'. For example: 'You will need to provide copies of your marriage certificate'." and "If something is optional, you can use 'can'. Avoid more complicated terms like 'You may be able to'."
- **Verdict:** confirmed.

### 8c. WRI-113 — contractions: "you'll" fine, avoid can't/don't/should've

- **Claim as stated:** GOV.UK: contractions "you'll" fine, avoid can't/don't/should've.
- **Source title:** Use clear language — GOV.UK content and publishing guidance ("Be careful with contractions")
- **URL:** https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language
- **Verbatim supporting sentence:** "Use contractions like 'you'll', but avoid negative contractions like 'can't' or 'don't'. Many users find negative contractions hard to read, or misread them as the opposite of what they say. Avoid 'should've', 'could've', 'would've' and 'they've' too. These can also be hard to read."
- **Verdict:** confirmed. Note the guidance also bans 'they've', which the claim omits. The A to Z style guide ("contractions" entry) repeats the can't/don't/should've/could've/would've rules.

### 8d. WRI-51 — avoid generic headings like "Introduction" and question headings

- **Claim as stated:** GOV.UK: avoid generic headings like "Introduction" and question headings.
- **Source title:** Create a clear structure for your content — GOV.UK content and publishing guidance ("Break up the text with headings")
- **URL:** https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-structure/
- **Verbatim supporting sentence:** "Write headings that are: descriptive – avoid generic headings like 'Introduction'"
- **Verbatim supporting sentence:** "Headings should not: be questions – they're hard to frontload and users want answers, not questions"
- **Verdict:** confirmed. (Context note: the Service Manual's older "Writing for user interfaces" page says question headings are fine for form/UI page headings — that guidance covers question pages, not content structure headings. The current content guidance above is the primary source for this claim.)

### 8e. WRI-39 — currency "£75.50 but not £75.00"

- **Claim as stated:** GOV.UK: currency written as whole units or full minor units — "£75.50 but not £75.00".
- **Source title:** A to Z style guide — GOV.UK content and publishing guidance (entry: "money")
- **URL:** https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/
- **Verbatim supporting sentence:** "Use the £ symbol: £75. Do not use decimals unless pence are included: £75.50 but not £75.00."
- **Verdict:** confirmed.

### 8f. WRI-26 — error summary at top of page repeating each message

- **Claim as stated:** GOV.UK: error summary at top of page repeating each message.
- **Source title:** Error summary — GOV.UK Design System
- **URL:** https://design-system.service.gov.uk/components/error-summary/
- **Verbatim supporting sentence:** "Use this component at the top of a page to summarise any errors a user has made. When a user makes an error, you must show both an error summary and an Error message component next to each answer that contains an error."
- **Verbatim supporting sentence (placement):** "Put the error summary at the top of the main container. If your page includes breadcrumbs or a back link, place it below these, but above the <h1>."
- **Verdict:** confirmed.

### 8g. TYP-72 — at least 1.5x space above a heading as below

- **Claim as stated:** GOV.UK: at least 1.5x space above a heading as below.
- **Source title:** Typography — U.S. Web Design System (USWDS)
- **URL:** https://designsystem.digital.gov/typography
- **Verbatim supporting sentence:** "Headings should be closer to the text they introduce than the text that preceeds [sic] them. It's important that headings are more visually connected to the text for which they're the heading than the text of the previous section to reduce ambiguity and cognitive dissonance. Use at least 1.5 times the amount of whitespace above the heading as below it."
- **Verdict:** corrected from GOV.UK to USWDS. The 1.5x rule is U.S. Web Design System guidance. The GOV.UK Design System headings page (https://design-system.service.gov.uk/styles/headings/) and spacing page (https://design-system.service.gov.uk/styles/spacing/) were fetched and contain no 1.5x heading-spacing rule. The canon's own docs/disagreements.md already attributes this to USWDS correctly ("USWDS asks for at least 1.5 times as much space above a heading as below"), so the claim list's GOV.UK grouping is the error, not the canon.

### 8h. UXF-122 — user needs written as "I need/want/expect to [do what], so that [why]"

- **Claim as stated:** GOV.UK: user needs written as "I need/want/expect to [do what], so that [why]".
- **Source title:** Learning about users and their needs — GOV.UK Service Manual ("Writing user needs")
- **URL:** https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs
- **Verbatim supporting sentence:** "User needs are usually written in the format: I need/want/expect to… [what does the user want to do?] So that… [why does the user want to do this?]"
- **Corroborating source (search snippet, not fetched directly):** Identify user needs — GOV.UK content and publishing guidance, https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/identify-user-needs: "All GOV.UK user needs follow the same template, with 3 parts. As a… [who is the user?] I need to… [what does the user want to do?] So that… [why does the user want to do this?]"
- **Verdict:** confirmed.

## 9. WRI-21 — NN/g permission prompt formula shown when user picks the feature

- **Claim as stated:** NN/g pattern for permission pre-prompts "[App] would like to access your [resource] so that you can [benefit]" shown when the user picks the feature.
- **Source title:** 3 Design Considerations for Effective Mobile-App Permission Requests — NN/g (Maria Rosala, Apr 28, 2019)
- **URL:** https://www.nngroup.com/articles/permission-requests/ (publicly readable; no paywall encountered)
- **Verbatim supporting sentence (formula):** "Explain why the app requires access and convey the user benefits. Generally, a good content formula for permission requests goes like this: [app] would like to access your [resource] so that you can [benefit/task]."
- **Verbatim supporting sentence (timing):** "Context-related permission requests are less likely to cause surprise: users select an icon in the app (such as a camera or microphone symbol) or tap inside an address field (for location), and the system reacts with a permission request."
- **Verdict:** confirmed, with a terminology note. The formula and the "ask when the user picks the feature" timing are both in this article. NN/g calls the thing a "permission request" (context-related vs system-initiated); the claim's term "pre-prompts" is loose — NN/g's related advice about screens before unexpected requests is "design additional screens for unexpected requests, so that the rationale and benefits can be communicated to users before the permission-request dialog appears."

## 10. UXF-116 — NN/g: 3-5 evaluators for heuristic evaluation, 1-2 hours each

- **Claim as stated:** NN/g: 3-5 evaluators for heuristic evaluation, 1-2 hours each.
- **Source title:** Heuristic Evaluations: How to Conduct — NN/g (Kate Moran, Kelley Gordon, Jun 25, 2023)
- **URL:** https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/ (publicly readable)
- **Verbatim supporting sentence:** "Ideally, three to five people should independently evaluate the same interface."
- **Verbatim supporting sentence (time):** "It's important to timebox this activity to make it manageable. We recommend reserving about 1–2 hours."
- **Corroborating source:** The Theory Behind Heuristic Evaluations — NN/g (Jakob Nielsen, Nov 1, 1994), https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/theory-heuristic-evaluations/ (fetched): "My recommendation is normally to use three to five evaluators since one does not gain that much additional information by using larger numbers."
- **Verdict:** confirmed.

## 11. UXF-120 — Jakob's law wording

- **Claim as stated:** Jakob's law wording "users spend most of their time on other sites".
- **Source title:** End of Web Design — NN/g (Jakob Nielsen, Jul 22, 2000)
- **URL:** https://www.nngroup.com/articles/end-of-web-design/ (the URL https://www.nngroup.com/articles/jakobs-law/ 404s; the wording appears on several NN/g pages)
- **Verbatim supporting sentence:** "Jakob's Law of the Internet User Experience — Users spend most of their time on other sites. This means that users prefer your site to work the same way as all the other sites they already know."
- **Corroboration (search snippets of NN/g pages):** the NN/g video page "Jakob's Law of Internet User Experience" (https://www.nngroup.com/videos/jakobs-law-internet-user-experience/) summary uses the identical sentence; "Top 10 Mistakes in Web Design" renders it as "users spend most of their time on other websites."
- **Verdict:** confirmed.

## 12. TYP-101 — condensed text 11.2% slower at a glance; uppercase single words faster than lowercase

- **Claim as stated:** NN/g-reported study: condensed text took 11.2% longer to read at a glance; uppercase single words read faster than lowercase for glance reading.
- **Source title:** Typography for Glanceable Reading: Bigger Is Better — NN/g (Page Laubheimer, Nov 26, 2017)
- **URL:** https://www.nngroup.com/articles/glanceable-fonts/ (publicly readable)
- **Verbatim supporting sentence:** "Lowercase lettering required 26% more time for accurate reading than uppercase, and condensed text required 11.2% more time than regular."
- **Original source (search snippet of PDF, not fetched directly):** Sawyer, Dobres, Chahine, Reimer et al., "The Cost of Cool: Typographic Style Legibility in Reading at a Glance", Proc. HFES 61(1), 2017 (https://journals.sagepub.com/doi/10.1177/1541931213601698; PDF at https://jdobr.es/pdf/Sawyer-etal-2017.pdf): "…lowercase text required 26% more time for accurate reading, while condensed text required 11.2% more time."
- **Verdict:** confirmed. Caveat the canon should keep: the study measured single (pseudo)words at a glance; NN/g adds "However, these findings don't necessarily apply to scanning or reading longer text. We generally don't recommend using all-caps text for longer passages."

## 13. WRI-52 — NN/g 1997: objective wording raised measured usability 27%

- **Claim as stated:** NN/g 1997 claim that objective wording instead of promotional claims raised measured usability by 27%.
- **Source title:** How Users Read on the Web — NN/g (Jakob Nielsen, Sep 30, 1997)
- **URL:** https://www.nngroup.com/articles/how-users-read-on-the-web/ (publicly readable)
- **Verbatim supporting sentence:** "It was somewhat surprising to us that usability was improved by a good deal in the objective language version (27% better)."
- **Verbatim table row:** "Objective language using neutral rather than subjective, boastful, or exaggerated language (otherwise the same as the control condition) | … | 27%"
- **Underlying study (search snippet, not fetched directly):** Morkes & Nielsen, "Concise, SCANNABLE, and Objective: How to Write for the Web", NN/g 1997 (https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web): "our combined version recorded a 124% improvement in measured usability, whereas the three individual improvements 'only' scored from 27% to 58%."
- **Verdict:** confirmed.

## 14. WRI-04 — NN/g: aim general-audience writing at grade 6-8 reading level

- **Claim as stated:** NN/g: aim general-audience writing at grade 6-8 reading level.
- **Source title:** UX Writing: FAQs from Practitioners — NN/g (May 8, 2026)
- **URL:** https://www.nngroup.com/articles/ux-writing-faqs/ (publicly readable)
- **Verbatim supporting sentence:** "Aim for a 6th – 8th grade reading level for general audiences."
- **Corroboration (search snippet, not fetched directly):** NN/g, "Legibility, Readability, and Comprehension" (2015), https://www.nngroup.com/articles/legibility-readability-comprehension/: "Aim at an 8th-grade reading level if targeting a broad consumer audience." and NN/g, "Lower-Literacy Users" (2005): "use text aimed at a 6th grade reading level on the homepage, important category pages, and landing pages. On other pages, use text geared to an 8th grade reading level."
- **Verdict:** confirmed.

## 15. ARIA APG — canon accessibility rules vs w3.org/WAI/ARIA/apg/

Canon files checked: skills/plumb/rules/accessibility/semantics-and-structure.md (A11-01, A11-02, A11-03), names-and-text-alternatives.md, status-messages-and-errors.md (A11-63, A11-64).

### 15a. Native element preferred over role=button on a div (supports A11-01/A11-03)

- **Source title:** Link Pattern — WAI-ARIA Authoring Practices Guide (APG)
- **URL:** https://www.w3.org/WAI/ARIA/apg/patterns/link/
- **Verbatim supporting sentence:** "Authors are strongly encouraged to use a native host language link element, such as an HTML <A> element with an href attribute. As with other WAI-ARIA widget roles, applying the link role to an element will not cause browsers to enhance the element with standard link behaviors, such as navigation to the link target or context menu actions. When using the link role, providing these features of the element is the author's responsibility."
- **Button-side evidence:** https://www.w3.org/WAI/ARIA/apg/patterns/button/ — "Nevertheless, elements occasionally have the visual style of a link but perform the action of a button. In such cases, giving the element role button helps assistive technology users understand the function of the element. However, a better solution is to adjust the visual design so it matches the function and ARIA role." The APG's button examples are titled "Examples of clickable HTML div and span elements made into accessible command and toggle buttons" and require the full pattern (Space and Enter activation).
- **Verdict:** partially verified. The explicit "strongly encouraged to use a native host language" sentence exists in the APG for links, not for buttons — the APG Button pattern contains no equivalent native-element sentence. The canon's A11-01/A11-03 position is consistent with the APG (div/span role=button demands full pattern implementation), but a rule citing "APG says prefer native button" would be overstating what the APG Button page says.

### 15b. Links for navigation, buttons for actions (supports A11-02)

- **Source titles:** Button Pattern and Link Pattern — APG
- **URLs:** https://www.w3.org/WAI/ARIA/apg/patterns/button/ ; https://www.w3.org/WAI/ARIA/apg/patterns/link/
- **Verbatim supporting sentences:** Button: "A button is a widget that enables users to trigger an action or event, such as submitting a form, opening a dialog, canceling an action, or performing a delete operation." Link: "A link widget provides an interactive reference to a resource. The target resource can be either external or local, i.e., either outside or within the current page or application." Plus the Button pattern note: "The types of actions performed by buttons are distinctly different from the function of a link (see link pattern). It is important that both the appearance and role of a widget match the function it provides."
- **Verdict:** confirmed. The APG does not contain the literal sentence "links navigate, buttons act", but its role definitions and the button/link note support A11-02's distinction (URL-changing = link, in-place action = button). The canon's A11-02 "why" (open-in-new-tab, middle-click, announcements) matches the APG link note about native link behaviors.

### 15c. aria-live/status announcements (supports A11-63/A11-64)

- **Source titles:** Alert Pattern — APG; WAI-ARIA 1.2 specification — W3C
- **URLs:** https://www.w3.org/WAI/ARIA/apg/patterns/alert/ ; https://www.w3.org/TR/wai-aria-1.2/
- **Verbatim supporting sentences (ARIA 1.2 spec):** "Elements with the role status have an implicit aria-live value of polite and an implicit aria-atomic value of true." and "Elements with the role alert have an implicit aria-live value of assertive, and an implicit aria-atomic value of true." and "An alert is a specialized form of the status role, which is processed as an atomic live region. Alerts are assertive live regions, which means they cause immediate notification for assistive technology users."
- **Verbatim supporting sentence (APG Alert pattern, no focus move):** "Because alerts are intended to provide important and potentially time-sensitive information without interfering with the user's ability to continue working, it is crucial they do not affect keyboard focus." Also: "It is important to note that, at this time, screen readers do not inform users of alerts that are present on the page before page load completes." (supports A11-64's render-live-regions-empty-at-load advice.)
- **Verdict:** confirmed, with a sourcing note. The APG has no dedicated "status messages / live regions" pattern page (checked the patterns index; candidates /patterns/status-message, /patterns/live-region, /patterns/notifications all 404). The polite/atomic and assertive/atomic mappings come from the WAI-ARIA 1.2 spec on w3.org (the normative source the APG builds on), and the APG Alert pattern confirms the no-focus-move and announce-when-added behaviour. A11-63's "role=status is polite and atomic; role=alert is assertive and atomic" is exactly right per the spec.

## 16. TYP-01 / TYP-14 — Material 3 type scale; label-small = 11sp

- **Claim as stated:** Canon TYP-14 (docs/disagreements.md) says "Material label small is 11sp"; TYP-01 (must: "Define a type scale of named roles, each fixing size, line-height and weight, and use only those roles") cites Apple HIG Typography and Android M3 Compose typography.
- **Source title:** Material Design 3 in Compose — Android Developers (Typography section, default type scale figure)
- **URL:** https://developer.android.com/develop/ui/compose/designsystems/material3
- **Verbatim supporting sentence (label-small 11sp):** the M3 default type scale table on the page lists "labelSmall  New  Roboto Medium, 11/16" (11sp size / 16 line height), alongside "labelMedium Roboto Medium 12/16" and "labelLarge Roboto Medium 14/20".
- **Verbatim supporting sentence (TYP-01 named roles):** "Material Design 3 defines a type scale, including text styles that have been adapted from Material Design 2. The naming and grouping have been simplified to: display, headline, title, body, and label, with large, medium, and small sizes for each."
- **Apple side (TYP-01):** https://developer.apple.com/design/human-interface-guidelines/typography — "The system defines a set of typographic attributes — called text styles — that work with both typeface families. A text style specifies a combination of font weight, point size, and leading values for each text size."
- **Verdict:** confirmed. Material label-small is 11sp (rendered as 11/16 in the Compose type-scale table), so docs/disagreements.md's correction stands. Note the subpages /material3/typography and /material3/color-scheme 404 on developer.android.com; all typography content lives on the main Material Design 3 in Compose page. Also note the page's caveat that M3 Display Small "can be assigned different values depending upon the device context" — the scale is a framework of named roles, matching TYP-01's "named roles" requirement.

---

## Fetch log (every URL attempted, including failures)

### Apple (HIG)
| URL | Result |
|---|---|
| https://developer.apple.com/design/human-interface-guidelines/colors | 404 (page is `/color`) |
| https://developer.apple.com/design/human-interface-guidelines/color | direct curl = 18KB JS shell, no prose; webfetch empty; **fetched via r.jina.ai render proxy — success** |
| https://developer.apple.com/design/human-interface-guidelines/typography | same as above; **success via r.jina.ai** |
| https://developer.apple.com/design/human-interface-guidelines/materials | same as above; **success via r.jina.ai** (no tint guidance found there) |
| https://developer.apple.com/tutorials/data/design/color.json | 404 |
| https://developer.apple.com/tutorials/data/design/color | 404 |
| https://developer.apple.com/tutorials/data/design/typography.json | 404 |
| https://developer.apple.com/tutorials/js/index.61ff2b2d.js | fetched (bundle inspection; no data endpoint found) |
| https://developer.apple.com/tutorials/js/chunk-common.5a6521d9.js | fetched (bundle inspection) |

### Google Material Design
| URL | Result |
|---|---|
| https://developer.android.com/develop/ui/compose/designsystems/material3 | **fetched — success** (476KB; colour scheme, type scale, on-role pairing all present) |
| https://developer.android.com/develop/ui/compose/designsystems/material3/color-scheme | 404 |
| https://developer.android.com/develop/ui/compose/designsystems/material3/typography | 404 |
| https://m2.dev/material/3/styles/color | redirects to https://m360.newbuilds.com/ (unusable — failed) |
| https://m3.material.io/styles/color/system/overview | **fetched via r.jina.ai — success** (no "13 tones" on this page) |
| https://m3.material.io/styles/color/how-the-system-works | shadow-DOM stub via render proxy (failed) |
| https://m3.material.io/m3/pages/color/how-the-system-works | **fetched via r.jina.ai — success** (13 tonal steps; tone values 0–100 by 10s plus 95/98/99) |

### GOV.UK
| URL | Result |
|---|---|
| https://www.gov.uk/guidance/style-guide | fetched — hub page ("Style guides"), links to new guidance domain |
| https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/ | **fetched — success** (complete A–Z; click, contractions, money entries) |
| https://www.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/ | 404 (wrong host) |
| https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/tone-of-voice/clear-language | redirect stub, 584 bytes (failed) |
| https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-language | **fetched — success** (contractions, must/need/can) |
| https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-structure/ | **fetched — success** (headings) |
| https://design-system.service.gov.uk/components/error-summary/ | **fetched — success** |
| https://design-system.service.gov.uk/styles/typography/ | 404 ("Page not found") |
| https://design-system.service.gov.uk/styles/ | fetched (index; found /styles/headings/, /styles/spacing/) |
| https://design-system.service.gov.uk/styles/headings/ | **fetched — success** (no 1.5x rule present) |
| https://www.gov.uk/service-manual/user-research/start-by-learning-user-needs | **fetched — success** (user need format) |
| https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/identify-user-needs | not fetched directly — websearch snippet only (corroboration for 8h) |

### USWDS
| URL | Result |
|---|---|
| https://designsystem.digital.gov/typography | direct curl = redirect stub; **fetched via r.jina.ai — success** (1.5x heading whitespace rule) |

### W3C
| URL | Result |
|---|---|
| https://www.w3.org/WAI/ARIA/apg/patterns/button/ | **fetched — success** |
| https://www.w3.org/WAI/ARIA/apg/patterns/link/ | **fetched — success** |
| https://www.w3.org/WAI/ARIA/apg/patterns/alert/ | **fetched — success** |
| https://www.w3.org/WAI/ARIA/apg/patterns/ | fetched (index; pattern links not in static HTML) |
| https://www.w3.org/WAI/ARIA/apg/patterns/status-message | 404 |
| https://www.w3.org/WAI/ARIA/apg/patterns/live-region | 404 |
| https://www.w3.org/WAI/ARIA/apg/patterns/notifications | 404 |
| https://www.w3.org/TR/wai-aria-1.2/ | **fetched — success** (implicit aria-live/aria-atomic for status and alert) |

### NN/g (all publicly readable; no paywall encountered on any fetched article)
| URL | Result |
|---|---|
| https://www.nngroup.com/articles/jakobs-law/ | 404 |
| https://www.nngroup.com/articles/end-of-web-design/ | **fetched — success** (Jakob's law wording) |
| https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/ | **fetched — success** (3–5 evaluators; 1–2 hours) |
| https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/theory-heuristic-evaluations/ | **fetched — success** (Nielsen 1994, three to five evaluators) |
| https://www.nngroup.com/articles/permission-requests/ | **fetched — success** (formula; context-related timing) |
| https://www.nngroup.com/articles/glanceable-fonts/ | **fetched — success** (11.2% condensed; 26% lowercase) |
| https://www.nngroup.com/articles/how-users-read-on-the-web/ | **fetched — success** (27% objective) |
| https://www.nngroup.com/articles/ux-writing-faqs/ | **fetched — success** (6th–8th grade) |
| https://www.nngroup.com/articles/legibility-readability-comprehension/ | not fetched directly — websearch snippet only (corroboration for WRI-04) |
| https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web | not fetched directly — websearch snippet only (corroboration for WRI-52) |
| https://jdobr.es/pdf/Sawyer-etal-2017.pdf | not fetched directly — websearch snippet only (original TYP-101 study) |

## Summary of verdicts

- Confirmed: COL-88, TYP-95, TYP-106, TYP-107, COL-91, COL-89, WRI-10, WRI-110, WRI-113, WRI-51, WRI-39, WRI-26, UXF-122, WRI-21 (terminology note), UXF-116, UXF-120, TYP-101 (caveat note), WRI-52, WRI-04, TYP-14/TYP-01 (11sp confirmed), ARIA 15b, ARIA 15c (via WAI-ARIA 1.2 spec + APG Alert pattern).
- Corrected: COL-90 tone enumeration — "(0,10,...,100)" → 13 tones include intermediate values ("0 to 100 in increments of 10, as well as 95, 98, and 99" per m3.material.io); the "13 tones" and key-colour/scheme claims stand. TYP-72 — the 1.5x heading-whitespace rule is USWDS (designsystem.digital.gov/typography), not GOV.UK; GOV.UK Design System pages contain no such rule.
- Partially verified: ARIA 15a — APG explicitly encourages native host-language elements for links; the APG Button pattern has no equivalent sentence, though its div/span examples and "better solution" note support the canon's position.
- Unverified: none of the listed claims ended fully unverified; all NN/g articles checked were publicly readable (no paywall bypass needed or attempted).

---

# ADDENDUM — second verifier pass (same day, 2026-12-08)

The sections above cover claims 1–7 (Apple colours/typography), GOV.UK (a)–(h), and several NN/g/ARIA items. This addendum adds the remaining assigned claims with independently fetched primary evidence. Method difference: Apple HIG prose was fetched via the official per-page markdown alternates (`<page-url>.md`, linked in each page's HTML `<head>` as `rel="alternate" type="text/markdown"`), which return full text without JS. Verdicts on overlapping claims match the sections above.

## A1. SUR-74 — Icons: artwork ~80% of canvas with 10% margin; glyphs resized by visual weight
- **Claim as stated:** HIG Icons — artwork kept to about 80% of canvas with 10% margin; glyphs resized by visual weight.
- **Source title:** Icons — Apple Human Interface Guidelines
- **URL fetched:** https://developer.apple.com/design/human-interface-guidelines/icons.md (200)
- **Verbatim 1 (interface icons, visual weight):** "Maintain visual consistency across all interface icons in your app. … Depending on the visual weight of an icon, you may need to adjust its dimensions to ensure that it appears visually consistent with other icons."
- **Verbatim 2 (80%/10% — macOS document icons section):** "Define a margin that measures about 10% of the image canvas and keep most of the image within it. Although parts of the image can extend into this margin for optical alignment, it's best when the image occupies about 80% of the image canvas. For example, most of the center image in a 256x256 px canvas would fit in an area that measures 205x205 px."
- **Verdict:** confirmed with scope correction — the visual-weight resizing rule applies to interface icons generally, but the 80%/10% margin rule appears under "Platform considerations > macOS > Document icons" (artwork/center-image canvas), not as a general interface-icon rule.
- **Date checked:** 2026-12-08

## A2. INT-13 / INT-14 — one or two prominent buttons per view; red reserved for destruction the person didn't ask for
- **Claim as stated:** HIG allows one or two prominent buttons per view; red reserved for destruction the person did not ask for.
- **Source titles:** Buttons — Apple HIG; Alerts — Apple HIG
- **URLs fetched:** https://developer.apple.com/design/human-interface-guidelines/buttons.md (200); https://developer.apple.com/design/human-interface-guidelines/alerts.md (200)
- **Verbatim 1 (Buttons):** "In general, use a button that has a prominent visual style for the most likely action in a view. … Keep the number of prominent buttons to one or two per view. Presenting too many prominent buttons increases cognitive load, requiring people to spend more time considering options before making a choice."
- **Verbatim 2 (Buttons, Role section):** "Destructive. The button performs an action that can result in data destruction." … "a primary button uses an app's accent color, whereas a destructive button uses the system red color."
- **Verbatim 3 (Alerts):** "Use the destructive style to identify a button that performs a destructive action people didn't deliberately choose. For example, when people deliberately choose a destructive action — such as Empty Trash — the resulting alert doesn't apply the destructive style to the Empty Trash button because the button performs the person's original intent."
- **Verdict:** confirmed — "one or two" is verbatim on Buttons; red = destructive style (Buttons) reserved for actions "people didn't deliberately choose" (Alerts).
- **Date checked:** 2026-12-08

## A3. WRI-16 — ellipsis for items needing more input; progress labels like "Checking out…"
- **Claim as stated:** HIG ellipsis usage — menu item or button needing more input shows an ellipsis; progress labels like "Checking out…".
- **Source titles:** Menus — Apple HIG; Buttons — Apple HIG
- **URLs fetched:** https://developer.apple.com/design/human-interface-guidelines/menus.md (200); buttons.md (200)
- **Verbatim 1 (Menus):** "Append an ellipsis to a menu item's label when the action requires more information before it can complete. The ellipsis character (…) signals that people need to input information or make additional choices, typically within another view."
- **Verbatim 2 (Buttons):** "Configure a button to display an activity indicator when you need to provide feedback about an action that doesn't instantly complete. … For example, the label 'Checkout' could change to 'Checking out…' while the activity indicator is visible."
- **Verdict:** confirmed — menu-item ellipsis is verbatim on Menus; "Checking out…" appears on Buttons as an activity-indicator label example (not as a general ellipsis rule for buttons).
- **Date checked:** 2026-12-08

## A4. UXF-101 — marketing barred from Time Sensitive only (not all active levels)
- **Claim as stated:** HIG Managing notifications — marketing barred from Time Sensitive only (not from all active levels).
- **Source title:** Managing notifications — Apple Human Interface Guidelines
- **URL fetched:** https://developer.apple.com/design/human-interface-guidelines/managing-notifications.md (200)
- **Verbatim:** "Never use the Time Sensitive interruption level to send a marketing notification. People may have agreed to receive marketing notifications from your app, but such a notification must never break through a Focus or scheduled delivery setting." (Section "Sending marketing notifications"; the same section allows marketing with explicit permission: "Get people's permission if you want to send them promotional or marketing notifications.")
- **Verdict:** confirmed — the bar is specifically on the Time Sensitive level; marketing is otherwise permitted with opt-in, so "not from all active levels" is accurate.
- **Date checked:** 2026-12-08

## A5. PRF-81 — first interactive frame ~400ms after cold launch; launch-screen logo only if fixed on first screen
- **Claim as stated:** WWDC 2019 (or HIG) — first interactive frame about 400ms after cold launch; launch-screen logo allowed only when fixed on first screen.
- **Source titles:** Optimizing App Launch — WWDC 2019 session 423 (transcript); Launching — Apple HIG
- **URLs fetched:** https://developer.apple.com/videos/play/wwdc2019/423/ (200, full transcript); https://developer.apple.com/design/human-interface-guidelines/launching.md (200)
- **Verbatim 1 (WWDC19):** "Well, we need to hit the goal of rendering our first frame within 400 milliseconds. That's so that we have pixels displayed to the user during the launch animation, and by the time that launch animation is complete, your app is interactive and responsive."
- **Verbatim 2 (Launching):** "Don't advertise. The launch screen isn't a branding opportunity. Avoid creating a screen that looks like a splash screen or an 'About' window, and don't include logos or other branding elements unless they're a fixed part of your app's first screen."
- **Verdict:** confirmed — nuance: 400ms is a stated goal for the first frame in a WWDC session (not an HIG page), with interactivity expected by the end of the launch animation.
- **Date checked:** 2026-12-08

## A6. MOT-08 — "0.2Hz limit for idle motion"
- **Claim as stated:** Apple guidance — 0.2Hz limit for idle motion.
- **Source title:** Motion — Apple Human Interface Guidelines (Platform considerations > visionOS)
- **URL fetched:** https://developer.apple.com/design/human-interface-guidelines/motion.md (200)
- **Verbatim:** "Avoid showing objects that oscillate in a sustained way. In particular, you want to avoid showing an oscillation that has a frequency of around 0.2 Hz because people can be very sensitive to this frequency. If you need to show objects oscillating, aim to keep the amplitude low and consider making the content translucent."
- **Verdict:** corrected from "0.2Hz limit for idle motion" to "avoid sustained oscillation at around 0.2 Hz (visionOS comfort guidance, because people are sensitive to that frequency)". The HIG says nothing about a cap on idle/ambient motion generally; it warns against a specific oscillation frequency.
- **Date checked:** 2026-12-08

## A7. MOT-50 — spring bounce 0 default, ~0.3 at end of gesture, above 0.4 with caution
- **Claim as stated:** Apple guidance — spring bounce 0 default, about 0.3 at end of gesture, above 0.4 with caution.
- **Source title:** Animate with springs — WWDC 2023 session 10158 (transcript). NOT in HIG Motion (motion.md has no spring-parameter guidance; accessibility.md only says "Tightening animation springs to reduce bounce effects").
- **URLs fetched:** https://developer.apple.com/videos/play/wwdc2023/10158/ (200, full transcript); motion.md (200)
- **Verbatim 1:** "When you're not sure, use a spring with bounce 0, which is also what you get if you don't specify the bounce. This gives you a great general purpose spring that's the most versatile."
- **Verbatim 2:** "And for larger bounce values like 30%, you do start to feel some noticeable bounciness." … "Bounce can also make sense when you want an animation to feel more physical, like if it's going to be used at the end of a gesture."
- **Verbatim 3:** "But you should be cautious about using values higher than around 0.4, since they may feel too exaggerated for a UI element."
- **Verdict:** confirmed — all three numbers match, but the source is WWDC23 "Animate with springs" (echoed in SwiftUI docs), not HIG Motion.
- **Date checked:** 2026-12-08

## A8. INT-41 — Continue/Done inactive until required data present
- **Claim as stated:** HIG keeps Continue/Done inactive until required data present (for native).
- **Source title:** Entering data — Apple Human Interface Guidelines
- **URL fetched:** https://developer.apple.com/design/human-interface-guidelines/entering-data.md (200)
- **Verbatim:** "When data entry is necessary, make sure people understand that they must provide the required data before they can proceed. For example, if you include a Next or Continue button after a set of text fields, make the button available only after people enter the data you require."
- **Verdict:** confirmed — wording is "make the button available only after people enter the data you require"; the example names Next/Continue (not Done).
- **Date checked:** 2026-12-08

## M1. LAY-17 / LAY-104 — window size classes by width (600/840/1200/1600dp), fixing no column count
- **Claim as stated:** Material 3 / Android window size classes by width (600, 840, 1200, 1600dp) fixing no column count.
- **Source title:** Use window size classes — Android Developers (Compose adaptive layouts)
- **URL fetched:** https://developer.android.com/develop/ui/compose/layouts/adaptive/window-size-classes (200). Note: https://developer.android.com/guide/practices/screens_support (200) does NOT contain the size classes.
- **Verbatim (breakpoints table):** "Compact width | width < 600dp … Medium width | 600dp ≤ width < 840dp … Expanded width | 840dp ≤ width < 1200dp … Large width | 1200dp ≤ width < 1600dp … Extra-large width | width ≥ 1600dp"
- **Verbatim (no column mandate):** "Use window size classes to make high-level application layout decisions, such as deciding whether to use a specific canonical layout to take advantage of additional screen space." The page prescribes no column counts; canonical-layout grid details live on JS-walled m3.material.io.
- **Verdict:** confirmed for the breakpoints; "fixing no column count" is consistent with the docs' silence (inference, not an explicit statement).
- **Date checked:** 2026-12-08

## M2. UXF-25 / LAY-96 — Material navigation bar 3–5 destinations
- **Claim as stated:** Material navigation bar holds 3-5 destinations.
- **Source title:** Material Design 3 in Compose — Android Developers (Navigation components)
- **URL fetched:** https://developer.android.com/develop/ui/compose/designsystems/material3 (200)
- **Verbatim:** "`NavigationBar` is used for compact devices when you want to target 5 or less destinations"
- **Verdict:** partially verified — developer.android.com confirms the upper bound ("5 or less"); the lower bound of 3 comes from the M3 spec on JS-walled m3.material.io and is not stated on developer.android.com.
- **Date checked:** 2026-12-08

## M3. MOT-132 / MOT-16 — easing tokens: decelerate to enter, accelerate to exit, standard on screen
- **Claim as stated:** Material 3 easing tokens — decelerate to enter, accelerate to exit, standard on screen.
- **Sources:** developer.android.com hosts the MotionScheme API reference (no token table) and mentions "emphasized decelerate" on the reposition-view page; the token table lives on JS-walled m3.material.io. Google's official material-components-android repo docs (docs/theming/Motion.md) carry it and were used.
- **URLs fetched:** https://developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme.md.txt (200 — no easing token table); https://m3.material.io/styles/motion/easing-and-duration/applying-easing-and-duration (JS-walled, title only); https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md (200); https://developer.android.com/develop/ui/compose/animation/quick-guide (200 — no token table)
- **Verbatim (MDC-Android Motion.md table):** "motionEasingStandardInterpolator … Easing used for utility focused animations that begin and end on screen." / "motionEasingStandardDecelerateInterpolator … Easing used for utitlity focused animations that enter the screen." [sic] / "motionEasingStandardAccelerateInterpolator … Easing used for utility focused animations that exit the screen." (Emphasized variants carry identical enter/exit semantics.)
- **Verdict:** confirmed — behaviour matches exactly. Caveat: verified via Google's material-components-android GitHub docs because developer.android.com does not publish the token table and m3.material.io is JS-walled.
- **Date checked:** 2026-12-08

## M4. SUR-17 — M3 dark theme elevation via tonal overlays
- **Claim as stated:** Material 3 dark theme elevation via tonal overlays.
- **Source title:** Material Design 3 in Compose — Android Developers (Elevation section)
- **URL fetched:** https://developer.android.com/develop/ui/compose/designsystems/material3 (200)
- **Verbatim:** "Material 3 represents elevation mainly using tonal color overlays. This is a new way to differentiate containers and surfaces from each other — increasing tonal elevation uses a more prominent tone — in addition to shadows." … "Elevation overlays in dark themes have also changed to tonal color overlays in Material 3. The overlay color comes from the primary color slot."
- **Verdict:** confirmed.
- **Date checked:** 2026-12-08

## G1. INT-09 — avoid disabled buttons where possible
- **Claim as stated:** GOV.UK advises avoiding disabled buttons where possible (poor contrast, confusion).
- **Source title:** Button — GOV.UK Design System ("Disabled buttons" section)
- **URL fetched:** https://design-system.service.gov.uk/components/button/ (200)
- **Verbatim:** "Disabled buttons have poor contrast and can confuse some users, so avoid them if possible." … "Only use disabled buttons if research shows it makes the user interface easier to understand."
- **Verdict:** confirmed — both the reasons and the "if possible" hedge are verbatim.
- **Date checked:** 2026-12-08

## G2. INT-120 — never preselect a radio option
- **Claim as stated:** GOV.UK: never preselect a radio option.
- **Source title:** Radios — GOV.UK Design System
- **URL fetched:** https://design-system.service.gov.uk/components/radios/ (200)
- **Verbatim:** "Do not pre-select radio options as this makes it more likely that users will: not realise they've missed a question; submit the wrong answer" … "Users cannot go back to having no option selected once they have selected one, without refreshing their browser window. Therefore, you should include 'None of the above' or 'I do not know' if they are valid options."
- **Verdict:** confirmed. (The Select page adds the same rule for selects used in questions: "you should not pre-select any of the options in case it influences users' answers.")
- **Date checked:** 2026-12-08

## G3. INT-90 — select as a last resort, prefer radios
- **Claim as stated:** GOV.UK: select as a last resort; prefer radios.
- **Source title:** Select — GOV.UK Design System
- **URL fetched:** https://design-system.service.gov.uk/components/select/ (200)
- **Verbatim:** "The select component should only be used as a last resort in public-facing services because research shows that some users find selects very difficult to use." … "Asking questions means you're less likely to need to use the select component, and can consider using a different solution, such as a Radios component."
- **Verdict:** confirmed.
- **Date checked:** 2026-12-08

## G4. LAY-20 / LAY-22 — 75-character lines; right-align columns of numbers
- **Claim as stated:** GOV.UK: lines kept to 75 characters; right-align columns of numbers.
- **Source titles:** Layout — GOV.UK Design System; Table — GOV.UK Design System
- **URLs fetched:** https://design-system.service.gov.uk/styles/layout/ (200); https://design-system.service.gov.uk/components/table/ (200)
- **Verbatim 1 (Layout):** "For most types of page, we recommend using either a 'two-thirds' or a 'two-thirds and one-third' layout. That stops lines of text getting so long that the page becomes difficult to read on desktop devices. This would usually mean no more than 75 characters per line."
- **Verbatim 2 (Table):** "When comparing columns of numbers, align the numbers to the right in table cells."
- **Verdict:** confirmed — with the nuance that the 75-character figure is a "usually" recommendation tied to the two-thirds layout, not an absolute limit.
- **Date checked:** 2026-12-08

## G5. WRI-26 / INT-43 — focus-move element (addition to section 8f above)
- **Claim as stated:** error summary at top repeating each message; focus moves to it.
- **Source title:** Error summary — GOV.UK Design System ("How it works")
- **URL fetched:** https://design-system.service.gov.uk/components/error-summary/ (200)
- **Verbatim:** "You must: move keyboard focus to the error summary (the govuk-frontend javascript will do this for you)" … "make sure the error messages in the error summary are worded the same as those which appear next to the inputs with errors"
- **Verdict:** confirmed — section 8f above covers top placement and repetition; the focus-move requirement ("You must: move keyboard focus to the error summary") completes the INT-43 half of the claim.
- **Date checked:** 2026-12-08

## Addendum fetch log (this pass)
- https://developer.apple.com/design/human-interface-guidelines/icons.md — 200
- https://developer.apple.com/design/human-interface-guidelines/buttons.md — 200
- https://developer.apple.com/design/human-interface-guidelines/alerts.md — 200
- https://developer.apple.com/design/human-interface-guidelines/menus.md — 200
- https://developer.apple.com/design/human-interface-guidelines/managing-notifications.md — 200
- https://developer.apple.com/design/human-interface-guidelines/notifications.md — 200
- https://developer.apple.com/design/human-interface-guidelines/onboarding.md — 200
- https://developer.apple.com/design/human-interface-guidelines/accessibility.md — 200
- https://developer.apple.com/design/human-interface-guidelines/entering-data.md — 200
- https://developer.apple.com/design/human-interface-guidelines/launching.md — 200
- https://developer.apple.com/design/human-interface-guidelines/forms.md — 404
- https://developer.apple.com/design/human-interface-guidelines/conventions.md — 404
- https://developer.apple.com/design/human-interface-guidelines/launch.md — 404
- https://developer.apple.com/design/human-interface-guidelines/performance.md — INVALID (JS shell; page does not exist)
- https://developer.apple.com/design/human-interface-guidelines/user-experience.md — INVALID (JS shell; page does not exist)
- https://developer.apple.com/design/human-interface-guidelines/writing.md — 200 (no ellipsis content; text-field hints only)
- https://developer.apple.com/tutorials/data/index/index.json — INVALID (JS shell, not JSON)
- https://developer.apple.com/videos/play/wwdc2019/423/ — 200 (transcript)
- https://developer.apple.com/videos/play/wwdc2023/10158/ — 200 (transcript)
- https://developer.android.com/develop/ui/compose/designsystems/material3 — 200
- https://developer.android.com/develop/ui/compose/designsystems/material3-color — 404
- https://developer.android.com/develop/ui/compose/designsystems/llms.txt — 200 (index)
- https://developer.android.com/guide/practices/screens_support — 200 (no size classes)
- https://developer.android.com/develop/ui/compose/layouts/adaptive/window-size-classes — 200
- https://developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme.md.txt — 200
- https://developer.android.com/design/ui/mobile/guides/patterns/predictive-back — 200
- https://developer.android.com/develop/ui/compose/animation/quick-guide — 200
- https://m3.material.io/styles/motion/easing-and-duration/applying-easing-and-duration — JS-walled (title only)
- https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md — 200 (Google-official M3 motion token table)
- https://design-system.service.gov.uk/components/button/ — 200
- https://design-system.service.gov.uk/components/radios/ — 200
- https://design-system.service.gov.uk/components/select/ — 200
- https://design-system.service.gov.uk/components/table/ — 200
- https://design-system.service.gov.uk/components/error-summary/ — 200
- https://design-system.service.gov.uk/styles/layout/ — 200
- https://design-system.service.gov.uk/styles/headings/ — 200
- https://design-system.service.gov.uk/styles/spacing/ — 200
- https://design-system.service.gov.uk/styles/type-scale/ — 200
- https://www.gov.uk/service-manual/agile-delivery/writing-user-stories — 200 (UXF-122 corroboration: "I need/want/expect to… So that…")

---

# ADDENDUM 2 — ARIA APG and remaining NN/g claims (second verifier pass, 2026-12-08)

## R1. INT-68 — APG slider keyboard: arrows/Home/End required; Page Up/Down optional; Shift+Arrow and ten-step size NOT standard
- **Claim as stated:** APG slider — arrows, Home, End required; Page Up/Down optional; Shift+Arrow and ten-step size are NOT standard (the canon corrected this).
- **Source title:** Slider Pattern — WAI-ARIA Authoring Practices Guide (APG)
- **URL fetched:** https://www.w3.org/WAI/ARIA/apg/patterns/slider/ (200)
- **Verbatim (Keyboard Interaction):** "Right Arrow: Increase the value of the slider by one step. Up Arrow: Increase the value of the slider by one step. Left Arrow: Decrease the value of the slider by one step. Down Arrow: Decrease the value of the slider by one step. Home: Set the slider to the first allowed value in its range. End: Set the slider to the last allowed value in its range." … "Page Up (Optional): Increase the slider value by an amount larger than the step change made by Up Arrow. Page Down (Optional): Decrease the slider value by an amount larger than the step change made by Down Arrow."
- **Verdict:** confirmed — arrows, Home and End carry no "(Optional)" marker; Page Up/Down are explicitly "(Optional)"; neither Shift+Arrow nor a fixed ten-step size appears anywhere in the pattern (the optional keys are defined only as "an amount larger than the step change"). The canon's correction stands.
- **Date checked:** 2026-12-08

## R2. INT-112 — APG listbox/menu focus: first item focused; disabled items remain focusable
- **Claim as stated:** APG listbox/menu focus — first item focused, disabled items remain focusable (canon's correction).
- **Source titles:** Listbox Pattern and Menu Pattern — APG
- **URLs fetched:** https://www.w3.org/WAI/ARIA/apg/patterns/listbox/ (200); https://www.w3.org/WAI/ARIA/apg/patterns/menu/ (200)
- **Verbatim 1 (Listbox):** "When a single-select listbox receives focus: If none of the options are selected before the listbox receives focus, the first option receives focus." (Multi-select: "focus is set on the first option and there is no automatic change in the selection state.")
- **Verbatim 2 (Menu):** "When a menu opens, or when a menubar receives focus, keyboard focus is placed on the first item."
- **Verbatim 3 (Menu, disabled):** "Disabled menu items are focusable but cannot be activated." … "When a menu item is disabled, aria-disabled is set to true."
- **Verdict:** confirmed — with two scope notes: (a) the "disabled items are focusable" sentence is in the Menu pattern; the Listbox pattern does not discuss disabled options; (b) menubar first-entry focus is set on "the first menuitem that is not disabled" (initial focus skips disabled items, but they remain focusable once focus is inside).
- **Date checked:** 2026-12-08

## R3. A11-29 — APG tabs: activation conditional (automatic or manual)
- **Claim as stated:** APG tabs — activation is conditional (automatic or manual).
- **Source title:** Tabs Pattern — APG
- **URL fetched:** https://www.w3.org/WAI/ARIA/apg/patterns/tabs/ (200)
- **Verbatim 1:** "Tabs With Automatic Activation: A tabs widget where tabs are automatically activated and their panel is displayed when they receive focus." / "Tabs With Manual Activation: A tabs widget where users activate a tab and display its panel by pressing Enter or Space."
- **Verbatim 2:** "It is recommended that tabs activate automatically when they receive focus as long as their associated tab panels are displayed without noticeable latency. Otherwise, automatic activation slows focus movement, which significantly hampers users' ability to navigate efficiently across the tab list."
- **Verdict:** confirmed — both activation models are defined, and the choice is explicitly conditional on panel-display latency.
- **Date checked:** 2026-12-08

## R4. INT-111 — APG tooltip pattern is work in progress; binding requirements from WCAG 1.4.13
- **Claim as stated:** APG tooltip pattern is work in progress; binding requirements from WCAG 1.4.13.
- **Source title:** Tooltip Pattern — APG
- **URL fetched:** https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/ (200)
- **Verbatim (WIP status):** "NOTE: This design pattern is work in progress; it does not yet have task force consensus." … "Progress and discussions are captured in issue 128." … "Work to develop a tooltip example is tracked by issue 127."
- **Verdict:** partially confirmed — the "work in progress" status is verbatim on the APG Tooltip page. However, the APG tooltip page does NOT cite WCAG 1.4.13 (Content on Hover or Focus) anywhere — the only WCAG references on the page are the site-wide "WCAG 2 Guidance" navigation links. The 1.4.13 binding requirements are a real WCAG 2.1/2.2 success criterion, but they come from WCAG itself, not from the APG page; a canon rule attributing them to the APG tooltip pattern would overstate that page.
- **Date checked:** 2026-12-08

## R5. MOT-104 — carousels: stop control required (APG pattern / WCAG 2.2.2)
- **Claim as stated:** APG/WCAG 2.2.2 for carousels — stop control required. Verify what APG says about carousels if a pattern exists.
- **Source titles:** Carousel (Slide Show or Image Rotator) Pattern — APG; Understanding SC 2.2.2 Pause, Stop, Hide — W3C WCAG 2.2
- **URLs fetched:** https://www.w3.org/WAI/ARIA/apg/patterns/carousel/ (200); https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html (200)
- **Verbatim 1 (APG carousel, functional requirements):** "If the carousel can automatically rotate, it also: Has a button for stopping and restarting rotation. … Stops rotating when keyboard focus enters the carousel. It does not restart unless the user explicitly requests it to do so. Stops rotating whenever the mouse is hovering over the carousel."
- **Verbatim 2 (APG carousel, rationale):** "Ensuring all users can easily control and are not adversely affected by slide rotation is an essential aspect of making carousels accessible."
- **Verbatim 3 (WCAG 2.2.2):** "For any moving, blinking or scrolling information that (1) starts automatically, (2) lasts more than five seconds, and (3) is presented in parallel with other content, there is a mechanism for the user to pause, stop, or hide it unless the movement, blinking, or scrolling is part of an activity where it is essential."
- **Verdict:** confirmed — an APG carousel pattern exists and mandates a stop/restart control for auto-rotating carousels. Note: the APG carousel page does not cite "2.2.2" by number; WCAG 2.2.2 is the underlying success criterion (verified on w3.org), and the APG requirements align with it (the focus-stop behaviour alone would NOT satisfy 2.2.2, which is why APG also requires an explicit button).
- **Date checked:** 2026-12-08

## N1. INT-51 / PRF-09 — indicator timing bounds (NN/g response times)
- **Claim as stated:** NN/g indicator timing bounds (0.1s / 1s / 10s; progress indicator for long waits).
- **Source title:** Response Times: The 3 Important Limits — NN/g (Jakob Nielsen, Jan 1, 1993, excerpt from Usability Engineering; publicly readable)
- **URL fetched:** https://www.nngroup.com/articles/response-times-3-important-limits/ (200)
- **Verbatim 1:** "0.1 second is about the limit for having the user feel that the system is reacting instantaneously…" / "1.0 second is about the limit for the user's flow of thought to stay uninterrupted…" / "10 seconds is about the limit for keeping the user's attention focused on the dialogue. For longer delays, users will want to perform other tasks while waiting for the computer to finish, so they should be given feedback indicating when the computer expects to be done."
- **Verbatim 2:** "As a rule of thumb, percent-done progress indicators should be used for operations taking more than about 10 seconds."
- **Verbatim 3 (2014 web addendum):** "For delays of more than 1 second, indicate to the user that the computer is working on the problem, for example by changing the shape of the cursor." … "Anything slower than 10 seconds needs a percent-done indicator as well as a clearly signposted way for the user to interrupt the operation."
- **Verdict:** confirmed — the bounds are 0.1s (instant), 1s (flow of thought; feedback needed beyond), 10s (attention; percent-done indicator needed beyond).
- **Date checked:** 2026-12-08

## N2. UXF-63 — "5 participants per group"
- **Claim as stated:** NN/g: 5 participants per group.
- **Source title:** Why You Only Need to Test with 5 Users — NN/g (Jakob Nielsen, Mar 18, 2000; publicly readable)
- **URL fetched:** https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/ (200). Note: https://www.nngroup.com/articles/5-users/ — 404.
- **Verbatim 1:** "The best results come from testing no more than 5 users and running as many small tests as you can afford." … "Spend this budget on 3 studies with 5 users each!"
- **Verbatim 2 (multi-group guidance):** "You need to test additional users when a website has several highly distinct groups of users. … I recommend: 3–4 users from each category if testing two groups of users; 3 users from each category if testing three or more groups of users (you always want at least 3 users to ensure that you have covered the diversity of behavior within the group)"
- **Verdict:** corrected from "5 participants per group" to "up to 5 participants per study for a single homogeneous group; 3–4 per group when testing two distinct groups, 3 per group for three or more groups". The "5" figure is a per-study ceiling, not a per-group rule.
- **Date checked:** 2026-12-08

## N3. PRF-68 / PRO-68 — parallel design merged variant 70%
- **Claim as stated:** NN/g: parallel design, merged variant improves measured usability 70%.
- **Source title:** 3 Design Processes for High Usability: Iterative Design, Parallel Design, and Competitive Testing — NN/g (Therese Fessenden, Dec 3, 2024; updated version of a 2011 Nielsen article; publicly readable)
- **URL fetched:** https://www.nngroup.com/articles/parallel-and-iterative-design (200)
- **Verbatim:** "In 1996, we conducted a research study of parallel design, in which we evaluated 3 different approaches: 1. Out of 4 parallel versions, simply pick the best one and iterate on it. This approach resulted in measured usability 56% higher than the average of the original 4 designs. 2. Follow the recommended process and use a merged design, instead of picking a winner. Here, measured usability was 70% higher, giving us an additional 14% gain from including the best ideas of the 'losing' designs. 3. Continue iterating from the merged design. After one iteration, measured usability was 152% higher than the average of the original designs."
- **Corroboration (search snippet, not fetched directly):** "Parallel Design and Testing" (https://nngroup.com/articles/parallel-design): "These interfaces are then merged to a unified design. In a case study, measured usability from version 1 to version 2 was improved by 18% when using traditional iterative design and by 70% when using parallel design."
- **Verdict:** confirmed — the merged (not winner-picked) design from 4 parallel versions measured 70% higher usability than the average of the original designs (vs 56% for pick-the-best).
- **Date checked:** 2026-12-08

## N4. UXF-116 — spot-check corroboration (3-5 evaluators, 1-2 hours)
- **Claim as stated:** NN/g: 3-5 evaluators for heuristic evaluation, 1-2 hours each.
- **Source title:** How to Conduct a Heuristic Evaluation — NN/g (Kate Moran & Kelley Gordon, Jun 25, 2023; publicly readable)
- **URL fetched:** https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/ (200) — independently re-fetched this pass to corroborate section 10 above.
- **Verbatim:** "Ideally, three to five people should independently evaluate the same interface." … "It's important to timebox this activity to make it manageable. We recommend reserving about 1–2 hours."
- **Verdict:** confirmed (matches section 10 above).
- **Date checked:** 2026-12-08

## N5. Remaining claim-36 items covered by the earlier pass
- UXF-120 (Jakob's law), TYP-101 (condensed 11.2%), WRI-52 (objective wording 27%, 1997), WRI-04 (grade 6-8) were verified with verbatim quotes and fetch logs in sections 11–14 above; all four NN/g articles were publicly readable (no paywall encountered, none bypassed). This pass did not re-fetch them.

## Addendum 2 fetch log
- https://www.w3.org/WAI/ARIA/apg/patterns/slider/ — 200
- https://www.w3.org/WAI/ARIA/apg/patterns/listbox/ — 200
- https://www.w3.org/WAI/ARIA/apg/patterns/menu/ — 200
- https://www.w3.org/WAI/ARIA/apg/patterns/tabs/ — 200
- https://www.w3.org/WAI/ARIA/apg/patterns/tooltip/ — 200
- https://www.w3.org/WAI/ARIA/apg/patterns/carousel/ — 200
- https://www.w3.org/WAI/ARIA/apg/patterns/ — 200 (index; lists Carousel and Tooltip patterns)
- https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html — 200 (SC 2.2.2 Pause, Stop, Hide)
- https://www.nngroup.com/articles/response-times-3-important-limits/ — 200 (public)
- https://www.nngroup.com/articles/5-users/ — 404
- https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/ — 200 (public)
- https://www.nngroup.com/articles/parallel-and-iterative-design — 200 (public)
- https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/ — 200 (public; spot-check)
- https://nngroup.com/articles/parallel-design — not fetched directly (websearch snippet only; corroboration for N3)

## Addendum 2 summary
- Confirmed: INT-68, INT-112 (scope notes), A11-29, MOT-104 (pattern exists; WCAG number not cited by APG), INT-51/PRF-09, PRF-68/PRO-68, UXF-116 (spot-check).
- Partially confirmed: INT-111 — WIP status verbatim; WCAG 1.4.13 not cited on the APG tooltip page.
- Corrected: UXF-63 — "5 per group" → up to 5 per study; 3–4 per group (two groups) / 3 per group (three or more).
- Paywall status: every NN/g page fetched in this verification was publicly readable; no paywall was encountered and nothing was bypassed.


---

# ADDENDUM 3 — reconciliation against the canon text (owner agent, 2026-12-08)

The verifier prompts paraphrased each claim. Several "corrected" or "partial" verdicts above were measured against that paraphrase, not against the rule. This section re-reads each flagged item against the canon's own text (rule files and docs/disagreements.md), and closes the remaining gaps with four extra fetches. Same rule as for COL-90 earlier: a correction counts only if the canon itself says the wrong thing.

## X1. MOT-08 (A6) — no correction; scope note only
- **Canon text:** values say "loaders avoid slow sway near 0.2Hz"; docs/disagreements.md says "The 0.2Hz limit comes from Apple's HIG".
- **Source:** A6 above, HIG Motion: "you want to avoid showing an oscillation that has a frequency of around 0.2 Hz because people can be very sensitive to this frequency."
- **Verdict:** confirmed. The rule's value matches the HIG. The verifier's "0.2Hz limit for idle motion" wording is not in the canon. Scope note: the sentence sits under Platform considerations > visionOS; the canon applies it to loaders on every platform. That is a generalisation the owner may want to note, not an error (open-questions.md item 12).

## X2. UXF-63 (N2) — no correction; the canon's second reference states the per-group figure
- **Canon text:** "about 5 participants per user group"; values: "with several distinct groups, 3 to 4 per group".
- **Extra fetch:** How Many Test Users in a Usability Study? — NN/g, https://www.nngroup.com/articles/how-many-test-users/ (200), the second reference in docs/evidence.md for UXF-63.
- **Verbatim:** "When the users and their tasks are this different, you're essentially running a new test for each target audience, and you'll need close to 5 users per group. Typically, you can get away with 3–4 users per group because the user experience will overlap somewhat between the two groups."
- **Verdict:** confirmed. N2 read only "Why You Only Need to Test with 5 Users"; the canon's other cited article supports "about 5 per user group" and "3 to 4 per group" in those words. N2's "3 per group for three or more groups" is extra detail the rule does not contradict.

## X3. INT-111 (R4) — no correction
- **Canon text:** docs/disagreements.md: "The APG tooltip pattern is still marked work in progress; the binding requirements come from WCAG 1.4.13." docs/evidence.md cites the WCAG 1.4.13 Understanding doc and the APG tooltip page as separate references.
- **Verdict:** confirmed. The canon never says the APG page cites 1.4.13; it takes the binding part from WCAG directly. R4's "partial" was about the paraphrase.

## X4. UXF-25 / LAY-96 (M2) — lower bound now confirmed first-party
- **Canon text:** UXF-25 values "bottom bar: 3 to 5"; LAY-96 values "Android: navigation bar with 3 to 5 destinations at compact width"; disagreements: "Material allows 3 to 5 destinations in a navigation bar; Apple suggests five or fewer tabs."
- **Extra fetch 1:** Layouts and navigation patterns — Android Developers, https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns (200), the reference docs/evidence.md gives for both rules.
- **Verbatim:** "The navigation bar can hold three to five navigation destinations across the same hierarchy level. This component translates to the navigation rail for large screens."
- **Extra fetch 2:** Tab bars — Apple HIG, https://developer.apple.com/design/human-interface-guidelines/tab-bars.md (200).
- **Verbatim:** "If horizontal space limits the number of visible tabs, the trailing tab becomes a More tab in iOS and iPadOS ... so limit scenarios in your app where this can happen." / "If you let people select their own tabs, aim for a default list of five or fewer to preserve continuity between compact and regular view sizes."
- **Verdict:** confirmed, both bounds. M2 fetched a different Android page (the Compose Material 3 page), which states only the upper bound. Scope note: HIG's "five or fewer" sits in the customisable-tab-bar paragraph; the More-tab overflow warning is general.

## X5. INT-41 (A8) — confirmed with a nuance on "Done"
- **Canon text:** docs/disagreements.md: "Apple HIG keeps Continue and a sheet's Done inactive until required data is present."
- **Source for Continue:** A8 above, HIG Entering data: "if you include a Next or Continue button after a set of text fields, make the button available only after people enter the data you require."
- **Extra fetch:** Sheets — Apple HIG, https://developer.apple.com/design/human-interface-guidelines/sheets.md (200).
- **Evidence for Done:** the multi-step section ("For sheets with a multi-step flow, the placement of buttons can vary across steps.") shows "an inactive Done button" on the first and subsequent steps and an active one on the final step. This is in the illustrations' descriptions only; no prose sentence ties Done to required data.
- **Verdict:** confirmed for Continue (prose). Supported for Done by illustration only. No change proposed; recorded in open-questions.md item 13 in case the owner wants the wording tightened.

## X6. PRF-81 (A5) — confirmed; rule wording slightly stronger than the source
- **Canon text:** rule: "reach the first interactive frame about 400ms after a cold launch"; disagreements: "WWDC 2019 sets 400ms to the first frame".
- **Source:** A5 above: "we need to hit the goal of rendering our first frame within 400 milliseconds ... by the time that launch animation is complete, your app is interactive and responsive."
- **Verdict:** confirmed. The disagreements entry matches the source exactly. The rule's "first interactive frame" merges two WWDC targets (first frame at 400ms; interactive by the end of the launch animation). Owner wording decision, open-questions.md item 11.

## X7. MOT-132 (M3) — exact values confirmed
- **Canon values:** Standard cubic-bezier(0.2, 0, 0, 1); standard decelerate (0, 0, 0, 1); standard accelerate (0.3, 0, 1, 1); emphasized decelerate (0.05, 0.7, 0.1, 1); emphasized accelerate (0.3, 0, 0.8, 0.15); emphasized on-screen is a two-segment path.
- **Extra fetch:** material-components-android docs/theming/Motion.md (raw, 200), the reference docs/evidence.md gives for MOT-132.
- **Verbatim (table):** "motionEasingStandardInterpolator | cubic-bezier: 0.2, 0, 0, 1" / "motionEasingStandardDecelerateInterpolator | cubic-bezier: 0, 0, 0, 1" / "motionEasingStandardAccelerateInterpolator | cubic-bezier: 0.3, 0, 1, 1" / "motionEasingEmphasizedInterpolator | path: M 0,0 C 0.05, 0, 0.133333, 0.06, 0.166666, 0.4 C 0.208333, 0.82, 0.25, 1, 1, 1" / "motionEasingEmphasizedDecelerateInterpolator | cubic-bezier: 0.05, 0.7, 0.1, 1" / "motionEasingEmphasizedAccelerateInterpolator | cubic-bezier: 0.3, 0, 0.8, 0.15"
- **Verdict:** confirmed, all five beziers exact and the two-segment emphasized path as stated. M3 checked the semantics only; this closes the numbers.

## X8. LAY-104 (M1) — reference URL is live
- docs/evidence.md cites https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes. M1 fetched .../window-size-classes; curl shows that path redirects to the cited URL (both end at use-window-size-classes, 200, same 362,648 bytes). No evidence patch needed.

## X9. Remaining addendum items checked against the canon text
- **MOT-50 (A7):** canon cites "Apple WWDC23: Animate with springs" already, which is the source A7 found. Confirmed, attribution already correct.
- **INT-112 (R2):** canon values say "APG: a menu focuses its first item, and disabled items stay focusable", which is the Menu pattern's wording. Confirmed; R2's scope note (the Listbox pattern is silent on disabled options) does not touch the rule.
- **MOT-104 (R5):** canon values say "hover or focus pausing alone does not meet WCAG 2.2.2" and require a stop button; both match R5. Confirmed.
- **A11-29 (R3):** disagreements: "We follow the conditional version, which matches the APG." Confirmed by R3.
- **INT-68 (R1):** canon values mark Page Up/Down optional in APG and Shift+Arrow as outside APG. Confirmed by R1.
- **INT-51 / PRF-09 (N1):** NN/g's 0.1s / 1s / 10s limits confirmed. The canon's 300ms and 400ms show-delays are `consensus`/`practice` values and are not claimed to come from this article; no conflict.
- **PRO-68 (N3):** confirmed (merged design 70% vs pick-the-best 56%). N3's "PRF-68" label is a slip in the verifier prompt: PRF-68 is the INP yield rule and cites web.dev, not NN/g. Only PRO-68 applies.
- **LAY-17 (M1):** disagreements already says "Material 3 and Android define window size classes by width (600, 840, 1200, 1600dp) and fix no column count". Confirmed; "fix no column count" is the docs' silence, as M1 notes.
- **SUR-17 (M4), INT-09 (G1), INT-120 (G2), INT-90 (G3), LAY-20 / LAY-22 (G4), WRI-26 / INT-43 (G5), UXF-116 (N4):** confirmed as recorded above; no canon wording conflicts.

## Addendum 3 fetch log
- https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns — 200
- https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes — 200
- https://developer.android.com/develop/ui/compose/layouts/adaptive/window-size-classes — 200 after redirect to use-window-size-classes
- https://developer.apple.com/design/human-interface-guidelines/sheets.md — 200
- https://developer.apple.com/design/human-interface-guidelines/entering-data.md — 200 (re-read for X5)
- https://developer.apple.com/design/human-interface-guidelines/tab-bars.md — 200
- https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md — 200
- https://www.nngroup.com/articles/how-many-test-users/ — 200 (public)

## Addendum 3 summary
- Corrections to the canon: **none**. Three addendum flags (MOT-08, UXF-63, INT-111) dissolve against the canon's actual text; one partial (UXF-25 / LAY-96 lower bound) is now confirmed first-party.
- Wording notes for the owner (no patch): PRF-81 "first interactive frame"; MOT-08 visionOS scope; INT-41 "a sheet's Done" rests on illustrations.
- Verifier-prompt slip: "PRF-68" in N3 should read PRO-68 only.

## Addendum 4: proxy reads re-checked first-hand (2026-12-08)

Every verdict above that rested on an r.jina.ai render-proxy read was re-checked against a first-party copy:

- Apple HIG Color, Typography and Materials: Apple's own Markdown alternates, cached in the WP1 pass (`wp1-cache/text/78b9889d526cf487.txt`, `b0bc06c4f2105253.txt`, `ea4946184d175710.txt`). All 15 TYP-95 table rows (macOS and tvOS sizes, leading and weights) are in Apple's Typography tables exactly. The quotes for TYP-106, TYP-107, COL-91 and COL-89 match verbatim. COL-88's quote matches to its last sentence, where Apple's text links the API name. The Materials page has no tint guidance, as the proxy read found.
- m3.material.io colour pages: the site's own content files (`/_dsm/content/m3/...json`, allowed by robots.txt), saved as `wp5-cache/m3-site/color-how-the-system-works.json`. It says tones run "from 0 to 100 in increments of 10, as well as 95, 98, and 99", with 13 tones from a key colour, as read before.
- USWDS typography: fetched direct from designsystem.digital.gov (`wp5-cache/round5/uswds-typography.html`). The 1.5x heading whitespace guidance is there, as read before.

No verdict changes.

