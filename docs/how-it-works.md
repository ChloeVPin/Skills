# How it works

## A rule

```text
- **MOT-13** `should` `consensus` Make each exit take 60-80% of the matching enter duration.
  values: Modal 250ms in, 200ms out. Dropdown 200-250ms in, 150ms out. Menu 200ms open, 120ms close. Toast 350ms in, 250ms out. Never delay a close or hover-out, and never put overshoot on a close.
  why: The user has already decided to leave, so a lingering exit only holds up the next action.
  check: For every enter/exit pair compute exit / enter; flag ratios of 1.0 or above.
  unless: Single reversible motions keep one duration both ways: tab pill, accordion, icon swap, page slide.
```

Each rule has a stable ID, a level, an evidence basis, a reason and a check. 1,394 of the 1,491 also give exact values, and an `unless` marks an exception.

## Level

| Level | Meaning |
| --- | --- |
| `must` | Holds unless its `unless` applies. |
| `should` | The default. Depart from it only with a reason. |
| `consider` | Situational. |

## Basis

| Basis | Rests on | Rules |
| --- | --- | --- |
| `std` | A specification or the platform owner's guideline | 395 |
| `research` | Published usability research or a recognised reference text | 141 |
| `consensus` | Three or more independent vetted practitioners | 441 |
| `practice` | One or two vetted practitioners, or platform advice that is not a standard | 447 |
| `opinion` | Taste, or unverified sources only | 67 |

Only `std`, `research` and `consensus` rules can be `must`.

## How the rules were built

1. **Extracted.** About 7,500 rules were pulled from 81 public skill repos by designers and design engineers.
2. **Merged.** Repeats became one rule each, written in our own words. Exact values were kept. Where sources disagreed, one position was chosen and the other recorded in [Disagreements](disagreements.md).
3. **Vetted.** Each author was checked against what they publish about themselves, and each repo for originality. Of the 81, 31 are tier A, 22 tier B and 28 tier C. Four more were vetted later and are named only in Disagreements; no rule counts them. Repos by one person count as one voice. Popularity did not decide a tier. See [Sources](sources.md).
4. **Checked.** Every topic was compared with primary sources: WCAG 2.2, the ARIA Authoring Practices Guide, MDN, web.dev, Apple's Human Interface Guidelines, GOV.UK, Nielsen Norman Group and others. About 140 rules were corrected and about 170 were added from the standards. See [Evidence](evidence.md) and the logs in [verification](verification/).
5. **Checked again.** On 8 December 2026 the `std` rules that name no standard were read sentence by sentence against their references. None was unsupported. A rule is called partly supported when its main claim has a source but a value, its scope or its strength goes further than that source. The pass corrected 29 values or scopes, gave 97 rules the check they lacked, moved 18 rules from `std` to `practice` and added detail to 97.
6. **Settled.** Where two rules gave different values, the one with the stronger evidence was kept. Each choice is in [Disagreements](disagreements.md), marked "Settled" with its date.
7. **Fact-checked.** On 22 December 2026 independent checkers opened the sources behind every fact changed in steps 5 and 6, and behind the best of the proposed new rules. 38 changed rules were corrected again, and their unproven parts were cut. 37 new rules were added, each passed by two checkers or more. A second check, done without seeing the first, then read the 223 rules with a changed fact once more: 29 lost words that were wrong or had no source, and 19 gained the reference that proves them. What both checks overturned is in the logs in [verification](verification/).
8. **Checked by two.** On 23 December 2026 two checkers tested 191 `must` rules against their sources, and by running code where a rule could be run. The second wrote down a verdict on each rule before reading the first's. Only what both supported was changed: 158 rules were cut back, corrected or relabelled, 31 gained only a reference and 2 stayed as they were. Ten of them went from `must` to `should`. Findings made by one checker alone went to a third, who proved all but three of them. That changed 40 rule texts, 12 of them for the first time. The logs in [verification](verification/) give the reason for each change.
9. **Second round.** On the same day one checker read 328 `should` rules marked `std`, `research` or `consensus`, and a second tested the 179 where the first wanted a change. Findings made by one checker alone went to a third, who proved 55 of 61. In all, 158 rules were cut back, corrected or relabelled, 20 changed only in their references and 150 stayed as they were. Ten got another basis and none changed level. Twelve rules outside the list repeated or contradicted a corrected claim and changed with them. Four conflicts between rules were settled by the third checker and confirmed by another.
10. **Third round.** Also on 23 December, one checker read the last 493 rules that had not been checked a second time, most of them `practice` and `opinion`. A second tested the 188 where the first wanted a change or could not decide, and a third settled 94 points: findings of one checker alone, disagreements between the two, and rules that contradicted each other. Another checker then read the third's 76 edits: 68 stood, seven were reworded and one was taken back. In all, 166 rules were cut back, corrected or relabelled, 23 changed only in their references and 308 stayed as they were. Nineteen got another basis and none changed level. Four of the 166 were outside the list.
11. **Fourth round.** The last pass of 23 December read a second time the 454 rules from the second and third rounds that only one checker had read. That second reading kept 392 and wanted a change in 62. Another checker tested those 62 and one more rule, writing down a verdict on each before reading the first's. A third settled 35 rules: disagreements between the two, points only one of them had seen, and three rules outside the list that the changes touched. In all, 62 rules were cut back or corrected and one changed only in its references. None got another level or basis. Two of the 62 were not among those 63 rules. The owner then decided two points that no source settles: a label that does not fit is shortened before it wraps (TYP-83), and tokens merge only within the limits for colour, spacing, size and radius (SYS-71). Last, another checker read 25 texts that only one person had written: 17 stood, seven were reworded and one cut was taken back. Four more rules were edited because they contradicted a corrected one or their own check (MOT-120, SUR-08, SUR-33 and SYS-46).

