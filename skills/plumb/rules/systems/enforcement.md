# Design systems: Enforcement
A rule a machine checks holds every time; a sentence holds only when someone reads it.

- **SYS-48** `must` `consensus` Move every rule that code can detect into a lint rule, type, test or CI check.
  values: Test: if a reviewer needs more than a minute to spot the violation, automate it
  why: A check runs on every change, while prose is skipped when the reader is busy or the context is full.
  check: For each written rule ask what command verifies it; rules with a command belong in CI.
  unless: Judgement calls that no pattern can match stay in prose.
- **SYS-49** `should` `practice` Enforce the system with a raw-value rule and a restricted-import rule, failing the build once the code is clean.
  values: New rule: warn and report the count; when the count is zero, set to error and run CI with --max-warnings=0. Adopt per directory; before adopting, count raw values against token references and report the most repeated raw values
  why: Written guidance goes stale, and a rule that is red from day one gets switched off.
  check: CI output names both rules; a planted violation fails the build.
  unless: Raw HTML elements where a system component exists: keep at warn, with a required gap reference on any disable comment.
- **SYS-50** `should` `practice` Write each lint and refusal message as what to use instead and what to do when it does not fit.
  values: 'Use an icon from @acme/icons. No match? Log the gap in GAPS.md and do not substitute.'
  why: A bare prohibition makes an agent swap one forbidden option for another.
  check: Read every custom rule message; each names a replacement with its import path and a fallback step.
- **SYS-51** `should` `practice` After adding a lint rule, plant a violation and confirm the rule reports it.
  why: A rule that never fires gives false assurance.
  check: Create a file with one violation, run the linter, see the rule's name in the output, delete the file.
