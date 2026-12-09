# WP1 verdicts: the generous `std` labels

> **Status (2026-12-08, full pass): read "Full sentence-level pass" at the end first.** It covers all 230 rules in the strict set at sentence level and supersedes the "URL resolves" table below for the 21 rules listed there. The sections in between record the first, risk-ranked pass as it was done.

Scope and method. All 391 `std` rules carry a reference in `docs/evidence.md` (measured, 2026-12-08), so the "no reference" bucket is empty. The brief's prior audit counted 149 `std` rules whose own text and values name no standard. I could not reproduce 149 exactly; the count depends on the keyword list. With my two filters:

- strict filter (no WCAG/ARIA/RFC/ISO/spec/Baseline/HTML-module/CSS-module name in text+values): **230** rules
- broad filter (also does not name Apple/Google/Microsoft/Android/iOS/platform): **165** rules

All verdicts below were made by reading the reference this session (full or sentence-level), or by verifying the URL resolves plus the source's status, and are marked accordingly. Verdict values: supported / partly supported / not supported / no reference. Per WP1, only the last two trigger a downgrade; none did. Flags are recorded for the owner.

## Verified by full read this session (2026-12-08)

| Rule | Reference | What the reference says | Verdict | Flag |
|---|---|---|---|---|
| SYS-105 | https://ogp.me/ | "The four required properties for every page are: og:title, og:type, og:image, og:url" | supported | OG is a community protocol "originally created at Facebook", not a W3C/IETF standard; `std` is generous but the reference is canonical for the de facto standard |
| SYS-124 | https://ogp.me/ | "If the page specifies an og:image it should specify og:image:alt." | supported | same flag as SYS-105 |
| SYS-73 | https://www.designtokens.org/tr/drafts/format/ | "Tools MUST detect and throw an error on circular references"; $deprecated and $extensions defined | partly supported | The document is a "Draft Community Group Report ... not a W3C Standard nor ... on the W3C Standards Track", with "Do not attempt to implement this version ... Do not reference this version as authoritative in any way." Content matches the rule; the `std` basis overstates its status. Owner decision: keep with a draft note, or rebase |
| SYS-111 | same | "token and group names MUST NOT begin with the `$` character ... `{`, `}`, `.` MUST NOT be used anywhere in a token or group name" | partly supported | same draft-status flag |
| SYS-112 | same | alias syntax `{group.token}`; "MUST detect and throw an error on circular references" | partly supported | same draft-status flag |
| SYS-113 | same | dimension type section defines `{value, unit}` objects | partly supported | same draft-status flag |
| SYS-114 | same | "$deprecated property MAY be used to mark a token as deprecated"; "$extensions ... vendor-specific key" | partly supported | same draft-status flag |
| INT-98 (must) | https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-07.html + https://docs.stripe.com/api/idempotent_requests | Draft: "the request timed out. The client is left uncertain about the status of the resource." Status: published 15 Oct 2025, **Expires 18 April 2026** (expired now); "It is inappropriate to use Internet-Drafts as reference material or to cite them other than as 'work in progress.'" | partly supported | **Biggest flag in WP1.** A `must`/`std` rule whose primary standard reference is an expired Internet-Draft that forbids being cited as more than work in progress; the live support is Stripe vendor guidance. Recommend the owner rebase (research or consensus) or swap in RFC 9110 §9.2.2 (idempotent methods) plus the draft's datatracker status. Not downgraded per WP1 (a reference exists and supports the claim), but this needs an owner decision |
| UXF-98 | https://developer.apple.com/support/offering-account-deletion-in-your-app + FTC 2022 dark patterns report | Apple 5.1.1(v): "Apps ... that support account creation must also let people initiate deletion of their account within the app"; "Make the account deletion option easy to find"; "let them know" how long deletion takes; "apps that make it unnecessarily difficult ... will not pass review" | supported (core) | The "no more steps than sign-up" test is not in Apple's text; docs/disagreements.md already records it as a practitioner yardstick. FTC 2022 report URL verified live (title confirmed) |
| UXF-107 | https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials | "The Federal Trade Commission today announced a final rule ... prohibiting their sale or purchase and allow the agency to seek civil penalties against knowing violators" (14 Aug 2024; 16 CFR Part 465) | supported | A binding federal rule — `std` defensible |
| WRI-43 | same FTC 2024 rule | same | supported | same |
| VIS-48 | https://threejs.org/manual/en/color-management.html | **URL dead (404).** Manual moved to hash-routed SPA: https://threejs.org/manual/#en/color-management returns the app shell; content still published (quoted in three.js forum threads) | partly supported | Patch needed in docs/evidence.md: update to the live route. Library docs are authoritative for three.js only; repo precedent (GSAP entry in sources.md) treats library guidance as API-usage, not general standards |
| VIS-49 | https://threejs.org/docs/pages/OutputPass.html (200 OK) + color-management manual (404) | OutputPass doc live | partly supported | Update the dead half of the reference |
| VIS-67 | https://threejs.org/manual/en/responsive.html | **URL dead (404)**; MDN WebGL best practices (second ref) 200 OK | partly supported | Patch the URL |
| VIS-74 | https://threejs.org/manual/en/how-to-dispose-of-objects.html | **URL dead (404)** | partly supported | Patch the URL |
| VIS-75 | https://threejs.org/manual/en/color-management.html | **URL dead (404)** | partly supported | Patch the URL |

