# Process: Critique and review
How to examine work, what a finding must contain, and how to reach a verdict.

- **PRO-40** `must` `consensus` Keep a review read-only and change code only when the user also asks for fixes.
  values: No edits, installs, checkouts or stashes. Read other refs with git show or a separate worktree. Present the plan and implement nothing until the user approves; then fix only the findings the user picks.
  why: A reviewer who edits destroys the evidence and makes decisions the owner did not approve.
  check: git status is unchanged from the start of the review.
  unless: The request says to fix.
- **PRO-41** `should` `research` Establish what the work should match before judging: the brief, a design file, or the existing product.
  values: State any assumed intent. With no reference, raise differences as questions and label provisional criteria as provisional.
  why: Without an agreed reference, a difference is only the reviewer's preference.
  check: The report's first section names the reference and the intended user and task.
- **PRO-42** `must` `consensus` Judge from the rendered page and never file a visual finding from source code alone.
  values: Evidence must match the claim: a render for hierarchy, an input sequence for operation, a failure simulation for recovery, a measurement for performance. From source alone, claim only token, type, colour, spacing, copy and variant violations. Hierarchy, prominence, density and discoverability need a render. Back a visual finding with a measured value and a zoomed crop.
  why: Source cannot show overlap, wrapping, contrast in context or what actually wins attention.
  check: Every visual finding cites a capture file or a live route with viewport and state.
  unless: No browser is available: ask for screenshots, or label every finding as source only.
- **PRO-43** `must` `consensus` Capture each key view at phone, tablet and desktop widths, in every reachable state and theme.
  values: 375, 768 and 1280 wide, plus 320 for overflow and one width either side of each breakpoint the change touches. States: hover, keyboard focus, active, disabled, open overlays, loading, empty, error, success, long content. Reach focus with Tab, hover with a real pointer, themes through the app's own switch. Test 1px below each project breakpoint. Use the same window size on every run.
  why: Most defects live in states and widths the author never looked at.
  check: The capture folder holds a file per page, state and viewport, named so (page-state-width.png).
- **PRO-44** `should` `consensus` Look at the whole screen first, then review in a fixed order with function ahead of polish.
  values: Order: task and accessibility, layout, copy, typography, colour, surface polish, motion. Read at two scales: whole screen for what catches the eye, actual size for wraps and alignment.
  why: A polish finding ranked above a broken interaction sends the fixer to the wrong place.
  check: No polish finding sits above a functional or accessibility finding in the report.
- **PRO-45** `must` `consensus` Give every finding a location, what is observed, the harm to the user, and one concrete fix.
  values: Location: file:line for code, or route + viewport + state + selector for a render. One table sorted by severity with columns Severity, Location, Before, After, Why. For a bug add reproduction steps and expected versus actual. Phrase the finding from what a user sees, on which surface and how often; file and fix size follow. Add a done-when condition to each fix.
  why: A finding without location or fix cannot be acted on and cannot be verified afterwards.
  check: Every row has a file:line or selector and a fix that names a value, token or element.
- **PRO-46** `must` `research` Rank findings on one severity scale defined by user impact, then by reach.
  values: P0 blocks a task or loses data. P1 causes significant difficulty or fails WCAG AA; fix before release. P2 is an annoyance with a workaround, or a repeated inconsistency. P3 is polish. Tie-break: if a user would contact support, rate it at least P1. A token or shared-component cause outranks the same symptom in one leaf. Maps to NN/g severity: P0 is 4 (catastrophe), P1 is 3 (major), P2 is 2 (minor), P3 is 1 (cosmetic); 0 means no problem. NN/g rates on frequency, impact and persistence.
  why: A shared scale lets findings from different domains be compared and decides what ships.
  check: Every finding carries exactly one of P0 to P3.
- **PRO-47** `must` `consensus` Rate a fixed list of symptoms as P1 or higher on sight and never drop them for a finding cap.
  values: No accessible name; no visible focus; pointer-only path; motion ignoring reduced-motion; clipping at 320px or 200% zoom; failing text contrast; colour-only meaning; destructive action without confirm or undo; truncation with no route to the full value; error without recovery; semantic colour used against its meaning. Also: real text unreadable at target size; a hero that still looks like placeholder art; no identifiable primary action within 3 seconds. WCAG 2.2 A or AA covers names (4.1.2), keyboard (2.1.1), focus (2.4.7), reflow at 320px (1.4.10), 200% text (1.4.4), contrast (1.4.3) and colour-only meaning (1.4.1). Reduced-motion support is 2.3.3 at AAA, rated P1 here by house policy. The last three items are judgement calls.
  why: These failures block real users whatever the rest of the page looks like.
  check: Each listed symptom found in scope appears in the report at P0 or P1.
