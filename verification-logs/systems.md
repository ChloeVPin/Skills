# Verification log: systems

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 124 rules. Verbatim sentences live in notes/wp1-verdicts.md and notes/self-verification.md.

## (a) Corrections

- **SYS-108** values: "iOS ignores … theme_color" → theme_color honoured from Safari 15 (MDN browser-compat data). Patch with evidence in patches/systems.json; full quote in evidence-additions.md E1.

Earlier pass: five rules carry a basis-status flag for the owner (below).

## Confirmed as stated (fetched 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| SYS-43 | deprecate with replacement, migration path, dated removal | semver.org (200) + GOV.UK Frontend "staying up to date" (200); mild flag: semver is a de facto spec, not an RFC |
| SYS-105 | og:title, og:type, og:image, og:url required per page | ogp.me: "The four required properties for every page are: og:title, og:type, og:image, og:url" |
| SYS-121 | admit a new component only with evidence several teams need it | GOV.UK contribution criteria (200) + USWDS component lifecycle (200) |
| SYS-124 | og:image:alt on shareable pages | ogp.me: "If the page specifies an og:image it should specify og:image:alt." |
| SYS-21 | color-scheme Baseline since January 2022; theme-color limited | MDN color-scheme "Baseline Widely available" (status confirmed; exact date unverified — open-questions.md item 4) |

## Flagged for owner decision (no unilateral change)

- **SYS-73, SYS-111, SYS-112, SYS-113, SYS-114 (std on the Design Tokens Format Module)**: the reference is real and its content matches every rule verbatim (character restrictions on `$`, `{`, `}`, `.`; "Tools MUST detect and throw an error on circular references"; `$deprecated`; `$extensions`; `{value, unit}` dimensions; `{group.token}` aliases). But the document's own status block says: "Draft Community Group Report ... It is not a W3C Standard nor is it on the W3C Standards Track ... Do not reference this version as authoritative in any way." (version 2025.10, 08 September 2026). WP1 verdict: partly supported; `std` overstates the status. Owner decision: keep with a draft note, or rebase (open-questions.md item 2).

## (b) Could not verify

- Nothing else in this topic ended unverified this pass.

## (c) Changes made

- WP2: no systems rule was missing a check.

## WP1 full pass (2026-12-08)

18 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 7, partly supported 11, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: SYS-108, SYS-111, SYS-112, SYS-77, SYS-88. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Value corrections (patches/systems.json): SYS-108 values: "iOS ignores … theme_color" → theme_color honoured from Safari 15 (MDN browser-compat data).
- Quotes and per-rule notes: notes/wp1-batch-3.md, notes/wp1-verdicts.md (first pass).
