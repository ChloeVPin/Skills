# WP5 — Apple HIG topics the canon does not cite, and Material 3 on the web (2026-12-08)

Closes the two gaps left open in notes/wp5-reading-gaps.md sections 1 and 2. Everything here was read first-hand from first-party files, fetched one request at a time (curl, `sleep 1`, UA `canon-research-fetch/1.0`) and saved under `wp5-cache/hig/` (HIG) and `wp5-cache/hig/m3/` (Material). No render proxy, login or paywall was involved. Every Apple quote in section 2 was checked by script as an exact substring of the saved `.md` file and is under 25 words.

## 1. Method and enumeration

**Enumeration.** The HIG landing page's Markdown alternate (`https://developer.apple.com/design/human-interface-guidelines.md`) and the DocC index JSON (`https://developer.apple.com/tutorials/data/design/human-interface-guidelines.json`) were both fetched (200). Both list only the six top-level sections, so topics were enumerated from each section's own `.md` page, and Components from its eight sub-group pages. All section and sub-group pages are saved as `_section-*.md` in the cache.

| Section | Topics | Cited in evidence.md | Uncited | Read | Skipped |
|---|---|---|---|---|---|
| Getting started | 9 | 1 | 8 | 1 | 7 |
| Foundations | 18 | 10 | 8 | 6 | 2 |
| Patterns | 25 | 7 | 18 | 16 | 2 |
| Components (8 groups) | 64 | 7 | 57 | 43 | 14 |
| Inputs | 13 | 2 | 11 | 3 | 8 |
| Technologies | 29 | 0 | 29 | 3 | 26 |
| **Total** | **158** | **27** | **131** | **72** | **59** |

So the real gap was 131 uncited topics, 94 of them in the four sections the brief names, not "~45". The 27 cited topics (`grep -o "human-interface-guidelines/[a-z0-9-]*" docs/evidence.md | sort -u`) are: accessibility, alerts, buttons, color, dark-mode, designing-for-ios, drag-and-drop, gestures, icons, keyboards, launching, layout, managing-notifications, materials, menus, motion, notifications, offering-help, playing-audio, playing-haptics, right-to-left, sheets, tab-bars, text-fields, typography, undo-and-redo, writing. All 27 exist in today's topic list.

Cited elsewhere in the workspace but not in evidence.md, and therefore still in the read set: entering-data (evidence-additions.md, INT-41), inclusion (SUR-57), segmented-controls (UXF-75), sidebars (UXF-80), onboarding (fetched in wp3b, not cited). The workspace also uses six slugs that are not current topics: colors, conventions, forms, launch, performance, user-experience (the last two were already recorded as JS-shell-only in wp5-reading-gaps.md).

**Read (72).** All 68 topics in Foundations, Patterns, Components and Inputs that bear on app or web interface design. I also read four topics outside those sections because they bear directly on interface design: design-principles (Getting started), voiceover, generative-ai and machine-learning (Technologies). The 68 pages in those four sections were read in full. For generative-ai and machine-learning I read every guideline paragraph's lead sentence, and the full paragraph wherever a row was recorded. Every guideline concrete enough to be a rule was compared with the canon by keyword search over text, values, why, unless and check, and the closest rules were read in full before classing.

**Skipped (59), with a one-word reason.**
- Foundations (2): immersive-experiences (visionOS), spatial-layout (visionOS).
- Patterns (2): live-viewing-apps (domain: live TV, EPG and cloud DVR; fetched and skimmed to confirm scope), workouts (fitness).
- Components (14): lockups (tvOS), dock-menus (system), home-screen-quick-actions (system), ornaments (visionOS), digit-entry-views (tvOS), activity-rings (fitness), app-shortcuts (Siri), complications (watchOS), controls (system), live-activities (system), snippets (Siri), top-shelf (tvOS), watch-faces (watchOS), widgets (system).
- Inputs (8): action-button (hardware), camera-control (hardware), digital-crown (hardware), eyes (visionOS), game-controls (games), gyro-and-accelerometer (hardware), nearby-interactions (hardware), remotes (tvOS).
- Getting started (7, outside the four sections): designing-for-ipados (overview), designing-for-macos (overview), designing-for-tvos (overview), designing-for-visionos (overview), designing-for-watchos (overview), designing-for-games (games), designing-for-iphone-duo (overview). The landing page lists designing-for-macos and designing-for-iphone-duo as "New and updated". They summarise other topics but are the obvious next read if platform overviews are wanted.
- Technologies (26): airplay (media), always-on (hardware), app-clips (distribution), apple-in-app-purchase (commerce), apple-pay (payments), augmented-reality (AR), carekit (health), carplay (automotive), game-center (games), healthkit (health), homekit (home), icloud (service), id-verifier (identity), imessage-apps-and-stickers (messaging), live-photos (media), mac-catalyst (porting), maps (mapping), nfc (hardware), photo-editing (extension), researchkit (research), shareplay (service), shazamkit (audio), sign-in-with-apple (product), siri (voice), tap-to-pay-on-iphone (payments), wallet (payments).

Inside read pages, sections that apply only to visionOS, tvOS or watchOS hardware, API names and system-feature mechanics were skipped. Each topic's note in section 2 says what was left out.

**Fetch failures: none.** Every request returned 200, and every HIG `.md` was served as `text/markdown`. The cache holds 73 topic pages (72 read plus live-viewing-apps, checked for scope) and 16 index files (the landing `.md`, the DocC JSON, 6 section pages and 8 Components sub-group pages). Material sources are listed in section 3.

**Classes.** covered = the canon already says it (ID only, no proposal). refines = the canon has the rule but a value differs or Apple adds a concrete detail. new = nothing in the canon. conflicts = the canon says otherwise. Tier is suggested conservatively: must only where Apple states a requirement or a licence or accessibility obligation applies. Basis is std throughout, because the HIG is a platform owner's guideline. "Topic dir" names the existing canon rules file that the nearest rule lives in.

**Limits.**
- The 68 topics in the four sections were classified in four parallel passes (Foundations with Inputs, Patterns, and Components in two halves). All four used the same canon search tool. I classified the four extra topics myself. I spot-checked every conflict, all 159 "new" rows by proposal text and a random sample of "covered" rows. I did not re-derive every row.
- A "covered" verdict sometimes rests on a broader canon rule. For example, file-management's "use the default file browser" maps to UXF-16's "use standard patterns".
- Twelve rows say "Same proposal as …" and reuse a proposal written under another topic. Passkeys appear twice, under privacy and managing-accounts.

## 2. Findings per topic

Columns: Topic (URL) | Quote (verbatim, from the saved `.md`) | Nearest canon rule(s) | Class | Proposed rule (own words; blank when covered) | Topic dir / tier / basis. Topic URLs are the HTML pages; the `.md` alternate of each was what was fetched. Topics are grouped by HIG section; the last group holds the four topics read outside the brief's four sections.

### Foundations

#### app-icons

