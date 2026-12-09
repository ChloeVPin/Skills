# Verification log: process

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 138 rules. Verdicts live in notes/wp1-verdicts.md.

## (a) Corrections

None.

## Confirmed as stated (fetched/checked 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| PRO-68 | a merged variant can beat the best single variant | NN/g Parallel and Iterative Design: merged design from 4 parallel versions measured 70% higher usability than the originals' average, against 56% for picking the best one |
| PRO-108 | keep field data, lab traces and source inference apart | web.dev lab-and-field-data-differences + vitals (both 200 OK) |
| PRO-134/135/136 | SKILL.md frontmatter, body size, third-party audit | platform.claude.com Agent Skills overview + best practices (both 200 OK) — Anthropic is the platform owner for the skill format, so `std` is defensible |

## Basis notes (for the owner, no change proposed)

- PRO-134/135/136 are rules about authoring agent skills, not interface design; they sit in the process topic. Their `std` basis rests on one platform owner's documentation. Consistent with the canon's treatment of tool-procedure sources (figma/mcp-server-guide), but worth a glance.

## (b) Could not verify

- Nothing else in this topic was fetched this pass.

## (c) Changes made

- WP2: PRO-17 received its missing `check:` line (patches/process.json). No tier, basis, text or value changes.

## WP1 full pass (2026-12-08)

6 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 3, partly supported 3, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: PRO-138. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Quotes and per-rule notes: notes/wp1-batch-5.md.

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/process.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 1 rules refined, 0 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **PRO-116** (should/consensus; Q103; Meng To): changed values, check.
