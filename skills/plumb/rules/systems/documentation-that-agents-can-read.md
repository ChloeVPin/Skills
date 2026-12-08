# Design systems: Documentation that agents can read
An agent builds from what it can load and paste, so the system's answers live in the repository in a fixed place and form.

- **SYS-52** `must` `consensus` Keep a DESIGN.md at the repository root and tell agents to read it from AGENTS.md.
  values: AGENTS.md: 'Before building or changing UI, read DESIGN.md.'
  why: A design file that no agent loads changes nothing.
  check: Both files exist, and the root agent file contains the pointer.
- **SYS-53** `should` `consensus` Structure DESIGN.md as token front matter followed by prose sections in a fixed order.
  values: YAML keys: version, name, description, colors, typography, rounded, spacing, motion, components; omitted lists sections left out on purpose. Section order: Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Motion, Voice & Content, Components, Do's and Don'ts. Omit sections that do not apply. Use the spec's heading names or listed aliases only. Exact values live in the front matter and rationale in the prose. The format is alpha; recheck on upgrade.
  why: A predictable order lets agents and parsers find values and intent without reading the whole file.
  check: Lint the file with a design-document linter, or check the heading order with a script.
- **SYS-54** `should` `consensus` Open DESIGN.md with one or two sentences on the intended feel and what the product must not feel like.
  values: 'Quiet, editorial, code-first: a precise developer tool with no marketing gloss.'
  why: A stated character lets an agent settle choices the tokens do not cover.
  check: The Overview section exists, is under about 60 words and names at least one thing to avoid.
- **SYS-55** `must` `consensus` List every semantic token with its value per theme, its use and what it must not be used for.
  values: | text-muted | #6B7280 | #9CA3AF | Captions, metadata, helper text. Never for disabled states. |; describe where and why the token is used, then give the exact value in parentheses; state each value once in one colour format
  why: Values alone document a palette, while the usage note records the decision.
  check: Every row in the token table has a non-empty usage cell.
- **SYS-56** `should` `consensus` Generate token tables from the token source and write only the usage notes by hand.
  values: Extract from custom properties, theme config and token JSON; ask the owner for the qualitative text
  why: Generated values cannot drift from the code, and intent is the only part a script cannot extract.
  check: Regenerate the tables in CI and fail on a diff.
- **SYS-57** `must` `consensus` Write each agent rule as a yes-or-no condition, a number, a pattern or an explicit list.
  values: Lint agent files for: appropriate, expected, if needed, use your judgment, looks fine, prefer, try
  why: Vague wording can be satisfied by almost any output.
  check: rg -n -i -w -e appropriate -e 'if needed' -e 'use your judgment' -e 'looks fine' over agent files returns nothing.
  unless: Graded keywords such as MUST, SHOULD and MAY are fine when the condition itself is checkable.
- **SYS-58** `should` `practice` Write rules for a class of components, neither for one instance nor as a universal ban.
  why: Instance rules protect one component, and universal rules break legitimate cases.
  check: Each rule names a category, such as raised surfaces or destructive actions, and the token or value it takes.
- **SYS-59** `should` `consensus` Record only what an agent gets wrong by default.
  values: Test: delete the rule and rerun a sample task; keep it only if the output gets worse; outside the overview, delete any sentence that changes no implementation choice
  why: Rules that restate what the code already shows cost context and dilute the ones that matter.
  check: Review the file for rules with no observed failure behind them.
- **SYS-60** `should` `practice` When a rule is broken again, tighten it or move it to a stronger mechanism; never add a duplicate.
  values: Ladder: failing check, hook, script, agent-file line, skill
  why: A rule that was violated was too weak, and repeating it changes nothing.
  check: Search the rules for two entries on the same subject; merge them and surface contradictions to the owner.
- **SYS-61** `should` `practice` Keep one vendor-neutral root agent file that is short and routes to path-scoped rules.
  values: AGENTS.md holds the facts; CLAUDE.md is the single line @AGENTS.md; rules carry a paths or globs scope
  why: Per-tool copies drift, and an agent holding every rule at once follows none of them well.
  check: Diff tool-specific agent files; they contain only imports or links.
- **SYS-62** `should` `practice` Name components and tokens in the rules file as code the agent can paste.
  values: A need-to-component table with import path and key props; a role-to-token table; one example per core component copied from a real call site
  why: Prose about 'our primary colour' does not help, and a token name does.
  check: The file contains code spans for at least half of the core components and colour tokens.
- **SYS-63** `should` `consensus` Give each component a machine-readable record with usage, when not to use it, and a status from a closed list.
  values: status: missing | experimental | needs-review | stable | deprecated; fields: name, type, usage, replacedBy, issue; a component contract also declares tokens, props, states, slots, accessibility and platforms
  why: The when-not note stops an agent picking the wrong one of two neighbours, and free-text statuses break queries.
  check: A generator validates every record and CI fails when a component has none.
