# Verification log: writing

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 115 rules. Verbatim sentences live in notes/wp3b-platform-guidance.md and notes/wp1-verdicts.md.

## (a) Corrections

None.

## Confirmed as stated (fetched 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| WRI-04 | grade 6-8 for general audiences | NN/g UX Writing FAQs: "Aim for a 6th – 8th grade reading level for general audiences." |
| WRI-10 | write "select", never "click" | GOV.UK A-to-Z style guide (guidance.publishing.service.gov.uk, fetched in full) |
| WRI-13 | link text names its destination | WCAG 2.4.4 Understanding + NN/g better-link-labels (both 200 OK) |
| WRI-16 | ellipsis for items needing more input; "Checking out…" progress label | Apple HIG Menus: "Append an ellipsis to a menu item's label when the action requires more information before it can complete."; HIG Buttons: "the label 'Checkout' could change to 'Checking out…' while the activity indicator is visible." |
| WRI-18 | state requirements positively before typing | WCAG 3.3.2 Understanding + Apple HIG (200 OK) |
| WRI-20 | link straight to a setting | Apple HIG Writing (200 OK); sentence-level read pending (open-questions.md item 8) |
| WRI-21 | permission formula shown when the user picks the feature | NN/g Permission Requests: "[app] would like to access your [resource] so that you can [benefit/task]."; context-related timing sentence. Terminology note: NN/g says "permission request", and its advice for unexpected requests is to design screens that communicate rationale before the dialog appears |
| WRI-26 | error summary at top repeating each message | GOV.UK error-summary component (fetched): "you must show both an error summary and an Error message component next to each answer that contains an error." |
| WRI-27/29 | empty states and destructive confirmations | Apple HIG Writing/Alerts + NN/g empty-state and confirmation-dialog articles (all 200 OK) |
| WRI-39 | currency whole units or full minor units | GOV.UK A-to-Z money entry (fetched in full) |
| WRI-43 | never invent proof | FTC final rule 2024 (see ux log) |
| WRI-51 | headings name the thing; no generic or question headings | GOV.UK clear-structure guidance (fetched) |
| WRI-52 | objective wording 27% more usable (1997) | NN/g How Users Read on the Web: "usability was improved by a good deal in the objective language version (27% better)." |
| WRI-108/110/113 | no full stop on labels; must/need/can; contractions | Microsoft style guide + GOV.UK clear-language and A-to-Z (fetched) |

## (b) Could not verify

- WRI-20's exact HIG sentence (pending, item 8 above).

## (c) Changes made

- WP2: 41 writing rules received their missing `check:` lines (patches/writing.json), including the three `must` rules WRI-03, WRI-07 and WRI-24. No tier, basis, text or value changes.

## WP1 full pass (2026-12-08)

21 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 14, partly supported 7, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: WRI-12, WRI-13, WRI-29, WRI-35, WRI-37. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Quotes and per-rule notes: notes/wp1-batch-4.md, notes/wp1-verdicts.md (first pass).

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/writing.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 2 rules refined, 8 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **WRI-21** (should/research; P019; Apple HIG): changed values.
- **WRI-108** (should/std; P179; Apple HIG): changed values, check, unless.

Added:

- **WRI-116** (should/std; P033; Apple HIG): Summarise sharing access in one short phrase that says who can do what, and keep the options behind it few and grouped..
- **WRI-117** (should/std; P050; Apple HIG): Name only the sign-in methods the current device offers, checking its capabilities before mentioning Face ID, Touch ID or a passkey..
- **WRI-118** (consider/practice; P353; fluid-functionalism): Label a select-all toggle with the number of items it will act on, matching the count shown elsewhere..
- **WRI-119** (should/std; P132; Apple HIG): On Apple platforms, title a toolbar or navigation bar with a word or short phrase under 15 characters, never the app name..
- **WRI-120** (consider/std; P013; Apple HIG): Think twice before putting humour in a string that will be translated or that people see repeatedly..
- **WRI-121** (should/std; P014; Apple HIG): Refer to unspecified people without gendered words, using plural or role nouns, and show a generic person with a non-gendered figure..
- **WRI-122** (should/std; P018; Apple HIG): Never use a disability to stand for a fault, and write about people's goals and achievements before any disability they have..
- **WRI-123** (consider/std; P051; Apple HIG): On Apple platforms, never call an app's account password or code a passcode..