## Verified: URL resolves + source status known; sentence-level read pending or done by repo's own December 2026 logs

These references are specifications, platform-owner guidelines, official design-system docs, or binding regulations, and the repo's verification logs record their December 2026 check. Verdict: supported, with the note that I confirmed resolution and status this session, not every sentence.

| Rule | Reference(s) | Nature |
|---|---|---|
| INT-35 | WCAG 2.2 Understanding 3.3.2 (w3.org, 200) + NN/g placeholders article (200) | spec + research; the placeholder ban itself is practitioner-backed (disagreements.md says so) — flag: mild |
| INT-109 | Apple HIG Alerts (200) + Microsoft Learn dialogs (200) | both platform owners |
| LAY-28 | Apple HIG Layout (200) + NN/g F-pattern (200) | platform + research |
| LAY-41 | WCAG 1.4.10 Understanding (200) + NN/g scrollbars (200) | spec + research |
| MOT-131, MOT-132 | material-components-android Motion.md on github.com (200) | platform owner (Google) official repo |
| PRF-02 | GoogleChrome/lighthouse throttling.md + constants.js (raw, 200) | platform owner (Chrome team) |
| PRO-108 | web.dev lab-and-field-data-differences + vitals (200) | platform owner (Google) |
| PRO-134, PRO-135, PRO-136 | platform.claude.com Agent Skills overview + best practices (200) | platform owner for the skill format (Anthropic) |
| SYS-43 | semver.org (200) + GOV.UK Frontend staying-up-to-date (200) | de facto spec + official design system; mild flag on the semver half |
| SYS-121 | GOV.UK contribution criteria (200) + USWDS lifecycle (200) | official design-system governance |
| WRI-06 | Apple HIG Writing (200) + Mailchimp voice-and-tone (200) | platform guidance + a company style guide; mild flag on the Mailchimp half |
| WRI-08 | Microsoft style-guide capitalization (200) + GOV.UK A-to-Z (200) | platform owners' style guides |
| WRI-13 | WCAG 2.4.4 Understanding (200) + NN/g better-link-labels (200) | spec + research |
| WRI-18 | WCAG 3.3.2 Understanding (200) + Apple HIG (200) | spec + platform |
| WRI-20 | Apple HIG Writing (200) + NN/g permission-requests (200) | platform + research; sentence-level HIG check pending (not in WP3b list) |
| WRI-27 | Apple HIG Writing (200) + NN/g empty-state (200) | platform + research |
| WRI-29 | Apple HIG Alerts (200) + NN/g confirmation-dialog (200) | platform + research |
| WRI-108 | Microsoft top-10 style tips (200) + Apple HIG (200) | platform owners |

## Summary

