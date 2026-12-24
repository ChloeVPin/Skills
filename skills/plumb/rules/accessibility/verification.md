# Accessibility: Verification
Automated tools catch a minority of problems, so every flow also needs a manual pass.

- **A11-68** `should` `consensus` Review each flow twice: keyboard only, then with a screen reader checking every control's name, role and state.
  values: VoiceOver on macOS and iOS, NVDA on Windows, TalkBack on Android. Cover interactive states such as open menus, errors and loading, as well as static screens. Pairings by share in WebAIM survey 11: JAWS with Chrome 31.2%, NVDA with Chrome 17.3%, JAWS with Edge 17.0%, NVDA with Firefox 9.1%, VoiceOver with Safari 4.3%. Cover one Windows pairing, VoiceOver with Safari on macOS and iOS, and TalkBack with Chrome. Test NVDA in browse and focus modes. On Android inspect the Compose semantics tree.
  why: No static scan can fully judge focus and announcements.
  check: Record, per flow, any control that cannot be reached, lacks a name or announces the wrong state. Walk the running page with real Tab presses, forward then backward, and log every stop; never judge focus order from markup.
- **A11-69** `should` `research` Run automated accessibility checks on every page and state in CI, and treat a clean result as partial.
  values: axe, Lighthouse or WAVE.
  why: In a UK government test on a page with 143 known barriers, the best scanner found about 40 percent and the worst 17 percent.
  check: CI fails on new violations; the manual review still runs before release.
- **A11-70** `should` `consensus` Test key flows at 200% and 400% zoom, in forced colours, with reduced motion and with a larger default font.
  values: DevTools rendering emulation covers forced-colors, prefers-reduced-motion and prefers-contrast. Set the browser default font size to 32px to find text sized in px, which does not grow.
  why: Each user setting exposes a different class of failure that default conditions hide.
  check: Keep a checklist per flow with one pass or fail entry per setting.
- **A11-71** `should` `practice` Log each issue with its location, WCAG criterion, severity, user impact and a concrete fix.
  values: Severity: critical blocks access; major causes significant difficulty; minor has a workaround; enhancement goes beyond conformance. Contrast findings state measured and required ratios. Code review tiers: critical covers missing alt, unnamed icon buttons, unlabelled fields, click handlers on div or span and anchors without href; serious covers removed focus outlines, colour-only status and targets under 24px; moderate covers skipped heading levels and positive tabindex.
  why: A finding without a criterion and a remedy is hard to prioritise and easy to dismiss.
  check: Every ticket carries a severity, and a criterion number unless it goes beyond conformance; work is ordered by severity.
- **A11-83** `should` `std` Audit against WCAG 2.2: drop 4.1.1 Parsing and cover the nine criteria it added.
  values: Added: 2.4.11 (AA), 2.4.12 (AAA), 2.4.13 (AAA), 2.5.7 (AA), 2.5.8 (AA), 3.2.6 (A), 3.3.7 (A), 3.3.8 (AA), 3.3.9 (AAA). Removed: 4.1.1.
  why: Checklists written for 2.1 miss the new target size, focus, dragging and authentication criteria.
  check: The audit template lists each of the nine criteria and has no 4.1.1 row.
- **A11-95** `should` `practice` Count the actions an assistive technology user needs for each core task and compare with the pointer path.
  values: Five swipes where a sighted user needs one is a defect. Close the gap with headings, landmarks, custom actions and skip links.
  why: A flow can pass every criterion and still cost a screen reader user five times the effort.
  check: Record step counts per task for pointer, keyboard and screen reader.
- **A11-96** `consider` `opinion` Fix audit findings in a fixed order, starting with accessible names and keyboard access.
  values: Order: names, keyboard access, focus and dialogs, semantics, forms and errors, announcements, contrast and states, media and motion.
  why: Names and keyboard access block whole flows, while later items degrade them.
  check: Order the audit findings by the stated sequence (names, keyboard access, focus and dialogs, semantics, forms and errors, announcements, contrast and states, media and motion). Any finding that blocks a core flow outright is marked as the exception and scheduled first; the rest keep the order.
  unless: A finding blocks a core flow outright; fix that first.
