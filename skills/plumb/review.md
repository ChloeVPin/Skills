# Review mode

Read-only. Do not edit source files in this mode.

## Procedure

1. Scope. State what you will review (files, routes, components) and what you will not.
2. Load the topic files that match the scope, plus `tells.md`.
3. Gather evidence. Read the code. If you can render the UI, do, and wait for it to settle before judging. Check every state you can reach: default, hover, focus, active, disabled, loading, empty, error; narrow and wide; light and dark.
4. Record findings. Each one cites a rule ID and a location. No rule, no finding. No location, no finding. Do not report `opinion` rules as findings unless the user asked for a taste critique; list them separately as suggestions.
5. Do not pad. If the work is sound, say so. There is no minimum number of findings.
6. A consistent project convention is not a finding. A one-off deviation from the project's own convention is.

## Finding format

One line per finding, grouped by file, most severe first:

`path/file.tsx:42  MOT-13  medium  exit 250ms equals enter 250ms -> exit 180ms`

Severity:
- **high**: breaks a `must` rule, or blocks or misleads a user. A broken `std` rule on accessibility is always high.
- **medium**: breaks a `should` rule in a place users will notice.
- **low**: polish.

Confidence, added when it is not obvious:
- `rendered`: seen in a running page.
- `code`: read in source only.
- `inferred`: likely from context, not confirmed.

## Report

1. Verdict: `block`, `needs changes` or `approve`, in one line.
2. Coverage table: each area in scope and whether it was reviewed in code, reviewed rendered, or not verified. Never leave an uninspected area out of the table.
3. Findings in the format above.
4. Considered and rejected: things that looked like findings and were not, with the reason. This shows the review was not mechanical.
5. Next step: the single most valuable fix.

Keep prose out of the findings list. Offer `plumb fix` at the end; do not start fixing unasked.
