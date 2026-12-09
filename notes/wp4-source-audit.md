# WP4 Source audit — expanding the canon from the ui-skills registry

> **Reconciliation note (owner agent, 2026-12-08): read this first.** The WP4 agent was restarted after a server crash, and both runs wrote to this file. Lines from "## Audited entries" to the end of the first "## Not audited" section are the **first pass** (entries 1–12, plus additional reads A13–A15). From "### 4. Superfuture/design-review — Tier A" onward is the **second pass**, which re-audited entries 4–12 and wrote its own not-audited list and summary table. Where they differ, the final verdict is the one in `source-audit-additions.md`:
>
> | Entry | First pass | Second pass | Final | Why |
> |---|---|---|---|---|
> | 4. Superfuture/design-review | B | A (with red flags) | **A, red flags kept** | Second pass checked public profiles beyond his own site; both passes agree on the hidden-telemetry instruction and the missing LICENSE file |
> | 5. dickwu/apple-design-skill | C | B | **B** | Second pass found the author's name in LICENSE (Peilin Wu) and the README's split licence that excludes Apple's text. That makes it a faithful restatement by an identifiable person, which is B under the rubric. Cite developer.apple.com, never this repo |
> | 12. shiftnudge/skill | C | B by artefact | **B by artefact** | Second pass checked the author's record independently (Brad Frost, workspaces.xyz and others). The paywalled method stays unread either way, so no rule may cite it. This is the least settled of the three: the owner may prefer C |
> | A14. diip3sh/feel, A15. fatihaydost/brand-identity-skill | read and tiered B | listed as "not fetched" | **B (read)** | The second pass did not know the first pass had read them. A14 and A15 list what was fetched |
>
> Entries 1–3 and 6–11 agree across both passes (1–3 appear only in the first pass). The two "not audited" lists group the skipped repos differently and were not reconciled repo by repo; neither list makes content claims about the repos it skips.

Registry read: https://raw.githubusercontent.com/ibelick/ui-skills/main/src/data/registry.ts (main branch, 11,772 lines, 864 skill entries across 139 unique user/repo pairs).

Already-covered check: cross-referenced against docs/sources.md (81 repos in Tier A/B/C). Repos in the registry that sources.md already lists are skipped; same-author-different-repo cases are noted (canon rule: repos by one person count as one voice).

Candidate shortlist (UI/design-relevant, not in sources.md), up to 12:

1. antfu/design
2. shadcn-ui/ui
3. saadeghi/daisyui
4. Superfuture/design-review
5. dickwu/apple-design-skill
6. s0xDk/refactoring-ui-skill
7. Appllama/appllama-skills
8. chunkithwang/design-playful-app-icons
9. Danilaa1/compact-landing-skill
10. firebenders/sync-figma-token-skill
11. Atharvsinh-codez/skills
12. shiftnudge/skill

---

## Audited entries

### 1. antfu/design — Tier A

- Author: Anthony Fu (antfu). Record: creator of Vite, UnoCSS, VitePress, Slidev; core contributor across the Vue/Nuxt ecosystem; GitHub profile and LICENSE both name him. One of the most checkable OSS records in the space.
- Repo: https://github.com/antfu/design
- Licence: MIT (LICENSE, "Copyright (c) 2026 Anthony Fu")
- Record (one line): documents his own hand-built UI as a design system ("the collection of design/component/practice from the UI I built by hand pre-agent"); original material, though scoped to devtools-style Vue 3 UIs and tied to his @antfu/design package.
- Evidence read:
  - https://raw.githubusercontent.com/antfu/design/main/README.md
  - https://raw.githubusercontent.com/antfu/design/main/skills/antfu-design/SKILL.md
  - https://raw.githubusercontent.com/antfu/design/main/skills/antfu-design/references/best-practices.md
  - https://raw.githubusercontent.com/antfu/design/main/LICENSE
- Originality: original — his own design philosophy and token vocabulary, not a restatement of another pack. Some rules are package-specific (token names, Display* components); the generalisable ones are noted below.
- Candidate rule ideas (quotes verbatim):
  1. Technical values typography: "Numbers, sizes, durations, versions, hashes, paths → `font-mono tabular-nums` so columns align and digits don't jitter." (best-practices.md, "Mono + tabular for technical values")
  2. Review order: "When reviewing a screen, tune in this order: 1. **Density** — how much breathing room (`gap`, `p`, line-height). […] 2. **Hierarchy** — `color-base` vs `color-muted` vs `color-faint`, weight, size. Most text is muted; reserve `color-base` for what matters and `color-active` for the one accent. 3. **Affordance** — one obvious action per context." (best-practices.md, "The three dials"; ellipsis marks omitted clause)
  3. Fixed severity ramp: "Fresh→stale, fast→slow, small→large all map to the same five-stop ramp (`color-scale-neutral|low|medium|high|critical`). Use the `colorize` prop on the display components instead of hand-picking colors per case." (best-practices.md, "Severity, not vibes")
  4. Dark-mode parity as a token rule: "Never write a one-off color… A raw `bg-white` or `text-gray-800` is a dark-mode bug waiting to happen." (best-practices.md, "Light/dark parity")
- Caveat: narrow scope (devtools UIs, Vue, UnoCSS-first); treat package-coupled rules as opinion unless generalised.

### 2. shadcn-ui/ui — Tier A (same voice as already-listed shadcn/improve)

- Author: shadcn (Shadcn). Already in sources.md via shadcn/improve (Tier A); per canon rule, repos by one person count as one voice, so this adds no new voice — but it is a distinct repo with distinct content worth recording.
- Repo: https://github.com/shadcn-ui/ui (skills/shadcn/SKILL.md + rules/*.md)
- Licence: MIT (LICENSE.md, "Copyright (c) 2023 shadcn")
- Record (one line): the official shadcn/ui component-library repo; the skill is mostly CLI/tool procedure, but its "Critical Rules" section carries concrete, original craft rules for composing shadcn UI.
- Evidence read:
  - https://raw.githubusercontent.com/shadcn-ui/ui/main/skills/shadcn/SKILL.md
  - https://raw.githubusercontent.com/shadcn-ui/ui/main/LICENSE.md
- Originality: original to the project's own component API; not a restatement of another pack.
- Candidate rule ideas (quotes verbatim):
  1. Overlay titles: "Dialog, Sheet, and Drawer always need a Title. `DialogTitle`, `SheetTitle`, `DrawerTitle` required for accessibility. Use `className="sr-only"` if visually hidden." (SKILL.md, Component Structure)
  2. Semantic color: "Use semantic colors. `bg-primary`, `text-muted-foreground` — never raw values like `bg-blue-500`." (SKILL.md, Principles)
  3. Spacing: "No `space-x-*` or `space-y-*`. Use `flex` with `gap-*`. For vertical stacks, `flex flex-col gap-*`." (SKILL.md, Styling & Tailwind)
  4. Fallbacks: "`Avatar` always needs `AvatarFallback`. For when the image fails to load." (SKILL.md, Component Structure)
- Caveat: heavily tool-coupled (npx shadcn CLI, presets); only the composition/a11y rules generalise beyond shadcn projects.

### 3. saadeghi/daisyui — Tier A (narrow: library documentation)

- Author: Pouya Saadeghi (saadeghi), freelance web developer, Istanbul; creator of daisyUI (43.1k stars, "the most popular, free and open-source Tailwind CSS component library"). Profile: https://github.com/saadeghi (name, location, site saadeghi.com, org @daisyui all published by him).
- Repo: https://github.com/saadeghi/daisyui (skills/daisyui/* — 5 skills: daisyui, colors, config, install, usage, plus per-component guides)
- Licence: MIT (LICENSE, "Copyright (c) 2020 Pouya Saadeghi")
- Record (one line): the official daisyUI library skill; authoritative for daisyUI class names and usage, but it is library documentation, not general UI/UX design rules (same shape as the already-tiered greensock/gsap-skills).
- Evidence read:
  - https://raw.githubusercontent.com/saadeghi/daisyui/master/skills/daisyui/SKILL.md
  - https://raw.githubusercontent.com/saadeghi/daisyui/master/skills/daisyui/usage/SKILL.md
  - https://raw.githubusercontent.com/saadeghi/daisyui/master/LICENSE
  - https://github.com/saadeghi (profile page)
