# Process

How design work gets directed, built with an agent, reviewed and shipped. The canon favours a direction taken from the subject, evidence from rendered pages, and reports that say what was left unchecked.

Principles:
- A direction comes from the subject, the audience and the brief; anything another product could use unchanged is a default.
- A claim about how a page looks needs a rendered page behind it.
- Reviewing and fixing are separate jobs, and taste never blocks.
- Every report names its scope and lists what was left unchecked.
- A prototype becomes a product when its states, worst-case data and shortcuts have been dealt with.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/process/setting-a-direction.md` | Setting a direction: Decide who the work is for and what it should look like before any code exists. | 24 | 4 |
| `rules/process/tells-of-generated-ui.md` | Tells of generated UI: The visible patterns that mark a page as machine-made, each with its fix. | 27 | 3 |
| `rules/process/critique-and-review.md` | Critique and review: How to examine work, what a finding must contain, and how to reach a verdict. | 34 | 13 |
| `rules/process/working-with-an-agent.md` | Working with an agent: How to brief, correct and verify an agent that builds UI. | 31 | 6 |
| `rules/process/prototype-to-production.md` | Prototype to production: What a demo needs before it can ship, and how to hand it over. | 22 | 7 |

Quick tells:
- grep finds linear-gradient or background-clip: text with purple, violet or indigo stops
- Three or more sibling cards with identical icon, heading, blurb structure form the main layout
- Uppercase letter-spaced eyebrow above each heading, or 01/02/03 on items with no order
- One border-radius, one soft shadow and padding: 24px on every container
- The same fade-and-rise entrance class on every section
- Stats, testimonials or logos that trace to no source
- A review with no file:line or selector, no severity and no not-checked list
- "Build passes" or "no issues found" offered as proof with no capture and no stated scope
- A product preview built from styled divs, or version strings, clocks and status dots that report nothing
- A verdict that says "close enough", "mostly there" or "pass with notes"
