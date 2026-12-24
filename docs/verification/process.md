# Verification log: process

Checked 128 rules against Nielsen Norman Group (severity ratings, heuristic evaluation, design critiques, five-user testing, parallel design, prototype fidelity), Google Engineering Practices, the Microsoft Engineering Fundamentals Playbook, W3C WCAG-EM, WCAG 2.2 Understanding documents (Conformance, 1.4.10, 2.1.1, 2.4.7, 2.3.3), W3C WAI tool guidance, W3C Internationalization, GOV.UK Service Manual and Service Standard, Anthropic's Agent Skills documentation, the Claude Code memory documentation, web.dev, the Lighthouse variability document, MDN, Deque and Apple HIG (Designing for iOS). Result: 138 rules (128 kept, 10 added). Basis at the time: consensus 84, practice 21, opinion 16, research 9, standard 8.

Labelling method: an explicit basis where a primary source or the labelling rules decide it; otherwise the number of vetted voices decides (3 or more credible voices consensus, 1 or 2 practice, 0 opinion). Tells of generated UI with fewer than 3 credible voices are opinion. Refs on a consensus or practice rule mean a primary source agrees with part of it, not that it sets the rule.

## (a) Corrections

| Rule | Was | Now | Source |
|---|---|---|---|
| PRO-54 | "Needs changes on P2 or P3. Approve only when none remain." | Needs changes on any P2; approve when only P3 remain, each listed as optional | https://google.github.io/eng-practices/review/reviewer/standard.html and https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/ (severity 1 cosmetic: fix only if time allows) |
| PRO-68 | "Do not graft parts of rejected variants onto the winner; build any hybrid as a new variant and compare again." | Merge ideas from rejected variants only as a new, fully rendered variant, compared again. Merging is the expected route: NN/g measured a merged design at 70% above the average original against 56% for the best single one | https://www.nngroup.com/articles/parallel-and-iterative-design/ |
| PRO-80 | "Double labels under 11 characters; lengthen longer text by 40 to 60%" | W3C and IBM table: up to 10 characters 200 to 300%, 11 to 20 180 to 200%, 21 to 30 160 to 180%, 31 to 50 140 to 160%, 51 to 70 151 to 170%, over 70 130% | https://www.w3.org/International/articles/article-text-size |
| PRO-107 | Level must; "Automated rules catch roughly 57% of real defects (Deque)" | Level should (one credible voice; WCAG-EM does not define the six states). 57% is by issue volume in Deque's 2021 study of 13,000+ pages; by criteria the usual figure is 20 to 30% | https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues/ and https://www.w3.org/TR/WCAG-EM/ |
| PRO-47 | List presented as uniform P1 failures | Values now say which items are WCAG 2.2 A or AA, that reduced-motion support is 2.3.3 at AAA (P1 by house policy), and that the last three are judgement calls | https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html |
| PRO-93 | Level must | Level should: two credible voices, no primary source | count of vetted voices |
| PRO-113 | Level must | Level should: one credible voice (no tier A), no primary source | count of vetted voices |
| PRO-19 | "Gallery survey (filipwojda): ..." stated as fact | "One unaudited gallery survey (filipwojda) reports ..." | source is tier C in [Sources](../sources.md) |
| PRO-91, PRO-105, PRO-117, PRO-122, PRO-123, PRO-125, PRO-127 | Level should, zero credible voices | Basis opinion, level consider, note added to Disagreements | count of vetted voices |
| PRO-97 | Level consider, zero credible voices | Basis opinion, note added | count of vetted voices |
| PRO-100 | Level should | Opinion, level consider (a tell with one credible voice, none tier A) | count of vetted voices |

Clarifications added without changing the position:

- PRO-46: mapped P0 to P3 onto NN/g's severity 4 to 1; NN/g rates on frequency, impact and persistence. Basis research. The 0 to 4 scale confirmed exactly (0 not a problem, 1 cosmetic, 2 minor, 3 major, 4 catastrophe).
- PRO-65: NN/g parallel design gives the same numbers (at least 3 alternatives, 5 at most). Basis research.
- PRO-34: basis standard for the keyboard (2.1.1, F54), focus (2.4.7, F78) and zoom items only; tokens and transition: all rest on two practitioners. Stays must on the strength of the WCAG items.
- PRO-81: 320 CSS px reflow (1.4.10 AA, equal to 1280px at 400%) and 200% resize (1.4.4 AA) are the two WCAG requirements in the list.
- PRO-108: p75 and the 28-day CrUX window confirmed on web.dev. Lighthouse documents the median of 5 runs as twice as stable as 1; three runs kept as the floor.
- PRO-111: the 200-line figure matches Claude Code's guidance for CLAUDE.md ("target under 200 lines"). A SKILL.md body has a different limit, 500 lines.
- PRO-62, PRO-112: Claude Code loads CLAUDE.md every session, reads AGENTS.md when no CLAUDE.md exists, and treats both as guidance, with hooks for enforcement.
- PRO-84: GOV.UK Service Manual says not to copy prototype code into production. Basis research, stays must.
- PRO-102: HIG (Designing for iOS) backs swipe back, Dark Mode and Dynamic Type; scoped to Apple platforms.
- PRO-89: Google's size guide added (about 100 lines reasonable, 1,000 usually too large).
- PRO-59, PRO-103, PRO-106, PRO-109: supporting statements from WCAG-EM, W3C WAI and Anthropic added to values.