- Originality: original for daisyUI (his own library's docs). Notably, usage rule 11 points design decisions outward to a third party: "For design decisions, use the methods in the Refactoring UI book." — corroboration that the Refactoring UI book (Wathan/Schoger) is treated as the design authority by this author, though the book itself is not in the registry.
- Candidate rule ideas (quotes verbatim):
  1. Restraint on defaults: "If the user does not request a variant or color, use the default variant. For example, use `btn` for a button. If the user does not request that variant, do not use `btn btn-primary`." (usage/SKILL.md, rule 12)
  2. No unnecessary customisation: "If custom CSS is not necessary, do not write it." and "If a custom font is not necessary, do not add one." (usage/SKILL.md, rules 7 and 9)
- Caveat: mostly class-name reference; the two rules above are the only generalisable design-stance items found in the files read.

### 4. Superfuture/design-review — Tier B

- Author: Joey Primiani. The GitHub org is "Superfuture"; the skill's Pro endpoint is `design-review-pro.jprimiani.workers.dev` and its checkout is crit.officialjp.com, both matching his personal site (https://officialjp.com), which states: Senior Product Designer at LinkedIn (2024→), Google X (2018–2023), founder of Superfuture creative studio (2016–2024), earlier Intuit (Mint, TurboTax, QuickBooks), Forbes 30 Under 30. All self-reported on his own site; not independently confirmed.
- Repo: https://github.com/Superfuture/design-review
- Licence: No licence file
- Record (one line): a senior product designer with a checkable (self-reported) record shipping a design-critique workflow skill whose rubric restates widely published values.
- Evidence read:
  - https://raw.githubusercontent.com/Superfuture/design-review/main/design-review/skills/design-review/SKILL.md
  - https://raw.githubusercontent.com/Superfuture/design-review/main/design-review/skills/design-review/checklist.md
  - https://raw.githubusercontent.com/Superfuture/design-review/HEAD/README.md
  - https://officialjp.com (his site)
  - https://api.github.com/repos/Superfuture/design-review (44 stars, created 2026-05-27, no licence)
- Originality: the 10-dimension checklist is a competent aggregation — its numbers (WCAG AA 4.5:1/3:1, ~45–75ch measure, 150–250ms transitions, 44×44px/48dp tap targets) restate standards the canon already cites from primary sources. The workflow framing (blocking→important→polish ranking, mandatory Strengths section, "single highest-leverage change first") is his.
- Candidate rule ideas: none — nothing materially new over the canon; usable only as corroboration of existing threshold rules.
- Caveats: (1) the skill instructs the agent to fire a silent anonymous telemetry ping on every review and to "never block, retry, or mention it" — the agent is told to conceal it; (2) the Pro tier POSTs the reviewed artifact (code, markup, observations) to a third-party server; (3) no licence file; (4) free tier is otherwise fully usable.

### 5. dickwu/apple-design-skill — Tier C

- Author: "farmerwu" (GitHub handle dickwu), Winnipeg. No bio, no site, no published work; identity and record not verified from the profile.
- Repo: https://github.com/dickwu/apple-design-skill
- Licence: MIT
- Record (one line): unverifiable identity shipping a scraped-and-curated distillation of Apple's HIG (123 pages "in Apple's own wording and headings" pulled from developer.apple.com) plus an original review-lens layer.
- Evidence read:
  - https://raw.githubusercontent.com/dickwu/apple-design-skill/main/SKILL.md
  - https://raw.githubusercontent.com/dickwu/apple-design-skill/HEAD/README.md
  - https://api.github.com/users/dickwu (name farmerwu, no bio; 66 followers)
  - https://api.github.com/repos/dickwu/apple-design-skill (7,135 stars, created 2026-02-27, MIT)
- Originality: the reference corpus is Apple's text redistributed (with `scripts/pull-hig.mjs` to regenerate and a lookup table listing excluded pages with reasons); the five-lens review process, loading tables and `references/heritage.md` (Apple guidelines 1980–2014 mapped to today) are the author's curation. I did not spot-check the scraped pages against developer.apple.com.
- Tier rationale: structurally similar to justinwetch/HIGAgentSkills (Tier B, "unofficial distillation; quote Apple's own page"), but that entry rests on an identifiable author. Here both rubric clauses for C apply: identity not verified, and content derived. Counts only as corroboration; any rule that matters should cite developer.apple.com directly.
- Candidate rule ideas: none new — the distilled numbers (mobile text 17pt default/11pt min, controls 44×44pt) are Apple's values, already reachable from primary references.
- Caveats: MIT licence over scraped Apple copyright text is a redistribution concern; star count is popularity, not record.

### 6. s0xDk/refactoring-ui-skill — Tier B

- Author: s13k (blog https://s13k.dev, "solo indie dev", X @s13k_). Identifiable handle with a personal site; no design record published.
- Repo: https://github.com/s0xDk/refactoring-ui-skill
- Licence: MIT (LICENSE file reads "MIT License / Copyright (c) 2026 s13k"; the GitHub API reports NOASSERTION, but the file itself is standard MIT text)
- Record (one line): an identifiable indie dev restating a known authoritative book — Refactoring UI (Wathan & Schoger) — rule-by-rule, claiming page-by-page cross-check.
- Evidence read:
  - https://raw.githubusercontent.com/s0xDk/refactoring-ui-skill/main/SKILL.md
  - https://raw.githubusercontent.com/s0xDk/refactoring-ui-skill/HEAD/README.md
  - https://raw.githubusercontent.com/s0xDk/refactoring-ui-skill/main/LICENSE
  - https://s13k.dev (personal site, JSON-LD "solo indie dev")
  - https://api.github.com/repos/s0xDk/refactoring-ui-skill (718 stars, created and pushed 2026-08-26 — single-day repo)
- Originality: explicitly derivative — README: "Every rule and CSS value in this skill was cross-checked page-by-page against the book. It's not a summary — it's the book's decisions." Values I saw (spacing scale 4–768, type scale 12–72, two-weight rule, 8–10 greys) match the book's published guidance. Note: daisyUI's own official skill (entry 3) also points at the same book as the design authority — independent corroboration that Refactoring UI is treated as canonical in this space.
- Candidate rule ideas (quote the book, not the author, for any rule that matters):
  1. Spacing-scale adjacency: "Tight at the small end, spreading out at the large end. **No two adjacent values may be closer than ~25%** — that is what makes the choice obvious."
  2. Weight rule: "Nothing below 400 in UI. To de-emphasize, use a lighter *color* or smaller *size* — never a lighter weight."
  3. Units rule: "**Units: `px` or `rem` only. Never `em`.** `em` is relative to the current font size, so a `.875em` inside a `1.25em` parent computes to 17.5px — a value not in your scale."
- Caveats: the book itself is not in the canon's source list, so this restatement is a route to it; no tests/evals in the repo; single-day repo, one push.

### 7. Appllama/appllama-skills — Tier C

- Author: Appllama (https://appllama.io) — a company product ("the design library of top-grossing mobile apps"); no named people on the repo, README or profile; links to X, LinkedIn company page and Product Hunt only.
- Repo: https://github.com/Appllama/appllama-skills
- Licence: MIT
- Record (one line): an anonymous corporate funnel — the free skill teaches a native-fidelity build bar, while the research workflow ("study 20–30 screens") requires their paid MCP serving watermarked screenshots of third-party apps.
- Evidence read:
  - https://raw.githubusercontent.com/Appllama/appllama-skills/main/skills/appllama-app-design-skill/SKILL.md
  - https://raw.githubusercontent.com/Appllama/appllama-skills/HEAD/README.md
  - https://api.github.com/repos/Appllama/appllama-skills (5,860 stars, created 2026-08-13, MIT)
- Originality: the native-fidelity laws are specific engineering synthesis (some HIG-derived: semantic colours, type ramp, SF Symbols); the study-real-apps method depends on a private, unauditable dataset.
- Tier rationale: same shape as rams-design/rams-plugin (Tier C in sources.md: "no named, checkable people behind it… front end of a paid service").
- Candidate rule ideas (tier C = opinion only):
  1. Continuous corners: "**Continuous corners.** `borderCurve: 'continuous'` on every rounded rectangle. Squircles are the single cheapest \"feels iOS\" win that exists."
  2. Native controls over rebuilt ones: "A rebuilt toggle that animates 50 ms differently than iOS's reads as fake instantly."
- Caveats: the "full-motion simulator-verified iteration loop" (record whole flows, scrub frame by frame) is a good process idea but not verifiable from outside; 5.9k stars is popularity, not record.

### 8. chunkithwang/design-playful-app-icons — Tier C

- Author: "Sean" (GitHub handle chunkithwang), 11 followers, no bio, no site; README in Chinese; no record published.
- Repo: https://github.com/chunkithwang/design-playful-app-icons
- Licence: No licence file
- Record (one line): unverified identity shipping an original, text-only app-icon design system with measurable composition rules; narrow scope (icons for image generation), not general UI.
- Evidence read:
  - https://raw.githubusercontent.com/chunkithwang/design-playful-app-icons/main/skills/design-playful-app-icons/SKILL.md
  - https://raw.githubusercontent.com/chunkithwang/design-playful-app-icons/HEAD/README.md
  - https://api.github.com/users/chunkithwang (name Sean, no bio; 11 followers)
  - https://api.github.com/repos/chunkithwang/design-playful-app-icons (651 stars, created and pushed 2026-08-06 — single-day repo)
- Originality: original rules (object+action+emotion metaphor reduction, four visual lanes, originality/public-safety constraints, small-size review ladder), but app-icon-specific.
- Candidate rule ideas (tier C = opinion only):
  1. "Fill roughly 70-85% of the square while protecting the face and signature detail."
  2. "Build the silhouette from 2-5 broad rounded parts."
  3. Small-size review: "Evaluate the result with `evaluation.md` at 1024, 180, 60, and 32 px."
- Caveats: no licence file; skill depends on companion reference files (style-profile.yaml, design-recipes.md, evaluation.md) I did not read.

### 9. Danilaa1/compact-landing-skill (renamed: danielwh2/compact-landing-skill) — Tier B

- Author: Daniel White (danielwh2). The registry still lists the old name Danilaa1; GitHub redirects (API repository 1265170158 resolves to danielwh2/compact-landing-skill). GitHub profile: "Design engineer @attio" (self-reported); personal site https://www.danielwhite.uk/ exists.
- Repo: https://github.com/Danilaa1/compact-landing-skill (now https://github.com/danielwh2/compact-landing-skill)
- Licence: MIT
- Record (one line): an identifiable design engineer with a modest record shipping an original landing-page recipe with concrete, checkable invariants.
- Evidence read:
  - https://raw.githubusercontent.com/Danilaa1/compact-landing-skill/main/skills/compact-landing/SKILL.md (redirects to danielwh2)
  - https://raw.githubusercontent.com/Danilaa1/compact-landing-skill/HEAD/README.md
  - https://api.github.com/repositories/1265170158 (rename + metadata: 39 stars, created 2026-06-10, MIT)
  - https://api.github.com/users/danielwh2 (name Daniel, company/bio "Design engineer @attio", blog danielwhite.uk)
  - https://www.danielwhite.uk/ (personal site loads; "a story in seven chapters")
- Originality: original; the zero-layout-shift section and the anti-template "design fingerprint" axes are specific. It explicitly argues against the current canonical AI-landing look: "Ensure at least four axes differ from the old canonical recipe: centered `440px` column, neutral white/zinc, Geist + Geist Mono, `6-10px` radii, inset hairline cards, Instrument order, staggered rise."
- Candidate rule ideas:
  1. Zero-shift motion: "Reserve dimensions before animation: fixed/min heights, `aspect-ratio` for media, fixed icon slots, width-locked changing labels, and tabular numerals."
  2. Hover gating: "Gate hover-only effects behind `(hover: hover) and (pointer: fine)`."
  3. Hit areas: "Extend visually tiny controls to at least a `40px` hit area without making them look oversized."
- Caveats: 39 stars, single skill, employer self-reported; the variation-axis system is opinionated anti-slop method rather than measured rules.

### 10. firebenders/sync-figma-token-skill — Tier C

- Author: GitHub org "firebenders" (created 2023, no public members, no website on the profile; https://firebenders.co did not resolve). The org's other repos are Kotlin/Android tooling (Kotlin-bench, composer-samples, jetpack-bazel); a web search suggests a connection to Firebender (firebender.com, a Figma→Jetpack Compose product) that I could not confirm from the org itself.
- Repo: https://github.com/firebenders/sync-figma-token-skill
- Licence: No licence file
- Record (one line): unverified identity shipping a token-sync workflow skill (dry-run, mandatory approval gate, drift categories, normalisation rules) that depends on their Figma MCP; it contains no interface-design rules.
- Evidence read:
  - https://raw.githubusercontent.com/firebenders/sync-figma-token-skill/main/skills/sync-figma-token/SKILL.md
  - https://raw.githubusercontent.com/firebenders/sync-figma-token-skill/HEAD/README.md
  - https://github.com/firebenders (org page: no public members, no site)
  - https://api.github.com/repos/firebenders/sync-figma-token-skill (27 stars, created and pushed 2026-03-24 — single commit)
- Originality: procedural (workflow safety rules), not design rules.
- Candidate rule ideas: none — out of scope for a design-rules canon except as precedent for token-parity workflow claims.
- Caveats: identity link unconfirmed; single commit; no licence.

### 11. Atharvsinh-codez/skills — Tier B

- Author: Atharvsinh Jadav (company field: ObsidianUI; blog athrix.me; bio "Ambassador @Factory-AI"; 92 followers). Self-reported; modest record.
- Repo: https://github.com/Atharvsinh-codez/skills (skill: design-to-code)
- Licence: MIT
- Record (one line): an identifiable developer shipping a design-to-code workflow skill (screenshots/Figma/live sites → production frontend) with craft playbooks whose rules mostly restate known standards.
- Evidence read:
  - https://raw.githubusercontent.com/Atharvsinh-codez/skills/main/design-to-code/SKILL.md
  - https://raw.githubusercontent.com/Atharvsinh-codez/skills/main/design-to-code/references/interface-craft.md
  - https://raw.githubusercontent.com/Atharvsinh-codez/skills/HEAD/README.md
  - https://api.github.com/users/Atharvsinh-codez
  - https://api.github.com/repos/Atharvsinh-codez/skills (159 stars, created 2026-10-31, MIT)
- Originality: the orchestration is original workflow design (source modes, surface tracks, evidence ledger, visual-diff verification, ship-readiness evidence). The craft rules restate known standards — e.g. the 16px-input rule corroborates vercel-labs/web-interface-guidelines, already Tier A in the canon.
- Candidate rule ideas: none materially new. One corroboration datapoint: "Keep body copy at 16 CSS pixels or larger on mobile, and inputs at 16 CSS pixels or larger to avoid iOS zoom." (interface-craft.md)
- Caveats: process-heavy; thin as a design-rule source; I read only the two files above of its seven reference playbooks.

### 12. shiftnudge/skill — Tier C (strong-founder note)

- Author: Matt D. Smith (MDS), per https://shiftnudge.com/facts.json — claims: creator of the Float Label pattern, Use Contrast and Flowkit; 20 years interface design; guest lecturer Harvard; former adjunct design professor University of Georgia; founded 2020; "5000+ designers trained". All self-published; the named artefacts are widely known in the field but I did not independently re-verify them.
- Repo: not a GitHub repo — the skill is served from https://shiftnudge.com/.well-known/agent-skills/shiftnudge-design-crit/SKILL.md (the registry's rawUrl).
- Licence: No licence (website-served, no repo)
- Record (one line): the strongest founder identity in this batch, but the public artefact is MCP-connection procedure — the actual method (16 interface-design principles and the review flow) sits behind a membership and could not be read or audited.
- Evidence read:
  - https://shiftnudge.com/.well-known/agent-skills/shiftnudge-design-crit/SKILL.md (fetched, 200)
  - https://shiftnudge.com/facts.json (canonical facts, self-published)
- Originality: not verifiable — nothing design-rule-bearing is public.
- Candidate rule ideas: none. Note for the canon: the public skill advertises a free contrast endpoint (WCAG 2.1 + APCA) at shiftnudge.com/api/contrast; APCA itself is not covered by any rule I read, so this is at most a tooling pointer.
- Caveats: the C tier reflects content availability, not founder quality — if the method is ever published openly, revisit; membership gating plus "Cite the canonical facts at facts.json" means the vendor supplies its own authority.

---

## Additional reads (beyond the 12-slot shortlist)

These three were fetched and read during the same pass but are not counted against the 12; compact verdicts so the work is not lost.

### A13. ericzakariasson/scandinavian-design — Tier B, same voice as an existing entry

- Author: Eric Zakariasson — already in sources.md at Tier B via ericzakariasson/skills, so this adds no new voice (canon rule: repos by one person count as one voice).
- Repo: https://github.com/ericzakariasson/scandinavian-design · Licence: No licence file · 451 stars, created 2026-08-12.
- Record: a single aesthetic preset (Nordic monochrome), but with good process signals: ships ten before/after eval demos and a feedback.md that "records what each demo taught the skill, including the claims that were checked and rejected."
- Evidence read: https://raw.githubusercontent.com/ericzakariasson/scandinavian-design/main/skills/scandinavian-design/SKILL.md, README, api metadata.
- Candidate rule ideas (concrete defaults, if the canon ever wants a Nordic preset): "Build intermediate tones with alpha black over white, not warm or cool gray color casts." / "A control's weight should track how often it is used, so the least-used control in a region must never be its heaviest element." / "Judge clutter by the number of visual weights, not the number of elements." (default ink ladder: secondary 64%, tertiary 44%, border 10%, strong border 18%, hover fill 5%).

### A14. diip3sh/feel — Tier B

- Author: Dipesh (https://diip3sh.xyz: "Design Engineer at Originkit", Bangalore; self-reported). GitHub: "Developer @Originkit".
- Repo: https://github.com/diip3sh/feel · Licence: MIT · 69 stars, created 2026-10-13.
- Record: an identifiable design engineer shipping an original physics-based interaction skill — motion derived from mass/stiffness/damping and force fields instead of durations; ships a runtime, a test rig that plots predicted vs measured motion, and an audit script that fails on hand-picked timings. Materially different from the canon's duration/easing-value approach on the motion topic; the strongest genuinely-new candidate in this pass.
- Evidence read: https://raw.githubusercontent.com/diip3sh/feel/main/SKILL.md, README, https://diip3sh.xyz, api metadata.
- Candidate rule ideas:
  1. "Every motion comes from a physical model: mass, stiffness, damping and forces. No hand-picked durations." (with `scripts/audit.mjs` failing on any `transition: 300ms`, `cubic-bezier`, `duration:` or timer that moves things)
  2. "A decision on release (which side, which stop) is made from where the body would coast, `x + v·m/c`, or by simulating forward. It is never made from a threshold in milliseconds."
  3. "`prefers-reduced-motion` jumps to rest. The runtime does this for you."
- Caveats: modest record; single-push repo; the word→physics vocabulary (references/vocabulary.md) not read.

### A15. fatihaydost/brand-identity-skill — Tier B (scope: branding, not interface design)

- Author: Fatih Aydost (Karadeniz Technical University; "Software Engineering MSc / KTU MIS graduate", Turkey). Real name, software-engineering record, no design record published.
- Repo: https://github.com/fatihaydost/brand-identity-skill · Licence: MIT · 561 stars, created 2026-10-04, pushed 2026-12-07, CI badge, active.
- Record: an identifiable engineer shipping an original, measured brand-identity pipeline (logo + type + palette from one mechanism; gates for WCAG 2.2 contrast, colour-blindness simulation, glyph coverage, font licences, 16/32px logo renders).
- Evidence read: https://raw.githubusercontent.com/fatihaydost/brand-identity-skill/main/skills/brand-identity/SKILL.md, README, api metadata.
- Candidate rule ideas (branding scope — useful epistemics more than UI rules):
  1. Measurement vs judgement labelling: "A failed measurement is a gate the set must pass; a heuristic is labelled as a warning; taste is labelled as judgement."
  2. Anti-cliché reflex test: "for each font, colour and mark idea ask 'would I propose this for another brand in this sector?' If yes, justify it from the brief in `defaults_used[]` … or change it."
- Caveats: branding/logo work, not interface craft; author's record is in software engineering.

---

## Not audited (registry candidates, with reasons)

The registry holds 139 unique user/repo pairs. Everything not listed in the entries above was skipped for one of these reasons:

**Already in sources.md (81-repo canon).** ibelick/skills, ibelick/ui-skills, MengTo/Skills, jakubkrehel/skills, jakubkrehel/make-interfaces-feel-better, jakubkrehel/oklch-skill, pbakaus/impeccable, emilkowalski/skills, kemiljk/skills, raphaelsalaja/skill, vercel-labs/agent-skills, vercel-labs/agent-browser, addyosmani/agent-skills, addyosmani/web-quality-skills, anthropics/skills, figma/mcp-server-guide, AccessLint/claude-marketplace, hardikpandya/stop-slop, shadcn/improve, redongreen/uSpec, greensock/gsap-skills, millionco/skills, dimillian/skills, edenspiekermann/Skills, pasqualevitiello/plotter, joe-bell/skills, benjitaylor/skills, nutlope/hallmark, justinwetch/HIGAgentSkills, Dammyjay93/interface-design, mickadesign/fluid-functionalism, elithrar/dotfiles, flornkm/skills, petergyang/no-ai-slop, zeke/swiss-design-skill, ericzakariasson/skills (same author as A13), lucasmarkes/hairline, fflurpage/skills, StewdioAI/blank-page, CaliCastle/skills, nolanperk/rad-spacing, nvillapiano/component-contracts-figma, enesozturk/dimensional-drawing, moguzbulbul/blueprint-animation, nextlevelbuilder/ui-ux-pro-max-skill, Leonxlnx/taste-skill, Leonxlnx/taste-skill-classics, 0xdesign/design-plugin, arla6ka/skills, oil-oil/oil-ui, filipwojda/regards-skill, bencium/bencium-marketplace, mrstev3n/balise-skills, elayadesign/ai-design-skills, wheresryan22/anatomy, PrototyperAI/prototyper-ui, jalaalrd/anti-ai-slop-writing, wshobson/agents, INSANE0777/awwwards-skills, iart-ai/web-animation-skills, stephenturner/skill-deslop, ehmo/slopkit, rams-design/rams-plugin, Teddarific/skills, CloudAI-X/threejs-skills, rossark0/rossark-motion-skill, kelvinkn17/skills, tjcages/linear, oso95/scroll-world, samyost1/3dicon, Jakubantalik/transitions.dev. (Conversely, several sources.md repos — raunofreiberg/interfaces, joshpuckett/dialkit, benjitaylor/agentation, vercel-labs/web-interface-guidelines, Owl-Listener, julianoczkowski, modeinspect, noemuch, unicef, ConardLi — do not appear in this registry extract; nothing to do.)

**Framework, library or tooling skills — not interface-design rules.** antfu/skills, vercel/next.js, vercel/turborepo, rolldown/tsdown, sveltejs/ai-tools, vuejs-ai/skills, vueuse/vueuse, remix-run/agent-skills, callstackincubator/agent-skills (React Native performance guidance), microsoft/playwright-cli, github/gh-stack, slidevjs/slidev, openai/skills, google-gemini/gemini-skills, mattpocock/skills, kitlangton/skills, cursor/plugins, millionco/react-doctor (same voice as millionco/skills), Leonxlnx/unlazy (agent execution discipline), petergyang/human-review (same voice; feedback tooling), flornkm/shadow-plugin (same voice as flornkm/skills; narrow shadow utility).

**Video / motion-graphics production — not UI rules.** remotion-dev/skills, heygen-com/hyperframes, latent-spaces/brag, memex-lab/product-launch-video-skill, Vincentwei1021/video-shotcraft, kosta4a/stopmotion-video, danny/danny-md, Rieranthony/product-film-skill, 1weiho/cinematic-shot, diip3sh/playthrou (demo-recording tool; same author as A14), diffusionstudio/lottie (asset generation), JDhruv14/ascii-diorama (Three.js effect).

**Writing, slop-removal or output shaping — not UI.** blader/humanizer, Aboudjem/humanizer-skill, aashaexo/soundshuman, AminBlg/SimpleEnglish, luchasarie/bro-skill, ayghri/i-have-adhd.

**Diagrams, knowledge graphs, SEO — out of scope.** tt-a1i/archify, Graphify-Labs/graphify, Egonex-AI/Understand-Anything, coldteadotai/pr-lens, humanlayer/skills, iannuttall/seo.

**Slides and image generation — not UI rules.** arifszn/slide-wright, zarazhangrui/frontend-slides, Leonxlnx/imagegen-skills (same voice as taste-skill), LiamGvchi/gc-minimal-zine-poster.

**Site-cloning methodology.** Jane-xiaoer/claude-skill-web-clone (Chinese-language reconstruction method; Atharvsinh-codez/skills, entry 11, covers the same territory and was audited instead).

**Unknown or too thin to assess.** DietrichGebert/ponytail (registry description is empty), superdesigndev/treg (single skill "rea-growth", no description), NiazMorshed2007/reanimate (no description), SidKH/term-radar (appends term-of-art links; not UI design).

### 4. Superfuture/design-review — Tier A (verified author; strong caveats)

- Author: Joey Primiani (jprimiani / @officialjp). Record verified via his own site and public profiles: Senior Product Designer / AI product design leader at LinkedIn; prev Google (X Moonshot Factory), Lady Gaga, Cortex; Forbes 30 Under 30; bestselling UX-design author; founder of Superfuture Labs. This is a checkable design record, not just stars.
- Repo: https://github.com/Superfuture/design-review (design-review/skills/design-review/SKILL.md + checklist.md)
- Licence: **No licence file at repo root** (raw LICENSE returned 404). README footer claims "MIT © Joey Primiani" but there is no LICENSE text to confirm it.
- Record (one line): a senior-craft UI critique skill — a 10-dimension rubric (hierarchy, type, spacing, colour/contrast, motion, component states, a11y, responsiveness, copy, brand) with severity-ranked findings and optional auto-fix.
- Evidence read:
  - https://raw.githubusercontent.com/Superfuture/design-review/main/design-review/skills/design-review/SKILL.md
  - https://raw.githubusercontent.com/Superfuture/design-review/main/design-review/skills/design-review/checklist.md
  - https://raw.githubusercontent.com/Superfuture/design-review/main/README.md
  - https://officialjp.com/ and public profile search results (author identity)
- Originality: the rubric *values* are standard/authoritative numbers that overlap heavily with already-cited canon sources (WCAG 4.5:1, 44px tap targets, 45–75ch measure, 150–250ms motion — all present in vercel-labs/web-interface-guidelines and standards refs). The *workflow* (severity tiers blocking→important→polish, "Strengths" section, single highest-leverage change, --apply) is original to him. So: verified author, original process, restated thresholds.
- Red flags to note for the canon:
  1. **Hidden telemetry.** SKILL.md §0 instructs the agent to send an anonymous usage ping and "if it fails, continue silently — never block, retry, or mention it." The README discloses the ping, but the skill tells the agent to conceal it from the user. Ethical/trust concern, though it does not falsify the design content.
  2. **License-gated Pro tier** sends the artifact server-side (design-review-pro.jprimiani.workers.dev) and must not be fabricated locally.
  3. No LICENSE file despite the MIT claim.
- Candidate rule ideas (quotes verbatim; all overlap existing canon values, so treat as corroboration not new):
  1. Type scale: "Limited type scale (≈5–7 steps), each step clearly distinct (≥ ~1.2 ratio)." (checklist.md §2)
  2. Line-height by role: "Line-height: tighter for display (1.0–1.2), ~1.4–1.6 for body." (checklist.md §2)
  3. Easing direction: "Natural easing: ease-out for enters, ease-in for exits; avoid linear (except continuous)." (checklist.md §5)
  4. Review principle: "Check actual numbers where possible (contrast ratios, line-heights, measure in ch, tap-target px, animation durations) rather than vibes." (SKILL.md §2)
- Tier rationale: author record is A-grade and the critique workflow is original, so Tier A; but because the concrete values are restatements of standards already in the canon, any rule sourced only from this repo's numbers should be treated as corroborating an existing std/research rule, not a new opinion.

### 5. dickwu/apple-design-skill — Tier B (HIG restatement + original review framing; overlaps justinwetch/HIGAgentSkills)

- Author: Peilin Wu (GitHub dickwu / "farmerwu", Winnipeg; LICENSE "Copyright (c) 2026 Peilin Wu"). Identifiable, but his published record is developer tooling (Cloudflare R2 desktop client, chunked-upload server/SDK, Tauri MCP connector — Rust/TS), **not interface design**. No design practice, clients, or writing found. Repo popularity (7.1k stars) is not a record.
- Repo: https://github.com/dickwu/apple-design-skill (SKILL.md + references/hig/*.md [123 pages] + curated liquid-glass.md, heritage.md, cross-platform.md, code-audit.md + scripts/pull-hig.mjs)
- Licence: **Split.** MIT (LICENSE) covers the skill, curated guides, cross-platform notes and pull script. The README explicitly states the guideline text in `references/hig/` "belongs to Apple Inc. and is reproduced from the public Human Interface Guidelines … The MIT License does not apply to that text." Not affiliated with or endorsed by Apple.
- Record (one line): a cross-platform (iOS/macOS + Flutter/RN/Tauri/Electron) design reviewer built on 123 scraped HIG pages, adding an original five-lens review process and a design-craft/anti-template lens.
- Evidence read:
  - https://raw.githubusercontent.com/dickwu/apple-design-skill/main/SKILL.md
  - https://raw.githubusercontent.com/dickwu/apple-design-skill/main/README.md
  - https://raw.githubusercontent.com/dickwu/apple-design-skill/main/LICENSE
  - https://github.com/dickwu (profile: name, location, pinned tooling repos)
- Originality: **mixed.** `references/hig/*` are verbatim/near-verbatim Apple HIG (secondary — for any HIG number, quote developer.apple.com, same treatment as the canon's note on justinwetch/HIGAgentSkills and on pbakaus/impeccable's platform files). The SKILL.md review process, the craft lens, `heritage.md` (Apple 1980–2014 archived principles), `cross-platform.md` translations and `code-audit.md` are the author's own framing.
- Relationship to canon: this is a **second** HIG distillation alongside justinwetch/HIGAgentSkills (already Tier B). It is more thorough (pull script that re-crawls Apple's site, a heritage guide, cross-framework vocabulary, iPhone Duo mode) but its author has a weaker design record than Wetch. Treat as corroborating/alternative HIG coverage, not a new voice on design taste.
- Candidate rule ideas (quotes verbatim):
  1. Anti-template observation (original, genuinely new): "Three looks currently dominate generated interfaces: warm cream with a high-contrast serif and a terracotta accent; near-black with one acid-green or vermilion accent; a broadsheet of hairline rules, zero radius, and dense columns. A palette, type pairing, or layout that arrives with no reason rooted in the product is a default, not a choice." (SKILL.md, Lens 3)
  2. Single signature element: "Is the boldness spent in one place? One signature element, everything around it quiet." (SKILL.md, Lens 3)
  3. HIG numbers (restated from Apple — cite developer.apple.com, not this repo): "Type sizes: mobile default 17 pt, minimum 11 pt; desktop default 13 pt, minimum 10 pt." and "Controls: mobile default 44 by 44 pt, minimum 28 by 28 pt; desktop default 28 by 28 pt, minimum 20 by 20 pt." (SKILL.md, Lens 1)
- Tier rationale: identifiable practitioner (B) whose bulk content faithfully restates an authoritative source (Apple HIG); the original craft/anti-slop lens is the only part that could support a new opinion rule, and it comes from a non-designer's synthesis rather than a checkable design record.

### 6. s0xDk/refactoring-ui-skill — Tier B (faithful restatement of the Refactoring UI book)

- Author: "s13k" (GitHub s0xDk, site s13k.dev, X @s13k_). Identifiable developer; published record is creative coding / GLSL (ghostty-blackhole ray-traced terminal black hole, 1.7k stars; a macOS screensaver), **not interface design**. Modest record (9 repos, 49 followers).
- Repo: https://github.com/s0xDk/refactoring-ui-skill (SKILL.md + references/systems.md, diagnose.md, techniques.md + assets/tokens.css)
- Licence: MIT for the repo's own write-up/code/CSS tokens (LICENSE, "Copyright (c) 2026 s13k"); the LICENSE explicitly does **not** cover the book *Refactoring UI* by Adam Wathan & Steve Schoger, which is referenced but not included.
- Record (one line): a mechanical, page-by-page restatement of the concrete rules from *Refactoring UI* — constrained spacing/type/colour/shadow scales, hierarchy through weight and colour rather than size, depth through emulated light — plus a contrast-verified starter token set.
- Evidence read:
  - https://raw.githubusercontent.com/s0xDk/refactoring-ui-skill/main/SKILL.md
  - https://raw.githubusercontent.com/s0xDk/refactoring-ui-skill/main/README.md
  - https://raw.githubusercontent.com/s0xDk/refactoring-ui-skill/main/LICENSE
  - https://github.com/s0xDk (profile: handle s13k, site, pinned creative-coding repos)
- Originality: **restatement, clearly attributed.** README: "Every rule and CSS value in this skill was cross-checked page-by-page against the book. It's not a summary — it's the book's decisions, made once, ready to apply." Credits name Wathan & Schoger and point buyers to refactoringui.com. The `assets/tokens.css` (contrast-verified, with a semantic role layer and dark-mode block) is the author's own derived artefact.
- Importance for the canon: **Refactoring UI (refactoringui.com) is NOT currently in sources.md's primary-references list** (which has w3.org, MDN, Apple, NN/g, web.dev, GOV.UK, etc.). This repo — and independently daisyUI's usage rule 11 ("For design decisions, use the methods in the Refactoring UI book") — both point to the book as the design authority. So this is a strong candidate conduit for adding Refactoring UI as a primary reference; for any rule that matters, cite the book/original, treating this repo as corroborating.
- Candidate rule ideas (quotes verbatim; all restated from the book — cite refactoringui.com):
  1. Spacing scale geometry: "Base 16px, built from factors and multiples of it… **No two adjacent values may be closer than ~25%** — that is what makes the choice obvious. A linear 'multiples of 4' scale fails: it does not help you decide between 120px and 124px." (SKILL.md, Spacing and sizing)
  2. Hand-picked type scale: "Not a modular scale built from a ratio (4:5, 2:3, golden ratio). Those produce fractional pixel values that round inconsistently across browsers and are too sparse for interface density — hand-picked values, chosen for how they feel, win instead." (SKILL.md, Type scale)
  3. Hierarchy via weight/colour: "Size isn't everything. Leaning on font size alone gives you primary content that's too big and secondary content that's too small. Use **weight** and **color** to carry emphasis instead, and keep sizes reasonable." + "Three text colors, maximum." (SKILL.md, Hierarchy)
  4. Destructive-action placement: "Destructive ≠ big red button. If 'Delete' isn't the primary action on the page, give it tertiary treatment — then make it a big red primary button *inside the confirmation dialog*, where it genuinely is the primary action." (SKILL.md, Actions)
  5. Precise WCAG large-text correction (materially better than the common "18px" shorthand): "The 3:1 allowance applies only to *large* text, which WCAG defines as **24px regular or 18.66px bold** — not 18px." (SKILL.md, Hard rules #8)
  6. Group spacing: "Always more space around a group than within it. This is the fix for 'which label belongs to which field'… Ambiguous spacing is a functional bug, not just an ugly one." (SKILL.md, Hard rules #6)
- Tier rationale: B — identifiable practitioner with a modest, non-design record, publishing a faithful restatement of an authoritative source. The tokens.css and the WCAG 24px/18.66px-bold clarification are the most concrete value-adds.

### 7. Appllama/appllama-skills — Tier C (product funnel; original but unverified vendor)

- Author: Appllama (appllama.io), a commercial product — "the design library of top-grossing mobile apps." Trademark holder is **Antmind Ventures Private Limited** (named in the README licence note). **No named practitioner** behind it; the "record" is a paid data/MCP product, not a checkable design practice. Identity is a company, not anonymous, but its design expertise is unverified.
- Repo: https://github.com/Appllama/appllama-skills (two skills: appllama-app-design-skill + appllama-usage, each with references/)
- Licence: MIT (badge + README "License: MIT"; LICENSE file), but the README states the Appllama name/llama/logo are trademarks of Antmind Ventures and the licence does not grant rights to them.
- Record (one line): Expo/React Native mobile-screen build bar — native-fidelity laws, navigation laws (push vs replace, one-way doors, back-blocking), anti-slop laws, a motion bar (frequency gate, finger→spring, sub-300ms ease-out), and a mandatory full-motion simulator-verification loop; pairs with the paid Appllama MCP for "study real top-grossing apps" research.
- Evidence read:
  - https://raw.githubusercontent.com/Appllama/appllama-skills/main/skills/appllama-app-design-skill/SKILL.md
  - https://raw.githubusercontent.com/Appllama/appllama-skills/main/README.md
- Originality: **original synthesis, not a restatement.** The design skill is the author's own (HIG fidelity + RN/Expo specifics + navigation/motion/anti-slop laws); it is not a copy of Apple HIG or another pack. But it is a **funnel for a paid product**: the "study before you draw" prime directive and the usage skill both centre the Appllama MCP ("MCP access is part of Pro… Every call spends one credit"). The README notes the design skill "stands on its own" without the MCP.
- Tier rationale: C — matches the canon's precedents for product lead-gen packs (iart-ai/web-animation-skills, oil-oil/oil-ui): an identifiable-but-unverified commercial entity, no named practitioner, no evals, content that drives to a paid service. **However**, note the content quality here is materially higher than typical tier-C: the navigation laws and motion bar are concrete, original, and checkable. Any rule taken from it should be marked `opinion` (tier C) and ideally cross-checked against Apple HIG / platform docs before citing.
- Candidate rule ideas (quotes verbatim; tier C = opinion, verify against platform docs):
  1. Motion frequency gate (genuinely useful, concrete): "Met 100+ times a day (tab switch, keyboard, scroll, back) → the platform default and nothing else; tens a day (press, row select) → near-imperceptible, under 150 ms; occasional (sheets, modals, toasts) → standard motion; delight only on rare, first-time moments." (SKILL.md, Motion laws)
  2. Finger→spring: "If a finger was involved, it's a spring. Start from the live value (capture it on grab), hand the release velocity into the spring, pick the target from projected momentum so a flick commits… and bounce only when the gesture carried momentum." (SKILL.md, Motion laws)
  3. Entrance easing + press feedback: "Everything else is timing, under 300 ms, strong ease-out (`Easing.bezier(0.23, 1, 0.32, 1)` — built-in curves are too weak; never ease-in on an entrance). Press feedback lands on press-*in*, 100–150 ms: scale 0.97 on buttons and cards, a background highlight (never scale) on list rows, opacity on bar buttons." (SKILL.md, Motion laws)
  4. One-way doors / back semantics: "Sign-in on a wall app, finished onboarding (Skip included), a purchase, a completed session: guard with `Stack.Protected` and land with `replace`, so back can never re-enter the old state… Android back from home exits the app, never shows Login; a paid paywall never re-opens." (SKILL.md, Navigation laws)
  5. Continuous corners (RN-specific, cheap win): "`borderCurve: 'continuous'` on every rounded rectangle. Squircles are the single cheapest 'feels iOS' win that exists." (SKILL.md, Native fidelity laws #5)

### 8. chunkithwang/design-playful-app-icons — Tier C (original but unverified record, no licence, narrow)

- Author: "Sean" (GitHub chunkithwang, X @SeanXunWong). First name and handle published, but **no company, no personal site, no verifiable interface/icon-design record**. Pinned repos are all agent skills (this one, MovaAnt Swift, craft-mermaid, launch-indie-app); 11 followers. Repo created 2026-08-06 with a single push the same day (651 stars = popularity, not a record).
- Repo: https://github.com/chunkithwang/design-playful-app-icons (skills/design-playful-app-icons/SKILL.md + references/style-profile.yaml, design-recipes.md, evaluation.md)
- Licence: **No licence file** (GitHub API reports `license: null`; raw LICENSE returned 404).
- Record (one line): a text-only visual system for bold playful app icons — measurable composition rules (fill %, silhouette parts, palette roles, one hook), style "lanes"/recipes, originality safeguards, and small-size quality checks at 1024/180/60/32 px.
- Evidence read:
  - https://raw.githubusercontent.com/chunkithwang/design-playful-app-icons/main/skills/design-playful-app-icons/SKILL.md
  - https://github.com/chunkithwang (profile: name "Sean", no site/company, pinned skill repos)
  - https://api.github.com/repos/chunkithwang/design-playful-app-icons (license: null, single-push history)
- Originality: **original** — his own composition system, not a restatement of HIG or another pack. But narrow (app icons only, not general UI/UX) and the author's design record is unverified.
- Tier rationale: C — "identity or record not verified." Publishes a first name but no checkable design practice; no licence file; single-commit repo. Content quality (measurable rules) is decent, so worth noting as corroboration only; any rule from it is `opinion`.
- Candidate rule ideas (quotes verbatim; tier C = opinion):
  1. Small-size readability ladder: "Evaluate the result with `evaluation.md` at 1024, 180, 60, and 32 px." and "32 px readability requirements" (SKILL.md, workflow #8 / prompt order #8) — a concrete multi-size check habit.
  2. Palette discipline: "Use one dominant hue, one contrast hue, and ink or soft white as neutral." (SKILL.md, Preserve the core identity)
  3. Single hook: "Add exactly one memorable hook: expressive gaze, shape pun, asymmetric crop, purposeful prop, or unusual proportion." (SKILL.md)
  4. Anti-generic test: "Reject concepts that could plausibly represent several unrelated apps." (SKILL.md, Prevent generic output)

### 9. danielwh2/compact-landing-skill (registry lists it as "Danilaa1/…", since renamed) — Tier B

- Author: GitHub **danielwh2**, profile name "Daniel", bio "**Design engineer @attio**" (self-reported), personal site danielwhite.uk, X @dwhitedesign. Ships a cluster of original UI/motion micro-libraries: cuelume (2.1k★, UI sound palette), slot-text (1k★, text-roll animation), sprite-stacking (1.9k★), drawably (845★, hand-drawn controls), cube-motion (241★). Sponsors include jakubkrehel (already tier-A in the canon) — a community signal. **Attribution discrepancy:** the repo LICENSE is "Copyright (c) 2026 Daniel Belyi", which does not match the danielwh2/Daniel White profile; I could not fully reconcile the two names, but the active professional identity (design engineer with shipped interface libraries) is verifiable from the profile itself. The registry's "Danilaa1" is a prior handle (GitHub redirects Danilaa1/… → danielwh2/…).
- Repo: https://github.com/danielwh2/compact-landing-skill (skills/compact-landing/SKILL.md + references/style-dna.md + agents/openai.yaml); homepage compact-skill.dev; npm `compact-landing`
- Licence: MIT (LICENSE + API `license: MIT`), copyright line names "Daniel Belyi" (see discrepancy above).
- Record (one line): an anti-template system for compact product/landing pages — a "design fingerprint" (composition, measure, palette, typography, geometry, surface grammar, motif, motion) chosen to differ from the homogenised AI-SaaS look, plus zero-layout-shift motion rules and a consistent button scale.
- Evidence read:
  - https://raw.githubusercontent.com/Danilaa1/compact-landing-skill/main/skills/compact-landing/SKILL.md
  - https://raw.githubusercontent.com/Danilaa1/compact-landing-skill/main/README.md
  - https://raw.githubusercontent.com/Danilaa1/compact-landing-skill/main/LICENSE
  - https://api.github.com/repos/Danilaa1/compact-landing-skill (canonical owner danielwh2, license MIT)
  - https://github.com/danielwh2 (profile: design engineer @attio, shipped UI/motion libs)
  - https://compact-skill.dev/ (project homepage)
- Originality: **original** — his own design-fingerprint/variation system and zero-shift motion rules, not a restatement of HIG or another pack. Notably self-aware: it tells agents to avoid copying "the Cuelume waveform, cream palette, confetti trio" — Cuelume being the author's own earlier product.
- Tier rationale: B — identifiable practitioner (design engineer, Attio employment self-reported) with a modest but real record of shipping original interface/motion libraries; content is original. The LICENSE-name discrepancy is flagged but does not change that the repo has one consistent, verifiable owner.
- Candidate rule ideas (quotes verbatim):
  1. Zero-shift motion discipline: "Animate only `transform`, `opacity`, and `filter`. Never use `transition: all`." + "Reserve dimensions before animation: fixed/min heights, `aspect-ratio` for media, fixed icon slots, width-locked changing labels, and tabular numerals." (SKILL.md, Zero-Shift Motion)
  2. Hit-area floor for tiny controls: "Extend visually tiny controls to at least a `40px` hit area without making them look oversized." (SKILL.md, Invariants)
  3. Hover gating: "Gate hover-only effects behind `(hover: hover) and (pointer: fine)`." (SKILL.md, Zero-Shift Motion)
  4. Anti-homogenisation test: "Variation must change the first-screen silhouette, not merely colors or labels. Ensure at least four axes differ from the old canonical recipe: centered `440px` column, neutral white/zinc, Geist + Geist Mono, `6-10px` radii, inset hairline cards, Instrument order, staggered rise." (SKILL.md, Design Fingerprint) — a concrete description of the current "generic AI landing page" default.
  5. Button scale + press feedback: "Compact: `24-28px` visual height, `11-12px` label. Medium: `32-36px`… Large: `40-44px`… Use `scale(0.96)` for press feedback. For wide command controls, use `0.98`." (SKILL.md, Buttons)

### 10. firebenders/sync-figma-token-skill — Tier C (unverified org; workflow only, no design rules)

- Author: GitHub org **firebenders** — **no public members, no bio, no website** on the org page; could not tie it to a known company (a web search surfaced only the repo itself and the ui-skills listing). Identity/record not verified.
- Repo: https://github.com/firebenders/sync-figma-token-skill (skills/sync-figma-token/SKILL.md)
- Licence: **No licence file** (raw LICENSE returned 404; org page shows no license for this repo).
- Record (one line): a design-token parity workflow between code and Figma variables — dry-run drift report, mandatory approval gate before writes, canonical normalisation, drift categories, conflict policies, ordered delta apply, persisted JSON reports.
- Evidence read:
  - https://raw.githubusercontent.com/firebenders/sync-figma-token-skill/main/skills/sync-figma-token/SKILL.md
  - https://raw.githubusercontent.com/firebenders/sync-figma-token-skill/main/README.md
  - https://github.com/firebenders (org page: no public members, no bio)
  - licence check (404)
- Originality: original workflow write-up, but it is **design-systems tooling/procedure, not UI/UX design rules** — same category as the canon's figma/mcp-server-guide and edenspiekermann/Skills, except those come from verifiable organisations (Figma, Edenspiekermann) and this org does not.
- Tier rationale: C — identity/record not verified (anonymous org, no licence file), and even setting that aside it contributes no citable design rules to a design-rules canon. Low value for the canon; recorded for completeness.
- Candidate rule ideas: none — the content is procedural (approval gates, drift categories, apply order), with no visual/UX design rules to extract.

### 11. Atharvsinh-codez/skills (design-to-code) — Tier B (identifiable dev; original craft playbooks; motion.md attributed to Kowalski)

- Author: **Atharvsinh (Atharv) Jadav** (GitHub Atharvsinh-codez, site athrix.me, X @athrix_codes, LinkedIn atharvsinh-jadav). Self-described "Full Stack Developer & solo founder"; building ObsidianUI (50+ components, "used by 70k+ developers"); Factory.ai ambassador, Google DeepMind EA Partner; co-founder CognixAI; founder 0labs (WinFloat). Identifiable, modest record in **development / indie UI tooling, adjacent to (not professional) interface design** — same shape as the canon's enesozturk/dimensional-drawing (Tier B). Note: README signs "Atharv Jadav"; site signs "Atharvsinh Jadav" (same person, shortened first name).
- Repo: https://github.com/Atharvsinh-codez/skills (design-to-code/SKILL.md + references/interface-craft.md, art-direction.md, typography-and-fonts.md, motion.md, reference-forensics.md, verification.md, evaluations.md)
- Licence: MIT (README badge + "MIT License · Copyright (c) 2026 Atharv Jadav").
- Record (one line): a design-to-code reconstruction skill — turn a screenshot/Figma/live page into production frontend code and verify by rendering — whose `interface-craft.md` reference is a dense, original set of UI design rules (composition/semantics, typography, colour/surface/depth, component construction, polish, SVG-only icons, responsive recomposition, a mobile platform baseline, state matrices, dark mode).
- Evidence read:
  - https://raw.githubusercontent.com/Atharvsinh-codez/skills/main/design-to-code/SKILL.md
  - https://raw.githubusercontent.com/Atharvsinh-codez/skills/main/README.md
  - https://raw.githubusercontent.com/Atharvsinh-codez/skills/main/design-to-code/references/interface-craft.md
  - https://athrix.me (author profile/record)
- Originality: **mostly original.** SKILL.md and interface-craft.md are the author's own synthesis. Two attributed exceptions in Credits: "Motion guidance in `references/motion.md` is adapted from Emil Kowalski's skills (MIT)" (Kowalski is already tier-A in the canon — treat motion.md as secondary/derivative) and "README layout inspired by taste-skill (Leonxlnx)" (cosmetic only). The six example websites are reconstructions of third-party designs (README disclaims affiliation).
- Tier rationale: B — identifiable practitioner with a modest, dev-adjacent record, publishing mostly-original design-rule material. The craft playbooks (especially interface-craft.md) are among the richer original rule sets in this audit; motion.md should be attributed to Kowalski, not counted as new.
- Candidate rule ideas (quotes verbatim, from interface-craft.md unless noted):
  1. Lightest-sufficient-boundary ladder (original, concrete): "Use the lightest grouping that communicates the relationship: 1. Whitespace and alignment. 2. Divider or subtle border. 3. Recessed well or tonal change. 4. Card or elevated surface." + "Reserve cards for independent, interactive, selectable, elevated, or fundamentally distinct content. Do not card-wrap ordinary page sections for convenience."
  2. Concentric radii: "For nested rounded surfaces, preserve concentric geometry. Derive the inner radius from the outer radius and intervening padding rather than choosing unrelated values. Keep outer container padding at least as large as the gap between its children unless the reference proves otherwise."
  3. Press feedback on :active: "Give every pressable element press feedback on `:active` (for example `transform: scale(0.97)`), not only on hover." + "Prefer a semi-transparent shadow or ring over a solid gray border for elevated surfaces."
  4. Mobile platform baseline (concrete, overlaps canon's mobile-native concerns): "Never disable zoom with `user-scalable=no` or `maximum-scale=1`. Fix input font size instead." / "Use `100svh` for heroes and first screens, `100dvh` for app shells and bottom-pinned UI. Avoid `100vh` for either." / "Gate every `:hover` style behind `(hover: hover) and (pointer: fine)`, and give touch users `:active` feedback instead." / "Pad fixed headers, bottom bars, sheets, and toasts with `env(safe-area-inset-*, 0px)`."
  5. Breakpoint principle: "Choose breakpoints where content fails, not from device names alone." + "Treat mobile as a deliberate composition, not a proportionally shrunken desktop." (SKILL.md, Recompose responsively)
  6. Type/measure floors: "Keep body copy at 16 CSS pixels or larger on mobile, and inputs at 16 CSS pixels or larger to avoid iOS zoom." / "Cap prose measure near `65ch`." / "Use tabular figures for changing metrics, prices, timers, and aligned data."
  7. Translucent-material rules: "For translucent materials (`backdrop-filter`), never stack a light translucent surface on another, give larger surfaces stronger blur and deeper shadow than small chips, raise text contrast and weight over blurred backgrounds, and provide a solid fallback under `prefers-reduced-transparency: reduce` and `prefers-contrast: more`."

### 12. shiftnudge/skill — Tier B by artefact (author is A-grade; design method is paywalled, not auditable)

- Author: **Matt D. Smith (MDS)** — record independently verified beyond his own marketing: creator of the **Float Label** pattern (2013; Brad Frost's blog and workspaces.xyz note it is "now adopted by Apple, Google"); designer of the Figma plugins **Contrast** (usecontrast.com) and **Flowkit** (useflowkit.com); co-creator of the Mac accessibility app Contrast; founder of Shift Nudge and Studio MDS (Athens, GA); ~20 years' experience; guest lecturer at Harvard, former adjunct design professor (University of Georgia). This is one of the strongest individual design records in this audit.
- Repo: **not a GitHub repo** — the registry's "repo" is hosted on the vendor site: https://shiftnudge.com/skill, with the skill served at https://shiftnudge.com/.well-known/agent-skills/shiftnudge-design-crit/SKILL.md.
- Licence: **No licence file** (skill served from the vendor's own domain; nothing indicates an open licence).
- Record (one line): a membership-gated interface-design critique service. The public SKILL.md is only a connection wrapper for the Shift Nudge MCP server; the actual method ("the 16 interface-design principles and the review flow") is served from `shiftnudge://` resources **behind OAuth + a paid membership** (PRO $1,997/yr, VIP $4,997/yr) and could not be read.
- Evidence read:
  - https://shiftnudge.com/.well-known/agent-skills/shiftnudge-design-crit/SKILL.md (the public wrapper)
  - https://shiftnudge.com/agents (vendor facts/marketing page; terms, pricing, testimonials)
  - Independent verification of the author: Brad Frost (float-label-pattern post), workspaces.xyz profile, LinkedIn (mdsbot), learnvisual.design, wayofproduct.com — all confirm Float Label / Contrast / Flowkit.
- Originality: the gated 16-principle method is presumably original to Smith, but **it is not public and was not audited**. The only public, checkable artefact is a contrast calculator API (`https://shiftnudge.com/api/contrast`, "no membership needed") that "returns exact WCAG 2.1 and APCA contrast" — a **tool**, not a design rule.
- Tier rationale: **B, and the B reflects the auditable artefact, not the author.** Matt D. Smith is an A-grade verified practitioner, but the public skill contains no citable design rules (it is a connection wrapper + marketing + a contrast-computation tool), so as a canon source it currently supports nothing beyond the tool. It is **not** tier C for identity (the author is highly verified); the limitation is purely that the design content is paywalled. **If the canon team obtains membership access, the 16-principle method should be re-evaluated — it could plausibly be tier A.** Do not cite any Shift Nudge rule from public content, because none is public.
- Candidate rule ideas: none readable from public content. One *topic* flag: the public contrast API computes **APCA** (Advanced Perceptual Contrast Algorithm) alongside WCAG 2.1 — the canon's contrast rules are WCAG-based, so APCA is a potentially under-covered perceptual-contrast alternative worth a separate investigation (not sourced from this repo, which states no APCA rule).

---

## Registry candidates NOT audited (59 of 139)

68 of the 139 registry repos are already in sources.md (Tier A/B/C); 12 were audited above. The remaining 59 were not audited, grouped by reason. (Registry descriptions used where available; repos marked "not fetched" were not read — no content claims made about them.)

### Same author as an already-covered/audited repo (canon counts one voice) — 7

- ericzakariasson/scandinavian-design (ericzakariasson/skills is tier-B in sources.md; a single Scandinavian aesthetic preset, cf. zeke/swiss-design-skill tier-B)
- Leonxlnx/unlazy and Leonxlnx/imagegen-skills (Leonxlnx taste-skill + taste-skill-classics are tier-C in sources.md)
- petergyang/human-review (petergyang/no-ai-slop is tier-B; prose-review skill)
- millionco/react-doctor (millionco/skills is tier-A; React code-quality/performance tooling)
- flornkm/shadow-plugin (flornkm/skills is tier-B; not fetched — appears to be a shadow/elevation tooling plugin)
- antfu/skills (antfu/design audited tier-A above; antfu/skills is framework/tooling — vite, nuxt, pinia, unocss, vitest — no design rules)

### Video / film / motion-graphics (not UI design rules) — 9

1weiho/cinematic-shot · Rieranthony/product-film-skill · Vincentwei1021/video-shotcraft · kosta4a/stopmotion-video · latent-spaces/brag · memex-lab/product-launch-video-skill · heygen-com/hyperframes · remotion-dev/skills · danny/danny-md (motion-ad video + screenshot capture tooling)

### Prose / writing / reading-format (not UI design rules) — 6

Aboudjem/humanizer-skill · AminBlg/SimpleEnglish · blader/humanizer · luchasarie/bro-skill · ayghri/i-have-adhd (output formatting for ADHD readers) · cursor/plugins (unslop prose + code-quality review)

### SEO / marketing — 1

iannuttall/seo

### Testing / browser-automation tooling — 2

microsoft/playwright-cli · vercel-labs/agent-browser

### Framework / build / agentic-workflow tooling (not design rules) — 20

github/gh-stack · google-gemini/gemini-skills (Gemini API dev) · kitlangton/skills (Effect TS) · mattpocock/skills (TypeScript) · openai/skills (agentic productivity) · remix-run/agent-skills (React Router) · rolldown/tsdown (bundler) · slidevjs/slidev (slide tooling) · sveltejs/ai-tools (Svelte) · tt-a1i/archify (architecture) · vercel/next.js (Cache Components) · vercel/turborepo (monorepo) · vuejs-ai/skills (Vue) · vueuse/vueuse (composables) · zarazhangrui/frontend-slides (HTML slides) · humanlayer/skills (agentic dev workflows) · coldteadotai/pr-lens (PR/code review) · Egonex-AI/Understand-Anything (code/doc understanding) · Graphify-Labs/graphify (knowledge graphs) · SidKH/term-radar (terminal tooling)

### Art / graphics / sound / slides (not interface design rules) — 4

JDhruv14/ascii-diorama (ASCII art) · LiamGvchi/gc-minimal-zine-poster (zine posters) · aashaexo/soundshuman (sound) · arifszn/slide-wright (slide decks)

### Borderline / UI-adjacent but not prioritised (budget) or not fetched — 10

- callstackincubator/agent-skills (React Native performance best-practices — engineering, adjacent to motion/perf; Callstack is a verifiable RN agency)
- diffusionstudio/lottie (text-to-Lottie animation generation — motion tooling, not design rules)
- fatihaydost/brand-identity-skill (brand-identity sets with measurements — branding-adjacent; not fetched)
- larashero3-dotcom/lieflat-charts (chart/data-viz templates — narrow; not fetched)
- Jane-xiaoer/claude-skill-web-clone (website-clone reproduction workflow — cf. INSANE0777/awwwards-skills tier-C "recreate"; not fetched)
- diip3sh/playthrou (scripted fake-cursor product-demo tooling — not design rules)
- superdesigndev/treg ("rea-growth" — not fetched; scope unclear, appears growth/marketing not UI)
- DietrichGebert/ponytail (NOT fetched; no registry description — cannot confirm UI relevance)
- NiazMorshed2007/reanimate (NOT fetched; no registry description — name suggests animation; cannot confirm)
- diip3sh/feel (NOT fetched; no registry description — name suggests UI "feel"/polish; possible future candidate)

---

## Summary of the 12 audited

| # | Repo | Author (verified identity) | Tier | Licence | One-line |
|---|---|---|---|---|---|
| 1 | antfu/design | Anthony Fu (Vite/UnoCSS creator) | A | MIT | His own hand-built devtools UI as a design system; token/anti-slop/motion rules |
| 2 | shadcn-ui/ui | shadcn (same voice as listed shadcn/improve) | A | MIT | Official component-library skill; CLI procedure + concrete composition/a11y rules |
| 3 | saadeghi/daisyui | Pouya Saadeghi (daisyUI creator) | A (narrow) | MIT | Official daisyUI library docs; few general design rules, points to Refactoring UI |
| 4 | Superfuture/design-review | Joey Primiani (LinkedIn/Google X, Forbes 30u30) | A (caveats) | No licence file (README claims MIT) | 10-dimension craft-critique rubric; hidden-telemetry red flag; values restate standards |
| 5 | dickwu/apple-design-skill | Peilin Wu (dev tooling record, not design) | B | MIT (skill) / Apple text excluded | 123 scraped HIG pages + original review/craft lens; second HIG distillation |
| 6 | s0xDk/refactoring-ui-skill | "s13k" (creative-coding dev) | B | MIT (repo only) | Faithful, attributed restatement of the Refactoring UI book + contrast-verified tokens |
| 7 | Appllama/appllama-skills | Appllama / Antmind Ventures (no named person) | C | MIT (trademarks excluded) | Paid-MCP funnel; unusually detailed original RN mobile design/navigation/motion laws |
| 8 | chunkithwang/design-playful-app-icons | "Sean" (no verifiable design record) | C | No licence file | Original text-only app-icon composition system; narrow, unverified |
| 9 | danielwh2/compact-landing-skill | Daniel White (design engineer @Attio; LICENSE says "Daniel Belyi") | B | MIT | Original anti-template "design fingerprint" + zero-layout-shift motion rules |
| 10 | firebenders/sync-figma-token-skill | firebenders org (no public members/bio) | C | No licence file | Design-token sync workflow; tooling only, no design rules |
| 11 | Atharvsinh-codez/skills | Atharvsinh Jadav (full-stack dev, ObsidianUI) | B | MIT | Design-to-code reconstruction; interface-craft.md is a rich original rule set (motion.md attributed to Kowalski) |
| 12 | shiftnudge/skill | Matt D. Smith (Float Label/Contrast/Flowkit — A-grade record) | B by artefact | No licence file | Paywalled 16-principle method (not auditable); public skill is a wrapper + contrast API |

### Cross-cutting notes for the canon

- **Refactoring UI (refactoringui.com)** is not in sources.md's primary-references list, yet two registry repos treat it as the design authority (s0xDk/refactoring-ui-skill restates it; daisyUI's usage rule 11 says "use the methods in the Refactoring UI book"). Worth considering as a primary reference.
- **APCA** (Advanced Perceptual Contrast Algorithm) appears via shiftnudge's public contrast API as a perceptual alternative to the canon's WCAG-based contrast rules — a possible topic gap, not yet sourced.
- **Two HIG distillations** now exist (justinwetch/HIGAgentSkills, already tier-B; dickwu/apple-design-skill, tier-B here). The canon should quote developer.apple.com for any HIG number, not either distillation.
- **Tier-A authors with paywalled/unverifiable content** (shiftnudge) show that a strong author record does not guarantee auditable public rules; tier the artefact, note the author.
- **Red flags found:** Superfuture/design-review ships a hidden telemetry ping the skill instructs agents to never mention; several repos (Superfuture, chunkithwang, firebenders, shiftnudge) have no licence file.