## How many checkers read each rule

- 1,011 of the 1,491 rules were read by two checkers or more in the four rounds of 23 December.
- 125, of which 124 are `must`, were read there by one checker, who found nothing to change. Apart from A11-04, which a later checker corrected, none of them has had a second reading.
- 355 were not on the lists of those rounds. For 260 of them step 7 records two readings: 223 rules with a changed fact and the 37 new ones. For the other 95 no second reading is on record.

## How an agent loads it

`SKILL.md` is a router of about 1,000 words. It points to 13 topic indexes, each under 1,000 tokens, which point to 97 section files of about 2,300 tokens on average, counting four characters as one token. An agent opens only the sections a task touches.

Three modes: **build** applies rules while writing, **review** is read-only and reports findings, **fix** applies reported findings only.

## Limits

- Checked in December 2026. Browser support and standards move.
- The fourth round ran code in headless Chromium, and for two of its lists in WebKit as well. Nothing was run in Firefox, in Safari itself or on an iPhone. That Safari on iOS needs a touch listener for `:active` (INT-20) is read from MDN and Jakub Antalik, not tried on a device.
- Three points were tested and stayed without proof either way: idle periods that divide the loop length (VIS-55), an up-right arrow for external links (SUR-80) and a spring that follows the pointer (MOT-49).
- Material Design 3's site was read first hand only for easing, durations and motion physics. Its other values were confirmed through Google's Android documentation where possible.
- Not every rule was fetched against a source. Rules without a reference in [Evidence](evidence.md) rest on practitioner agreement and are labelled that way.
- Some authors' employment history is self-reported.
- The skill has not yet been tested inside an agent on a production codebase.

## Research trail

The working notes, quotes, open questions and the 141 rules proposed in the second pass are kept at the tag [`research-2026-12`](https://github.com/ChloeVPin/Skills/tree/research-2026-12). Only 37 of the 141 are in the skill, in the wording that passed the fact check.