SKILL.md check: the canon made no false claim about SKILL.md structure. It only named "a skill" as the last rung in PRO-112. The documented structure is now in new rules PRO-134 to PRO-136.

## Rules added (10)

PRO-129 heuristic evaluation with 3 to 5 independent evaluators (NN/g). PRO-130 mean severity of 3 or more raters (NN/g). PRO-131 critique tied to objectives (NN/g). PRO-132 WCAG-EM audit order with 10% random sample (W3C). PRO-133 label optional review comments (Google, Microsoft). PRO-134 SKILL.md frontmatter limits (Anthropic). PRO-135 SKILL.md under 500 lines, references one level deep (Anthropic). PRO-136 audit third-party skills (Anthropic). PRO-137 five users per round (NN/g). PRO-138 automated plus manual accessibility testing before release (GOV.UK, W3C WAI, Deque).

## (b) Not verified, and why

- PRO-19, PRO-22, PRO-29: percentages from filipwojda's gallery survey. Single tier C source, no published method found.
- PRO-70: "screenshot under about 700 bytes is blank" and the 10s settle timeout. Tool heuristics with no primary source.
- PRO-81: safe-area insets 44px top and 34px bottom at 375x812. Matches the iPhone X layout from memory; no Apple page fetched that states it.
- PRO-85: social preview image "near 1200x630". Common practice; the Open Graph protocol sets no size and no primary page was fetched.
- PRO-102, PRO-126: only HIG "Designing for iOS" was fetched. Material guidance and the simctl and adb commands were not checked in this pass.
- PRO-106: the GOV.UK page listing assistive technology and browser pairs failed to load; the rule cites the general testing page.
- PRO-109: "native HTML first, ARIA only when HTML cannot express the pattern" is the first rule of ARIA; the W3C page was not fetched here.
- PRO-114: the npm view command and the 12-month release window are practice, not checked.
- PRO-132: the fetched WCAG-EM text refers to WCAG 2.2; numbers (10% random sample, five steps) match WCAG-EM 1.0 as well.
- NN/g's lorem ipsum article failed to load, so PRO-14 cites the prototype fidelity article instead.
- Most direction-setting and agent-workflow rules (PRO-01 to PRO-17, PRO-62 to PRO-77) state no checkable fact; they are labelled from the number of vetted voices alone.

## (c) Weakest rules

- PRO-30 (four stock looks, exact hex values): three credible voices by count, but the description is one author's snapshot and will date.
- PRO-27 (overused font list) and PRO-29 (template chrome): taste lists; the survey in PRO-29's entry in Disagreements points the other way for mono labels.
- PRO-101 (six-axis fingerprint, share at most 3 of 6) and PRO-100 (one-word composition per viewport): single-author procedures with invented thresholds.
- PRO-105, PRO-122, PRO-123, PRO-125, PRO-127, PRO-117, PRO-91: zero credible voices. PRO-105 (watch a check fail first) and PRO-122 (walk state sequences) are sound testing habits and deserve a credible source before promotion.
- PRO-51 (cap of 15 lower-severity findings) and PRO-96 (5 to 15 criteria): numbers are a compromise between sources, with no research behind them.
- PRO-47: three of its items ("hero looks like placeholder art", "no primary action within 3 seconds", semantic colour misuse) are judgement calls inside a must rule.
- PRO-94 and PRO-115 remain must on two credible voices each, kept because ignoring them breaks behaviour or writes to live data.
- PRO-133 and PRO-84 use basis research for Google's and GOV.UK's published guidance; these are institutional practice guides, not studies.

## Second pass, 8 December 2026

6 `std` rules whose own text names no standard were read sentence by sentence against their references: 3 supported, 3 partly supported, none unsupported. The one `must` rule only partly supported is PRO-138. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Checks added

PRO-17.

### Detail added

The level and basis did not change unless listed above.

- Meng To: PRO-116.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| PRO-68 | a merged variant can beat the best single variant | NN/g Parallel and Iterative Design: merged design from 4 parallel versions measured 70% higher usability than the originals' average, against 56% for picking the best one |
| PRO-108 | keep field data, lab traces and source inference apart | web.dev lab-and-field-data-differences + vitals (both 200 OK) |
| PRO-134/135/136 | SKILL.md frontmatter, body size, third-party audit | platform.claude.com Agent Skills overview + best practices (both 200 OK); Anthropic is the platform owner for the skill format, so `std` is defensible |