- **SYS-64** `should` `consensus` Render documentation examples from real example files, with no hand-written code samples.
  values: One example per real usage, named after the usage; a UI-kit preview page built from the real components, with props tables from their types, kept out of navigation and marked noindex
  why: Pasted snippets drift from what actually renders.
  check: rg -n '^\s*```(tsx|jsx)' docs/ returns nothing.
- **SYS-65** `should` `consensus` Move design decisions out of chat, design-file comments and hosted docs into the repository, with reason and date.
  values: A decision log row: decision, rationale, date, link to the original discussion
  why: An agent working in the code cannot read them, and the reason lets later readers judge whether a decision still holds.
  check: Grep for comments such as 'ask design'; each becomes a rule or a logged gap.
- **SYS-66** `should` `practice` Ship usage guidance inside a published library's package.
  values: README, types, doc comments on each export, and a guidance file listed in the package's files
  why: A guidance file at the library's own repository root never reaches an agent working in a consuming project.
  check: Unpack the published package and confirm the guidance file and doc comments are present.
- **SYS-67** `must` `consensus` Tell agents what to do when the system has no answer: record the gap and stop, never improvise.
  values: A gaps file or issue label; a catalogue entry with status missing and a linked issue; mark the unknown as TBD, or build a declared stand-in from existing parts; never invent a token name
  why: Most systems say what to use and leave the missing case open, which is where agents invent.
  check: The root agent file contains the gap instruction and names where gaps are logged.
- **SYS-68** `consider` `practice` State in DESIGN.md which source wins when two rules conflict.
  values: Example order: accessibility, then platform convention, then the design file, then imitation of a reference; open the file with usage fit, agent priority rules and the source conflict policy
  why: Without a stated order an agent resolves conflicts at random.
  check: The file has a conflict section listing the order.
- **SYS-69** `should` `consensus` Define tokens before building, and write the design document from what was actually built.
  values: Before: type roles, spacing, palette, radii, shadows, motion. After: record decisions and measured component patterns.
  why: Tokens set first prevent one-off values, while a rulebook written ahead of the work describes wishes.
  check: Every statement in the document matches the current code.
- **SYS-99** `should` `practice` When reconstructing DESIGN.md from a live site or brand book, record only values with evidence, and mark each as mapped or inferred.
  values: ledger row: role, value, source, scope, recurrence, confidence; promote a computed style only when a loaded declaration or custom property agrees, or it recurs for the same role; sample up to 3 templates at desktop and mobile widths; a site-wide rule needs 2 templates; usually inferred from a brand book: type scale, spacing scale, radii
  why: A guessed value written as fact gets copied into every later build.
  check: Every token in the file traces to a ledger row with a source. Low-confidence rows are absent.
- **SYS-100** `should` `practice` In DESIGN.md front matter, reference tokens from components with brace paths, and never let primitives reference each other.
  values: backgroundColor: "{colors.primary}"; rounded: "{rounded.sm}"; variants as sibling keys: button-primary, button-primary-hover; component fields: backgroundColor, textColor, typography, rounded, padding, size, height, width (unknown fields lint as warnings); motion has its own token group; shadows and focus rings go in prose; a flat name and a nested path that flatten to the same name are an error
  why: Brace references keep one value per token, so a parser can resolve and export every component.
  check: Parse the front matter and resolve every {path}. Fail on an unresolved path or a literal repeated inside a component.
- **SYS-101** `should` `practice` Lint DESIGN.md and run one token export for the repository's target, and fail on any empty category.
  values: lint: npx @google/design.md lint DESIGN.md; broken-ref is an error; contrast-ratio warns under 4.5:1; export --format css-tailwind (Tailwind v4 @theme), json-tailwind (v3) or dtcg; any CSS colour format is accepted, hex #RRGGBB recommended
  why: An export can exit with code 0 while emitting nothing for a malformed group.
  check: Count emitted tokens per populated front-matter group. A group with zero output fails.
- **SYS-102** `consider` `opinion` Write each agent rule with a stable id, a level, the instruction, a because clause and a wrong and right code pair.
  values: 'tokens-only MUST reference tokens by role, never hex, because a raw value keeps its light colour in the dark theme'; cut a rule that no snippet can violate; sharpen a rule whose opposite sounds equally fine
  why: The consequence lets an agent judge edge cases, and the code pair removes doubt about what counts as a violation.
  check: Each rule has the five parts, and each wrong example fails the matching lint or review check.
- **SYS-103** `consider` `opinion` Document each component in one fixed order: description, examples, variants, states, props, usage, accessibility, tokens, related.
  values: usage holds when to use, when not to use with the alternative component named, rules, content and limits; state limits as numbers below a measured breaking point or mark them not measured; write only from code, stories and real call sites, and log apparent bugs as defects
  why: A fixed order lets a reader or agent jump to the same place on every component page.
  check: Lint component docs for the nine headings in order.
- **SYS-104** `should` `practice` Once a design file is locked, record any page-level difference in a Variants section of that file, never as a local override.
  why: A local override is invisible to the next page, which then diverges again.
  check: Diff page styles against the tokens file. Each difference maps to a named entry under Variants.