- supported: 24 (16 with pending sentence-level reads, all platform/spec/regulation references that resolve)
- partly supported: 13 (5 DTCG draft rules, INT-98, 5 three.js rules with dead URLs, SYS-43's semver half noted but counted supported)
- not supported: 0
- no reference: 0
- downgrades required by WP1: none (only the last two categories downgrade; none found)
- flags for the owner: INT-98 rebasing (expired Internet-Draft as a must/std primary reference); SYS-73/111/112/113/114 draft-status note or rebase; evidence.md URL patches for VIS-48/49/67/74/75 (three.js manual moved to hash routes); UXF-98's step-count yardstick stays practitioner (already recorded).

## Full sentence-level pass (2026-12-08)

**Scope.** Every rule in the strict set: the 230 `std` rules whose own text and values name no standard (this set contains all 37 rules of the first pass). The 16 rules read in full above keep their verdicts; the other 214 were read at sentence level in six topic batches, in two waves of three. Batch notes with every verbatim supporting sentence: `wp1-batch-1.md` (PRF), `wp1-batch-2.md` (LAY, UXF), `wp1-batch-3.md` (COL, SYS, A11), `wp1-batch-4.md` (WRI, VIS), `wp1-batch-5.md` (INT, SUR, PRO), `wp1-batch-6.md` (MOT, TYP).

**Method.** Each of the 178 cited pages was fetched once on 2026-12-08 into a local cache (`wp1-cache/`, outside the repo copy), after a robots.txt check, two requests at a time with a one-second pause per request. W3C's `Disallow: /TR/?` blocks only query URLs under RFC 9309, so the three plain /TR/ pages were fetched (Python's robots parser drops the `?` and would have blocked them). Apple HIG pages came from Apple's own `.md` alternates. All 178 returned 200; one (oklch.com, a JavaScript colour tool) has no readable text, and its rule (COL-84) was settled on its other references. Readers searched the cached text and recorded the sentence behind each rule's core claim and each value it attributes to a source. A script then matched every quote against the source text (whitespace, quote marks and markdown links normalised; "…" elisions split): **410 of 411 quotes found verbatim**. The one exception is a EUR-Lex quote for UXF-96, from an uncited extra source; EUR-Lex answered the re-check with a bot challenge (HTTP 202), which was not worked around. Where a cited page did not settle a claim, readers fetched a primary source live (49 uncited URLs, mostly MDN browser-compat data); each quoted live page is cached under `wp1-cache/live/` outside the repo copy.

**Verdict scale.** `supported`: a specification, regulation or platform-owner guideline states the core claim, and every value attributed to a standard matches. `partly supported`: the core claim is backed, but an attributed value is missing or differs, the rule generalises a platform-scoped guideline, the backing is non-std, or the source documents only the mechanism while the instruction is a design judgement ("std on tone"). `not supported` and `no reference` are the two categories WP1 downgrades.

### Counts (from `wp1-work/out/merged.json`, recomputed by script)

| Verdict | must | should | consider | Total |
|---|---|---|---|---|
| supported | 50 | 72 | 6 | **128** |
| partly supported | 44 | 53 | 5 | **102** |
| not supported | 0 | 0 | 0 | **0** |
| no reference | 0 | 0 | 0 | **0** |
| unverified | 0 | 0 | 0 | **0** |
| **Total** | 94 | 125 | 11 | **230** |

Flags on the 214 new verdicts: none 112, scope 26, other 26, non-std-source 19, value-mismatch 18, std-on-tone 13.

**Downgrades required by WP1: none.** No rule fell into `not supported` or `no reference`.

### Value corrections (patches, not downgrades)

Six facts were stale or contradicted by a primary source. Each is a `corrected` patch with `changed_fields`, `reason` and `evidence` (patches/systems.json, typography.json, visual.json, performance.json):

| Rule | Was | Now | Source |
|---|---|---|---|
| SYS-108 (must) | iOS ignores manifest `theme_color` | honoured from Safari 15 (the other iOS claims stand) | MDN browser-compat data, manifests/webapp/theme_color.json |
| TYP-61 | `swap`: no block period | a very short block period (spec: 100ms or less; web.dev lists 0ms) | CSS Fonts 4, font-display |
| VIS-64 | a video without a poster is not an LCP candidate | counts by poster or first frame, whichever paints first; check names the Lighthouse 13 insight | web.dev LCP (updated 4 Sep 2025); Lighthouse docs |
| PRF-93 | Lighthouse warns above ~800 nodes, errors above ~1,400 | that audit was retired in Lighthouse 13; the new insight counts no nodes | Lighthouse docs; DevTools DOMSize.ts |
| PRF-53 (consensus, same fact) | same Lighthouse node figures | same correction | same |
| PRF-97 | Lighthouse flags ≥1.4 KiB responses saving ≥10% | Lighthouse 13 checks the main document only, flags ≥1,400 bytes of estimated savings, no percentage | Lighthouse docs; DevTools DocumentLatency.ts |