Covers layered icon design, shape, appearances and specifications. Skipped: Icon Composer/Liquid Glass layer mechanics (tooling), tvOS/visionOS/watchOS specifics (platform hardware), Apple-hardware replica ban (legal).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| app-icons (https://developer.apple.com/design/human-interface-guidelines/app-icons) | "For iOS, iPadOS, and macOS icons, provide square layers so the system can apply rounded corners." | SUR-83 | covered | | — |
| app-icons (https://developer.apple.com/design/human-interface-guidelines/app-icons) | "Keep primary content centered to avoid truncation when the system adjusts corners or applies masking." | SUR-93, SUR-83 | covered | | — |
| app-icons (https://developer.apple.com/design/human-interface-guidelines/app-icons) | "If you do import a background layer, make sure it’s full-bleed and opaque." | SUR-83, SUR-93 | covered | | — |
| app-icons (https://developer.apple.com/design/human-interface-guidelines/app-icons) | "Include text only when it’s essential to your experience or brand." | SUR-91 | refines | Keep text out of an app icon unless it is the brand mark itself; never repeat the app name or add words such as Watch, Play or New. | surfaces/images-and-media.md / should / std |
| app-icons (https://developer.apple.com/design/human-interface-guidelines/app-icons) | "Prefer illustrations to photos and avoid replicating UI components." | VIS-08, SUR-55 | new | Build an app icon around one simple drawn concept on a plain or gradient background; never use a photo, a screenshot or copies of standard UI controls. | surfaces/images-and-media.md / should / std |
| app-icons (https://developer.apple.com/design/human-interface-guidelines/app-icons) | "Make sure to avoid extremely thin line weights and sharp corners, because they tend to lose detail and crispness in smaller icon sizes" | SUR-51 | refines | Add to SUR-51: in app icons avoid hairline strokes and sharp corners, which lose detail at the smallest system sizes. | surfaces/icons.md / should / std |
| app-icons (https://developer.apple.com/design/human-interface-guidelines/app-icons) | "Let the system handle blurring and other visual effects." | none | new | On Apple platforms, ship app icon layers without baked-in highlights, drop shadows, bevels, blurs or glows; the system applies its own. | surfaces/images-and-media.md / should / std |
| app-icons (https://developer.apple.com/design/human-interface-guidelines/app-icons) | "Keep your icon’s features consistent across appearances." | COL-64, SUR-66 | refines | Give an app icon dark and tinted variants that keep the default's shapes and change only colour, avoiding excessively bright artwork in the dark variant. | surfaces/images-and-media.md / should / std |
| app-icons (https://developer.apple.com/design/human-interface-guidelines/app-icons) | "Provide a visually consistent icon design across all the platforms your app supports." | none | new | Use one icon design on every platform the product ships on, letting each platform's mask set the outer shape. | surfaces/images-and-media.md / should / std |
| app-icons (https://developer.apple.com/design/human-interface-guidelines/app-icons) | "The system automatically scales your icon to produce smaller variants that appear in certain locations, such as Settings and notifications." | SUR-83 | new | Supply a native Apple app icon as one unmasked square master (1024x1024 px for iOS, iPadOS, macOS and visionOS; 1088x1088 px for watchOS) and let the system scale it. | surfaces/images-and-media.md / should / std |

#### branding

Covers brand voice, accent colour, fonts, logos and launch screens. Skipped: voice-and-tone line (too general to be a rule), trademark line (legal).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| branding (https://developer.apple.com/design/human-interface-guidelines/branding) | "Minimize its use on controls and instead use it intentionally for primary actions or status indicators" | COL-04, COL-05, COL-06 | covered | | — |
| branding (https://developer.apple.com/design/human-interface-guidelines/branding) | "It can work well to use a custom font for headlines and subheadings while using system fonts for body copy and captions" | TYP-56, TYP-59, TYP-105 | refines | In native Apple apps, confine a brand face to headings and subheadings and set body and caption text in the system font, which is tuned for small sizes. | typography/choosing-typefaces.md / consider / std |
| branding (https://developer.apple.com/design/human-interface-guidelines/branding) | "Express your brand with familiar components." | UXF-16, PRO-102 | covered | | — |
| branding (https://developer.apple.com/design/human-interface-guidelines/branding) | "Resist the temptation to display your logo throughout your app or game unless it’s essential for providing context." | none | new | Show the logo only where it gives context, such as the home link or sign-in; never repeat it across screens or spend space on elements that only display the brand. | layout/hierarchy-and-composition.md / should / std |
| branding (https://developer.apple.com/design/human-interface-guidelines/branding) | "Avoid using a launch screen as a branding opportunity." | UXF-93, PRF-81 | covered | | — |

#### images

Covers scale factors, formats and image QA. Skipped: tvOS layered/parallax images, visionOS spatial photos, watchOS autoscaling PDFs (platform hardware).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| images (https://developer.apple.com/design/human-interface-guidelines/images) | "Provide high-resolution assets for all bitmap images in your app, for every device you support." | PRF-28, PRF-29 | refines | In native apps supply every bitmap at the platform's scale factors: @2x and @3x on iOS, @2x on iPadOS and watchOS, @1x and @2x on macOS and tvOS. | performance/loading-assets.md / should / std |
| images (https://developer.apple.com/design/human-interface-guidelines/images) | "position control points at whole values so that they’re cleanly aligned at 1x" | SUR-75 | covered | | — |
| images (https://developer.apple.com/design/human-interface-guidelines/images) | "Flat icons, interface icons, and other flat artwork that requires high-resolution scaling" | VIS-63 | covered | | — |
| images (https://developer.apple.com/design/human-interface-guidelines/images) | "Include a color profile with each image." | COL-47, COL-91 | new | Embed a colour profile in every bitmap asset so its colours render as intended on different displays. | color/gamut-and-gradients.md / should / std |
| images (https://developer.apple.com/design/human-interface-guidelines/images) | "Always test images on a range of actual devices." | PRO-86, SUR-51 | refines | Check bitmap images on real devices at each pixel density for pixelation, stretching and compression before release. | process/prototype-to-production.md / consider / std |

#### inclusion

Covers inclusive language, gender, representation, stereotypes, disability and localisation. SUR-57's citation of this page is already pending in evidence-additions.md. Skipped: general empathy discussion (not rule-shaped).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| inclusion (https://developer.apple.com/design/human-interface-guidelines/inclusion) | "Pay attention to how you refer to people." | WRI-05 | covered | | — |
| inclusion (https://developer.apple.com/design/human-interface-guidelines/inclusion) | "Avoid using specialized or technical terms without defining them." | WRI-04 | covered | | — |
| inclusion (https://developer.apple.com/design/human-interface-guidelines/inclusion) | "Replace colloquial expressions with plain language." | WRI-04 | covered | | — |
| inclusion (https://developer.apple.com/design/human-interface-guidelines/inclusion) | "Humor is highly subjective and — similar to colloquial expressions — difficult to translate from one culture to another." | WRI-07, WRI-91 | refines | Keep humour out of strings that are translated or shown repeatedly, not only out of serious moments. | writing/vocabulary-and-voice.md / consider / std |
| inclusion (https://developer.apple.com/design/human-interface-guidelines/inclusion) | "You can help everyone feel welcome in your app or game by avoiding unnecessary references to specific genders." | none | new | Write copy without gendered pronouns for unspecified people, using plural or role nouns, and depict a generic person with a non-gendered figure. | writing/vocabulary-and-voice.md / should / std |
| inclusion (https://developer.apple.com/design/human-interface-guidelines/inclusion) | "Most apps and games don’t need to know a person’s gender, but if you require this information" | UXF-45 | new | Ask for gender only when the product needs it, and then offer options beyond two (such as nonbinary, self-identify and decline to state) plus a way to give pronouns. | interaction/forms.md / should / std |
| inclusion (https://developer.apple.com/design/human-interface-guidelines/inclusion) | "Using a context-specific experience to communicate something is useless for everyone who doesn’t share that context and effectively excludes them." | none | new | If security questions are used, base them on experiences everyone has, never on circumstances such as college or car ownership. | interaction/forms.md / consider / std |
| inclusion (https://developer.apple.com/design/human-interface-guidelines/inclusion) | "As you create copy and images that represent people, portray a range of human characteristics and activities." | VIS-08, VIS-12 | new | When imagery depicts people, show a range of ages, bodies, abilities and backgrounds, and never cast occupations or roles by stereotype. | visual/imagery-and-illustration.md / should / std |
| inclusion (https://developer.apple.com/design/human-interface-guidelines/inclusion) | "Avoid images and language that exclude people with disabilities." | none | new | Never use a disability as a metaphor for a negative quality, and describe a person before any disability they have. | writing/vocabulary-and-voice.md / should / std |
| inclusion (https://developer.apple.com/design/human-interface-guidelines/inclusion) | "Colors often have strong culture-specific meanings, so it’s essential to discover how people respond to specific colors in each locale you support." | COL-70 | covered | | — |

#### privacy

Covers data minimisation, permission requests, pre-alert screens, tracking prompts and authentication. Skipped: App Store privacy disclosures, keychain/sandbox/signing (engineering), on-device processing (engineering), location-button and visionOS ARKit specifics (system components).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| privacy (https://developer.apple.com/design/human-interface-guidelines/privacy) | "Request access only to data that you actually need." | UXF-99, UXF-45 | covered | | — |
| privacy (https://developer.apple.com/design/human-interface-guidelines/privacy) | "Avoid requesting permission at launch unless the data or resource is required for your app to function." | UXF-99, INT-105 | covered | | — |
| privacy (https://developer.apple.com/design/human-interface-guidelines/privacy) | "Use sentence case, avoid passive voice, and include a period at the end." | WRI-21 | refines | Write a permission's purpose text as one active, specific sentence in sentence case with a full stop, saying what the access is used for rather than citing a better experience. | writing/buttons-links-and-form-text.md / should / std |
| privacy (https://developer.apple.com/design/human-interface-guidelines/privacy) | "Include only one button and make it clear that it opens the system alert." | UXF-99 | covered | | — |
| privacy (https://developer.apple.com/design/human-interface-guidelines/privacy) | "Don’t include additional actions in your custom screen or window, unless needed to obtain a legal consent." | UXF-99 | refines | Give a pre-permission screen no close, cancel or other action besides its single Continue button, unless legal consent requires one. | ux/consent-permissions-and-notifications.md / should / std |
| privacy (https://developer.apple.com/design/human-interface-guidelines/privacy) | "displaying an image of the alert, and annotating the screen behind the alert" | UXF-99 | refines | Add to UXF-99: never show a picture of the system prompt or annotate the screen behind it to steer the choice. | ux/consent-permissions-and-notifications.md / should / std |
| privacy (https://developer.apple.com/design/human-interface-guidelines/privacy) | "Avoid relying solely on passwords for authentication." | A11-54, INT-122 | new | Offer passkeys for sign-in, and where passwords remain, back them with two-factor authentication. | interaction/forms.md / should / std |
| privacy (https://developer.apple.com/design/human-interface-guidelines/privacy) | "Avoid inventing custom authentication schemes." | A11-54 | new | Use the platform's sign-in features (passkeys, password autofill, Sign in with Apple) instead of a custom authentication scheme. | interaction/forms.md / should / std |

#### sf-symbols

Covers rendering modes, variants, weights/scales, animations and custom symbols. Skipped: rendering-mode, gradient and animation-preset mechanics (API catalogue), custom-symbol export and margin tooling, Apple-product symbol restrictions (folded into the licence row).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "corresponds to a weight of the San Francisco system font, helping you achieve precise weight matching between symbols and adjacent text" | SUR-47 | covered | | — |
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "The outline variant works well in toolbars, lists, and other places where you display a symbol alongside text." | SUR-50 | covered | | — |
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "you could use the slash variant of a symbol to show that an item or action is unavailable" | SUR-50, SUR-78 | new | Show that an item or action is off or unavailable with the slash variant of its own glyph rather than a different icon. | surfaces/icons.md / consider / std |
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "Symbols that use an enclosing shape — like a square or circle — can improve legibility at small sizes." | SUR-51 | refines | Add to SUR-51: at the smallest sizes, an enclosed variant (the glyph inside a circle or square) is a legible alternative. | surfaces/icons.md / consider / std |
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "Use variable color to communicate change — don’t use it to communicate depth." | none | new | Use a stepped fill across an icon's layers only to show a changing level such as signal or volume, and use opacity tiers, not level fills, for hierarchy. | surfaces/icons.md / consider / std |
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "Apply symbol animations judiciously." | MOT-01, MOT-10 | covered | | — |
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "Down-up, where the outgoing symbol scales down and the incoming symbol scales up, communicating a change in state." | MOT-38 | covered | | — |
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "Create a custom symbol that’s consistent with the ones the system provides in level of detail, optical weight, alignment, position, and perspective." | SUR-73 | covered | | — |
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "Provide alternative text labels for custom symbols." | SUR-90 | covered | | — |
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "Regardless of rendering mode, using system-provided colors ensures that symbols automatically adapt to accessibility accommodations and appearance modes like vibrancy and Dark Mode." | COL-73 | covered | | — |
| sf-symbols (https://developer.apple.com/design/human-interface-guidelines/sf-symbols) | "the prohibition against using symbols — or images that are confusingly similar — in app icons, logos, or any other trademarked use" | SUR-43 | new | Never use an SF Symbol, or a look-alike, in an app icon, logo or other trademarked mark. | surfaces/icons.md / must / std |

### Patterns

#### charting-data

Note: when to chart, simplicity, accessibility, chart types, descriptive text, sizing, consistency. The "match size to functionality" advice has no testable value and is not rowed.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| charting-data (https://developer.apple.com/design/human-interface-guidelines/charting-data) | "consider offering the data in other ways, such as in a list or table that people can scroll, search, and sort." | VIS-40 | covered |  | visual/data-graphics.md / should / std |
| charting-data (https://developer.apple.com/design/human-interface-guidelines/charting-data) | "consider giving people a way to reveal it gradually" | VIS-40, VIS-45, VIS-47 | refines | Keep the default chart sparse and let people opt into more detail (finer levels, subsets, extra series) instead of drawing everything at once. | visual/data-graphics.md / should / std |
| charting-data (https://developer.apple.com/design/human-interface-guidelines/charting-data) | "Make every chart in your app accessible." | A11-22, A11-23, A11-81 | covered |  | accessibility/names-and-text-alternatives.md / must / std |
| charting-data (https://developer.apple.com/design/human-interface-guidelines/charting-data) | "In general, prefer using common chart types." | VIS-40 | covered |  | visual/data-graphics.md / should / std |
| charting-data (https://developer.apple.com/design/human-interface-guidelines/charting-data) | "If you need to create a chart that presents data in a novel way, help people learn how to interpret the chart." | VIS-40 | new | When a chart uses an unfamiliar form, teach how to read it the first time it appears, for example by introducing its parts one at a time. | visual/data-graphics.md / consider / std |
| charting-data (https://developer.apple.com/design/human-interface-guidelines/charting-data) | "Descriptive text titles, subtitles, and annotations help emphasize the most important information in a chart" | A11-22, VIS-40 | refines | Give each chart a visible title or headline that states its main takeaway and annotate the key values; this text supplements the accessible alternative and never replaces it. | visual/data-graphics.md / should / std |
| charting-data (https://developer.apple.com/design/human-interface-guidelines/charting-data) | "it’s important to use one chart type and consistent colors, annotations, layouts, and descriptive text to signal that the dataset remains the same" | COL-67, VIS-40 | refines | Charts of the same dataset (a preview and its expanded view, or several perspectives) keep one chart type, colours, marks, annotations and layout; change type or style only to signal a real difference. | visual/data-graphics.md / should / std |

#### collaboration-and-sharing

Note: mostly the system share sheet, CloudKit/iCloud Drive, Messages and SharePlay integration (skipped as system technology); two items generalise.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| collaboration-and-sharing (https://developer.apple.com/design/human-interface-guidelines/collaboration-and-sharing) | "reminds people that the content is shared and identifies who’s sharing it" | none | new | Put Share in the toolbar, and once content is shared keep a visible indicator beside it showing that it is shared and with whom. | interaction/states-and-affordance.md / consider / std |
| collaboration-and-sharing (https://developer.apple.com/design/human-interface-guidelines/collaboration-and-sharing) | "Write succinct phrases that summarize the sharing permissions you support." | WRI-12, UXF-11 | new | Summarise sharing access in one plain phrase that says who can do what (Apple's example: "Only invited people can edit"), and keep the access choices few and grouped. | writing/buttons-links-and-form-text.md / should / std |

#### entering-data

Note: gathering data, field prompts, secure fields, choices, paste/drop, validation, required data, macOS expansion tooltips. tvOS digit-entry and visionOS secure-field notes skipped (platform-only). evidence-additions.md already cites this page for INT-41.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| entering-data (https://developer.apple.com/design/human-interface-guidelines/entering-data) | "Don’t ask people to enter information that you can gather automatically" | UXF-15, UXF-118, A11-109 | covered |  | ux/choices-defaults-and-cognitive-limits.md / should / std |
| entering-data (https://developer.apple.com/design/human-interface-guidelines/entering-data) | "you might display a prompt in a text field — like “username@company.com” — or provide an introductory label" | INT-35, A11-19, WRI-17 | conflicts | No change to INT-35 or A11-19 (WCAG 3.3.2 plus NN/g and GOV.UK research hold on the web); record in disagreements.md that the HIG offers an in-field prompt as an alternative to a label in native text fields. | interaction/forms.md / must (INT-35 unchanged; record only) / std |
| entering-data (https://developer.apple.com/design/human-interface-guidelines/entering-data) | "prefill fields with reasonable default values, which can minimize decision making and speed data entry" | UXF-14 | covered |  | ux/choices-defaults-and-cognitive-limits.md / should / std |
| entering-data (https://developer.apple.com/design/human-interface-guidelines/entering-data) | "Never prepopulate a password field." | INT-92, INT-37 | covered |  | interaction/forms.md / should / std |
| entering-data (https://developer.apple.com/design/human-interface-guidelines/entering-data) | "When possible, offer choices instead of requiring text entry." | INT-90 | covered |  | interaction/forms.md / should / std |
| entering-data (https://developer.apple.com/design/human-interface-guidelines/entering-data) | "let people provide data by dragging and dropping it or by pasting it" | INT-38, INT-94 | covered |  | interaction/forms.md / must / std |
| entering-data (https://developer.apple.com/design/human-interface-guidelines/entering-data) | "When you verify values as soon as people enter them" | INT-40, INT-117 | covered |  | interaction/forms.md / should / std |
| entering-data (https://developer.apple.com/design/human-interface-guidelines/entering-data) | "make the button available only after people enter the data you require" | INT-41, A11-72, WRI-19 | conflicts | Already recorded in disagreements.md for INT-41. Keep the web rule, and write the recorded native exception into INT-41's unless field: in Apple-platform sheets and step flows, Continue, Next or Done may stay unavailable until required fields are filled, with the requirement stated beside it (A11-72). | interaction/forms.md / should (INT-41 unchanged; unless clause only) / std |
| entering-data (https://developer.apple.com/design/human-interface-guidelines/entering-data) | "Consider using an expansion tooltip to show the full version of clipped or truncated text in a field." | INT-111, LAY-40 | covered |  | layout/overflow-and-resilient-sizing.md / must / std |

#### feedback

Note: status, alerts, warnings, completion and failure feedback. The watchOS indeterminate-indicator item is skipped (watchOS only).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| feedback (https://developer.apple.com/design/human-interface-guidelines/feedback) | "when you provide feedback using color, text, sound, and haptics, people can receive it whether they silence their device" | A11-43, COL-11, INT-34 | covered |  | accessibility/contrast-and-colour.md / must / std |
| feedback (https://developer.apple.com/design/human-interface-guidelines/feedback) | "When status feedback is available near the items it describes, people get important information without having to take action or leave their current context." | INT-50, INT-110 | covered |  | interaction/feedback-loading-empty-and-error.md / should / std |
| feedback (https://developer.apple.com/design/human-interface-guidelines/feedback) | "Alerts can lose their impact if you use them too often or to deliver unimportant information." | INT-110 | covered |  | interaction/keyboard-menus-and-overlays.md / should / std |
| feedback (https://developer.apple.com/design/human-interface-guidelines/feedback) | "In contrast, don’t warn people when data loss is the expected result of their action." | INT-57, INT-58 | refines | Warn only when a loss is unexpected as well as irreversible; when losing the data is the point of the action and it can be recovered (Finder's move to Trash), show no warning. | interaction/feedback-loading-empty-and-error.md / should / std |
| feedback (https://developer.apple.com/design/human-interface-guidelines/feedback) | "It’s generally best to reserve this type of confirmation for activities that are sufficiently important" | INT-103 | covered |  | interaction/feedback-loading-empty-and-error.md / should / std |
| feedback (https://developer.apple.com/design/human-interface-guidelines/feedback) | "Show people when a command can’t be carried out and help them understand why." | UXF-39, INT-60 | covered |  | ux/flows-feedback-and-recovery.md / must / std |

#### file-management

Note: creating/opening, autosave, extensions, unsaved-change markers. Quick Look, the iOS document launcher, file-provider and Finder Sync extensions, and the macOS save-panel mechanics are skipped as system technology.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| file-management (https://developer.apple.com/design/human-interface-guidelines/file-management) | "Regardless of the availability of keyboard shortcuts, include an Add (+) button to help people create a new document." | UXF-20, INT-114 | covered |  | ux/choices-defaults-and-cognitive-limits.md / should / std |
| file-management (https://developer.apple.com/design/human-interface-guidelines/file-management) | "Use the default file browser unless you have an important reason to create a custom one." | INT-94, UXF-16 | covered |  | interaction/forms.md / should / std |
| file-management (https://developer.apple.com/design/human-interface-guidelines/file-management) | "automatically perform periodic saves while they’re editing and when they close a file or switch to another app" | INT-45, UXF-43, INT-48 | refines | In editors, save automatically at intervals while the person edits and again whenever the document closes or the app loses focus (pagehide or visibilitychange on the web), so no explicit Save is needed. | interaction/forms.md / should / std |
| file-management (https://developer.apple.com/design/human-interface-guidelines/file-management) | "Hide file extensions by default, but let people view them if they choose." | LAY-40 | new | In native file views, hide file extensions by default, offer a way to show them, and apply that choice in every open and save view. | layout/overflow-and-resilient-sizing.md / consider / std |
| file-management (https://developer.apple.com/design/human-interface-guidelines/file-management) | "customize the title of the Open button to reflect the task" | WRI-12 | covered |  | writing/buttons-links-and-form-text.md / must / std |
| file-management (https://developer.apple.com/design/human-interface-guidelines/file-management) | "When autosaving is on, showing a dot in these locations is confusing" | INT-45, INT-56 | new | Show an unsaved-changes marker only when the document really needs a manual save; with autosave on show none, or an "Edited" note that clears the moment the save completes. | interaction/forms.md / should / std |

#### going-full-screen

Note: when to offer full screen, layout, controls, resuming, entering and exiting, hiding chrome, iOS gesture deferral. Dock access, display-mode changes and the macOS camera-housing item are skipped as system mechanics.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| going-full-screen (https://developer.apple.com/design/human-interface-guidelines/going-full-screen) | "Support full-screen mode when it makes sense for your experience." | none | new | Offer a full-screen mode for games, video and photo slideshows, and focused deep-work tasks. | layout/responsive-adaptation.md / consider / std |
| going-full-screen (https://developer.apple.com/design/human-interface-guidelines/going-full-screen) | "adjust your layout in full-screen mode, but don’t programmatically resize your window" | none | new | In full screen, use the extra space by adjusting proportions while keeping the same set of items, and never resize the window from code. | layout/responsive-adaptation.md / consider / std |
| going-full-screen (https://developer.apple.com/design/human-interface-guidelines/going-full-screen) | "Continue to provide access to essential features and controls so people can complete their task without exiting full-screen mode." | LAY-63 | new | Keep every control needed to finish the task (playback controls in media) visible or one gesture away while in full screen. | layout/responsive-adaptation.md / should / std |
| going-full-screen (https://developer.apple.com/design/human-interface-guidelines/going-full-screen) | "like tapping, swiping down, or moving the cursor to the top of the screen" | LAY-63 | new | When hiding toolbars and navigation to focus on content, bring them back on a tap, a swipe down or the pointer reaching the top edge, and never hide controls needed to navigate or finish the task. | layout/responsive-adaptation.md / should / std |
| going-full-screen (https://developer.apple.com/design/human-interface-guidelines/going-full-screen) | "help them resume where they left off when they return" | VIS-21, MOT-71, UXF-43 | refines | Pause games, slideshows and playing media when the page or app is hidden, and resume from the same point when the person returns (VIS-21 and MOT-71 cover decorative loops only). | ux/flows-feedback-and-recovery.md / should / std |
| going-full-screen (https://developer.apple.com/design/human-interface-guidelines/going-full-screen) | "Let people choose when to exit full-screen mode." | none | new | Enter and leave full screen only on the person's command (a button, the View menu or Control-Command-F on Mac), and never exit automatically when a video or game ends. | layout/responsive-adaptation.md / should / std |
| going-full-screen (https://developer.apple.com/design/human-interface-guidelines/going-full-screen) | "If supporting this results in unexpected exits, you can enable two swipes rather than one to exit." | INT-23 | refines | Add to INT-23's unless: a full-screen game may defer the iOS Home-indicator swipe so exiting takes two swipes, only when one-swipe exits prove accidental. | interaction/targets-and-touch.md / consider / std |

#### loading

Note: placeholders, background loading, long waits, progress indicators. Game-specific custom loading views, the BackgroundAssets framework and the watchOS item are skipped (games, API, watchOS).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| loading (https://developer.apple.com/design/human-interface-guidelines/loading) | "consider showing placeholder text, graphics, or animations as content loads, replacing these elements as content becomes available." | INT-52, PRF-10, LAY-110 | covered |  | interaction/feedback-loading-empty-and-error.md / should / std |
| loading (https://developer.apple.com/design/human-interface-guidelines/loading) | "Let people do other things in your app or game while they wait for content to load." | PRF-10, INT-53 | new | Load without blocking the rest of the interface: confine the loading state to the region that needs the data and keep navigation and other actions usable. | performance/response-and-waiting.md / should / std |
| loading (https://developer.apple.com/design/human-interface-guidelines/loading) | "If loading takes an unavoidably long time, give people something interesting to view while they wait." | PRF-94, UXF-92 | new | For waits that cannot be shortened, fill the time with useful content such as tips, sized to the estimated wait so it neither runs out nor repeats. | performance/response-and-waiting.md / consider / std |
| loading (https://developer.apple.com/design/human-interface-guidelines/loading) | "progress indicator when you know how long loading will take" | PRF-10 | covered |  | performance/response-and-waiting.md / should / std |

#### managing-accounts

Note: when to require accounts, sign-in copy, passkeys, biometrics, deletion. TV-provider accounts and the tvOS/watchOS items are skipped (platform-only).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "Ask people to create an account only if your core functionality requires it" | UXF-47 | covered |  | ux/onboarding-and-empty-states.md / should / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "write a brief, friendly description of the reasons for the requirement and its benefits" | WRI-21 | covered |  | writing/buttons-links-and-form-text.md / should / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "Delay sign-in for as long as possible." | UXF-47 | covered |  | ux/onboarding-and-empty-states.md / should / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "If you need to continue using passwords for authentication, augment security by requiring two-factor authentication" | A11-54, INT-122 | new | Prefer passkeys for sign-up and sign-in; where passwords remain, require a second factor. | interaction/forms.md / should / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "Always identify the authentication method you offer." | WRI-12 | refines | Name the sign-in method on its button ("Sign in with Face ID", "Sign in with passkey") rather than a bare "Sign in". | writing/buttons-links-and-form-text.md / should / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "Refer only to authentication methods that are available in the current context." | none | new | Mention only the authentication methods the current device supports; check capability before naming Face ID, Touch ID or a passkey. | writing/buttons-links-and-form-text.md / should / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "In general, avoid offering an app-specific setting for opting in to biometric authentication." | UXF-73 | covered |  | ux/choices-defaults-and-cognitive-limits.md / should / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "If you use the term in your interface, people might think you’re asking them to reuse their passcode" | WRI-01 | new | On Apple platforms never call an account secret a "passcode"; people read that word as their device unlock code. | writing/vocabulary-and-voice.md / consider / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "you must also help them delete it, not just deactivate it" | UXF-98 | covered |  | ux/consent-permissions-and-notifications.md / must / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "avoid making one version of the deletion flow longer or more complicated than the other" | UXF-98 | refines | Keep account deletion equally short in the app and on the website; neither flow adds steps the other lacks. | ux/consent-permissions-and-notifications.md / should / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "If you offer a way to schedule account deletion, offer an option for immediate deletion as well." | UXF-98 | refines | If deletion can be scheduled (for example to use remaining paid time), always offer immediate deletion too, and notify the person when deletion has finished. | ux/consent-permissions-and-notifications.md / should / std |
| managing-accounts (https://developer.apple.com/design/human-interface-guidelines/managing-accounts) | "Billing for an auto-renewable subscription continues through Apple until people cancel the subscription, regardless of whether they delete their account." | UXF-98 | refines | In the deletion flow, say whether deleting the account stops billing; where a store bills separately, state that the subscription continues until cancelled there and link to how to cancel. | ux/consent-permissions-and-notifications.md / should / std |

#### modality

Note: when to use modals, nesting, full-screen modals, dismissal, data-loss confirmation, titles, stacking. "Keep modal tasks simple, short" has no testable value and is not rowed; visionOS Shared/Full Space details skipped.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| modality (https://developer.apple.com/design/human-interface-guidelines/modality) | "Present content modally only when there’s a clear benefit." | INT-67 | covered |  | interaction/keyboard-menus-and-overlays.md / should / std |
| modality (https://developer.apple.com/design/human-interface-guidelines/modality) | "avoid including buttons that people might mistake for the button that dismisses the modal view." | INT-67 | refines | Inside a modal that has subviews, give no control a look or position that could be mistaken for the modal's own dismiss button. | interaction/keyboard-menus-and-overlays.md / should / std |
| modality (https://developer.apple.com/design/human-interface-guidelines/modality) | "Consider using a full-screen modal style for in-depth content or a complex task." | INT-67, LAY-58 | new | Present media viewing and complex multistep edits (photo or document markup) as a full-screen modal rather than a small dialog. | interaction/keyboard-menus-and-overlays.md / consider / std |
| modality (https://developer.apple.com/design/human-interface-guidelines/modality) | "Always give people an obvious way to dismiss a modal view." | INT-67 | covered |  | interaction/keyboard-menus-and-overlays.md / should / std |
| modality (https://developer.apple.com/design/human-interface-guidelines/modality) | "if closing the view could result in the loss of user-generated content, be sure to explain the situation" | INT-108, INT-45 | covered |  | interaction/keyboard-menus-and-overlays.md / must / std |
| modality (https://developer.apple.com/design/human-interface-guidelines/modality) | "you provide a title that names the modal view’s task" | INT-67 | covered |  | interaction/keyboard-menus-and-overlays.md / should / std |
| modality (https://developer.apple.com/design/human-interface-guidelines/modality) | "Let people dismiss a modal view before presenting another one." | INT-110, INT-86 | refines | Close one modal before opening another of any kind; only an alert may appear above an open modal, and never more than one alert at a time (INT-86 and INT-110 cover sheets and alerts only). | interaction/keyboard-menus-and-overlays.md / should / std |

#### multitasking

Note: pausing, background completion, notifications. Audio-interruption handling (native audio session; playing-audio is already cited) and the platform sections (iPad windowing, PiP, visionOS) describe system behaviour and are skipped.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| multitasking (https://developer.apple.com/design/human-interface-guidelines/multitasking) | "Pause activities that require people’s attention or active participation when they switch away." | VIS-21, MOT-71, UXF-43 | refines | Same rule as the going-full-screen resume row: pause games, slideshows and media when hidden, and resume from the same point. | ux/flows-feedback-and-recovery.md / should / std |
| multitasking (https://developer.apple.com/design/human-interface-guidelines/multitasking) | "Finish user-initiated tasks in the background." | INT-98 | new | Keep a task the person started (upload, export, processing) running when they navigate elsewhere or switch away, and show its result when they return. | interaction/feedback-loading-empty-and-error.md / should / std |
| multitasking (https://developer.apple.com/design/human-interface-guidelines/multitasking) | "people don’t generally need to know the moment a routine or secondary task completes" | UXF-100 | refines | Notify about a background task's completion only when it is important or time-sensitive; let routine completions wait until the person returns. | ux/consent-permissions-and-notifications.md / should / std |

#### onboarding

Note: interactive teaching, tips, optional tutorials, splash, setup deferral, permission timing, rating and purchase timing. App Store licensing and large-download items are skipped as store and packaging mechanics. Fetched in wp3b but not cited.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| onboarding (https://developer.apple.com/design/human-interface-guidelines/onboarding) | "provide an interactive onboarding experience where people can safely test an action, discover a feature, or try out a game mechanic" | UXF-50 | covered |  | ux/onboarding-and-empty-states.md / should / std |
| onboarding (https://developer.apple.com/design/human-interface-guidelines/onboarding) | "Consider providing a collection of context-specific tips instead of a single onboarding flow." | UXF-50, UXF-92, UXF-49 | covered |  | ux/onboarding-and-empty-states.md / should / std |
| onboarding (https://developer.apple.com/design/human-interface-guidelines/onboarding) | "design a brief, enjoyable experience that doesn’t require people to memorize a lot of information" | UXF-49 | covered |  | ux/onboarding-and-empty-states.md / should / std |
| onboarding (https://developer.apple.com/design/human-interface-guidelines/onboarding) | "don’t present it again on subsequent launches, but make sure it’s easy for people to find if they want to view it later" | UXF-48 | covered |  | ux/onboarding-and-empty-states.md / must / std |
| onboarding (https://developer.apple.com/design/human-interface-guidelines/onboarding) | "they don’t need to learn how to use the system or the device." | UXF-46 | new | Teach only your product in onboarding; leave out how to use the operating system, browser or device. | ux/onboarding-and-empty-states.md / consider / std |
| onboarding (https://developer.apple.com/design/human-interface-guidelines/onboarding) | "Aim to display your splash screen just long enough for people to absorb the information at a glance" | UXF-93 | refines | UXF-93 bans a branding splash before the first screen; the HIG allows one inside first-run onboarding. Add to UXF-93's values: if first-run onboarding opens with a splash, hold it only for a glance and never show it on later launches. | ux/onboarding-and-empty-states.md / should / std |
| onboarding (https://developer.apple.com/design/human-interface-guidelines/onboarding) | "Postpone nonessential setup flows or customization steps." | UXF-47, UXF-14 | covered |  | ux/onboarding-and-empty-states.md / should / std |
| onboarding (https://developer.apple.com/design/human-interface-guidelines/onboarding) | "present a permission request when people first access the specific function that relies on private data or resources" | UXF-99, INT-105 | covered |  | ux/consent-permissions-and-notifications.md / should / std |
| onboarding (https://developer.apple.com/design/human-interface-guidelines/onboarding) | "Prefer letting people experience your app or game before prompting them for ratings or purchases." | UXF-47 | refines | Extend UXF-47 to upsell and rating prompts: show none until the person has reached first value (see the ratings-and-reviews rows). | ux/onboarding-and-empty-states.md / should / std |

#### playing-video

Note: player choice, aspect ratio, keyboard control, audio mixing, resuming, barriers before content. tvOS transport controls, content tabs and interactive-overlay timing (0.5s), the TV-app black loading screen after two seconds, and the visionOS and watchOS items are skipped (platform-only); TV-app items that generalise are rowed.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| playing-video (https://developer.apple.com/design/human-interface-guidelines/playing-video) | "If your app truly requires a custom video player, reference the behavior and interface of the system video player" | A11-24, UXF-16 | refines | Prefer the platform's built-in video player; a custom player keeps the native one's controls, gestures and keyboard shortcuts. | surfaces/images-and-media.md / should / std |
| playing-video (https://developer.apple.com/design/human-interface-guidelines/playing-video) | "Always display video content at its original aspect ratio." | SUR-60, LAY-48 | refines | Show video at its native aspect ratio and never bake letterbox or pillarbox bars into the file; let the player add them. | surfaces/images-and-media.md / should / std |
| playing-video (https://developer.apple.com/design/human-interface-guidelines/playing-video) | "people expect to press Space on a connected keyboard to play or pause media playback" | INT-114 | refines | Add Space for play and pause to INT-114's standard shortcuts, active whenever a media player has focus or is the page's main content. | interaction/keyboard-menus-and-overlays.md / should / std |
| playing-video (https://developer.apple.com/design/human-interface-guidelines/playing-video) | "Avoid allowing audio from different sources to mix as viewers switch between modes." | INT-70, INT-115 | new | Never let two audio sources play at once: when one starts, pause or mute the other. | interaction/sound.md / should / std |
| playing-video (https://developer.apple.com/design/human-interface-guidelines/playing-video) | "If playback can be resumed, do so automatically without prompting for confirmation." | UXF-43 | new | Resume a long video automatically from where the viewer stopped, without asking first. | surfaces/images-and-media.md / should / std |
| playing-video (https://developer.apple.com/design/human-interface-guidelines/playing-video) | "avoid displaying splash screens, detail screens, intro animations, or any other barriers that make it take longer to reach content" | UXF-93, MOT-09 | covered |  | ux/onboarding-and-empty-states.md / should / std |

#### printing

Note: discoverability, availability, options, macOS print panel. Custom print-panel categories and page-setup mechanics are skipped as system technology.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| printing (https://developer.apple.com/design/human-interface-guidelines/printing) | "Help people find your print action by placing it in standard system locations." | none | new | Put Print where the platform puts it: the File menu on Mac, the share or action sheet on iPhone and iPad. | ux/navigation-and-information-architecture.md / consider / std |
| printing (https://developer.apple.com/design/human-interface-guidelines/printing) | "remove the Print action from the Action sheet in an iOS or iPadOS app" | INT-91 | conflicts | INT-91 keeps unavailable items in place, disabled; the HIG dims Print in macOS menus but removes it from iOS action sheets. Add to INT-91's unless: transient action sheets omit unavailable actions; menus and menu bars keep them dimmed. | interaction/forms.md / should / std |
| printing (https://developer.apple.com/design/human-interface-guidelines/printing) | "Make sure interdependencies between options are clear." | UXF-15, WRI-19 | new | When choosing one option makes another unavailable, show it in place by disabling the dependent option with its reason, rather than failing later. | ux/choices-defaults-and-cognitive-limits.md / consider / std |
| printing (https://developer.apple.com/design/human-interface-guidelines/printing) | "Separate advanced features from frequently used features." | UXF-12 | covered |  | ux/choices-defaults-and-cognitive-limits.md / should / std |
| printing (https://developer.apple.com/design/human-interface-guidelines/printing) | "Consider letting people preview the effect of a setting." | none | new | Where a setting's effect is visual, preview it live (a thumbnail that updates) before the person commits. | ux/choices-defaults-and-cognitive-limits.md / consider / std |
| printing (https://developer.apple.com/design/human-interface-guidelines/printing) | "At minimum, it makes sense to store print settings until the document is closed in case people want to print it again." | UXF-14 | covered |  | ux/choices-defaults-and-cognitive-limits.md / should / std |

#### ratings-and-reviews

Note: App Store rating prompts. Resetting the summary rating is App Store Connect mechanics and is skipped.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| ratings-and-reviews (https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews) | "Avoid asking for a rating on first launch or during onboarding" | UXF-93, UXF-47 | new | Ask for a rating only after the person has shown engagement (finished a significant task or level), never on first launch or during onboarding, and only at a natural pause, never mid-task. | ux/consent-permissions-and-notifications.md / should / std |
| ratings-and-reviews (https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews) | "Consider allowing at least a week or two between requests" | none | new | Space rating requests at least one to two weeks apart, and ask again only after further engagement. | ux/consent-permissions-and-notifications.md / should / std |
| ratings-and-reviews (https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews) | "The system automatically limits the display of the prompt to three occurrences per app within a 365-day period." | none | new | On Apple platforms use the system rating prompt, which the system shows at most three times per app in 365 days, rather than a custom dialog. | ux/consent-permissions-and-notifications.md / should / std |

#### searching

Note: placement, single location, scope, suggestions, history privacy. Spotlight indexing, File Importer, Quick Look generators and the system open/save views are skipped as system technology.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| searching (https://developer.apple.com/design/human-interface-guidelines/searching) | "If search is important, give it a primary position in your app or view." | UXF-35 | refines | When search is central to the product, give it a primary slot (a dedicated tab or a top-level toolbar position), never a nested menu. | ux/navigation-and-information-architecture.md / should / std |
| searching (https://developer.apple.com/design/human-interface-guidelines/searching) | "Aim to make your app’s content searchable through a single location." | UXF-35 | covered |  | ux/navigation-and-information-architecture.md / should / std |
| searching (https://developer.apple.com/design/human-interface-guidelines/searching) | "Clearly display the current scope of a search." | UXF-35 | covered |  | ux/navigation-and-information-architecture.md / should / std |
| searching (https://developer.apple.com/design/human-interface-guidelines/searching) | "Provide suggestions to make searching easier." | UXF-35 | covered |  | ux/navigation-and-information-architecture.md / should / std |
| searching (https://developer.apple.com/design/human-interface-guidelines/searching) | "If you do show search history, provide a way for people to clear it if they want." | UXF-35 | covered |  | ux/navigation-and-information-architecture.md / should / std |

#### settings

Note: defaults, number of settings, shortcuts, detection, system-wide settings, general versus task-specific options, macOS settings window. The system Settings-app bundle and watchOS items are skipped (system feature, watchOS); macOS window chrome details (dimmed minimize/zoom, no settings button in the toolbar) are not rowed.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| settings (https://developer.apple.com/design/human-interface-guidelines/settings) | "Aim to provide default settings that give the best experience to the largest number of people." | UXF-14 | covered |  | ux/choices-defaults-and-cognitive-limits.md / should / std |
| settings (https://developer.apple.com/design/human-interface-guidelines/settings) | "Minimize the number of settings you offer." | UXF-73, UXF-14 | new | Offer as few settings as possible; add one only when no single default serves the people who need it. | ux/choices-defaults-and-cognitive-limits.md / should / std |
| settings (https://developer.apple.com/design/human-interface-guidelines/settings) | "people often use the standard Command-Comma (,) keyboard shortcut to open an app’s settings" | INT-114 | covered |  | interaction/keyboard-menus-and-overlays.md / should / std |
| settings (https://developer.apple.com/design/human-interface-guidelines/settings) | "Avoid using settings to ask for setup information you can get in other ways." | UXF-73 | covered |  | ux/choices-defaults-and-cognitive-limits.md / should / std |
| settings (https://developer.apple.com/design/human-interface-guidelines/settings) | "Respect people’s systemwide settings and avoid including redundant versions of them in your custom settings area." | UXF-73, COL-60 | covered |  | ux/choices-defaults-and-cognitive-limits.md / should / std |
| settings (https://developer.apple.com/design/human-interface-guidelines/settings) | "prefer letting people modify task-specific options without going to your settings area" | UXF-73 | covered |  | ux/choices-defaults-and-cognitive-limits.md / should / std |
| settings (https://developer.apple.com/design/human-interface-guidelines/settings) | "Restore the most recently viewed pane." | UXF-14, A11-12 | new | Reopen settings on the section the person viewed last (A11-12 already covers naming the current section in the title). | ux/choices-defaults-and-cognitive-limits.md / consider / std |

### Components / content

#### charts

Anatomy, marks, axes, descriptive content, colour and chart accessibility. Swift Charts and Audio Graphs API specifics and the watchOS section skipped (API / hardware). Overlaps the separate charting-data pattern page.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "Use a fixed or dynamic axis range depending on the meaning of your chart." | VIS-44 | covered | | — |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "bar charts can work well when you use zero for the lower bound of the Y axis" | VIS-39 | covered | | — |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "Prefer familiar sequences of values in the tick and grid-line labels for an axis." | VIS-44 | covered | | — |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "Typically, you want the data itself to be most prominent" | VIS-45 | covered | | — |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "Summarize the main message of your chart to help make it approachable and useful for everyone." | A11-22, VIS-40 | covered | | — |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "In a compact environment, maximize the width of the plot area to give people enough space to comfortably examine a chart." | LAY-20, VIS-42 | covered | | — |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "don’t require interaction to reveal critical information" | INT-05, A11-22 | refines | Show a chart's key values and main message without any interaction; reserve scrubbing, tapping and hovering for extra detail (INT-05 covers hover only). | visual/data-graphics.md / should / std |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "consider expanding the hit target to include the entire plot area" | A11-81, INT-15 | new | When chart marks are too small to target, make the whole plot area the pointer target and let people scrub across it to read values. | visual/data-graphics.md / should / std |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "let people move focus among subsets of values instead of navigating through all individual data points" | A11-23, A11-81 | refines | Give keyboard and switch users a logical path through an interactive chart (along the x axis), and for large datasets let them move between groups of values before individual points. | accessibility/names-and-text-alternatives.md / should / std |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "Animating such changes can help people notice them, but you need to highlight the changes in other ways, too" | MOT-07, A11-63 | refines | When a chart's marks or axes change, signal the change in a non-animated way as well (announcement or visible marker), so screen reader and reduced-motion users notice it. | accessibility/status-messages-and-errors.md / should / std |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "display the label for each vertical grid line on its trailing side" | LAY-14 | refines | Align a chart's leading edge with the content around it; put grid-line and y-axis tick labels on the trailing side so they do not stick out past that edge. | visual/data-graphics.md / consider / std |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "Avoid relying solely on color to differentiate between different pieces of data or communicate essential information in a chart." | A11-43, COL-68 | covered | | — |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "Aid comprehension by adding visual separation between contiguous areas of color." | VIS-45, VIS-39 | refines | Separate adjacent colour segments in stacked bars and areas with a thin gap so each segment reads on its own (a gap, not the bar border VIS-45 rules out). | visual/data-graphics.md / should / std |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "To help people form their own interpretations, use actual values in your descriptions." | A11-22, A11-81 | new | Write chart accessibility labels as context plus actual values: no subjective words such as rapidly or almost, unambiguous dates and spelled-out units ('June 6', '60 minutes'), and what a series means rather than its colour. | accessibility/names-and-text-alternatives.md / should / std |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "explain what each axis represents, and describe details like the upper and lower axis bounds" | A11-22 | refines | In a chart's text overview, name the chart type, say what each axis represents and give the axis bounds, alongside the one-sentence summary. | accessibility/names-and-text-alternatives.md / should / std |
| charts (https://developer.apple.com/design/human-interface-guidelines/charts) | "Hide visible text labels for axes and ticks from assistive technologies." | A11-22 | covered | | — |

#### image-views

When to use an image view, symbols versus images, text over images. tvOS layered images, visionOS spatial content and watchOS animation API skipped (platform hardware / API).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| image-views (https://developer.apple.com/design/human-interface-guidelines/image-views) | "Use an image button instead of an image view to make a clickable image." | A11-01, PRO-34 | covered | | — |
| image-views (https://developer.apple.com/design/human-interface-guidelines/image-views) | "If you want to display an icon in your interface, consider using a symbol or interface icon instead of an image view." | SUR-43, SUR-45 | covered | | — |
| image-views (https://developer.apple.com/design/human-interface-guidelines/image-views) | "consider ways to make the text object stand out, like adding a text shadow or background layer" | COL-32 | covered | | — |
| image-views (https://developer.apple.com/design/human-interface-guidelines/image-views) | "Aim to use a consistent size for all images in an animated sequence." | PRF-84 | new | Prescale every frame of an image-sequence animation to one size and shape that matches the display size, so nothing is rescaled per frame. | performance/heavy-effects-and-large-data.md / consider / std |

#### text-views

Multiline text display and editing. The text view versus label versus text field choice is API-level and skipped; tvOS note skipped.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| text-views (https://developer.apple.com/design/human-interface-guidelines/text-views) | "It’s a good idea to adopt Dynamic Type so your text still looks good if people change text size on their device." | TYP-105, A11-53 | covered | | — |
| text-views (https://developer.apple.com/design/human-interface-guidelines/text-views) | "If a text view contains useful information such as an error message, a serial number, or an IP address" | TYP-51, INT-24 | covered | | — |
| text-views (https://developer.apple.com/design/human-interface-guidelines/text-views) | "the keyboard you display when editing a text view needs to be appropriate for the type of content" | INT-37 | covered | | — |

#### web-views

Embedded web content inside a native app. Two best practices, both native-app scope.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| web-views (https://developer.apple.com/design/human-interface-guidelines/web-views) | "If people are likely to use your web view to visit multiple pages, allow forward and back navigation, and provide corresponding controls" | UXF-76 | new | In an in-app web view where people may follow links across pages, provide back and forward controls. | ux/navigation-and-information-architecture.md / should / std |
| web-views (https://developer.apple.com/design/human-interface-guidelines/web-views) | "Avoid using a web view to build a web browser." | none | new | Use an in-app web view only for brief visits to web content, and hand full browsing to the system browser instead of rebuilding one. | ux/navigation-and-information-architecture.md / should / std |

### Components / layout-and-organization

#### boxes

Bordered or tinted group containers with optional titles. iOS default colours and macOS title position are API defaults, skipped.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| boxes (https://developer.apple.com/design/human-interface-guidelines/boxes) | "Prefer keeping a box relatively small in comparison with its containing view." | SUR-08, LAY-07 | new | Keep a bordered group box clearly smaller than its container; a box that nearly fills the window stops reading as a group and crowds the rest. | surfaces/depth-model.md / consider / std |
| boxes (https://developer.apple.com/design/human-interface-guidelines/boxes) | "Consider using padding and alignment to communicate additional grouping within a box." | SUR-08, LAY-07 | covered | | — |
| boxes (https://developer.apple.com/design/human-interface-guidelines/boxes) | "Use sentence-style capitalization. Avoid ending punctuation unless you use a box in a settings pane, where you append a colon to the title." | WRI-08, WRI-108 | covered | | — |

#### collections

Grid or row layouts for mostly image-based content.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| collections (https://developer.apple.com/design/human-interface-guidelines/collections) | "Avoid creating a custom layout that might confuse people or draw undue attention to itself." | LAY-36, PRO-20 | refines | Lay out a collection as a standard row or uniform grid, and use a custom arrangement only when it carries meaning (LAY-36 covers the bento case only). | layout/hierarchy-and-composition.md / consider / std |
| collections (https://developer.apple.com/design/human-interface-guidelines/collections) | "Consider using a table instead of a collection for text." | VIS-40, PRO-20 | new | Same proposal as lists-and-tables (text in a list or table, grids for image-led items). | layout/hierarchy-and-composition.md / should / std |
| collections (https://developer.apple.com/design/human-interface-guidelines/collections) | "Use adequate padding around images to keep focus or hover effects easy to see and prevent content from overlapping." | INT-11 | covered | | — |
| collections (https://developer.apple.com/design/human-interface-guidelines/collections) | "Consider using animations to provide feedback when people insert, delete, or reorder items." | MOT-34, MOT-07 | covered | | — |
| collections (https://developer.apple.com/design/human-interface-guidelines/collections) | "try to avoid changing the layout while people are viewing and interacting with it, unless it’s in response to an explicit action" | INT-54 | covered | | — |

#### column-views

macOS-only browser (Miller columns) for deep hierarchies. Kept because the pattern exists on the web too.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| column-views (https://developer.apple.com/design/human-interface-guidelines/column-views) | "Show the root level of your data hierarchy in the first column." | none | new | In a column (Miller) browser, keep the root level in the first column and show details of a selected leaf item in the last column. | layout/hierarchy-and-composition.md / consider / std |
| column-views (https://developer.apple.com/design/human-interface-guidelines/column-views) | "This is especially important if the names of some data items are too long to fit within the default column width." | LAY-86 | new | Same proposal as lists-and-tables (resizable columns). | layout/overflow-and-resilient-sizing.md / should / std |

#### disclosure-controls

Disclosure triangles and disclosure buttons for progressive disclosure. SwiftUI note skipped.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| disclosure-controls (https://developer.apple.com/design/human-interface-guidelines/disclosure-controls) | "Use a disclosure control to hide details until they’re relevant." | UXF-12, A11-74 | covered | | — |
| disclosure-controls (https://developer.apple.com/design/human-interface-guidelines/disclosure-controls) | "A disclosure triangle points inward from the leading edge when its content is hidden and down when its content is visible." | A11-11 | new | Point a disclosure triangle toward the trailing side when collapsed and down when expanded (mirrored in RTL); point a disclosure button down when collapsed and up when expanded. | surfaces/icons.md / consider / std |
| disclosure-controls (https://developer.apple.com/design/human-interface-guidelines/disclosure-controls) | "Make sure your labels indicate what is disclosed or hidden" | LAY-47, UXF-12 | covered | | — |
| disclosure-controls (https://developer.apple.com/design/human-interface-guidelines/disclosure-controls) | "Place a disclosure button near the content that it shows and hides." | UXF-12 | covered | | — |
| disclosure-controls (https://developer.apple.com/design/human-interface-guidelines/disclosure-controls) | "Use no more than one disclosure button in a single view." | UXF-12 | new | Put at most one show-more-options button in a view; use labelled disclosure rows when several sections need to expand. | ux/choices-defaults-and-cognitive-limits.md / consider / std |

#### labels

Static, non-editable text. watchOS date and timer components skipped (watchOS).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| labels (https://developer.apple.com/design/human-interface-guidelines/labels) | "Use system-provided label colors to communicate relative importance." | COL-73, COL-13 | refines | On Apple platforms, map text to the four label colours by job: label for primary text, secondaryLabel for supplemental text, tertiaryLabel for unavailable items, quaternaryLabel for watermark text (COL-73 lists only the first two). | color/roles-and-restraint.md / should / std |
| labels (https://developer.apple.com/design/human-interface-guidelines/labels) | "Make useful label text selectable." | TYP-51, INT-24 | covered | | — |
| labels (https://developer.apple.com/design/human-interface-guidelines/labels) | "If you adjust the style of a label or use custom fonts, make sure the text remains legible." | TYP-94, TYP-105 | covered | | — |

#### lists-and-tables

Rows of data, selection, editing, column headings, styles. tvOS focus-scaling and watchOS row-count and page-navigation items skipped (tvOS / watchOS hardware).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "Prefer displaying text in a list or table." | VIS-40, PRO-20 | new | Show text-led items in a list or table, and keep grids and collections for image-led items or items that vary widely in size. | layout/hierarchy-and-composition.md / should / std |
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "People appreciate being able to reorder a list, even if they can’t add or remove items." | MOT-103, INT-25 | new | Where a list's order matters to its owner, let people reorder it even when they cannot add or remove items. | interaction/gestures-and-drag.md / consider / std |
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "a table that lists options often highlights a row only briefly before adding an image" | INT-10, UXF-29 | refines | In a list used for navigation keep the selected row highlighted; in a list of options highlight the tapped row only briefly and mark the chosen option with a checkmark. | interaction/states-and-affordance.md / should / std |
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "an ellipsis in the middle of text can make an item easier to distinguish" | TYP-36 | covered | | — |
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "Use descriptive column headings in a multicolumn table." | A11-97, WRI-08, WRI-108 | refines | Head every column of a multi-column table with a noun or short noun phrase, with no ending punctuation or trailing colon. | writing/buttons-links-and-form-text.md / should / std |
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "Use an info button only to reveal more information about a row’s content." | SUR-80 | covered | | — |
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "Avoid adding an index to a table that displays controls — like disclosure indicators — in the trailing ends of its rows." | none | new | Never pair a trailing alphabetical index with trailing row controls such as chevrons in one list; both compete for the same edge. | interaction/targets-and-touch.md / consider / std |
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "If people click the heading of a column that’s already sorted, re-sort the data in the opposite direction." | INT-113 | covered | | — |
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "People appreciate resizing columns to help them concentrate on different areas or reveal clipped data." | LAY-86, LAY-60 | new | Let people resize the columns of data tables, outlines and column browsers whose values vary in width, within sensible minimums. | layout/overflow-and-resilient-sizing.md / should / std |
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "Consider using alternating row colors in a multicolumn table." | none | new | Consider alternating row backgrounds in wide multi-column tables to help the eye track a row across columns. | surfaces/borders.md / consider / std |
| lists-and-tables (https://developer.apple.com/design/human-interface-guidelines/lists-and-tables) | "Use an outline view instead of a table view to present hierarchical data." | A11-97 | new | Show hierarchical rows in a tree table with expand and collapse controls in the first column only, and use a flat table for data that is not hierarchical. | interaction/keyboard-menus-and-overlays.md / should / std |

#### outline-views

macOS hierarchical table (tree table). Most items echo lists-and-tables.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| outline-views (https://developer.apple.com/design/human-interface-guidelines/outline-views) | "Expose data hierarchy in the first column only." | A11-97 | new | Same proposal as lists-and-tables (tree table, hierarchy in first column only). | interaction/keyboard-menus-and-overlays.md / should / std |
| outline-views (https://developer.apple.com/design/human-interface-guidelines/outline-views) | "Always provide column headings in a multi-column outline view." | A11-97, WRI-108 | refines | Same proposal as lists-and-tables (noun column headings, no trailing colon). | writing/buttons-links-and-form-text.md / should / std |
| outline-views (https://developer.apple.com/design/human-interface-guidelines/outline-views) | "It’s important to let people adjust column width as needed to reveal data that’s wider than the column." | LAY-86 | new | Same proposal as lists-and-tables (resizable columns). | layout/overflow-and-resilient-sizing.md / should / std |
| outline-views (https://developer.apple.com/design/human-interface-guidelines/outline-views) | "Option-clicking the disclosure triangle expands all of its subfolders" | none | new | Let people expand a tree node together with all its descendants in one action, such as Option- or Alt-click on its disclosure triangle. | interaction/keyboard-menus-and-overlays.md / consider / std |
| outline-views (https://developer.apple.com/design/human-interface-guidelines/outline-views) | "Retain people’s expansion choices." | UXF-14, UXF-43 | new | Remember which nodes of a tree or outline people expanded and restore that state when they return. | ux/flows-feedback-and-recovery.md / should / std |
| outline-views (https://developer.apple.com/design/human-interface-guidelines/outline-views) | "Consider using alternating row colors in multi-column outline views." | none | new | Same proposal as lists-and-tables (alternating rows). | surfaces/borders.md / consider / std |
| outline-views (https://developer.apple.com/design/human-interface-guidelines/outline-views) | "In an editable outline view cell, people expect to be able to single-click a cell to edit its contents." | none | new | In an editable file-style list, let a single click on a selected name start editing it and a double click open the item. | interaction/states-and-affordance.md / consider / std |
| outline-views (https://developer.apple.com/design/human-interface-guidelines/outline-views) | "Consider using a centered ellipsis to truncate cell text instead of clipping it." | TYP-36 | covered | | — |

#### split-views

Multi-pane layouts (sidebar, list, detail). tvOS, visionOS and watchOS sections skipped (platform hardware).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| split-views (https://developer.apple.com/design/human-interface-guidelines/split-views) | "To support navigation, persistently highlight the current selection in each pane that leads to the detail view." | UXF-29, INT-10 | covered | | — |
| split-views (https://developer.apple.com/design/human-interface-guidelines/split-views) | "Prefer using a split view in a regular — not a compact — environment." | LAY-58, LAY-96 | covered | | — |
| split-views (https://developer.apple.com/design/human-interface-guidelines/split-views) | "Account for narrow, compact, and intermediate window widths." | LAY-65, LAY-58 | covered | | — |
| split-views (https://developer.apple.com/design/human-interface-guidelines/split-views) | "Set reasonable defaults for minimum and maximum pane sizes." | LAY-86 | refines | Keep LAY-86 and add Apple's reason: set pane minimums so the divider never shrinks out of sight; basis can move from practice to std. | layout/overflow-and-resilient-sizing.md / should / std |
| split-views (https://developer.apple.com/design/human-interface-guidelines/split-views) | "Provide multiple ways to reveal hidden panes." | MOT-92 | new | When people can hide a pane, toolbar or other chrome, give at least two ways to bring it back, such as a toolbar button and a menu command with a keyboard shortcut. | layout/responsive-adaptation.md / should / std |
| split-views (https://developer.apple.com/design/human-interface-guidelines/split-views) | "The thin divider measures one point in width, giving you maximum space for content while remaining easy for people to use." | SUR-22, LAY-07 | new | Divide resizable panes with a 1pt (1px) line, and use a thicker divider only when the content on both sides has strong lines of its own. | surfaces/borders.md / consider / std |

#### tab-views

macOS in-window tabbed panes (iOS equivalent is a segmented control).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| tab-views (https://developer.apple.com/design/human-interface-guidelines/tab-views) | "Make sure the controls within a pane affect content only in the same pane." | INT-125 | new | Scope every control inside a tab panel to that panel; nothing in one tab may change another tab's content. | interaction/keyboard-menus-and-overlays.md / should / std |
| tab-views (https://developer.apple.com/design/human-interface-guidelines/tab-views) | "In general, use nouns or short noun phrases for tab labels." | UXF-75, WRI-08 | refines | Extend UXF-75's noun-label value to in-page tabs: label each tab with a noun or short noun phrase that predicts its panel. | ux/navigation-and-information-architecture.md / should / std |
| tab-views (https://developer.apple.com/design/human-interface-guidelines/tab-views) | "Avoid using a pop-up button to switch between tabs." | UXF-75, INT-90 | new | Switch between a few panels with visible tabs, not a select or dropdown; fall back to a dropdown only when there are too many panels for tabs. | ux/navigation-and-information-architecture.md / should / std |
| tab-views (https://developer.apple.com/design/human-interface-guidelines/tab-views) | "Avoid providing more than six tabs in a tab view." | UXF-25, LAY-96 | new | Keep an in-page tab set to six tabs or fewer; beyond that, use another pattern such as a menu of views. | ux/navigation-and-information-architecture.md / should / std |

### Components / menus-and-actions

#### activity-views

The iOS share sheet and share/action extensions. Extension-only items (modal over extension, progress in main app) skipped as system-feature mechanics.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| activity-views (https://developer.apple.com/design/human-interface-guidelines/activity-views) | "Avoid creating duplicate versions of common actions that are already available in the activity view." | none | new | Do not duplicate actions the system share sheet already offers, such as Print or Copy; give a similar custom action a distinct title ('Print Transaction'). | interaction/keyboard-menus-and-overlays.md / should / std |
| activity-views (https://developer.apple.com/design/human-interface-guidelines/activity-views) | "If you need to create a custom interface icon, center it in an area measuring about 70x70 pixels." | SUR-43 | new | Centre a custom share-sheet activity icon in an area of about 70x70px, or use an SF Symbol. | surfaces/icons.md / consider / std |
| activity-views (https://developer.apple.com/design/human-interface-guidelines/activity-views) | "Prefer a single verb or a brief verb phrase that clearly communicates what the action does." | WRI-12 | covered | | — |
| activity-views (https://developer.apple.com/design/human-interface-guidelines/activity-views) | "Use the Share button to display an activity view." | SUR-78 | refines | Open the platform share sheet from the standard Share button, and do not offer a second, different route to the same share actions. | surfaces/icons.md / should / std |

#### context-menus

Item-level menus opened by long press, secondary click or Control-click. iOS edit-menu/context-menu exclusivity, preview animation and visionOS height items skipped (native mechanics / visionOS).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "Prioritize relevancy when choosing items to include in a context menu." | UXF-80, UXF-11 | new | Fill a context menu only with the few commands most likely needed for the selected item, and leave advanced or rarely used commands to the main menus. | interaction/keyboard-menus-and-overlays.md / should / std |
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "Support context menus consistently throughout your app." | INT-23 | new | If one kind of item has a context menu, give every item of that kind one throughout the product. | interaction/keyboard-menus-and-overlays.md / should / std |
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "Always make context menu items available in the main interface, too." | INT-05, INT-25 | covered | | — |
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "If you need to use submenus to manage a menu’s complexity, keep them to one level." | UXF-80 | covered | | — |
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "Hide unavailable menu items, don’t dim them." | INT-91, INT-114 | conflicts | Add a context-menu exception to INT-91: context menus list only the commands that apply to the selection and hide the rest; main and menu-bar menus keep unavailable items visible but disabled (Apple allows dimmed Cut, Copy and Paste in macOS context menus). | interaction/forms.md / should / std |
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "Aim to place the most frequently used menu items where people are likely to encounter them first." | UXF-80 | new | Put the most-used context-menu items nearest the point where the menu opens, reversing the order when the menu opens upward. | interaction/keyboard-menus-and-overlays.md / consider / std |
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "Show keyboard shortcuts in your app’s main menus, not in context menus." | INT-114, SUR-70 | refines | List keyboard shortcuts in main and menu-bar menus, and leave them out of context menus (INT-114 says only "list shortcuts in menus"). | interaction/keyboard-menus-and-overlays.md / should / std |
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "In general, you don’t want more than about three groups in a context menu." | UXF-13, SUR-79 | new | Split a context menu into no more than about three separated groups. | interaction/keyboard-menus-and-overlays.md / should / std |
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "list them at the end of the menu and identify them as destructive" | INT-14 | refines | In menus, place destructive items such as Delete last, in their own group, in the danger colour. | interaction/states-and-affordance.md / should / std |
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "Include a title in a context menu only if doing so clarifies the menu’s effect." | none | new | Leave menu titles off context and pull-down menus unless the title clarifies scope, such as the count of selected items a command will affect. | writing/buttons-links-and-form-text.md / consider / std |
| context-menus (https://developer.apple.com/design/human-interface-guidelines/context-menus) | "Use the same icons as the system to represent actions such as Copy, Share, and Delete, wherever they appear." | SUR-78 | covered | | — |

#### edit-menus

Cut/Copy/Paste and related commands on selected content. Platform presentation styles and placement are system mechanics, skipped.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| edit-menus (https://developer.apple.com/design/human-interface-guidelines/edit-menus) | "Let people reveal an edit menu using the system-defined interactions they already know." | INT-23, SYS-25 | covered | | — |
| edit-menus (https://developer.apple.com/design/human-interface-guidelines/edit-menus) | "In general, let people copy content text, but not control labels." | INT-24, TYP-51 | covered | | — |
| edit-menus (https://developer.apple.com/design/human-interface-guidelines/edit-menus) | "In general, avoid implementing other controls that perform the same functions as edit menu items." | INT-81 | new | Do not add on-screen buttons that duplicate standard edit commands (Cut, Copy, Paste, Select All) for content people can already select; a copy button for a value that is hard to select (INT-81) is a different case. | interaction/states-and-affordance.md / consider / std |
| edit-menus (https://developer.apple.com/design/human-interface-guidelines/edit-menus) | "Use verbs or short verb phrases that succinctly describe the action your command performs." | WRI-12 | covered | | — |

#### pop-up-buttons

Menu of mutually exclusive options (a select). iPadOS popover note skipped (narrow).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| pop-up-buttons (https://developer.apple.com/design/human-interface-guidelines/pop-up-buttons) | "Use a pop-up button to present a flat list of mutually exclusive options or states." | UXF-75, UXF-72, INT-124 | new | Use a select (pop-up) for one choice among mutually exclusive values and a menu button (pull-down) for commands, multiple selection or submenus; never put actions in a select. | interaction/forms.md / should / std |
| pop-up-buttons (https://developer.apple.com/design/human-interface-guidelines/pop-up-buttons) | "When possible, make the default selection an item that most people are likely to want." | UXF-14 | covered | | — |
| pop-up-buttons (https://developer.apple.com/design/human-interface-guidelines/pop-up-buttons) | "Give people a way to predict a pop-up button’s options without opening it." | A11-19, INT-35 | covered | | — |

#### pull-down-buttons

Menu of commands related to a button. iOS gesture-reveal note is API mechanics, skipped.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| pull-down-buttons (https://developer.apple.com/design/human-interface-guidelines/pull-down-buttons) | "Avoid putting all of a view’s actions in one pull-down button." | UXF-02, UXF-01 | covered | | — |
| pull-down-buttons (https://developer.apple.com/design/human-interface-guidelines/pull-down-buttons) | "listing a minimum of three items can help the interaction feel worthwhile" | UXF-02 | covered | | — |
| pull-down-buttons (https://developer.apple.com/design/human-interface-guidelines/pull-down-buttons) | "Display a succinct menu title only if it adds meaning." | none | new | Same proposal as context-menus (menu title only when it clarifies scope). | writing/buttons-links-and-form-text.md / consider / std |
| pull-down-buttons (https://developer.apple.com/design/human-interface-guidelines/pull-down-buttons) | "Let people know when a pull-down button’s menu item is destructive, and ask them to confirm their intent." | INT-14, WRI-29 | covered | | — |
| pull-down-buttons (https://developer.apple.com/design/human-interface-guidelines/pull-down-buttons) | "the ellipsis icon doesn’t necessarily help them predict its contents" | UXF-02, SUR-78 | covered | | — |

#### the-menu-bar

macOS and iPadOS menu bar: menu order, standard items (long tables of standard File/Edit/View/Window items collapsed into one row), dynamic items. macOS menu bar extras and the per-menu "provide a View/Window menu" items skipped (macOS system features).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| the-menu-bar (https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) | "Support the default system-defined menus and their ordering." | none | new | In an app with a menu bar, keep the standard menus in the standard order: app menu, File, Edit, Format, View, app-specific menus, Window, Help. | interaction/keyboard-menus-and-overlays.md / should / std |
| the-menu-bar (https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) | "If a menu bar item isn’t actionable, disable the action instead of hiding it from the menu." | INT-91 | covered | | — |
| the-menu-bar (https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) | "Support the keyboard shortcuts defined for the standard menu items you include." | INT-114 | covered | | — |
| the-menu-bar (https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) | "Prefer short, one-word menu titles." | WRI-08 | new | Title menu-bar menus with one short word, and use title-style capitals when a title needs more than one. | writing/buttons-links-and-form-text.md / consider / std |
| the-menu-bar (https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) | "Ensure that each show/hide item title reflects the current state of the corresponding view." | WRI-15 | covered | | — |
| the-menu-bar (https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) | "Even when commands are available elsewhere in your app, it’s important to list them in the menu bar." | INT-05, INT-25, LAY-94 | new | In an app with a menu bar, list every command there, including those offered in toolbars and context menus, so each has a findable, keyboard-reachable home. | interaction/keyboard-menus-and-overlays.md / should / std |
| the-menu-bar (https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) | "Avoid making a dynamic menu item the only way to accomplish a task." | INT-63 | new | Never make a modifier-revealed alternate menu command the only route to a task, and reveal it with a single modifier key. | interaction/keyboard-menus-and-overlays.md / consider / std |
| the-menu-bar (https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) | "List the documents in the order people last opened them, with the most recently opened document first." | none | new | In a recent-items list, show names people recognise (not file paths), most recent first, with a Clear item (one row for the standard-item tables). | ux/navigation-and-information-architecture.md / consider / std |
| the-menu-bar (https://developer.apple.com/design/human-interface-guidelines/the-menu-bar) | "Automatically save changes periodically as people work so they don’t need to keep choosing File > Save." | INT-45, UXF-43 | covered | | — |

#### toolbars

Toolbar content, titles, navigation, actions and grouping. visionOS and watchOS sections and the iOS large-title API default skipped (platform hardware / API default).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "To accommodate variable view widths, define which items move to the overflow menu as the toolbar becomes narrower." | LAY-95 | covered | | — |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "Try to include all actions in the toolbar if possible, and only add this menu if you really need it." | LAY-95 | covered | | — |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "Reduce the use of toolbar backgrounds and tinted controls." | COL-89, SUR-87 | covered | | — |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "If you need to create a custom component, ensure that its corner radius is also concentric with the bar’s corners." | SUR-30 | covered | | — |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "offer ways to reliably restore hidden interface elements" | MOT-92 | new | Same proposal as split-views (at least two ways to restore hidden chrome). | layout/responsive-adaptation.md / should / std |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "Don’t title windows with your app name." | A11-12, WRI-111 | refines | Title a native window or toolbar after its content, never with the app name alone. | writing/headlines-and-page-copy.md / should / std |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "keep the title under 15 characters long so you leave enough room for other controls" | A11-12, WRI-111 | new | Keep toolbar and navigation-bar titles to a word or short phrase, under 15 characters. | writing/headlines-and-page-copy.md / should / std |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "Use the standard Back and Close buttons." | SUR-78, PRO-102 | refines | In native toolbars use the system back chevron and close glyph rather than text buttons reading Back or Close, and keep any custom version identical in look and behaviour. | surfaces/icons.md / should / std |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "Prefer simple, recognizable symbols for items instead of text" | UXF-28, A11-16 | new | In native toolbars show actions as recognisable standard symbols with accessible names, and use text only for actions with no clear symbol, such as Edit. | surfaces/icons.md / consider / std |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "Prefer system-provided symbols without borders." | SUR-50 | new | Put toolbar symbols on the bar without their own borders or outlined-circle variants; the bar already contains them. | surfaces/icons.md / consider / std |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "Only specify one primary action, and put it on the trailing side of the toolbar." | LAY-95, COL-89, UXF-01 | covered | | — |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "In general, aim for a maximum of three." | LAY-95 | new | Divide a toolbar into at most three groups, organised by function and frequency of use. | layout/responsive-adaptation.md / should / std |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "Keep actions with text labels separate." | LAY-12 | refines | Put fixed space between a text-labelled toolbar button and its neighbours so labels do not run together or merge with an adjacent icon into what looks like one control. | layout/spacing-scale-and-rhythm.md / should / std |
| toolbars (https://developer.apple.com/design/human-interface-guidelines/toolbars) | "Make every toolbar item available as a command in the menu bar." | INT-05 | new | Same proposal as the-menu-bar (every command listed in the menu bar). | interaction/keyboard-menus-and-overlays.md / should / std |

### Components / navigation-and-search

#### path-controls

macOS-only file-path control. Rule kept: the overflow behaviour (relevant to breadcrumbs). Skipped: "window body, not window frame" placement (macOS window-frame mechanics).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| path-controls (https://developer.apple.com/design/human-interface-guidelines/path-controls) | "If the list is too long to fit within the control, it hides names between the first and last items." | UXF-31, LAY-40 | refines | When a breadcrumb trail is too long for its space, collapse the middle crumbs and keep the root and the current item visible (Apple describes this as the control's built-in behaviour, not as a do/don't). | ux/navigation-and-information-architecture.md / consider / std |

#### search-fields

Placeholder, live search, suggestions, scope bars, tokens, and placement per platform. Skipped: tvOS search screen and watchOS full-screen text input (platform mechanics); SwiftUI/UIKit API notes.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| search-fields (https://developer.apple.com/design/human-interface-guidelines/search-fields) | "Use placeholder text to help people know what they can search for." | WRI-17, UXF-35 | covered | | — |
| search-fields (https://developer.apple.com/design/human-interface-guidelines/search-fields) | "If possible, start search immediately when a person types." | PRF-49, UXF-35 | new | Refine search results as the user types whenever search can answer that fast, using the debounce in PRF-49 for remote requests. | ux/navigation-and-information-architecture.md / should / std |
| search-fields (https://developer.apple.com/design/human-interface-guidelines/search-fields) | "Consider showing suggested search terms." | UXF-35 | covered | | — |
| search-fields (https://developer.apple.com/design/human-interface-guidelines/search-fields) | "Provide the most relevant search results first to minimize the need for someone to scroll" | UXF-35, UXF-03 | new | Order search results by relevance and group them by kind when they mix different types of content. | ux/navigation-and-information-architecture.md / should / std |
| search-fields (https://developer.apple.com/design/human-interface-guidelines/search-fields) | "Default to a broader scope and let people refine it as they need." | UXF-35 | covered | | — |
| search-fields (https://developer.apple.com/design/human-interface-guidelines/search-fields) | "Consider pairing tokens with search suggestions." | UXF-35 | new | When search supports filter tokens, offer them among the suggestions so people learn which tokens exist. | ux/navigation-and-information-architecture.md / consider / std |
| search-fields (https://developer.apple.com/design/human-interface-guidelines/search-fields) | "When at the top, position an inline search field above the list it searches, and consider pinning it to the top toolbar when scrolling." | LAY-34 | refines | Put a search field that filters one list directly above that list, and keep it pinned while the list scrolls. | layout/hierarchy-and-composition.md / should / std |
| search-fields (https://developer.apple.com/design/human-interface-guidelines/search-fields) | "Place search at the bottom if there’s room." | UXF-35 | new | In iOS apps where search is a priority, put the search field in a bottom toolbar within thumb reach; move it to the top only when bottom content must stay uncovered or there is no bottom toolbar. | ux/navigation-and-information-architecture.md / consider / std |
| search-fields (https://developer.apple.com/design/human-interface-guidelines/search-fields) | "Put a search field at the trailing side of the toolbar for many common uses." | UXF-35 | refines | On iPad, Mac and wide layouts put app-wide search at the trailing end of the toolbar, or at the top of the sidebar when it filters the sidebar. | ux/navigation-and-information-architecture.md / consider / std |
| search-fields (https://developer.apple.com/design/human-interface-guidelines/search-fields) | "consider immediately focusing the field when a person navigates to the area to help them search faster" | INT-22 | covered | | — |

#### sidebars

Sidebar navigation (evidence-additions.md already proposes this page for UXF-80). Skipped: Liquid Glass background-extension effect and SwiftUI/UIKit appearance APIs (API mechanics); visionOS sidebar-within-tab note.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| sidebars (https://developer.apple.com/design/human-interface-guidelines/sidebars) | "In general, show no more than two levels of hierarchy in a sidebar." | UXF-80 | covered | | — |
| sidebars (https://developer.apple.com/design/human-interface-guidelines/sidebars) | "When possible, let people customize the contents of a sidebar." | none | new | Let people choose and reorder the destinations a sidebar shows. | ux/navigation-and-information-architecture.md / consider / std |
| sidebars (https://developer.apple.com/design/human-interface-guidelines/sidebars) | "Avoid hiding the sidebar by default to ensure that it remains discoverable." | LAY-58, MOT-92 | new | Let people hide and show the sidebar with the platform's usual control, gesture or menu command, but show it by default wherever the width allows. | ux/navigation-and-information-architecture.md / should / std |
| sidebars (https://developer.apple.com/design/human-interface-guidelines/sidebars) | "Make sure any sidebar icon colors you choose serve a clear purpose." | COL-73, COL-07 | refines | In native sidebars let icons take the accent colour the user or system sets, and give a fixed colour only to the rare icon whose colour carries meaning. | color/roles-and-restraint.md / consider / std |
| sidebars (https://developer.apple.com/design/human-interface-guidelines/sidebars) | "Avoid putting critical information or actions at the bottom of a sidebar." | UXF-06 | refines | Keep critical information and actions out of the bottom of a sidebar or window, where a moved or shortened window hides them. | ux/hierarchy-and-focus.md / should / std |
| sidebars (https://developer.apple.com/design/human-interface-guidelines/sidebars) | "Consider using a tab bar first." | UXF-26 | covered | | — |
| sidebars (https://developer.apple.com/design/human-interface-guidelines/sidebars) | "Consider automatically hiding and revealing a sidebar when its container window resizes." | LAY-58 | covered | | — |
| sidebars (https://developer.apple.com/design/human-interface-guidelines/sidebars) | "Consider using familiar symbols to represent items in the sidebar." | SUR-43, SUR-78 | covered | | — |

#### token-fields

macOS token (chip) input. All three best practices recorded.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| token-fields (https://developer.apple.com/design/human-interface-guidelines/token-fields) | "By default, text people enter turns into a token whenever they type a comma." | INT-46 | new | In a chip or token input, turn typed text into a token on comma and on Return, treat each token as one selectable unit, and give it a menu of actions on that token. | interaction/forms.md / consider / std |
| token-fields (https://developer.apple.com/design/human-interface-guidelines/token-fields) | "suggestions that appear too quickly may distract people while they’re typing" | PRF-49 | refines | Delay autocomplete or token suggestions until typing pauses so they do not distract mid-word (Apple gives no value; PRF-49's 300ms debounce is the canon's number). | performance/rendering-and-animation-cost.md / consider / std |

### Components / presentation

#### action-sheets

Action sheets (confirmation dialogs). Skipped: watchOS "no more than four buttons" (watchOS only); SwiftUI/UIKit API notes.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| action-sheets (https://developer.apple.com/design/human-interface-guidelines/action-sheets) | "Use an action sheet — not an alert — to offer choices related to an intentional action." | INT-110, UXF-38 | refines | When the user's own action needs a clarifying choice (for example save or delete a draft), offer the choices in an action sheet tied to that action, and keep alerts for unexpected problems. | interaction/keyboard-menus-and-overlays.md / should / std |
| action-sheets (https://developer.apple.com/design/human-interface-guidelines/action-sheets) | "Use action sheets sparingly." | UXF-81, INT-110 | covered | | — |
| action-sheets (https://developer.apple.com/design/human-interface-guidelines/action-sheets) | "Aim to keep titles short enough to display on a single line." | WRI-29 | refines | Keep an action sheet's title to one line, and add a message only when the title and the action's context do not explain the choices. | writing/empty-loading-success-and-confirmation-states.md / should / std |
| action-sheets (https://developer.apple.com/design/human-interface-guidelines/action-sheets) | "Place the Cancel button at the bottom of the action sheet" | INT-109 | covered | | — |
| action-sheets (https://developer.apple.com/design/human-interface-guidelines/action-sheets) | "place these buttons at the top of the action sheet where they tend to be most noticeable" | INT-14, INT-109 | refines | In an action sheet, give destructive choices the destructive style and list them first, with Cancel last. | interaction/keyboard-menus-and-overlays.md / should / std |
| action-sheets (https://developer.apple.com/design/human-interface-guidelines/action-sheets) | "Avoid letting an action sheet scroll." | none | new | Keep an action sheet to few enough choices that it never scrolls. | interaction/keyboard-menus-and-overlays.md / should / std |

#### page-controls

Page dots for a flat list of pages. Skipped: UIKit background styles (Automatic/Prominent/Minimal) and scrubber-vs-style pairing (API mechanics); tvOS, visionOS and watchOS sections (platform-only).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| page-controls (https://developer.apple.com/design/human-interface-guidelines/page-controls) | "Page controls don’t represent hierarchical or nonsequential page relationships." | none | new | Use page dots only for a flat, ordered sequence of peer pages, never for hierarchy or non-sequential sets. | ux/navigation-and-information-architecture.md / should / std |
| page-controls (https://developer.apple.com/design/human-interface-guidelines/page-controls) | "Center a page control at the bottom of the view or window." | none | new | Centre page dots horizontally near the bottom of the view they page. | ux/navigation-and-information-architecture.md / consider / std |
| page-controls (https://developer.apple.com/design/human-interface-guidelines/page-controls) | "More than about 10 dots are hard to count at a glance." | none | new | Show at most about 10 page dots; for more peer pages, use a grid or list people can open in any order. | ux/navigation-and-information-architecture.md / should / std |
| page-controls (https://developer.apple.com/design/human-interface-guidelines/page-controls) | "Avoid using more than two different indicator images in a page control." | none | new | Keep page indicators to the default dot plus at most one special marker, all in the system colour. | ux/navigation-and-information-architecture.md / consider / std |
| page-controls (https://developer.apple.com/design/human-interface-guidelines/page-controls) | "Use the animated scrolling transition only for tapping." | MOT-04, MOT-03 | new | When people scrub across page dots, jump between pages without the scroll animation; animate only single-tap page changes. | motion/deciding-what-moves.md / should / std |

#### panels

macOS floating panels and HUDs. Skipped: show/hide panels with app activation, Window-menu listing, minimize button (macOS window-manager mechanics).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| panels (https://developer.apple.com/design/human-interface-guidelines/panels) | "displays the details of the currently selected item, automatically updating its contents when the item changes" | UXF-81, LAY-34 | new | Build an inspector as a non-modal panel that follows the current selection and updates when it changes; use a separate fixed window for details that must stay put. | ux/flows-feedback-and-recovery.md / consider / std |
| panels (https://developer.apple.com/design/human-interface-guidelines/panels) | "Prefer simple adjustment controls in a panel." | none | new | In floating panels and inspectors prefer direct adjustment controls such as sliders and steppers over typing or multi-step selection. | ux/flows-feedback-and-recovery.md / consider / std |
| panels (https://developer.apple.com/design/human-interface-guidelines/panels) | "Refer to panels by title in your interface and in help documentation." | WRI-74, A11-87 | refines | In interface and help text, refer to a panel, popover or window by its title or the task (Show Fonts), never by component jargon such as popover, panel or scene. | writing/buttons-links-and-form-text.md / should / std |
| panels (https://developer.apple.com/design/human-interface-guidelines/panels) | "Prefer standard panels." | SUR-36, SUR-88 | new | Use a dark translucent HUD panel only in media-focused views where a standard panel would cover the content, and keep it small. | surfaces/translucency-and-texture.md / consider / std |
| panels (https://developer.apple.com/design/human-interface-guidelines/panels) | "Use color sparingly in HUDs." | COL-57 | covered | | — |

#### popovers

Popovers. Skipped: macOS detachable popovers (macOS-only window behaviour).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "Use a popover to expose a small amount of information or functionality." | UXF-81, INT-106 | new | Keep a popover to a few related tasks and only as large as its content; move anything bigger into a sheet or page. | interaction/keyboard-menus-and-overlays.md / consider / std |
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "Ideally, a popover doesn’t cover the element that revealed it or any essential content people may need to see while using it." | LAY-34, MOT-24 | refines | Anchor a popover to its trigger without covering the trigger or content people need while it is open. | layout/hierarchy-and-composition.md / should / std |
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "Use a Close button for confirmation and guidance only." | INT-67, INT-108 | new | Give a popover Close, Cancel or Done only when it clarifies saving versus discarding; otherwise let it close on outside click or on selection. | interaction/keyboard-menus-and-overlays.md / consider / std |
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "If multiple selections are possible, make sure the popover remains open until people explicitly dismiss it" | none | new | Close a popover on selection only when it offers a single choice; keep a multi-select popover open until it is dismissed. | interaction/keyboard-menus-and-overlays.md / should / std |
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "Always save work when automatically closing a nonmodal popover." | INT-108 | covered | | — |
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "Never show a cascade or hierarchy of popovers, in which one emerges from another." | INT-106, UXF-81 | refines | Show one popover at a time, never open a popover from inside another, and let nothing but an alert appear above a popover. | interaction/keyboard-menus-and-overlays.md / should / std |
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "When possible, let people close one popover and open another with a single click or tap." | INT-106 | refines | Let one click on another trigger both close the open popover and open the new one. | interaction/keyboard-menus-and-overlays.md / should / std |
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "If you adjust the size of a popover, animate the change to avoid giving the impression that a new popover replaced the old one." | MOT-87 | covered | | — |
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "Instead, refer to a specific task or selection." | WRI-74 | refines | Same as the panels row: name the task or title in help text, never the component type (popover). | writing/buttons-links-and-form-text.md / should / std |
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "Avoid using a popover to show a warning." | INT-110 | new | Never deliver a warning in a popover, which is easy to miss or dismiss; use an alert or an inline message. | interaction/keyboard-menus-and-overlays.md / should / std |
| popovers (https://developer.apple.com/design/human-interface-guidelines/popovers) | "Avoid displaying popovers in compact views." | LAY-58 | refines | At compact widths, present popover content as a sheet instead of a popover. | layout/responsive-adaptation.md / should / std |

#### scroll-views

Scroll views and scroll edge effects. Skipped: macOS mini scroll bars, tvOS focus scrolling, visionOS indicator and Look to Scroll, watchOS Digital Crown paging (platform-only).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| scroll-views (https://developer.apple.com/design/human-interface-guidelines/scroll-views) | "Support default scrolling gestures and keyboard shortcuts." | MOT-69, A11-78 | covered | | — |
| scroll-views (https://developer.apple.com/design/human-interface-guidelines/scroll-views) | "Make it apparent when content is scrollable." | INT-69, LAY-46 | covered | | — |
| scroll-views (https://developer.apple.com/design/human-interface-guidelines/scroll-views) | "Avoid putting a scroll view inside another scroll view with the same orientation." | LAY-84 | covered | | — |
| scroll-views (https://developer.apple.com/design/human-interface-guidelines/scroll-views) | "To help maintain context during page-by-page scrolling, you can define a unit of overlap" | none | new | When content pages by a screenful, overlap consecutive pages by one unit, such as a line of text or a row, so readers keep their place. | interaction/keyboard-menus-and-overlays.md / consider / std |
| scroll-views (https://developer.apple.com/design/human-interface-guidelines/scroll-views) | "automatically scroll the content only as much as necessary to help people retain context" | LAY-101, INT-101 | new | Scroll automatically only to bring a new selection, found match, insertion point or drag-selection edge into view, and only as far as needed. | layout/layout-stability.md / should / std |
| scroll-views (https://developer.apple.com/design/human-interface-guidelines/scroll-views) | "If you support zoom, set appropriate maximum and minimum scale values." | A11-51, LAY-86 | new | Give in-app zoom (canvas, image or document viewers) a sensible minimum and maximum scale; this never limits page zoom (A11-51). | interaction/gestures-and-drag.md / consider / std |
| scroll-views (https://developer.apple.com/design/human-interface-guidelines/scroll-views) | "Only use a scroll edge effect when a scroll view is behind floating interface elements." | SUR-36 | covered | | — |
| scroll-views (https://developer.apple.com/design/human-interface-guidelines/scroll-views) | "If you show a page control with a scroll view, don’t show the scrolling indicator on the same axis" | LAY-46 | new | When a paged scroller shows page dots, hide its scrollbar on that axis. | layout/overflow-and-resilient-sizing.md / consider / std |

#### windows

iPadOS/macOS windows. Skipped: macOS main/key/inactive appearance (window-manager mechanics), "use the term window" (quote spans italics; folded into the panels terminology row), all visionOS window and volume guidance (spatial).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| windows (https://developer.apple.com/design/human-interface-guidelines/windows) | "Avoid opening new windows as default behavior unless it makes sense for your app." | A11-84, WRI-107 | new | Open content in the current window by default, and offer a new window or tab as an explicit choice such as a context-menu or File-menu command. | ux/navigation-and-information-architecture.md / should / std |
| windows (https://developer.apple.com/design/human-interface-guidelines/windows) | "Avoid creating custom window UI." | PRO-102, VIS-35 | covered | | — |
| windows (https://developer.apple.com/design/human-interface-guidelines/windows) | "Make sure window controls don’t overlap toolbar items." | LAY-62 | new | In resizable iPad windows, move leading-edge toolbar buttons inward when the window controls appear so they are never covered. | layout/responsive-adaptation.md / consider / std |
| windows (https://developer.apple.com/design/human-interface-guidelines/windows) | "Avoid putting critical information or actions in a bottom bar, because people often relocate a window in a way that hides its bottom edge." | UXF-06 | refines | Same as the sidebars row: keep critical information and actions out of a window's bottom bar; use it only for a little status about the window's contents. | ux/hierarchy-and-focus.md / should / std |

### Components / selection-and-input

#### color-wells

Colour well and colour picker. Skipped: macOS drag-and-drop between wells (system behaviour).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| color-wells (https://developer.apple.com/design/human-interface-guidelines/color-wells) | "Consider the system-provided color picker for a familiar experience." | SYS-25 | covered | | — |

#### combo-boxes

macOS combo box (text field plus list).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| combo-boxes (https://developer.apple.com/design/human-interface-guidelines/combo-boxes) | "Populate the field with a meaningful default value from the list." | UXF-14 | covered | | — |
| combo-boxes (https://developer.apple.com/design/human-interface-guidelines/combo-boxes) | "Make sure list items aren’t wider than the text field." | TYP-36, LAY-40 | new | Size a combobox so its longest option fits the field without truncation. | interaction/forms.md / consider / std |
| combo-boxes (https://developer.apple.com/design/human-interface-guidelines/combo-boxes) | "Generally, use title-style capitalization for labels and end them with a colon." | WRI-108, INT-35 | new | In macOS apps, end a label that introduces a control with a colon (WRI-108 only bans full stops). | writing/buttons-links-and-form-text.md / consider / std |

#### image-wells

macOS editable image slot.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| image-wells (https://developer.apple.com/design/human-interface-guidelines/image-wells) | "If your image well requires an image, display the default image again if people clear the content of the image well." | SUR-60 | new | When a required image slot (such as an avatar) is cleared, show its default image again instead of an empty box. | surfaces/images-and-media.md / consider / std |
| image-wells (https://developer.apple.com/design/human-interface-guidelines/image-wells) | "make sure the standard copy and paste menu items are available" | INT-38, INT-101 | new | Let an editable image slot take the standard copy, paste and delete commands and their keyboard shortcuts. | interaction/forms.md / consider / std |

#### pickers

Pickers and date pickers. Skipped: iOS compact/inline/wheels style list and macOS textual vs graphical date picker (control-style mechanics), watchOS Digital Crown.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| pickers (https://developer.apple.com/design/human-interface-guidelines/pickers) | "Consider using a picker to offer medium-to-long lists of items." | UXF-72, INT-90 | covered | | — |
| pickers (https://developer.apple.com/design/human-interface-guidelines/pickers) | "Use predictable and logically ordered values." | UXF-72 | covered | | — |
| pickers (https://developer.apple.com/design/human-interface-guidelines/pickers) | "Avoid switching views to show a picker." | LAY-34 | refines | Show a picker in context, below its field or in a popover, never on a separate screen. | layout/hierarchy-and-composition.md / should / std |
| pickers (https://developer.apple.com/design/human-interface-guidelines/pickers) | "Consider providing less granularity when specifying minutes in a date picker." | UXF-72 | covered | | — |

#### segmented-controls

Segmented controls (evidence-additions.md already proposes this page for UXF-75). Skipped: macOS spring loading (trackpad mechanics), tvOS focus spacing and split-view advice, visionOS tooltip note.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| segmented-controls (https://developer.apple.com/design/human-interface-guidelines/segmented-controls) | "Keep control types consistent within a single segmented control." | UXF-75 | covered | | — |
| segmented-controls (https://developer.apple.com/design/human-interface-guidelines/segmented-controls) | "Aim for no more than about five to seven segments in a wide interface and no more than about five segments on iPhone." | UXF-26 | refines | Cap a segmented control at about five segments on phones and five to seven on wide layouts (UXF-26 says 2 to 4 views). | ux/navigation-and-information-architecture.md / should / std |
| segmented-controls (https://developer.apple.com/design/human-interface-guidelines/segmented-controls) | "Prefer using either text or images — not a mix of both — in a single segmented control." | UXF-75 | covered | | — |
| segmented-controls (https://developer.apple.com/design/human-interface-guidelines/segmented-controls) | "Use nouns or noun phrases for segment labels." | UXF-75 | covered | | — |
| segmented-controls (https://developer.apple.com/design/human-interface-guidelines/segmented-controls) | "If your app includes tooltips, provide one for each segment in a segmented control." | A11-16, UXF-28 | refines | Give each icon segment a visible label beneath it or a tooltip, as well as its accessible name. | surfaces/icons.md / consider / std |
| segmented-controls (https://developer.apple.com/design/human-interface-guidelines/segmented-controls) | "Use a tab view in the main window area — instead of a segmented control — for view switching." | UXF-75 | refines | On desktop, switch whole views in the main content area with tabs, and keep segmented controls for toolbars, inspectors and closely related subviews. | ux/navigation-and-information-architecture.md / consider / std |

#### sliders

Sliders. Skipped: iOS "don't use a slider for volume" (system volume view API), visionOS horizontal preference, watchOS step buttons.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| sliders (https://developer.apple.com/design/human-interface-guidelines/sliders) | "with minimum values on the leading side and maximum values on the trailing side (for horizontal sliders)" | LAY-68, INT-68 | new | Put a slider's minimum at the leading end and its maximum at the trailing end, and on vertical sliders the minimum at the bottom. | interaction/keyboard-menus-and-overlays.md / should / std |
| sliders (https://developer.apple.com/design/human-interface-guidelines/sliders) | "Consider supplementing a slider with a corresponding text field and stepper." | INT-68 | covered | | — |
| sliders (https://developer.apple.com/design/human-interface-guidelines/sliders) | "Consider giving live feedback as the value of a slider changes." | MOT-07 | new | Apply a slider's effect live while it moves so people see the result before they let go. | interaction/keyboard-menus-and-overlays.md / consider / std |
| sliders (https://developer.apple.com/design/human-interface-guidelines/sliders) | "Use circular sliders when values repeat or continue indefinitely." | none | new | Use a linear slider for a fixed start and end and a circular control for values that wrap, such as rotation. | interaction/keyboard-menus-and-overlays.md / consider / std |
| sliders (https://developer.apple.com/design/human-interface-guidelines/sliders) | "In many cases, labeling only the minimum and maximum values is sufficient." | VIS-44 | new | Label slider tick marks sparingly, usually only the minimum and maximum, with periodic labels on nonlinear scales, and show the thumb's value in a tooltip on hover. | interaction/keyboard-menus-and-overlays.md / consider / std |

#### steppers

Steppers.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| steppers (https://developer.apple.com/design/human-interface-guidelines/steppers) | "Consider pairing a stepper with a text field when large value changes are likely." | INT-68, INT-117 | new | Place a stepper beside the field that shows the value it changes, and make that field editable when values vary widely. | interaction/forms.md / should / std |
| steppers (https://developer.apple.com/design/human-interface-guidelines/steppers) | "For large value ranges, consider supporting Shift-click to change the value quickly." | INT-68 | refines | Let Shift-click on a stepper change the value by a larger step, such as 10 times the default (INT-68 sets Shift+Arrow for sliders only). | interaction/keyboard-menus-and-overlays.md / consider / std |

#### toggles

Switches, checkboxes, radio buttons and toggle buttons.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| toggles (https://developer.apple.com/design/human-interface-guidelines/toggles) | "Avoid relying solely on different colors to communicate state, because not everyone can perceive the differences." | A11-43, SUR-85 | covered | | — |
| toggles (https://developer.apple.com/design/human-interface-guidelines/toggles) | "Use the switch toggle style only in a list row." | UXF-72, INT-48 | new | Use a switch only in a list or settings row; elsewhere, such as a toolbar filter, use a toggle button whose background changes when on (aria-pressed on the web). | ux/choices-defaults-and-cognitive-limits.md / should / std |
| toggles (https://developer.apple.com/design/human-interface-guidelines/toggles) | "Be sure to use a color that provides enough contrast with the uncolored appearance to be perceptible." | COL-81, SUR-85 | covered | | — |
| toggles (https://developer.apple.com/design/human-interface-guidelines/toggles) | "Use a checkbox instead of a switch if you need to present a hierarchy of settings." | UXF-72 | new | Show a hierarchy of settings as checkboxes indented under their parent, not as switches. | ux/choices-defaults-and-cognitive-limits.md / consider / std |
| toggles (https://developer.apple.com/design/human-interface-guidelines/toggles) | "show a mixed state when the subordinate checkboxes have different states" | A11-15 | refines | When a parent checkbox controls a group, show it as mixed whenever the children differ (aria-checked="mixed"). | accessibility/semantics-and-structure.md / should / std |
| toggles (https://developer.apple.com/design/human-interface-guidelines/toggles) | "Prefer a switch for settings that you want to emphasize." | UXF-72 | new | In desktop forms use a switch for a setting that governs a group or a major feature, and checkboxes for ordinary single settings; do not swap existing checkboxes for switches. | ux/choices-defaults-and-cognitive-limits.md / consider / std |
| toggles (https://developer.apple.com/design/human-interface-guidelines/toggles) | "If you need to present more than about five options" | UXF-72, INT-90 | covered | | — |

#### virtual-keyboards

On-screen keyboards. Skipped: custom keyboard app extensions (system extension mechanics), tvOS/visionOS/watchOS sections, accessory-view Liquid Glass styling.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| virtual-keyboards (https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards) | "Choose a keyboard that matches the type of content people are editing." | INT-37 | covered | | — |
| virtual-keyboards (https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards) | "Consider customizing the Return key type if it helps clarify the text-entry experience." | INT-37 | covered | | — |
| virtual-keyboards (https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards) | "Play the standard keyboard sound while people type." | INT-72 | conflicts | Add to INT-72's unless: a custom on-screen keyboard or input view plays the system key click, which follows the user's keyboard-sound setting (INT-72 bans sound on typing). | interaction/sound.md / consider / std |
| virtual-keyboards (https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards) | "Using the layout guide also helps you keep important parts of your interface visible while the virtual keyboard is onscreen." | LAY-90 | covered | | — |

### Components / status

#### gauges

Gauges and macOS level indicators. Skipped: accessory (complication-style) variant and relevance style (rarely used).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| gauges (https://developer.apple.com/design/human-interface-guidelines/gauges) | "Write succinct labels that describe the current value and both endpoints of the range." | none | new | Label a gauge or meter with its current value and both ends of its range, so screen readers can read them as well. | accessibility/names-and-text-alternatives.md / should / std |
| gauges (https://developer.apple.com/design/human-interface-guidelines/gauges) | "Consider filling the path with a gradient to help communicate the purpose of the gauge." | COL-07 | new | Consider a gradient fill on a gauge when the colours map to the quantity, such as hot to cold. | visual/data-graphics.md / consider / std |
| gauges (https://developer.apple.com/design/human-interface-guidelines/gauges) | "Consider using the continuous style for large ranges." | none | new | Use a segmented capacity meter only for small ranges, filling whole segments; use a continuous bar for large ranges. | visual/data-graphics.md / consider / std |
| gauges (https://developer.apple.com/design/human-interface-guidelines/gauges) | "Consider changing the fill color to inform people about significant parts of the range." | COL-07, A11-43 | new | Change a meter's fill colour at meaningful thresholds, such as very low or very high, alongside a non-colour cue. | visual/data-graphics.md / consider / std |

#### progress-indicators

Determinate and indeterminate progress, refresh controls. Skipped: watchOS tint.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "When possible, use a determinate progress indicator." | PRF-10, INT-52 | covered | | — |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "Showing 90 percent completion in five seconds and the last 10 percent in 5 minutes can make people wonder" | INT-100 | refines | Pace determinate progress evenly so the bar does not race ahead and then stall near the end. | interaction/feedback-loading-empty-and-error.md / should / std |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "If a process stalls for some reason, provide feedback that helps people understand the problem and what they can do about it." | INT-100, INT-60 | refines | When a process stalls, say so and say what people can do, rather than leaving a frozen or endlessly spinning indicator. | interaction/feedback-loading-empty-and-error.md / should / std |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "When possible, switch a progress bar from indeterminate to determinate." | PRF-10 | refines | Switch an indeterminate bar to a determinate one as soon as the remaining work becomes measurable. | performance/response-and-waiting.md / should / std |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "Don’t switch from the circular style to the bar style." | INT-100 | covered | | — |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "If it’s helpful, display a description that provides additional context for the task." | WRI-33 | covered | | — |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "Display a progress indicator in a consistent location." | UXF-30 | new | Show progress for each kind of operation in the same place every time. | interaction/feedback-loading-empty-and-error.md / should / std |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "it can be useful to provide a Pause button in addition to a Cancel button" | INT-100 | covered | | — |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "Let people know when halting a process has a negative consequence." | UXF-38, INT-100 | refines | When cancelling loses completed work, confirm the cancel and offer to resume. | interaction/feedback-loading-empty-and-error.md / should / std |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "Don’t make people responsible for initiating every update." | PRF-12 | new | Refresh content automatically at sensible intervals and keep manual refresh as an extra, never the only way to update. | performance/response-and-waiting.md / should / std |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "If you do include a title, don’t use it to explain how to perform a refresh." | WRI-33 | new | Use a refresh control's caption for useful facts such as the last update time, never for instructions. | writing/empty-loading-success-and-confirmation-states.md / consider / std |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "Prefer an activity indicator (spinner) to communicate the status of a background operation or when space is constrained." | INT-52 | covered | | — |
| progress-indicators (https://developer.apple.com/design/human-interface-guidelines/progress-indicators) | "Avoid labeling a spinning progress indicator." | WRI-33, INT-42 | refines | Leave a small spinner next to the control that started a short task unlabelled; add text only when the wait is long enough to need it, and make it specific (macOS guidance). | writing/empty-loading-success-and-confirmation-states.md / consider / std |

#### rating-indicators

macOS star rating control.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| rating-indicators (https://developer.apple.com/design/human-interface-guidelines/rating-indicators) | "Within a rating indicator, symbols are always the same distance apart and don’t expand or shrink to fit the component’s width." | none | new | Draw a rating input as whole symbols at fixed spacing, never stretched to fill its container (Apple describes the control; partial symbols are not shown). | surfaces/icons.md / consider / std |
| rating-indicators (https://developer.apple.com/design/human-interface-guidelines/rating-indicators) | "let people adjust the rank of individual items inline without navigating to a separate editing screen" | UXF-81 | refines | Let people change an item's rating inline in the list, never on a separate edit screen. | ux/flows-feedback-and-recovery.md / consider / std |
| rating-indicators (https://developer.apple.com/design/human-interface-guidelines/rating-indicators) | "If you replace the star with a custom symbol, make sure that its purpose is clear." | SUR-78 | covered | | — |

### Components / system-experiences

#### status-bars

iOS/iPadOS status bar. Skipped: UIKit status-bar style APIs.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| status-bars (https://developer.apple.com/design/human-interface-guidelines/status-bars) | "Be sure to keep the status bar readable, and don’t imply that content behind it is interactive." | LAY-62, SUR-36, SYS-21 | refines | When content scrolls under the status bar, put a blurred or opaque backing behind it so the bar stays readable and nothing beneath looks tappable. | layout/responsive-adaptation.md / should / std |
| status-bars (https://developer.apple.com/design/human-interface-guidelines/status-bars) | "Avoid permanently hiding the status bar." | none | new | Hide the status bar only temporarily, during full-screen media, and bring it back with one simple gesture such as a tap. | layout/responsive-adaptation.md / consider / std |

### Inputs

#### apple-pencil-and-scribble

iPad-only stylus input. Kept only items that generalise to app or web UI. Skipped: squeeze, barrel roll, Scribble text-field behaviour, hover previews and PencilKit specifics (Pencil hardware).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| apple-pencil-and-scribble (https://developer.apple.com/design/human-interface-guidelines/apple-pencil-and-scribble) | "Avoid using hover to initiate an action." | INT-05 | covered | | — |
| apple-pencil-and-scribble (https://developer.apple.com/design/human-interface-guidelines/apple-pencil-and-scribble) | "Avoid using the double-tap gesture to perform an action that modifies content." | INT-23, INT-25 | new | Bind gestures that can fire by accident, such as double tap or squeeze, only to actions that are easy to undo, never to ones that change or delete content. | interaction/gestures-and-drag.md / should / std |
| apple-pencil-and-scribble (https://developer.apple.com/design/human-interface-guidelines/apple-pencil-and-scribble) | "Avoid placing controls in locations that may be obscured by either hand." | none | new | Place tool controls where neither a left nor a right hand covers them, or let people move them. | interaction/targets-and-touch.md / consider / std |
| apple-pencil-and-scribble (https://developer.apple.com/design/human-interface-guidelines/apple-pencil-and-scribble) | "Let people make a mark the moment Apple Pencil touches the screen" | none | new | In drawing canvases, start a mark on first contact, with no tool button or mode switch required first. | interaction/gestures-and-drag.md / consider / std |
| apple-pencil-and-scribble (https://developer.apple.com/design/human-interface-guidelines/apple-pencil-and-scribble) | "when people draw on top of existing content like a PDF or a photo, you want to prevent the dynamic adjustment of colors" | COL-64 | new | Keep annotation colours fixed when marks sit on a document or photo, instead of letting them adapt to dark mode. | color/dark-mode-and-theming.md / consider / std |

#### focus-and-selection

Covers focus effects, focus groups and list highlight on iPadOS/macOS. Skipped: tvOS focus states and parallax, visionOS hover, and the Full Keyboard Access scope note (a native setting; on the web every control must be focusable).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| focus-and-selection (https://developer.apple.com/design/human-interface-guidelines/focus-and-selection) | "Avoid changing focus without people’s interaction." | A11-86, A11-80 | covered | | — |
| focus-and-selection (https://developer.apple.com/design/human-interface-guidelines/focus-and-selection) | "In general, use a focus ring for a text or search field, but use a highlight in a list or collection." | A11-31, A11-30 | refines | Add to A11-31's unless: in lists and collections, show keyboard focus as a full-row highlight that meets 3:1, keeping the outline ring for fields and standalone controls. | accessibility/keyboard-and-focus.md / should / std |
| focus-and-selection (https://developer.apple.com/design/human-interface-guidelines/focus-and-selection) | "the system draws focused list items using white text and a background highlight that matches the app’s accent color" | INT-10, COL-01 | new | Highlight the focused list item with the accent colour and white text, and when focus leaves the list show its highlighted item in grey with normal text. | interaction/states-and-affordance.md / consider / std |
| focus-and-selection (https://developer.apple.com/design/human-interface-guidelines/focus-and-selection) | "Pressing the Tab key moves focus among focus groups, letting people navigate to sidebars, grids, and other app areas." | A11-29 | covered | | — |
| focus-and-selection (https://developer.apple.com/design/human-interface-guidelines/focus-and-selection) | "focus moves through focus groups in reading order: leading to trailing, and top to bottom." | A11-07, LAY-35 | covered | | — |
| focus-and-selection (https://developer.apple.com/design/human-interface-guidelines/focus-and-selection) | "You can also adjust a halo’s position if another component occludes or clips it." | INT-11 | covered | | — |
| focus-and-selection (https://developer.apple.com/design/human-interface-guidelines/focus-and-selection) | "Adjust the priority of an item to reflect its importance within a focus group." | A11-29, INT-112 | covered | | — |

#### pointing-devices

Covers pointer consistency, hit regions, hover effects, cursors and touch access to hover-revealed controls on Mac. Skipped: iPadOS highlight/lift effect mechanics and pointer accessories (system-provided), macOS system gesture table, visionOS pointer behaviour.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "Avoid redefining systemwide trackpad gestures." | INT-23 | covered | | — |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "Let people use the pointer to reveal and hide controls that automatically minimize or fade out." | A11-27 | new | When controls auto-hide, such as video playback controls or a minimised toolbar, bring them back when the pointer moves or rests over their area. | interaction/states-and-affordance.md / consider / std |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "ensure the result is the same whether they drag using touch or the pointer" | INT-84 | new | Give a modifier key held during a drag, such as Option to copy, the same result whether the drag uses touch or a pointer. | interaction/gestures-and-drag.md / consider / std |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "it works well to add about 12 points of padding around elements that include a bezel" | A11-49, LAY-12, INT-16 | refines | State Apple's 12pt (bezelled) and 24pt (borderless) figures as hit-region padding around each pointer target's visible edges; LAY-12 and INT-16 currently read them as the visible gap between controls. | layout/spacing-scale-and-rhythm.md / should / std |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "Create contiguous hit regions for custom bar buttons." | INT-16 | refines | Extend INT-16's unless to toolbars and button bars: let adjacent hit regions meet with no gap so the hover highlight does not drop out between buttons. | interaction/targets-and-touch.md / should / std |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "Avoid creating gratuitous pointer and content effects." | MOT-66, MOT-01, PRO-97 | covered | | — |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "Avoid displaying instructional text with a pointer." | none | new | Never attach instructional text to the cursor; make the control clear enough without it. | interaction/states-and-affordance.md / consider / std |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "scaling doesn’t work well for a table row because a row can’t expand without overlapping adjacent rows" | MOT-06, INT-07 | covered | | — |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "it doesn’t work well to use shadow without including scale" | MOT-45, PRF-40 | refines | On hover, pair any added shadow with a lift (scale or translate); a shadow on an element that does not move reads as false elevation. | motion/press-and-hover-feedback.md / consider / std |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "The content beneath the pointer is a URL link to a webpage, document, or other item." | INT-82, INT-83, INT-09 | new | Match the cursor to the action: pointing hand for links, open and closed hand for draggable content, resize arrows on dividers and resizable edges, crosshair for precise selection. | interaction/states-and-affordance.md / consider / std |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "If someone taps the area of a hidden control, reveal the control without activating it." | A11-27, INT-05 | refines | On touch, let the first tap on a hover-revealed control's area only reveal it, keep the current selection, and hide it again after a few seconds if unused. | accessibility/keyboard-and-focus.md / should / std |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "Make essential hidden controls available in a context menu." | INT-05, A11-27 | covered | | — |
| pointing-devices (https://developer.apple.com/design/human-interface-guidelines/pointing-devices) | "the pointer expands into a visible rectangle that encompasses the selection" | UXF-20, INT-126 | new | In grids and canvases that allow multiple selection, support click-and-drag selection with a visible selection rectangle. | interaction/gestures-and-drag.md / consider / std |

### Getting started (outside the four sections; read because it bears on interface design)

#### design-principles

Getting-started page, reintroduced June 2026: eight principles (purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight). Almost all of it is too general to be a rule; two concrete lines recorded.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| design-principles (https://developer.apple.com/design/human-interface-guidelines/design-principles) | "When a guided flow is necessary, make it easy to skip or escape so people can get to the main experience quickly." | UXF-48 | covered | | — |
| design-principles (https://developer.apple.com/design/human-interface-guidelines/design-principles) | "Keep content and controls in consistent, predictable positions, and use natural animations to ease transitions." | UXF-30, A11-99 | covered | | — |

### Technologies (outside the four sections; read because it bears on interface design)

#### generative-ai

Technologies page on designing generative features. Model choice, datasets, copyright and continuous-improvement items skipped (engineering and policy, not interface). The canon's ux/ai-and-automated-features.md (UXF-104 to UXF-106, all basis practice) already holds most of the interface guidance; this page is a std source for them.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| generative-ai (https://developer.apple.com/design/human-interface-guidelines/generative-ai) | "Never trick someone into thinking they’re interacting with or viewing content authored by a human if they’re actually interacting with AI." | UXF-104 | covered | | — |
| generative-ai (https://developer.apple.com/design/human-interface-guidelines/generative-ai) | "Give them the ability to dismiss new content they don’t want, and revert or retry content transformations or other actions they don’t agree with." | UXF-104 | covered | | — |
| generative-ai (https://developer.apple.com/design/human-interface-guidelines/generative-ai) | "Avoid automating destructive actions, like deleting photos, and actions that are hard to undo, like making a purchase on a person’s behalf." | UXF-104 | covered | | — |
| generative-ai (https://developer.apple.com/design/human-interface-guidelines/generative-ai) | "One technique is to offer diverse, predefined example inputs that hint at what’s possible for a feature." | UXF-106 | covered | | — |
| generative-ai (https://developer.apple.com/design/human-interface-guidelines/generative-ai) | "Ensure a great experience even when generative features aren’t available or people opt not to use them." | UXF-106 | covered | | — |
| generative-ai (https://developer.apple.com/design/human-interface-guidelines/generative-ai) | "After obtaining permission, use the minimum data you need and always offer a clear way to opt out of its use." | UXF-99, UXF-105, UXF-45 | covered | | — |
| generative-ai (https://developer.apple.com/design/human-interface-guidelines/generative-ai) | "it’s important to clearly communicate that AI-generated content may contain errors" | UXF-104, UXF-106 | refines | Say beside AI-generated content that it may contain errors, and keep generated factual claims (dates, facts about people) out of features that lack verified, current sources. | ux/ai-and-automated-features.md / should / std |
| generative-ai (https://developer.apple.com/design/human-interface-guidelines/generative-ai) | "Messages that describe what’s actually happening can be more helpful than a vague status message." | UXF-106, MOT-101, PRF-10 | refines | While a model generates, show a status line that names the step under way rather than a bare "Processing…", and on failure say what happened and the next step. | ux/ai-and-automated-features.md / consider / std |
| generative-ai (https://developer.apple.com/design/human-interface-guidelines/generative-ai) | "Offering people a choice can give them a greater sense of control" | none | new | Consider presenting several meaningfully different generated results to choose from instead of a single answer. | ux/ai-and-automated-features.md / consider / std |
| generative-ai (https://developer.apple.com/design/human-interface-guidelines/generative-ai) | "Consider offering a quick and easy way to give positive and negative feedback, like simple thumbs-up and thumbs-down buttons." | none | new | Place an optional feedback control (positive and negative, plus a route for detailed reports) beside AI output, where it does not interrupt the task. | ux/ai-and-automated-features.md / should / std |

#### machine-learning

Technologies page on ML-driven features. Model planning, data collection, calibration mechanics and accuracy trade-offs skipped (engineering); interface items on feedback, confidence, attribution and corrections recorded.

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| machine-learning (https://developer.apple.com/design/human-interface-guidelines/machine-learning) | "Instead, describe each option in a way that helps people understand what happens when they choose the option" | WRI-01 | new | Label each feedback option with what will happen when it is chosen, never with a vague verdict word such as Dislike. | writing/buttons-links-and-form-text.md / should / std |
| machine-learning (https://developer.apple.com/design/human-interface-guidelines/machine-learning) | "if people identify content they don’t want to see, hide it from their view and ensure it doesn’t appear elsewhere in your app." | UXF-104 | new | When people mark content as unwanted, remove it at once, keep it out of every other surface, and remember the choice. | ux/ai-and-automated-features.md / should / std |
| machine-learning (https://developer.apple.com/design/human-interface-guidelines/machine-learning) | "If your app receives implicit feedback related to private or sensitive topics, avoid offering recommendations based on that feedback." | UXF-105 | new | Do not base visible recommendations on private or sensitive behaviour, since devices and screens are often shared. | ux/ai-and-automated-features.md / consider / std |
| machine-learning (https://developer.apple.com/design/human-interface-guidelines/machine-learning) | "If you must display confidence directly, consider expressing it in terms of semantic categories." | UXF-106 | refines | Express model confidence as plain categories, ordering or an actionable suggestion, not a raw percentage, unless the domain expects numbers (weather, sport, polling). | ux/ai-and-automated-features.md / should / std |
| machine-learning (https://developer.apple.com/design/human-interface-guidelines/machine-learning) | "When you know that confidence values correspond to result quality, you generally want to avoid showing results when confidence is low." | UXF-106 | new | Withhold proactive, unrequested suggestions when the model's confidence is low. | ux/ai-and-automated-features.md / should / std |
| machine-learning (https://developer.apple.com/design/human-interface-guidelines/machine-learning) | "Don’t provide an attribution that implies understanding or judgment of people’s emotions, preferences, or beliefs." | UXF-105 | new | Explain why a result was suggested with factual reasons drawn from the person's activity, never with claims about their emotions or beliefs. | ux/ai-and-automated-features.md / should / std |
| machine-learning (https://developer.apple.com/design/human-interface-guidelines/machine-learning) | "List the most likely option first." | none | new | When offering several suggested options, put the most likely first and keep the set short enough to compare without scrolling. | ux/ai-and-automated-features.md / consider / std |
| machine-learning (https://developer.apple.com/design/human-interface-guidelines/machine-learning) | "When possible, use guided corrections instead of freeform corrections." | UXF-104 | new | Let people fix an automated result by picking from suggested alternatives before asking them to retype it. | ux/ai-and-automated-features.md / consider / std |
| machine-learning (https://developer.apple.com/design/human-interface-guidelines/machine-learning) | "Make it easy for people to correct frequent or predictable mistakes." | UXF-104 | covered | | — |
| machine-learning (https://developer.apple.com/design/human-interface-guidelines/machine-learning) | "Let people cancel calibration at any time." | UXF-48 | covered | | — |

#### voiceover

Technologies page (new March 2025) on screen-reader support. Rotor and visionOS Direct Gesture mode skipped (platform mechanics; rotor navigation is met on the web by headings and landmarks, A11-04, A11-05).

| Topic (URL) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| voiceover (https://developer.apple.com/design/human-interface-guidelines/voiceover) | "Exclude purely decorative images from VoiceOver." | A11-20, SUR-98, VIS-14 | covered | | — |
| voiceover (https://developer.apple.com/design/human-interface-guidelines/voiceover) | "describe only the information the image itself conveys." | A11-20 | refines | Keep alt text to what the image alone conveys, and never repeat a caption or label that sits beside it. | accessibility/names-and-text-alternatives.md / should / std |
| voiceover (https://developer.apple.com/design/human-interface-guidelines/voiceover) | "Make charts and other infographics fully accessible." | A11-22, A11-23 | covered | | — |
| voiceover (https://developer.apple.com/design/human-interface-guidelines/voiceover) | "Offer unique titles that succinctly describe each page’s content and purpose." | WRI-111, A11-05 | covered | | — |
| voiceover (https://developer.apple.com/design/human-interface-guidelines/voiceover) | "Examine your app for places where relationships among elements are visual only." | A11-98, A11-88 | refines | Expose every grouping that is shown only visually, such as an image with its caption or a card's parts, to assistive technology (figure with figcaption, or one grouped element), not only form-field groups. | accessibility/semantics-and-structure.md / should / std |
| voiceover (https://developer.apple.com/design/human-interface-guidelines/voiceover) | "It’s crucial to report visible changes so VoiceOver and other assistive technologies can help people update their understanding of the content." | A11-63, A11-65 | covered | | — |

## 3. Material Design 3 on the web (MOT-132)

**Sources, all first-party, fetched directly with no proxy and saved in `wp5-cache/hig/m3/`:**
- [W1] material-web generated token file, latest set: https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/latest/sass/_md-sys-motion.scss. Header: "Design system: Google Material 3", "Version: 34.0.21", "platform: web".
- [W2] material-web token set v0_192, the one `tokens/_md-sys-motion.scss` imports: https://raw.githubusercontent.com/material-components/material-web/main/tokens/versions/v0_192/_md-sys-motion.scss and https://raw.githubusercontent.com/material-components/material-web/main/tokens/_md-sys-motion.scss
- [W3] material-web's own component easing constants: https://raw.githubusercontent.com/material-components/material-web/main/internal/motion/animation.ts
- [W4] material-web CSS custom-property layer for the tokens: https://raw.githubusercontent.com/material-components/material-web/main/labs/gb/styles/motion/md-motion-tokens-easing.scss
- [W5] material-web README and roadmap: https://raw.githubusercontent.com/material-components/material-web/main/README.md and https://raw.githubusercontent.com/material-components/material-web/main/docs/roadmap.md
- [A1] material-components-android Motion.md (the reference evidence.md already gives for MOT-132): https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md
- [A2] Jetpack Compose Material 3 generated tokens ("VERSION: 41.1.19"): https://raw.githubusercontent.com/androidx/androidx/androidx-main/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens/MotionTokens.kt
- The repo tree was listed once through the GitHub API (`api.github.com/repos/material-components/material-web/git/trees/main?recursive=1`, saved as `_material-web-tree.json`) to find the token files.

m3.material.io was not fetched in this pass. It is JavaScript-only, and the brief asked for non-proxied first-party sources.

### MOT-132 values

| MOT-132 value | First-party evidence | Verdict |
|---|---|---|
| Standard `cubic-bezier(0.2, 0, 0, 1)` | [W1] "$easing-standard: cubic-bezier(0.2, 0, 0, 1);"; [W2] same; [W3] "STANDARD: 'cubic-bezier(0.2, 0, 0, 1)'"; [A1] "cubic-bezier: 0.2, 0, 0, 1"; [A2] "CubicBezierEasing(0.2f, 0.0f, 0.0f, 1.0f)" | **Confirmed** (web and Android) |
| Standard decelerate `cubic-bezier(0, 0, 0, 1)` | [W1] "$easing-standard-decelerate: cubic-bezier(0, 0, 0, 1);"; [W2], [W3], [A1], [A2] same values | **Confirmed** |
| Standard accelerate `cubic-bezier(0.3, 0, 1, 1)` | [W1] "$easing-standard-accelerate: cubic-bezier(0.3, 0, 1, 1);"; [W2], [W3] (".3,0,1,1"), [A1], [A2] same | **Confirmed** |
| Emphasized decelerate `cubic-bezier(0.05, 0.7, 0.1, 1)` | [W1] "$easing-emphasized-decelerate: cubic-bezier(0.05, 0.7, 0.1, 1);"; [W2], [W3], [A1], [A2] same | **Confirmed** |
| Emphasized accelerate `cubic-bezier(0.3, 0, 0.8, 0.15)` | [W1] "$easing-emphasized-accelerate: cubic-bezier(0.3, 0, 0.8, 0.15);"; [W2], [W3], [A1], [A2] same | **Confirmed** |
| "Emphasized on-screen motion is a two-segment path, not a single bezier" | [A1] "path: M 0,0 C 0.05, 0, 0.133333, 0.06, 0.166666, 0.4 C 0.208333, 0.82, 0.25, 1, 1, 1". On the web: [W1] "$easing-emphasized: $easing-standard;"; [W2] maps 'easing-emphasized' to cubic-bezier(0.2, 0, 0, 1); [A2] Compose's EasingEmphasizedCubicBezier is also "CubicBezierEasing(0.2f, 0.0f, 0.0f, 1.0f)". [W4] exposes the token to CSS as `--md-sys-motion-easing-emphasized`. material-web's components use a different stand-in: [W3] "EMPHASIZED: 'cubic-bezier(.3,0,0,1)'" with the note "`EASING.EMPHASIZED` is approximated with unknown accuracy." | **Confirmed for Android Views; refines for web.** The path is the spec value, but `md.sys.motion.easing.emphasized` as shipped to the web (and to Compose's cubic-bezier token) resolves to the standard curve, because one cubic-bezier cannot express two segments. Google's own web components meanwhile use cubic-bezier(.3,0,0,1). The canon's check ("each equals a token value") therefore cannot tell emphasized from standard on the web. |
| Role mapping "decelerate to enter, accelerate to exit, standard on screen" | [A1] standard set: "Easing used for utility focused animations that begin and end on screen."; emphasized set: "Easing used for common, M3-styled animations that begin and end on screen." Enter and exit rows follow the same pattern ("…that enter the screen", "…that exit the screen"). | **Enter and exit confirmed; "standard on screen" refines.** Google splits the curves into two sets. Emphasized is the set for common M3 transitions, and standard is for utility-focused ones. "Standard on screen" is right only for utility motion. The m3.material.io wording that emphasized is the recommended default for most transitions remains **unverified first-hand**: only Android's "common, M3-styled" label supports it. |
| (Not in MOT-132) linear and legacy tokens | [A1] "Material's curve system includes seven easing attributes"; the seventh is motionEasingLinearInterpolator, "Easing for simple, non-stylized motion." [W1] also ships legacy tokens: "$easing-legacy: cubic-bezier(0.4, 0, 0.2, 1);", legacy-accelerate (0.4, 0, 1, 1), legacy-decelerate (0, 0, 0.2, 1). | **Refines (detail).** MOT-132 lists six of seven easing tokens. The legacy set explains why [A1]'s transition tables still show cubic-bezier(0.4, 0.0, 0.2, 1) (the caveat recorded in wp1-batch-6). MOT-17's example exit curve cubic-bezier(0.4, 0, 1, 1) is M3's legacy accelerate token. |
| (Not in MOT-132) spring tokens | [W1] six spring tokens, e.g. "$spring-default-spatial-damping: 0.9;" and "$spring-default-spatial-stiffness: 700;". Full set (damping/stiffness): fast spatial 0.9/1400, fast effects 1/3800, default spatial 0.9/700, default effects 1/1600, slow spatial 0.9/300, slow effects 1/800. [A1] gives the same six values, with "Spring for small components like switches and buttons." (fast spatial), "Spring for animations that partially cover the screen like a bottom sheet or nav drawer." (default spatial) and "Spring for full screen animations." (slow spatial). [A1] says the damping value is the damping ratio. | **New** (see proposals below). Also a **scoped conflict with MOT-50**: MOT-50 defaults springs to zero bounce (damping ratio 1.0) and treats ratio 0.8 as a post-flick bounce. Every M3 spatial spring uses ratio 0.9, slightly underdamped, for all spatial motion; only the effects springs are critically damped. |

**Proposals from this section (own words):**
1. Refines MOT-132 (should stay consider/std): "When building for Material Design 3, use the emphasized easing set for common transitions and the standard set for small utility transitions; decelerate to enter, accelerate to exit." Values to add: the emphasized two-segment path for Android Views; on the web and in Compose's cubic-bezier token, `md.sys.motion.easing.emphasized` resolves to cubic-bezier(0.2, 0, 0, 1), and material-web's components use cubic-bezier(0.3, 0, 0, 1); linear token cubic-bezier(0, 0, 1, 1) for non-stylised motion; legacy (M2) tokens exist and should not be mistaken for M3 values.
2. New, next to MOT-132 (motion/duration-and-easing.md / consider / std): "When building for Material Design 3 with springs, use its six spring tokens: spatial springs (damping ratio 0.9) for position and size, effects springs (ratio 1) for colour and opacity; fast for small components, default for partial-screen surfaces, slow for full-screen transitions."
3. Conflict note for MOT-50 (add to unless): Material 3 products use M3's spatial springs, which settle with slight overshoot (ratio 0.9), in place of the zero-bounce default. Record it in disagreements.md beside the existing MOT-17/MOT-132 exit-curve entry.

**Aside, MOT-131 (durations).** The 16 duration steps are confirmed exactly by [W1], [W2], [A1] and [A2] ("$duration-short1: 50ms;" through "$duration-extra-long4: 1000ms;"). The value "Material's fade: 150ms in, 75ms out" is **not an M3 token value**. It is the MaterialFade default in [A1]'s transition tables, which label 150ms as motionDurationShort2 and 75ms as motionDurationShort1, whereas the same document's token table sets those tokens to 100ms and 50ms. Mark it as a library default (M2-era) or drop it.

### M3 as the web default

- **What the canon says.** No rule claims M3 is a web default. MOT-131 and MOT-132 open with "When building for Material Design 3". COL-90 ("On Material"), TYP-93 ("On Android") and COL-73 ("On native platforms") are scoped the same way. The canon's own web defaults are MOT-15 to MOT-18 (practitioner curves). disagreements.md says "Follow Material inside Material products." The only general claims are about Material's place among standards (e.g. A11-49's 48dp, TYP-14's 11sp), and those are stated as platform values.
- **What Google's first-party web sources say.** Google's M3 web component library is in maintenance: [W5] README "MWC is in maintenance mode pending new maintainers", and the roadmap says "There is no current work planned for new features or components." The README sends Angular users elsewhere ("Using Angular? We recommend using" Angular Material). On the web, the emphasized token collapses to the standard curve (table above).
- **Verdict.** The canon's scoping is **consistent with first-party evidence; no change.** No first-party source found here positions M3 as the default for web interfaces. Any claim that it is would be **unverified**.

## 4. Summary counts

**Topics.** 158 enumerated. 27 cited in evidence.md, 131 uncited. Of the uncited, 72 were read (68 in Foundations, Patterns, Components and Inputs, plus 4 from Getting started and Technologies) and 59 were skipped with reasons (section 1). No fetch failed.

**Findings (HIG, 439 rows):**

| Section | Topics read | covered | refines | new | conflicts | Rows |
|---|---|---|---|---|---|---|
| Foundations | 6 | 22 | 11 | 16 | 0 | 49 |
| Patterns | 16 | 47 | 21 | 28 | 3 | 99 |
| Components | 43 | 92 | 48 | 96 | 2 | 238 |
| Inputs | 3 | 10 | 5 | 10 | 0 | 25 |
| Getting started | 1 | 2 | 0 | 0 | 0 | 2 |
| Technologies | 3 | 12 | 5 | 9 | 0 | 26 |
| **Total** | **72** | **185** | **90** | **159** | **5** | **439** |

Per topic:

| Topic | cov | ref | new | con |
|---|---|---|---|---|
| app-icons | 3 | 3 | 4 | 0 |
| branding | 3 | 1 | 1 | 0 |
| images | 2 | 2 | 1 | 0 |
| inclusion | 4 | 1 | 5 | 0 |
| privacy | 3 | 3 | 2 | 0 |
| sf-symbols | 7 | 1 | 3 | 0 |
| charting-data | 3 | 3 | 1 | 0 |
| collaboration-and-sharing | 0 | 0 | 2 | 0 |
| entering-data | 7 | 0 | 0 | 2 |
| feedback | 5 | 1 | 0 | 0 |
| file-management | 3 | 1 | 2 | 0 |
| going-full-screen | 0 | 2 | 5 | 0 |
| loading | 2 | 0 | 2 | 0 |
| managing-accounts | 5 | 4 | 3 | 0 |
| modality | 4 | 2 | 1 | 0 |
| multitasking | 0 | 2 | 1 | 0 |
| onboarding | 6 | 2 | 1 | 0 |
| playing-video | 1 | 3 | 2 | 0 |
| printing | 2 | 0 | 3 | 1 |
| ratings-and-reviews | 0 | 0 | 3 | 0 |
| searching | 4 | 1 | 0 | 0 |
| settings | 5 | 0 | 2 | 0 |
| charts | 8 | 6 | 2 | 0 |
| image-views | 3 | 0 | 1 | 0 |
| text-views | 3 | 0 | 0 | 0 |
| web-views | 0 | 0 | 2 | 0 |
| boxes | 2 | 0 | 1 | 0 |
| collections | 3 | 1 | 1 | 0 |
| column-views | 0 | 0 | 2 | 0 |
| disclosure-controls | 3 | 0 | 2 | 0 |
| labels | 2 | 1 | 0 | 0 |
| lists-and-tables | 3 | 2 | 6 | 0 |
| outline-views | 1 | 1 | 6 | 0 |
| split-views | 3 | 1 | 2 | 0 |
| tab-views | 0 | 1 | 3 | 0 |
| activity-views | 1 | 1 | 2 | 0 |
| context-menus | 3 | 2 | 5 | 1 |
| edit-menus | 3 | 0 | 1 | 0 |
| pop-up-buttons | 2 | 0 | 1 | 0 |
| pull-down-buttons | 4 | 0 | 1 | 0 |
| the-menu-bar | 4 | 0 | 5 | 0 |
| toolbars | 5 | 3 | 6 | 0 |
| path-controls | 0 | 1 | 0 | 0 |
| search-fields | 4 | 2 | 4 | 0 |
| sidebars | 4 | 2 | 2 | 0 |
| token-fields | 0 | 1 | 1 | 0 |
| action-sheets | 2 | 3 | 1 | 0 |
| page-controls | 0 | 0 | 5 | 0 |
| panels | 1 | 1 | 3 | 0 |
| popovers | 2 | 5 | 4 | 0 |
| scroll-views | 4 | 0 | 4 | 0 |
| windows | 1 | 1 | 2 | 0 |
| color-wells | 1 | 0 | 0 | 0 |
| combo-boxes | 1 | 0 | 2 | 0 |
| image-wells | 0 | 0 | 2 | 0 |
| pickers | 3 | 1 | 0 | 0 |
| segmented-controls | 3 | 3 | 0 | 0 |
| sliders | 1 | 0 | 4 | 0 |
| steppers | 0 | 1 | 1 | 0 |
| toggles | 3 | 1 | 3 | 0 |
| virtual-keyboards | 3 | 0 | 0 | 1 |
| gauges | 0 | 0 | 4 | 0 |
| progress-indicators | 5 | 5 | 3 | 0 |
| rating-indicators | 1 | 1 | 1 | 0 |
| status-bars | 0 | 1 | 1 | 0 |
| apple-pencil-and-scribble | 1 | 0 | 4 | 0 |
| focus-and-selection | 5 | 1 | 1 | 0 |
| pointing-devices | 4 | 4 | 5 | 0 |
| design-principles | 2 | 0 | 0 | 0 |
| generative-ai | 6 | 2 | 2 | 0 |
| machine-learning | 2 | 1 | 7 | 0 |
| voiceover | 4 | 2 | 0 | 0 |

Of the 254 rows that need a proposal (refines, new, conflicts), 12 reuse a proposal already written under another topic, which leaves 242 distinct proposals. A few overlap across topics: passkeys appear under privacy and managing-accounts, and the one-popover and one-modal rules sit under popovers and modality.

**Most important HIG items:**
- **Conflicts (5):**
  - context-menus says to hide unavailable items in a context menu, and printing says to remove an unavailable Print from iOS action sheets. INT-91 says to keep unavailable items shown disabled. Proposal: an unless clause for context menus and action sheets; main menus keep items dimmed, which Apple's menu-bar page agrees with.
  - virtual-keyboards says custom keyboards play the system key click. INT-72 bans sound on typing. Proposal: an unless clause.
  - entering-data keeps Continue or Next unavailable until required data is entered, against INT-41. This is already in disagreements.md; the proposal writes the native exception into INT-41's unless field.
  - entering-data offers an in-field prompt as an alternative to a label, against INT-35 and A11-19. Record only; the web rule stands.
- **Refines worth acting on first:**
  - pointing-devices gives 12pt (bezelled) and 24pt (bezel-less) as **hit-region padding around each element**. LAY-12 and INT-16 state the same numbers as the gap between controls, and docs/verification/layout.md calls them "house values". They are Apple's, but they mean something different.
  - segmented-controls allows about five segments on iPhone and five to seven on wide layouts; UXF-26 says 2 to 4.
  - focus-and-selection gives lists and collections a full-row focus highlight instead of a ring (A11-31).
  - context-menus says keyboard shortcuts belong in main menus, not context menus (INT-114).
  - privacy says a pre-permission screen has no close or cancel button and shows no image of the system prompt (UXF-99), and the purpose string is one sentence in sentence case (WRI-21).
  - progress-indicators adds even pacing and a switch from indeterminate to determinate (INT-100, PRF-10).
  - managing-accounts adds deletion-flow detail (UXF-98).
- **New, highest value:**
  - Rating prompts, which the canon has nothing on: only after engagement, never at first launch, one to two weeks apart; Apple's system prompt shows at most three times per app in 365 days.
  - In-page tabs: six or fewer, never a dropdown, and controls scoped to their tab.
  - Popovers: never for warnings, never cascaded, shown as a sheet at compact widths.
  - Data tables: resizable columns, a tree table with the hierarchy in the first column only, and remembered expansion.
  - Full screen: entered and left only on the person's command, with chrome that comes back.
  - Passkeys and platform sign-in.
  - Cursor shape matched to the action.
  - Chart accessibility labels with real values, and the plot area as the target.
  - Gender-neutral copy, and no disability metaphors.
  - Toolbar titles under 15 characters.
  - AI features from generative-ai and machine-learning: an optional output-feedback control, confidence as plain categories, factual "why suggested" reasons, low-confidence proactive suggestions withheld, and feedback options labelled by consequence. The canon's UXF-104 to UXF-106 (basis practice) are confirmed by this std source and could cite it.

**Material 3 (section 3):**
- Five MOT-132 cubic-bezier values were **confirmed** first-hand on the web (material-web tokens) and on Android (MDC-Android and Compose tokens).
- The emphasized two-segment path was **confirmed for Android Views**. On the web, `md.sys.motion.easing.emphasized` resolves to cubic-bezier(0.2, 0, 0, 1), and material-web's components use cubic-bezier(.3,0,0,1), "approximated with unknown accuracy". This **refines** MOT-132.
- Role mapping **refines** MOT-132: emphasized is for common M3 transitions and standard for utility ones.
- Linear and legacy tokens: **refines (detail)**.
- Six spring tokens: **new**, with a **scoped conflict** with MOT-50's zero-bounce default.
- MOT-131's fade value (150ms in, 75ms out) is a library default, not an M3 token.
- "M3 as the web default": the canon makes no such claim, and first-party sources support keeping it scoped (material-web is in maintenance mode). **No change.**
- **Unverified:** the m3.material.io statement that emphasized is the recommended default for most transitions. Only Android's "common, M3-styled" label supports it first-hand.
