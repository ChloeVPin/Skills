# Design systems: Changing the system
A shared component has many consumers, so each change states its type, proves it and leaves a path forward.

- **SYS-39** `should` `practice` Declare one type for each system change before coding: create, refine, extend or refactor.
  values: Refine: visual only. Extend: additive API only. Refactor: identical DOM and API.
  why: A declared type stops unrequested improvements and gives each change evidence that can be checked.
  check: Refactor: render every example on base and branch and diff the HTML. Extend: diff the public types; every changed line is an addition.
- **SYS-40** `should` `practice` Count a component's consumers before changing it and scale the evidence to that count.
  values: 0 to 10 consumers: standard checks. 11 to 50: screenshots of 3 consumers. Over 50: 5 consumers and a human sign-off.
  why: A change to a component used twice differs in risk from one used three hundred times.
  check: Count imports of the component; attach before and after views of representative consumers with real content.
- **SYS-41** `should` `practice` Render every documented example in each theme and pixel-diff it against the main branch.
  values: maxDiffPixelRatio: 0.001; snapshots generated in the CI container
  why: Overrides merged without notice and token changes show up only in rendered output.
  check: The visual regression job runs on every change to tokens or shared components and fails on any diff.
- **SYS-42** `should` `std` Version the system with semver, tag each release and keep a changelog that marks breaking entries.
  values: Patch: fixes. Minor: additions. Major: renamed props, removals, changed behaviour. Prefix: 'BREAKING:'. One line per touched component.
  why: The version number tells consumers how risky an upgrade is, and the changelog tells them why.
  check: Check each release tag has changelog entries and that any removed or renamed export bumped the major version.
- **SYS-43** `should` `std` Deprecate with a replacement, a migration path and a dated removal; never delete outright.
  values: /** @deprecated Use Button from '@/components/ui/button'. Removed in 3.0. */; keep working for one minor cycle; ship a codemod or shim
  why: Removing something without a path strands consumers and leads them to fork.
  check: Every @deprecated tag names a replacement and a removal version.
- **SYS-44** `must` `consensus` Edit the source and rerun the generator; never edit generated files by hand.
  values: CI: run the generator, then git diff --exit-code on its output; a pre-edit hook that refuses generated paths; a file is generated if it has a do-not-edit header, sits in generated/, dist/ or build/, is gitignored, or is written by a package script; generators sort output and add a generated-by header so a second run gives no diff
  why: Hand edits vanish at the next regeneration, and stale output misleads everyone who searches it.
  check: Run the generator locally; the working tree must stay clean.
- **SYS-45** `should` `practice` Read an existing design system file before regenerating it, and never overwrite it without the owner's approval.
  values: Offer refresh, merge or overwrite; default to merge
  why: Regeneration discards decisions that a person made on purpose.
  check: Check for an existing file before writing; the write path requires an explicit flag or confirmation.
- **SYS-46** `should` `practice` During cleanup, apply only exact token matches and list every other swap for review.
  values: Grade each proposal: exact, within tolerance (2px or a colour difference of 2 or less), or gap; keep state prefixes and opacity
  why: A swap to a near value, or a raw element replaced by a component, is a visual change in disguise.
  check: The cleanup diff contains exact swaps only; a separate list holds the rest.
- **SYS-47** `should` `practice` Name the system's owner, who may contribute and how changes are proposed, reviewed and released.
  values: Lifecycle: proposal with use case, triage for duplication, design, review, build and test, versioned release
  why: Systems fragment when nobody can say who decides.
  check: The repository states an owner and a contribution path in a file the root agent file links to.
- **SYS-121** `should` `practice` Admit a new component only with evidence that several teams need it and that nothing existing covers it.
  values: Proposal: useful, unique. Before publishing: usable (researched with representative users, including disabled people), consistent, versatile (tested across browsers, devices and assistive technology)
  why: GOV.UK accepts proposals that are useful and unique, then publishes only what is usable, consistent and versatile.
  check: Each proposal links examples from more than one product and names the component it would duplicate, if any.