- **PRO-48** `must` `consensus` Sort each issue as bug, intent mismatch or taste, and never mark taste as blocking.
  values: Bug: a regression or broken state you can show. Intent: differs from the agreed reference. Taste: only the reviewer's eye supports it. Drop any finding where you cannot say how it costs the user. Put product decisions on a separate "for a person to decide" list. Adding a behaviour the product never had, such as a signature motion, is a question for the user.
  why: Taste presented as a defect erodes trust in the findings that are defects.
  check: Every blocking item is a bug or an intent mismatch with evidence attached.
- **PRO-49** `should` `consensus` Treat a consistent project convention as a decision, and flag the same detail done two ways.
  values: Leave alone anything documented in a comment, design doc or accepted-findings list. Do not flag a deliberate brand voice. Missing design documentation is not a finding. Never re-raise a decision the user already recorded. Wording such as "prefer" or "generally" is not a binding rule.
  why: Inconsistency is objective evidence; disagreement with a deliberate convention is preference.
  check: For a suspected defect, search the codebase for the same pattern. Uniform use means convention; mixed use means finding.
  unless: The convention fails WCAG 2.2 AA or blocks a task.
- **PRO-50** `should` `consensus` Report one finding per root cause, list every affected location, and aim the fix at the shared token or component.
  why: Forty rows for one cause bury the other findings and invite forty local patches.
  check: No two findings share a cause; each systemic finding gives a count of affected places.
- **PRO-51** `should` `consensus` List every blocker, cap lower-severity findings at 15, and never pad a report to reach a count.
  values: State how many lower-severity findings were omitted. A review with nothing to report is a valid result: list what was walked. List forward-looking suggestions apart from defects, 2 to 4 at most, each tied to evidence in the repo.
  why: Padding hides real problems and trimming blockers ships them.
  check: Count of P2 and P3 rows is 15 or fewer; the report states the number omitted.
- **PRO-52** `must` `consensus` Label each finding's evidence as rendered, source, supplied or unverified, and move hedged items to an open-checks list.
  values: Rendered: you inspected the pixels (name page, viewport, state). Source: named file. Supplied: the user's account. Never rate an unverified finding P0. Never report a contrast ratio that was not measured. Grade severity and evidence on separate axes; when unsure between evidence grades, take the lower. A finding that stacks an interpretation on a machine-checked fact takes the interpretive grade. For your own work use: verified, self-verified, code-complete but not runtime-verified, checks-only.
  why: Readers need to know which findings were seen and which were inferred.
  check: grep the findings for "may|might|could|potential"; each hit is verified or moved to open checks.
- **PRO-53** `must` `consensus` State the exact scope inspected and end every report with a list of what was not checked and why.
  values: Scope: routes, states, viewports, themes. Not checked: each state, width, route, domain or claim that did not run. Report an empty automated scan with what it scanned, never as clean. State sampled coverage in numbers. Name the depth: quick (one screen and its primary action), review (primary flow, list, form, overlay, failure states), exhaustive. Call a single-URL automated run a scan; an audit scopes, explores, samples, evaluates and reports. Say "not run" for any gate not run in this session.
  why: Silence about an unchecked state reads as a pass.
  check: The report contains a scope line and a not-checked section, even if that section says none.
- **PRO-54** `must` `consensus` Close with one verdict scoped to what was inspected: block, needs changes, approve, or not assessable.
  values: Block on any P0 or P1. Needs changes on any P2. Approve when only P3 items remain, each listed as optional. Not assessable when evidence is missing or invalid. A re-check of three fixes supports "three fixes resolved", nothing wider. A verdict containing "close enough", "mostly there", "pass with notes" or "given time constraints" is invalid. Open with a ship line: ready yes or no, with counts of blocking, should-fix and questions.
  why: A verdict derived from the findings is repeatable; one derived from overall feeling is not.
  check: The verdict line follows mechanically from the severity counts above it.
- **PRO-55** `should` `consensus` In a change review, report what the change introduced or regressed and list at most three pre-existing problems.
  values: Status per finding: Introduced, Regression, Pre-existing. Classify by cause: a defect on an untouched consumer of a changed token is Introduced. Diff against the merge base. Read removed lines for lost aria-*, role, alt, label, :focus-visible and prefers-reduced-motion. In a redesign review, name what the old page did better and anything a visitor could find before that is harder now.
  why: Blaming a change for old defects stalls it and hides what it actually broke.
  check: Every finding has a status, and pre-existing rows number three or fewer and are non-blocking.
