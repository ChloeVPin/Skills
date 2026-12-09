# Verification log: layout

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 112 rules. Verdicts live in notes/wp1-verdicts.md, notes/wp3a-web-standards.md and notes/self-verification.md.

## (a) Corrections

None.

## Confirmed as stated (fetched 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| LAY-28 | important content at top and leading edge | Apple HIG Layout + NN/g F-shaped pattern (both 200 OK) |
| LAY-41 | no horizontal page scroll; WCAG 1.4.10 exemption for two-dimensional content | WCAG 2.2 1.4.10 Understanding + Note 2 (fetched) |
| LAY-43 | CSS anchor positioning Baseline Newly available January 2026 with Firefox 147 | MDN anchor-name banner "Baseline 2026"; BCD Chrome 125 / Firefox 147 / Safari 26 (Firefox 147 exact; month unverified) |
| LAY-93 | 320 CSS px reflow = 400% zoom at 1280px start | WCAG 2.2 1.4.10 Note 1 (fetched verbatim) |
| LAY-17 | Material 3 / Android fix no column count (disagreements note) | Android "Use window size classes": breakpoints only, no column counts; "fix no column count" is the docs' silence, as the canon's note implies |
| LAY-20 | 55-75 characters per line | GOV.UK Layout: "This would usually mean no more than 75 characters per line." (a "usually" tied to the two-thirds layout) |
| LAY-22 | right-align columns of numbers | GOV.UK Table: "When comparing columns of numbers, align the numbers to the right in table cells." |
| LAY-96 | Android navigation bar 3 to 5 destinations; iOS avoids a More tab | Android "Layouts and navigation patterns" (the cited reference): "The navigation bar can hold three to five navigation destinations across the same hierarchy level."; Apple HIG Tab bars: the trailing tab "becomes a More tab ... so limit scenarios in your app where this can happen"; "aim for a default list of five or fewer" (customisable tab bars) |
| LAY-104 | window size classes at 600 / 840 / 1200 / 1600dp | Android "Use window size classes" breakpoint table (fetched); the cited URL is live, and the older .../window-size-classes path redirects to it |

## (b) Could not verify

- LAY-97 (foldables continuity): rests on the December 2026 Android guidance check; not re-fetched.

## (c) Changes made

- WP2: 2 layout rules received their missing `check:` lines (patches/layout.json): LAY-78, LAY-96. No tier, basis, text or value changes.

## WP1 full pass (2026-12-08)

28 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 17, partly supported 11, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: LAY-37, LAY-39, LAY-53, LAY-61, LAY-62, LAY-93. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Quotes and per-rule notes: notes/wp1-batch-2.md.

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/layout.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 5 rules refined, 13 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **LAY-34** (should/research; P142, P165; Apple HIG): changed values, check.
- **LAY-58** (must/consensus; P171; Apple HIG): changed values. `must` rule; delegated review: accept.
- **LAY-86** (consider/std; P106; Apple HIG): changed basis, values, why, check.
- **LAY-95** (should/practice; P136; Apple HIG): changed values, check.
- **LAY-60** (should/consensus; Q128; Hallmark): changed values, check.

Added:

- **LAY-113** (should/std; P009; Apple HIG): On Apple platforms, show your logo only where it gives essential context, and spend the space on information and controls instead..
- **LAY-114** (consider/std; P091; Apple HIG): In a column browser, keep the hierarchy's root level in the first column, and show details when the selected item has no children..
- **LAY-115** (should/std; P173; Apple HIG): Scroll automatically only to bring a new selection, search match or insertion point into view, and only as far as needed..
- **LAY-116** (should/practice; P345; fluid-functionalism): Anchor a dialog that filters a list by its top edge, so its search field stays still as results shrink or grow..
- **LAY-117** (consider/std; P100; Apple HIG): Let people resize the columns of data tables and column browsers, within a minimum width per column..
- **LAY-118** (consider/std; P175; Apple HIG): On iOS and iPadOS, when a paged scroll view shows a page control, hide its scroll indicator on that axis..
- **LAY-119** (should/std; P042; Apple HIG): When hiding toolbars and navigation so content can fill the screen, bring them back on a familiar gesture, and keep essential controls visible..
- **LAY-120** (should/std; P044; Apple HIG): Enter and leave full screen only when people ask, and never exit it automatically when a video or game ends..
- **LAY-121** (should/std; P107; Apple HIG): When people can hide a pane, give two or more ways to restore it, such as a toolbar button and a keyboard shortcut..
- **LAY-122** (consider/std; P212; Apple HIG): On iOS and iPadOS, hide the status bar only temporarily, as for full-screen media, and let one simple gesture such as a tap restore it..
- **LAY-123** (consider/practice; P247; Meng To): At narrow widths, remove interior guides, rules and ornaments before making type smaller..
- **LAY-124** (should/practice; Q107; Meng To): When a header hides on scroll, bring it back on screen whenever focus moves inside it..
- **LAY-125** (should/practice; Q101; Meng To): Let the document scroll: never set overflow: hidden on html or body of a page with content or controls, except while a modal is open..
