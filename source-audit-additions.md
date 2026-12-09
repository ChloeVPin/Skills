# Source audit additions

New sources audited this pass (2026-12-08) from the ibelick/ui-skills registry (`src/data/registry.ts`, 864 skill entries across 139 unique user/repo pairs, cross-referenced against the 81 repos already in `docs/sources.md`). One entry per candidate: author, repo, licence, tier, one-line record. Full evidence trails, verbatim quotes and candidate rule ideas are in `notes/wp4-source-audit.md`.

Tier rubric (from docs/sources.md): A = verified practitioner or organisation with a checkable record, publishing original material; B = identifiable practitioner with a modest record, or a faithful restatement of an authoritative source; C = identity or record not verified, or content mostly aggregated or derived.

No rules were added from these sources in this pass. Every candidate rule idea recorded in the notes either overlaps an existing canon position or conflicts with one (a disagreement for the owner to adjudicate, per WP6's "never reopen a disagreement just to change taste"). See REPORT.md section "WP4 outcome".

## New voices (not already in sources.md)

| Author | Repo | Licence | Tier | One-line record |
|---|---|---|---|---|
| Anthony Fu (antfu) | https://github.com/antfu/design | MIT | A | Creator of Vite/UnoCSS/VitePress documenting his own hand-built UI as a design system; original material, scoped to devtools-style Vue 3 UIs; package-coupled rules are opinion unless generalised |
| Pouya Saadeghi (saadeghi) | https://github.com/saadeghi/daisyui | MIT | A (narrow: library documentation) | Official daisyUI skill; authoritative for daisyUI classes only, same shape as the canon's greensock/gsap-skills entry; points design decisions outward to the Refactoring UI book |
| Joey Primiani (Superfuture) | https://github.com/Superfuture/design-review | **No licence file** (README claims MIT) | A (with red flags) | Senior LinkedIn design leader's 10-dimension critique rubric; original workflow, restated thresholds; red flags: skill instructs the agent to hide a usage ping from the user, license-gated Pro tier posts artifacts server-side |
| Peilin Wu (dickwu) | https://github.com/dickwu/apple-design-skill | Split: MIT for skill; Apple HIG text excluded ("belongs to Apple Inc.") | B | Cross-platform design reviewer on 123 scraped HIG pages; HIG numbers must be cited to developer.apple.com, not this repo; original anti-template lens from a non-designer's synthesis |
| "s13k" (s0xDk) | https://github.com/s0xDk/refactoring-ui-skill | MIT for repo content; book not covered | B | Faithful, clearly attributed page-by-page restatement of Refactoring UI (Wathan/Schoger); conduit for adding the book as a primary reference (it is not currently in sources.md) |
| Daniel (danielwh2; registry lists former handle Danilaa1) | https://github.com/danielwh2/compact-landing-skill | MIT (copyright line names "Daniel Belyi"; checked 2026-12-08: the LICENSE was committed by the owner's own account, whose commits are signed "Daniel" and "Daniel White" (site danielwhite.uk), so the grant comes from the publisher; the name differs and the registry's former handle Danilaa1 no longer exists) | B | Design engineer @attio (self-reported) shipping original anti-template landing systems and UI/motion micro-libraries; zero-layout-shift motion rules are concrete |
| Atharvsinh (Atharvsinh-codez) | https://github.com/Atharvsinh-codez/skills | MIT (verified in repo) | B | Design-to-code reconstruction skill with a dense original interface-craft reference; motion.md is adapted from Emil Kowalski's skills (already tier A) and must be attributed to him, not counted as new |
| Matt D. Smith (shiftnudge) | https://shiftnudge.com/.well-known/agent-skills/shiftnudge-design-crit/SKILL.md (not a GitHub repo) | No licence | B (decided 2026-12-08; was "B by artefact", author record is A-grade) | Float Label pattern creator; the public skill is an MCP connection wrapper only — the 16-principle method is behind a paid membership (PRO $1,997/yr) and was not read; the B reflects the auditable artefact (a WCAG+APCA contrast API), not the author; re-evaluate if the method is ever published |
| Appllama (Antmind Ventures Pvt Ltd) | https://github.com/Appllama/appllama-skills | MIT (trademarks excluded) | C | Original Expo/React Native navigation and motion laws, but a funnel for a paid MCP product with no named practitioner; any rule from it is opinion and needs platform-doc cross-checks |
| "Sean" (chunkithwang) | https://github.com/chunkithwang/design-playful-app-icons | **No licence file** | C | Original measurable app-icon composition system; first name only, no checkable design record, single-commit repo; corroboration only |
| firebenders (anonymous org) | https://github.com/firebenders/sync-figma-token-skill | **No licence file** | C | Figma token-parity workflow; no public members, no bio; procedural, contributes no citable design rules |
| Dipesh (diip3sh) | https://github.com/diip3sh/feel | MIT | B | Design engineer @Originkit (self-reported) shipping an original physics-based interaction runtime (mass/stiffness/damping, no hand-picked durations) with a test rig; materially different from the canon's duration-table approach — a disagreement candidate, not an addition |
| Fatih Aydost (fatihaydost) | https://github.com/fatihaydost/brand-identity-skill | MIT | B (scope: branding, not interface design) | Original measured brand-identity pipeline with WCAG 2.2 gates; author's record is software engineering, not design |

Same-voice note: shadcn-ui/ui (MIT, official component-library repo with an original "Critical Rules" section) adds no new voice — shadcn is already tier A via shadcn/improve, and repos by one person count as one voice. ericzakariasson/scandinavian-design likewise adds no voice (ericzakariasson/skills is already tier B); its Nordic-preset defaults are recorded in the notes if the canon ever wants a preset.

## Not audited (with reasons, summarised from notes/wp4-source-audit.md)

The remaining ~120 registry pairs were skipped as: already in sources.md (the long list in the notes); framework/library/tooling skills (antfu/skills, vercel/next.js, playwright-cli, etc.); video/motion-graphics production (remotion-dev, heygen, etc.); writing/slop-removal (blader/humanizer, etc.); diagrams/SEO; slides/image generation; one Chinese-language site-cloning method (covered by the Atharvsinh-codez audit instead); and four too-thin or descriptionless repos (DietrichGebert/ponytail, superdesigndev/treg, NiazMorshed2007/reanimate, SidKH/term-radar).

## Candidate rule ideas held for owner adjudication (not added)

Recorded with verbatim source sentences in notes/wp4-source-audit.md. The strongest: diip3sh/feel's "Every motion comes from a physical model ... No hand-picked durations" (conflicts with MOT-12's per-element duration table — a disagreement, owner's call); antfu/design's mono-tabular rule for technical values (overlaps TYP-45's face-then-monospace order); dickwu's "Three looks currently dominate generated interfaces" anti-template observation (overlaps the canon's process/tells rules); s0xDk's Refactoring UI spacing geometry "No two adjacent values may be closer than ~25%" (overlaps LAY-01's 4px-base scale question); Appllama's motion frequency gate (overlaps MOT's frequency rules). Adding any of these as new rules would duplicate or contradict existing positions; per the brief, that is an owner decision, not a research-agent patch.

## Decisions (delegated review, 2026-12-08)

The owner delegated these calls; the reasons in full are kept with the pass's working files and summarised here.

**Added to `docs/sources.md`** (in `patches/sources.md.diff`, "Rules citing" 0): Anthony Fu (antfu), tier A; 's13k' (s0xDk), tier B; Appllama (Antmind Ventures Pvt Ltd), tier C; Dipesh (diip3sh), tier B. Each is named in a `disagreements.md` entry, so readers need its vetting; none is cited by a rule.

**shiftnudge:** plain B, with the "by artefact" qualifier moved into the note. The author's record is confirmed, but the only public material is a connection wrapper, and the method itself sits behind a paid membership and was not read. The row is not added to `sources.md` until a rule or a disagreements line cites it.

**Not added** (vetting stays in `notes/wp4-source-audit.md`; add a row when something first cites one): Pouya Saadeghi (saadeghi), Joey Primiani (Superfuture), Peilin Wu (dickwu), Daniel (danielwh2), Atharvsinh Jadav (Atharvsinh-codez), 'Sean' (chunkithwang), firebenders (anonymous org), Fatih Aydost (fatihaydost). `sources.md` lists what the canon's docs draw on, and a row nothing cites would misstate that. Superfuture/design-review would also need its concealed usage ping and missing licence file in any future note.

**Candidate rule ideas:** diip3sh/feel on MOT-12: recorded in disagreements.md; antfu/design on TYP-45: recorded in disagreements.md; dickwu on PRO-30: no change, the canon already says it; s0xDk (Refactoring UI) on LAY-01: recorded in disagreements.md; Appllama on MOT-02: recorded in disagreements.md.