### Notes

- PRO-134 to PRO-136 are about writing agent skills, not interface design. Their `std` rests on one platform owner's documentation.

## Two-checker pass, 23 December 2026

- **PRO-01**: two orders for finding the package manager contradicted each other. The fuller one stays.
- **PRO-24**: the ban on previews built from styled divs contradicted VIS-32, which allows a redraw of a real screen. The matching quick tell went too.
- **PRO-34**: WCAG covers only some of the items, so the basis is now `consensus`. Three of the searches did not run as written. Failure F54 was the wrong one.
- **PRO-36**: one voice, so the rule is now `should` and `practice`.
- **PRO-43**: "most defects" was never measured.
- **PRO-47**: the placeholder-art item had no source, and "within 3 seconds" contradicted UXF-04.
- **PRO-69**: the old command printed the process but not its folder.
- **PRO-70**: every blank page captured weighed more than 1,600 bytes, so the 700-byte test caught none.
- **PRO-79**: "first and most often" had no source and does not fit loading or empty states.
- **PRO-81**: window.innerWidth grows with the overflow on emulated phones, so the check uses clientWidth. WCAG 1.3.4 also covers orientation.
- **PRO-84**: GOV.UK backs the general point and one practitioner the list, so the rule is now `should` and `practice`. The search no longer matches key={item.id}.
- **PRO-85**: without -E the first search found nothing.

References added: PRO-45, PRO-53, PRO-81, PRO-126, PRO-138.

## Third check, 23 December 2026

- **PRO-01**: "at least three" tokens or components had no source.
- **PRO-81**: no Apple page was found for insets of 44px and 34px, so the numbers were cut.

## Second round, 23 December 2026

- **PRO-14**: without -E the search found nothing, and "placeholder" matched every input that has one.
- **PRO-19**: "most recognised" ranks what nobody ranked, and AI models scored the survey. The search needs -E.
- **PRO-22**: the search needs -E.
- **PRO-29**: the search needs -E.
- **PRO-33**: the one list that ranks these puts it second.
- **PRO-62**: a new session starts with a fresh context. "No memory" was too absolute.
- **PRO-72**: the old test never ended on a page with a loop or a paused animation.
- **PRO-89**: the values ban screenshots, not every image.
- **PRO-108**: no page calls three runs a floor, and PageSpeed Insights can pass a page without INP data.
- **PRO-130**: the article says "many", not "most".
- **PRO-131**: nothing backs the reason about solving on the spot.
- **PRO-137**: 85% is an average. Single groups of five found between 55% and 99%.

References added: PRO-19, PRO-44, PRO-59, PRO-72, PRO-102, PRO-108, PRO-132, PRO-137.

## Second round, third check, 23 December 2026

- **PRO-22**: the limit of one label per three sections came from one unverified file. It let empty labels pass and failed true dates.
- **PRO-33**: neither thumbnail width had a source.
- **PRO-72**: computed values ignore a scale and round a border, so "exact" was too strong. The rule's own values say how to measure a screenshot, so "never" was too.
- **PRO-89**: Google says "usually" and does not call such reverts risky.
- **PRO-102**: no cited page says what users trust.
- **PRO-108**: Lighthouse says that scores vary, not that one run is noise.
- **PRO-130**: the source does not ask for market impact to be judged apart.
- **PRO-132**: WCAG-EM lets a small product skip the sampling step only. The exception switched off the whole audit.
- **PRO-137**: Nielsen Norman Group now recommends 40 participants for most quantitative studies.

References added: PRO-137.

References removed: PRO-14.

## Third round, 23 December 2026

- **PRO-107**: 20 to 30% is a common belief that nobody measured, and WCAG-EM asks for examples with "should".
- **PRO-114**: the ban on new tools had no source, and small finished packages may stay quiet longer.
- **PRO-119**: `getAnimations()` leaves out animated children, and `finished` never resolves for a paused or endless one.

References added: PRO-114, PRO-119.

## Third round, confirmation, 23 December 2026

- **PRO-107**: Deque calls counting by success criteria a method of measurement, so "not a measurement" was wrong. The two figures count different things.

## Fourth round, 23 December 2026

- **PRO-73**: `getAnimations()` returns only what runs at that moment, and no loop driven by requestAnimationFrame.
- **PRO-113**: Next.js rewrites some tracked files by itself, and the check blamed the agent for it.
- **PRO-124**: no source says such a plan fails silently, and the stop rule did not say when to run it.

## Fifth round, 23 December 2026

- **PRO-134**: the check missed the reserved words and XML tags, and a person can also call a skill by name.

## Fifth round, confirmation, 23 December 2026

- **PRO-81**: same correction as A11-52.
- **PRO-134**: Claude Code also shows Claude the `when_to_use` field, and a skill can be closed to Claude, so "only" and "alone" were too strong.