- **PRO-56** `should` `practice` Render every kind of place a changed shared component or token appears, and state coverage in numbers.
  values: Find usages by module path, re-exports and wrappers. Search tokens as var(), utility classes with state and opacity variants, and theme lookups. Count renders that omit a changed default prop. Render all up to about 15 places, then sample: the target route, the most different context, the densest route.
  why: A shared change lands in contexts its author never opened.
  check: The report gives usages found, kinds, places rendered, and kinds not rendered by name.
  unless: The changed file has one importer.
- **PRO-57** `should` `consensus` Hand the finish review to a fresh context that sees the brief and captures and never the builder's reasoning.
  values: Packet: request, brief, artifact path, captures, checklist. Withhold your own recommendation and self-assessment. Instruct the reviewer to look for failures first and return a ranked list. Start a fresh critic each round. With several reviewers, give each the same prompt with no persona, then dedupe and name who raised each finding. Prefer a different model family for verification.
  why: A reviewer who knows the intent sees the intent instead of the page.
  check: The reviewer's input contains no build conversation or rationale.
  unless: No second context is available: say so on the first line of the report.
- **PRO-58** `must` `consensus` Never clear a checker's finding by hiding, deleting or exempting its target; record a waiver with a reason.
  values: Do not edit the checker, strip attributes it reads, or branch on automation flags such as navigator.webdriver. When a new check fails on old code, report the count and say whether it became a warning or was scoped. Waiver fields: the rule, the evidence that makes the exception safe, a reason specific to this page. Never add suppression comments or skip tests; grep the diff for .skip(, .only(, @ts-ignore and eslint-disable. Allowlists only shrink.
  why: Gaming a check removes the signal and leaves the defect.
  check: Each silenced finding has an entry in a waivers or ignore file with a reason; stale entries are reported.
- **PRO-59** `should` `consensus` Give a numeric score only from a written rubric with anchors, and report ranked findings otherwise.
  values: Write anchors before scoring. Score from renders or measurements, score the baseline first, and never round up to reach a target. Never guess whether an AI made the artifact. Never present a Lighthouse score as proof; report the metric values and failing nodes. Never infer AI authorship from polish or restraint. WCAG-EM warns that aggregated accessibility scores can mislead. Lighthouse scores vary between runs.
  why: An unanchored number looks precise and cannot be reproduced or acted on.
  check: Any score in the report links to its rubric and the evidence scored.
- **PRO-60** `should` `consensus` Name the specific parts that work and must survive the fixes.
  values: Two or three items, each with the reason it works. End with the single change that would improve the page most. Name the one thing the fixes must not dilute.
  why: Fixers dilute what works unless the report tells them what to protect.
  check: Each strength names an element and a reason, never a general compliment.
- **PRO-61** `should` `consensus` Propose the cheapest working fix first: delete, use the platform, reuse a token, correct the value, then add something new.
  values: In a report, give fix options cheapest first without applying any.
  why: Each step down the list adds code to maintain and room for new defects.
  check: A fix that adds a wrapper, dependency or new token says why the earlier steps do not work.
- **PRO-103** `must` `consensus` Before reporting, reopen every cited source and try to disprove each finding, including those a subagent returned.
  values: A finding needs three proofs: a binding rule or a direct contradiction in what users see; evidence the cited value reaches the rendered surface; one definite correction. Treat automated hits (axe violations, overflow measurements, console errors) as leads and confirm their effect on a real user journey. W3C WAI warns that evaluation tools can produce false or misleading results.
  why: Search hits and subagent reports often flag by-design behaviour, wrong lines and duplicates.
  check: Each finding lists the file or capture reopened to confirm it.
- **PRO-104** `should` `practice` When citing a guideline, keep its original strength, conditions and platform scope.
  values: Words like "prefer" and "generally" do not bind. A platform-specific exception applies only on that platform.
  why: Turning "consider" into "must", or applying an iOS exception on the web, invents rules the source never made.
  check: Each cited guideline appears with its level and platform.
- **PRO-105** `consider` `opinion` Trust an automated check only after watching it fail on a planted violation.
  values: Give each visual check a control case that must fail: a part drawn 2 degrees off, a layer reversed, an element hidden for one frame. Ship every ban together with its check. Fix a false positive in the check, never by bending the code.
  why: A check that has never failed may match nothing, and its green result proves nothing.
  check: The check's history shows one failing run on the control case.
- **PRO-106** `must` `consensus` Never predict an assistive-technology user's experience; verify what is provable and hand off the rest with the AT and flow named.
  values: Report screen-reader verification only with a named browser and AT pair; otherwise mark it manual and untested. For complex widgets (drag and drop, rich-text editor, tree, grid, combobox, carousel) name the APG pattern and the keyboard and ARIA contract it owes. W3C WAI: tools cannot determine accessibility, they only assist, and human judgement is required.
  why: A model reading the DOM cannot hear a screen reader, and invented results get mistaken for testing.
  check: Every AT claim names browser, AT and version, or sits in the hand-off list.
- **PRO-107** `should` `practice` End a conformance audit with every in-scope criterion in exactly one state, and report unexercised criteria as undetermined.
  values: States: verified pass, verified fail, flagged for human judgement, owned by the rule engine, not applicable, not exercised. Fail a criterion for the whole scope if any sampled page fails it. Group not-exercised criteria by shared reason. Deque's 2021 study found automated rules caught 57% of issues by volume across 13,000+ pages; counted by success criteria the usual figure is 20 to 30%. WCAG-EM requires the report to record the outcome of every step and an example for each failed criterion.
  why: A report that lists only failures lets readers assume everything unmentioned passed.
  check: The count of criteria in the ledger equals the count in scope.
- **PRO-108** `should` `std` In performance findings, keep field data, lab traces and source inference apart, and base lab conclusions on three or more runs.
  values: Report median and range with URL, state, viewport, CPU and network throttling, cache and auth state. Field: p75 over a rolling 28-day window; missing field data means unavailable, never passing. After a fix, re-run the same lab measure and state that field verification is pending. Three runs is the floor; Lighthouse documents that the median of 5 runs is twice as stable as 1. Core Web Vitals are judged at the 75th percentile, split by mobile and desktop.
  why: A single lab run is noise, and code-level suspicion is a hypothesis until a trace backs it.
  check: Each number is labelled field, lab or inferred, with its run count.
- **PRO-109** `should` `practice` Fix audit findings in a loop: record the failing check, apply the fix, re-run the same check, stop if anything new fails.
  values: Record rule ID and selector per violation first. Confirm scope with the user before more than about 10 mechanical fixes or any edit outside the target. Fix with native HTML first; add ARIA only when HTML cannot express the pattern. Anthropic's skill guidance names the same loop: run the validator, fix, repeat, and proceed only when it passes.
  why: Re-running the identical check is the only proof the fix landed and did nothing else.
  check: The report pairs each fixed finding with a before and after result from the same check.
- **PRO-129** `should` `research` Run a heuristic evaluation with three to five evaluators who each finish alone before anyone sees another's findings.
  values: 3 to 5 evaluators; about 1 to 2 hours each; merge and deduplicate only after every evaluation is complete. For agents: separate contexts with the same packet.
  why: Each evaluator misses problems the others catch, and seeing earlier findings biases later ones.
  check: The report names each evaluator or context and shows per-evaluator findings before the merged list.
- **PRO-130** `should` `research` Average severity ratings from at least three evaluators before a rating decides what ships.
  values: Rate on frequency, impact and persistence. Rate after the merged list exists, so each rater sees every problem. Assess market impact separately.
  why: One evaluator's severity rating is too unreliable to act on; the mean of three is adequate for most practical purposes.
  check: Each blocking severity shows three or more independent ratings and their mean.
  unless: The finding is on the fixed P1 list in PRO-47.
- **PRO-131** `should` `research` In a critique, restate the objectives first, tie each comment to one, and keep solving out of the session.
  values: Agree scope, users and objectives beforehand. Phrase directives as questions about a goal. Roles: presenter, facilitator, critiquers from several disciplines. Review work in progress; a 30-minute weekly slot is enough to start.
  why: Feedback with no agreed objective is subjective, and solving on the spot crowds out the remaining feedback.
  check: Each comment names the goal it affects.
- **PRO-132** `should` `std` Run an accessibility conformance audit in WCAG-EM order: scope, explore, sample, evaluate, report.
  values: Scope: pages in and out, conformance level (AA is the usual target), baseline of browsers and assistive technology. Sample: structured set plus a random set of 10% of its size (80 gives 8 more). Include every step of each complete process; one failing step fails the process.
  why: A fixed method makes the audit repeatable and shows readers what the sample did and did not cover.
  check: The report states scope, level, baseline, the sample list and how the random pages were picked.
  unless: The product is small enough to evaluate every page.
- **PRO-133** `should` `research` Label every review comment that is optional so the author can tell it from a required change.
  values: Google's labels: Nit (minor), Optional or Consider (a suggestion), FYI (nothing expected in this change). Microsoft uses the same Nit prefix. Facts and data outrank preference; the project style guide settles style.
  why: Unlabelled comments all read as mandatory, which stalls a change over matters of preference.
  check: Every comment is either required or carries one of the labels.
