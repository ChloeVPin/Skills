# How it works

## A rule

```text
- **MOT-13** `should` `consensus` Make each exit take 60-80% of the matching enter duration.
  values: Modal 250ms in, 200ms out. Dropdown 200-250ms in, 150ms out.
  why: The user has already decided to leave, so a lingering exit only holds up the next action.
  check: For every enter/exit pair compute exit / enter; flag ratios of 1.0 or above.
```

Each rule has a stable ID, a level, an evidence basis, exact values where they exist, a reason, a check, and an `unless` when there is an exception.

## Level

| Level | Meaning |
| --- | --- |
| `must` | Holds unless its `unless` applies. |
| `should` | The default. Depart from it only with a reason. |
| `consider` | Situational. |

## Basis

| Basis | Rests on | Rules |
| --- | --- | --- |
| `std` | A specification or the platform owner's guideline | 391 |
| `research` | Published usability research or a recognised reference text | 145 |
| `consensus` | Three or more independent vetted practitioners | 459 |
| `practice` | One or two vetted practitioners | 390 |
| `opinion` | Taste, or unverified sources only | 70 |

Only `std`, `research` and `consensus` rules can be `must`.

## How the rules were built

1. **Extracted.** About 7,500 rules were pulled from 81 public skill repos by designers and design engineers.
2. **Merged.** Repeats became one rule each, written in our own words. Exact values were kept. Where sources disagreed, one position was chosen and the other recorded in [Disagreements](disagreements.md).
3. **Vetted.** Each author was checked against what they publish about themselves, and each repo for originality. 31 repos are tier A, 22 tier B, 28 tier C. Repos by one person count as one voice. Popularity did not decide a tier. See [Sources](sources.md).
4. **Checked.** Every topic was compared with primary sources: WCAG 2.2, the ARIA Authoring Practices Guide, MDN, web.dev, Apple's Human Interface Guidelines, GOV.UK, Nielsen Norman Group and others. About 140 rules were corrected and about 170 were added from the standards. See [Evidence](evidence.md) and the logs in [verification](verification/).

## How an agent loads it

`SKILL.md` is a router of about 1,000 words. It points to 13 topic indexes, each under 1,000 tokens, which point to section files of about 1,600 tokens on average. An agent opens only the sections a task touches.

Three modes: **build** applies rules while writing, **review** is read-only and reports findings, **fix** applies reported findings only.

## Limits

- Checked in December 2026. Browser support and standards move.
- Material Design 3's site could not be read during checking. Its values were confirmed through Android documentation where possible.
- Not every rule was fetched against a source. Rules without a reference in [Evidence](evidence.md) rest on practitioner agreement and are labelled that way.
- Some authors' employment history is self-reported.
- The skill has not yet been tested inside an agent on a production codebase.