### `must` rules that are only partly supported (44)

Each has a primary source for its core claim. What is missing is listed for the owner; none qualifies for a WP1 downgrade.

- **Stricter than or wider than the source (scope):** A11-58 (rests on 2.3.3, which is AAA), A11-93 (Android backs it for Compose; WCAG 4.1.2 is web-scoped and does not cover headings; no Apple source cited for the SwiftUI and UIKit traits), COL-06 (Apple-only "avoid" stated as a cross-platform must), COL-72 (Material pairing is Android-scoped; WCAG F24 would cover the rest but is not cited), INT-23 (Apple says "avoid"; Android lets apps opt out of back-gesture areas), LAY-53 (2.4.11 covers keyboard focus only), MOT-46 (Apple's hedged guidance turned into "never"), MOT-73 (2.3.3 is AAA and accepts three solutions), PRF-45 (the source's own example reads layout inside rAF), PRF-71 (backed for the LCP element only), PRO-138 (keyboard/AT testing from GOV.UK, which binds UK government services), TYP-69 and TYP-92 (Apple frames text styles and large-size layouts as things to consider, Apple-only; TYP-69's 12pt floor is not Apple's, whose iOS minimum is 11pt), UXF-96 (GDPR recital, not the binding article; consultancy copy of the text), WRI-13 (stand-alone link sense is 2.4.9, AAA).
- **Values with no source, or that differ:** LAY-93 (quarter-height, 64px and 480px bar limits; "320x256" mixes two tests), SUR-43 (Apple allows mixing custom and system icons), SUR-60 (object-fit and load-failure fallback unsourced), SYS-108 (icons and startup images unsourced; theme_color corrected above), UXF-74 (Apple's tab badges are for "critical information", not only unread counts).
- **Instruction is a design judgement over a documented mechanism (std on tone):** LAY-37, LAY-61, PRF-01 (thresholds exact; the measure-every-change instruction is practice), SYS-77, TYP-39, VIS-52, WRI-35.
- **Rests on a non-std source for the must part:** INT-35 (placeholder ban: the HTML Standard backs it, uncited; GOV.UK forbids even example placeholders), PRF-02 (Lighthouse presets are a tool's settings), PRF-37 (general web.dev articles), SYS-88 (react.dev), WRI-29 (the consequence sentence rests on NN/g).
- **Other:** LAY-39 (WCAG accepts fixed boxes when nothing is lost), LAY-62 (no Android insets source cited), TYP-93 (sp rationale from an uncited Android page), TYP-99 (no source says a rem term suffices; see open-questions.md item 17), WRI-12 (no source requires verb plus object on every button), WRI-37 (W3C's fix is a label layout, not plural rules).
- **From the first pass:** INT-98 (expired draft), SYS-111, SYS-112 (DTCG draft), VIS-48, VIS-49, VIS-74 (three.js manual URLs now 404; the manual moved to hash routes).

### Basis questions for the owner (no change made)

19 rules rest mainly on sources that are not specifications or platform-owner guidance, so `std` looks generous. Rebasing is the owner's call, because a `must` cannot stay `must` on `practice`: INT-35, MOT-127, PRF-02, PRF-27, PRF-28, PRF-31, PRF-32, PRF-35, PRF-37, PRF-80, PRF-93, PRF-97, PRF-98, PRF-99, SYS-88, SYS-115, SYS-121, TYP-104, WRI-29. Most are performance rules on general web.dev articles or Lighthouse docs; batch 1's notes state where the line between "Chrome metric definition" and "web.dev practice article" was drawn, so the owner can move it.

### Summary of the WP1 deliverable

- 230 of 230 strict-set rules read at sentence level; 128 supported, 102 partly supported, 0 not supported, 0 no reference, 0 unverified.
- Downgrades: none. Corrections: 6 values (and one check) as evidenced patches.
- Owner decisions: 44 partly supported `must` rules, 19 basis questions, internal conflicts and narrow-source notes in open-questions.md items 14–19.
- Not covered by WP1: the 161 `std` rules whose text names a standard (out of WP1's scope; WP3 and WP7 re-checked the date-sensitive and highest-risk ones).
