# Typography: Scripts and platforms
Latin defaults and fixed sizes break in other scripts and under user text settings.

- **TYP-66** `should` `practice` Pick fonts with real glyph coverage for every target script, and never synthesize bold or italic for non-Latin text.
  values: Noto Sans or Serif JP, SC, Hebrew as coverage fallbacks Also Noto KR, TC, Thai and Arabic; Be Vietnam Pro for Vietnamese.
  why: Fallback glyphs break the type system, and faux styles distort letterforms and ligatures.
  check: Render a sample in each supported language; DevTools Rendered Fonts shows the intended family, never a last-resort font.
- **TYP-67** `should` `practice` Set size, line-height, tracking and measure separately for Arabic, Hebrew and CJK text.
  values: Arabic and Hebrew body 16px minimum Chinese: reading pages 16-18px; product UI 14-16px; dense tools 13-14px; body line-height 1.6-1.75; multi-line headings 1.2-1.35; no negative tracking on display text; one or two orphaned characters on a last line is a defect. Arabic or Hebrew beside uppercase Latin: about 2pt larger.
  why: Settings tuned for Latin make joined and square scripts hard to read.
  check: For each Arabic, Hebrew and CJK locale, read the computed type settings: Arabic and Hebrew body at 16px minimum; Chinese 16-18px on reading pages, 14-16px in product UI, 13-14px in dense tools; body line-height 1.6-1.75; multi-line headings 1.2-1.35; no negative tracking on display text. Check last lines for one or two orphaned characters.
- **TYP-68** `should` `std` Set lang and dir correctly and use text-align: start so each paragraph aligns to its own script.
  values: Paragraphs of three or more lines align by their own language; one and two-line blocks follow the interface direction.
  why: Hyphenation and alignment both depend on the declared language and direction.
  check: html has lang; right-to-left content has dir='rtl' or dir='auto'; grep text-align: left and replace with start.
- **TYP-69** `must` `std` On native platforms use system text styles and keep font scaling on.
  values: Apple body runs about 14pt to 53pt across settings; base 14-16pt; nothing critical under 12pt; SwiftUI .font(.body) and @ScaledMetric; UIKit preferredFont(forTextStyle:) iOS default ramp, size/leading in pt: Large Title 34/41, Title1 28/34, Title2 22/28, Title3 20/25, Headline 17/22 semibold, Body 17/22, Callout 16/21, Subhead 15/20, Footnote 13/18, Caption1 12/16, Caption2 11/13. Default and minimum by platform: iOS and iPadOS 17 and 11pt; macOS 13 and 10pt; tvOS 29 and 23pt; visionOS 17 and 12pt; watchOS 16 and 12pt.
  why: User text settings range widely, and fixed sizes break at the extremes.
  check: Set the largest accessibility text size; every screen stays readable and scrollable with no clipped text.
- **TYP-92** `must` `std` At large text sizes, stack inline items under the text, cut text columns, let labels wrap and scale meaningful icons.
  values: SwiftUI: ViewThatFits or a switch on dynamicTypeSize.isAccessibilitySize; web: test at 200% text zoom
  why: A layout that keeps its small-text arrangement at accessibility sizes truncates every label.
  check: At the largest accessibility size no label is truncated, no row scrolls sideways and icons grew with the text.
- **TYP-93** `must` `std` On Android, map all text to Material type roles in sp units.
  values: Five roles (Display, Headline, Title, Body, Label), each in large, medium and small; MaterialTheme.typography.bodyMedium M3 defaults, size/line height in sp: display 57/64, 45/52, 36/44; headline 32/40, 28/36, 24/32; title 22/28, 16/24, 14/20; body 16/24, 14/20, 12/16; label 14/20, 12/16, 11/16.
  why: sp follows the user font-size setting; dp and px text ignores it.
  check: grep fontSize values in dp or px; set the system font size to largest and confirm text grows.
- **TYP-94** `should` `practice` On Apple platforms, keep body, captions, labels and controls in the system face, and limit a brand typeface to headings and subheadings.
  values: Apple HIG Branding, for every Apple platform: a custom font may carry headlines and subheadings while system fonts set body copy and captions, which they are designed to keep legible at small sizes; the custom face stays legible at every size and supports Bold Text and Dynamic Type (TYP-105)
  why: System text styles carry Dynamic Type, optical sizes and tracking that a custom face on rows and buttons loses.
  check: List rows, buttons and form fields use system text styles; the brand face appears only on headings and subheadings.
- **TYP-95** `consider` `std` Use each Apple platform's own text ramp; macOS runs smaller and tvOS far larger than iOS.
  values: macOS size/leading: Large Title 26/32, Title1 22/26, Title2 17/22, Title3 15/20, Headline 13/16 bold, Body 13/16, Callout 12/15, Subheadline 11/14, Footnote 10/13. tvOS: Title1 76/96, Title2 57/66, Title3 48/56, Headline 38/46, Body 29/36, Caption1 25/32. macOS has no Dynamic Type. Mockups of SF Pro need size-specific tracking (17pt: -0.026em; 12pt: 0; 10pt: +0.012em). tvOS also defines Callout 31/38 and Caption2 23/30; macOS Caption1 and Caption2 are 10/13.
  why: Sizes copied from iOS look oversized on a Mac and unreadable from a sofa.
  check: Compare each platform mockup's text sizes against that platform's ramp (macOS runs smaller, tvOS far larger than iOS): flag iOS sizes copied to macOS or tvOS. Where SF Pro is mocked, check size-specific tracking (17pt: -0.026em; 12pt: 0; 10pt: +0.012em).
- **TYP-105** `must` `std` Make custom fonts on Apple platforms follow Dynamic Type and the Bold Text setting.
  values: UIFontMetrics(forTextStyle:).scaledFont(for:); SwiftUI .custom(_:size:relativeTo:). Use sizes above the platform minimum when the custom face is thin.
  why: System fonts respond to those settings automatically; a custom face that ignores them locks out people who need larger or heavier text.
  check: Turn on Larger Text and Bold Text; custom-font text grows and thickens with system text.
- **TYP-106** `should` `std` Keep the order and relative emphasis of content the same at every text size, enlarging important content first.
  values: Primary elements stay at the top; tab titles and transient values need not grow as much as body content.
  why: Apple HIG notes that people enlarging text want the content they care about readable, and lose track when primary elements move.
  check: Render at the default and the largest supported text size: primary elements stay at the top and keep their relative emphasis (size and weight order); tab titles and transient values may grow less. Flag any reordering or emphasis inversion at the larger size.
- **TYP-107** `should` `std` Avoid Ultralight, Thin and Light system font weights for interface text on Apple platforms.
  values: Prefer Regular, Medium, Semibold or Bold. With a thin custom font, go above the recommended sizes.
  why: Apple HIG says light weights are hard to see, especially at small sizes.
  check: List the weights and families used for interface text on Apple platforms: flag Ultralight, Thin and Light (and named thin custom faces) at interface sizes. Regular, Medium, Semibold or Bold pass; a thin custom face is allowed only above the recommended sizes.
