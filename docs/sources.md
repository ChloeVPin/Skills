# Sources and how they were vetted

Practitioner material came from public skill repos. Each author was checked against what they publish about themselves (site, employer, shipped work, talks) and each repo for originality. Popularity did not decide the tier.

- **A**: verified practitioner or organisation with a checkable record, publishing original material.
- **B**: identifiable practitioner with a modest record, or a faithful restatement of an authoritative source.
- **C**: identity or record not verified, or content mostly aggregated or derived. Counts only as corroboration; a rule backed only by tier C is `opinion`.

Repos by one person, and packs derived from another pack, count as one voice. Some tier A and B employers are self-reported and were not independently confirmed. Rules are written in our own words; exact values are kept. Not affiliated with any author.

## Tier A

| Author | Repo | Licence | Rules citing | Note |
|---|---|---|---|---|
| Raphael Salaja | [raphaelsalaja/skill](https://github.com/raphaelsalaja/skill) | MIT | 424 | Employer history is self-reported on his own site; not cross-checked against employer pages. House rules are opinionated 'house defaults', t |
| Paul Bakaus | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 | 348 | Platform (iOS/Android) reference files are second-hand restatements of HIG/Material via another skill; treat those two files as tier C. SKIL |
| Jakub Krehel | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | MIT | 311 | No past employers listed; record rests on published writing and one current role. Accessibility skill cites WCAG 2.2. |
| Meng To | [MengTo/Skills](https://github.com/MengTo/Skills) | MIT | 310 | 274 skills (115 web-design), each a recipe for one visual effect from his own demos; high volume suggests agent-assisted authoring. No evals |
| Karl Koch (kemiljk) | [kemiljk/skills](https://github.com/kemiljk/skills) | MIT | 286 | Mostly distilled from his own writing and attributed where borrowed. Ships evals for two skills only; the Apple-native and motion skills are |
| Emil Kowalski | [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT | 215 | The apple-design skill is a restatement of Apple's talks, not his own practice; treat that one as secondary. Repo doubles as a funnel for hi |
| Benji Taylor | [benjitaylor/skills](https://github.com/benjitaylor/skills) | No licence file | 124 | Single narrow skill (faux product UI for marketing stills/demos); rules apply to staged product visuals, not general UI. |
| Vercel (vercel-labs); commit author John Phamous | [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) | MIT | 110 | Gives exact values (24px/44px targets, 16px mobile inputs, 150-300ms delays) and links to WAI-ARIA APG. No tests, which is normal for a guid |
| Raphael Salaja | [raphaelsalaja/userinterface-wiki](https://github.com/raphaelsalaja/userinterface-wiki) | MIT | 93 | README invites outside contributions, so individual articles may not all be his; check article bylines for any rule taken from it. |
| Julien Thibeaut (ibelick) | [ibelick/skills](https://github.com/ibelick/skills) | MIT | 90 | 14 original skills, but most are production workflows (films, reels, device frames, taste extraction), not UI rules. One skill has tests. |
| Jakub Krehel | [jakubkrehel/make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better) | MIT | 53 | Design engineer at Interfere; skill is the agent version of his own article on interface details |
| Rauno Freiberg | [raunofreiberg/interfaces](https://github.com/raunofreiberg/interfaces) | No licence file | 47 | Single 2023 README, not maintained as a skill; some items are stated as subjective by the author. No tests. |
| Jakub Antalik | [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev) | MIT | 47 | Each transition ships exact durations, easings and scale values with a live demo, so claims are checkable. Employers are self-reported. Scop |
| Vercel (vercel-labs org) | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | No licence file at root | 44 | 'Labs' org: experimental, not a product commitment. Several skills are Vercel-platform operations (deploy, optimise, CLI) with no design con |
| Anthropic | [anthropics/skills](https://github.com/anthropics/skills) | Per skill | 43 | Official, but the design skill is short aesthetic direction, not a standards-cited rule set. Only the claude-api skill carries evals. |
| Addy Osmani | [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) | MIT | 36 | A faithful restatement of primary sources by a recognised expert; cites WCAG criteria and web.dev throughout. Labelled unofficial, so it is  |
| Addy Osmani | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT | 27 | Repo is a general software-engineering lifecycle pack; only frontend-ui-engineering, accessibility-engineering and performance-optimization  |
| Jakub Krehel | [jakubkrehel/oklch-skill](https://github.com/jakubkrehel/oklch-skill) | MIT | 19 | Colour-space maths is standard (CSS Color 4); the skill is tooling more than opinion. |
| Figma | [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide) | No licence file | 19 | Authoritative for how to use Figma's tools; it is tool procedure, not general UI/UX guidance. No evals. |
| Joe Bell | [joe-bell/skills](https://github.com/joe-bell/skills) | MIT | 18 | Explicitly personal ('built for me, no support'). Only one of three skills (apple-web-app) concerns interfaces; the others are personal data |
| AccessLint (Cameron Cundiff) | [AccessLint/claude-marketplace](https://github.com/AccessLint/claude-marketplace) | No licence file | 16 | Small project (tens to low hundreds of stars), effectively one maintainer. Strong accuracy signals: ships a benchmark with hand-labelled fix |
| Hardik Pandya | [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) | MIT | 16 | Covers prose, not interface design; small (one SKILL.md and three reference files) with no evals. Credible as a design leader's writing guid |
| shadcn | [shadcn/improve](https://github.com/shadcn/improve) | MIT | 13 | The skill audits codebases and writes implementation plans; it contains almost no UI/UX rules, so it adds little backing for interface guida |
| Josh Puckett | [joshpuckett/dialkit](https://github.com/joshpuckett/dialkit) | MIT | 12 | This repo is a tuning library (live sliders for values and animation timing), with no SKILL.md and few normative rules; it backs tooling cla |
| Ian Guisard | [redongreen/uSpec](https://github.com/redongreen/uSpec) | MIT | 12 | Content is a documentation-generation pipeline (API, structure, colour, screen-reader specs from Figma), so it supports rules about spec for |
| GreenSock (GSAP); commit author Jack Doyle | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | MIT | 12 | Authoritative for the GSAP API; it is library usage, not general motion-design guidance. No evals. |
| Million Software, Inc. (commit author Ben MacLaurin) | [millionco/skills](https://github.com/millionco/skills) | MIT | 11 | Company record is React performance tooling, adjacent to interface design; the UI-relevant skills (interactive-hit-areas, tailwind-token-con |
| Benji Taylor | [benjitaylor/agentation](https://github.com/benjitaylor/agentation) | PolyForm Shield 1.0.0 | 11 | A feedback tool (annotate UI for agents) with two setup skills; it carries very few design rules. |
| Thomas Ricouard (Dimillian) | [dimillian/skills](https://github.com/dimillian/skills) | MIT | 10 | Authority is SwiftUI engineering on Apple platforms, not web UI or visual design; use for SwiftUI patterns and performance only. Half the re |
| Edenspiekermann (commit author Chris Goebel, @edenspiekermann.com address) | [edenspiekermann/Skills](https://github.com/edenspiekermann/Skills) | No licence file | 6 | Three short Figma workflow skills (apply, audit, fix design-system drift), no licence file and one commit; attribution to the agency rests o |
| Pasquale Vitiello | [pasqualevitiello/plotter](https://github.com/pasqualevitiello/plotter) | MIT | 5 | Illustration grammar for one visual style, with evals and a careful ATTRIBUTION.md. Narrow: little general UI/UX guidance. |
| Anthony Fu (antfu) | [antfu/design](https://github.com/antfu/design) | MIT | 0 | His own hand-built devtools UI written up as a system; scoped to Vue 3 and UnoCSS. Package-coupled token and component rules are opinion unless generalised. Named in disagreements only (TYP-45). |

## Tier B

| Author | Repo | Licence | Rules citing | Note |
|---|---|---|---|---|
| MC Dean (Marie-Claire Dean) | [Owl-Listener/designer-skills](https://github.com/Owl-Listener/designer-skills) | MIT | 295 | Author is real and senior, but the pack is 273 skills / 76 commands averaging ~45 lines each: generic checklists (e.g. a stock 12-64px type  |
| Hassan El Mghari (nutlope) / Together AI | [nutlope/hallmark](https://github.com/nutlope/hallmark) | MIT | 219 | Maker is an AI infrastructure company, not a design organisation; the record is in shipping AI apps, not interface craft. Sole commit author |
| Justin Wetch | [justinwetch/HIGAgentSkills](https://github.com/justinwetch/HIGAgentSkills) | MIT | 168 | A clearly attributed distillation with a dated source snapshot and tests, but it is unofficial; quote Apple's own page for any rule that mat |
| Damola (Oyindamola) Akinleye | [Dammyjay93/interface-design](https://github.com/Dammyjay93/interface-design) | MIT | 97 | Employer is self-reported on the profile and was not confirmed elsewhere. Principles are sensible but mostly qualitative; no evals or cited  |
| Mickael 'Micka' (micka.design) | [mickadesign/fluid-functionalism](https://github.com/mickadesign/fluid-functionalism) | MIT | 102 | Skill is generated from shipped component code with exact values, plus evals and tests. Career claims come from his own site only; surname n |
| Julian Oczkowski | [julianoczkowski/designer-skills](https://github.com/julianoczkowski/designer-skills) | Apache-2.0 | 76 | Career claims are self-reported. Content is a design-process workflow (brief, IA, tokens, review) rather than specific interface rules, and  |
| Modeinspect (Peter Bokor, Founding Design Engineer) | [modeinspect/design-engineer-skills](https://github.com/modeinspect/design-engineer-skills) | MIT | 54 | Content marketing for a product, though the skills are specific, original workflow guidance (repo orientation, visual QA, component impact)  |
| Noé Chagué | [noemuch/skills](https://github.com/noemuch/skills) | MIT | 41 | Modest public record; GitHub company field and site disagree on current employer (probably just stale). One skill, about making a design sys |
| Matt Silverlock (elithrar) | [elithrar/dotfiles](https://github.com/elithrar/dotfiles) | MIT | 33 | Record is back-end and infrastructure engineering, not interface design; the design skill (neo-industrial-design) encodes one person's visua |
| Florian Kiem (flornkm) | [flornkm/skills](https://github.com/flornkm/skills) | MIT | 31 | Three narrow, opinionated skills (SVG charts, container queries, WebGL components). Modest public record; no evals. |
| Peter Yang | [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) | MIT | 29 | Prose editing, not interface design; his record is in product management and writing. Ships an eval rubric. Employer not verified here. |
| UNICEF (repo under the unicef GitHub org; commit author Evan Wheeler) | [unicef/design.md](https://github.com/unicef/design.md) | No licence file | 22 | Official body, but the repo disclaims official status and is a one-commit draft. Rules are UNICEF brand specifics (colours, logo, type), not |
| Zeke Sikelianos | [zeke/swiss-design-skill](https://github.com/zeke/swiss-design-skill) | MIT | 15 | A single aesthetic preset, not general guidance; his recent record is developer tooling rather than interface design. Useful only for rules  |
| Eric Zakariasson | [ericzakariasson/skills](https://github.com/ericzakariasson/skills) | MIT | 11 | Record is in developer tooling, not interface design, and the three skills are about building games and a personal story page; little that c |
| Lucas Marques (lucasmarkes) | [lucasmarkes/hairline](https://github.com/lucasmarkes/hairline) | MIT | 11 | A component package for isometric line figures with a skill for making more; narrow scope, few general rules. No employer or wider record pu |
| Fflur Page | [fflurpage/skills](https://github.com/fflurpage/skills) | No licence file | 10 | Thin public record (freelance profile, no named clients). Two original, specific skills with exact preset values; no evals. |
| Stewdio (Blake Shao, co-founder and CPO) | [StewdioAI/blank-page](https://github.com/StewdioAI/blank-page) | MIT | 6 | Prompt-writing method for motion briefs, tied to the vendor's product; examples come from real sessions. Motion direction, not UI rules; no  |
| Cali Castle | [CaliCastle/skills](https://github.com/CaliCastle/skills) | MIT | 5 | Only one independently read source (his own site). The two skills are illustration/poster styles (Signal Geometry, Chalk Logic), not interfa |
| Nolan Perkins | [nolanperk/rad-spacing](https://github.com/nolanperk/rad-spacing) | No licence file | 4 | Borderline B/C: career details come from an aggregator profile, not his own page. The whole repo is one 66-line file with no licence, restat |
| Nick Villapiano | [nvillapiano/component-contracts-figma](https://github.com/nvillapiano/component-contracts-figma) | No licence file | 3 | His employment at One North is self-stated in the README (LinkedIn link, not read). README says the output was 'generated with Figma MCP + C |
| Enes Ozturk | [enesozturk/dimensional-drawing](https://github.com/enesozturk/dimensional-drawing) | MIT | 3 | Record is in React Native engineering, adjacent to design. The skill produces spec-sheet drawings; it measures UI but states few rules. No e |
| Oğuz Bülbül | [moguzbulbul/blueprint-animation](https://github.com/moguzbulbul/blueprint-animation) | CC BY-NC 4.0 | 2 | Licence is CC BY-NC 4.0: non-commercial only, so check before reusing any text. One skill for a before/after explainer animation; technique  |
| 's13k' (s0xDk) | [s0xDk/refactoring-ui-skill](https://github.com/s0xDk/refactoring-ui-skill) | MIT | 0 | Attributed restatement of the book Refactoring UI (Wathan and Schoger); the MIT licence excludes the book, which was not read. Author's record is creative coding. Named in disagreements only (LAY-01). |
| Dipesh (diip3sh) | [diip3sh/feel](https://github.com/diip3sh/feel) | MIT | 0 | Self-reported design engineer at Originkit. Original physics-only motion runtime with a test rig and an audit script; rejects fixed durations. Vocabulary file not read. Named in disagreements only (MOT-12). |

## Tier C

| Author | Repo | Licence | Rules citing | Note |
|---|---|---|---|---|
| Next Level Builder (org, Vietnam; no named public members) | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT | 284 | No identifiable author or design record; content is bulk tabular data (194 palettes, 80 styles, 194 rules) with marketing framing and cross- |
| Julien Thibeaut (ibelick) | [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | MIT | 212 | Author is credible, but this repo is a directory site plus a distilled playbook whose sources are not named, and the clone holds no SKILL.md |
| Leon Lin (Leonxlnx) | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT | 208 | Identifiable and evidently skilled, but no professional interface-design record to check; the underlying study is private so its measurement |
| 0xdesign / '0xdesigner' (pseudonymous) | [0xdesign/design-plugin](https://github.com/0xdesign/design-plugin) | No licence file | 162 | Identity and record could not be verified from the profile. No LICENSE file at repo root (plugin.json says MIT). |
| Arlan Marat (arla6ka) | [arla6ka/skills](https://github.com/arla6ka/skills) | MIT | 149 | Real name but no verifiable record in design. 85 SKILL.md files in one commit; ships an evals folder, which helps, but nobody checkable stan |
| Zhihuang Lin (oil-oil) | [oil-oil/oil-ui](https://github.com/oil-oil/oil-ui) | MIT | 103 | Real name is published but there is no checkable professional design record; the open-source skill is the free tier of a paid 'Pro' product, |
| Filip Wojda | [filipwojda/regards-skill](https://github.com/filipwojda/regards-skill) | MIT | 101 | Author is identifiable, but almost all rule content is inherited from taste-skill. Use only where it differs from upstream. |
| Bence Csernak (bencium) | [bencium/bencium-marketplace](https://github.com/bencium/bencium-marketplace) | MIT | 61 | Mixed marketplace (campaign strategy, EU AI Act review, Hungarian humanizer) from an AI consultant with no checkable interface-design record |
| Steven H-A (mrstev3n) | [mrstev3n/balise-skills](https://github.com/mrstev3n/balise-skills) | Apache-2.0 | 54 | Identifiable practitioner but only one evidence source and a very small public record; pack spans branding, legal, naming and motion, well b |
| Leon Lin (Leonxlnx) | [Leonxlnx/taste-skill-classics](https://github.com/Leonxlnx/taste-skill-classics) | MIT | 47 | Superseded material kept for compatibility; prompt-style presets (a 'variance engine', fake RNG step) rather than verifiable design rules. |
| 'Elaya' (elayadesign) | [elayadesign/ai-design-skills](https://github.com/elayadesign/ai-design-skills) | MIT | 32 | No author identity; the only commit in the clone is authored by 'Claude <noreply@anthropic.com>'. Star count (about 12.5k) is popularity onl |
| 'Ryan' (wheresryan22) | [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) | MIT | 31 | Identity and professional record not verifiable. The work itself is careful (evals, tests, CI, changelog), but it is illustration technique  |
| Prototyper / Protochase, Inc. (commit author Thijs Verreck) | [PrototyperAI/prototyper-ui](https://github.com/PrototyperAI/prototyper-ui) | MIT | 30 | Real company but no verifiable design record; accessibility claims (WCAG 2.1 AA) are inherited from Base UI rather than demonstrated. Compon |
| 'Jalaaldeen' (jalaalrd) | [jalaalrd/anti-ai-slop-writing](https://github.com/jalaalrd/anti-ai-slop-writing) | No licence file | 25 | No verifiable writing or design record. Research sources are named without links, so the claims cannot be traced. |
| Seth Hobson (wshobson) | [wshobson/agents](https://github.com/wshobson/agents) | MIT | 23 | Author is real, but this is a very large multi-contributor catalogue across every engineering domain; the ui-design and accessibility plugin |
| Afjal Hussein (INSANE0777) | [INSANE0777/awwwards-skills](https://github.com/INSANE0777/awwwards-skills) | MIT | 23 | No verifiable record. Content is tool-call procedure for one MCP server, including a site 'recreate' workflow; it holds few design rules and |
| ConardLi | [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | MIT | 22 | The main design skill is a rework of a vendor's unpublished system prompt, redistributed in the repo; provenance of that copy is unclear. RE |
| iArt.ai (commit author Yunfei Fu) | [iart-ai/web-animation-skills](https://github.com/iart-ai/web-animation-skills) | MIT | 22 | Lead-generation pack for a product; nine generic animation skills, no named practitioner, no evals. Some reduced-motion/WCAG mentions. |
| Stephen D. Turner | [stephenturner/skill-deslop](https://github.com/stephenturner/skill-deslop) | MIT | 22 | Author is real and well credentialed, but in genomics, and the content is an attributed remix. Use stop-slop, not this, as the source. |
| ehmo (handle only) | [ehmo/slopkit](https://github.com/ehmo/slopkit) | MIT | 17 | Identity not verified (GitHub profile page returned no name or bio). The repo itself is careful: CI, benchmarks against rival skills, attrib |
| rams.ai (HSLA0001 Inc.; commit author 'elirousso') | [rams-design/rams-plugin](https://github.com/rams-design/rams-plugin) | MIT | 12 | No named, checkable people behind it, and the plugin is the front end of a paid service whose 365 rules are not in the repo. It does cite WC |
| Teddy Ni (Teddarific) | [Teddarific/skills](https://github.com/Teddarific/skills) | No licence file | 10 | Identity unverified and the main skill is an attributed fork. No LICENSE file. Illustration technique, not interface rules. |
| CloudAI-X (anonymous) | [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | MIT | 9 | No identity. Content is a library API digest that calls itself 'verified' without showing tests or evals in the repo; version-specific claim |
| 'Ross' (rossark0; commit name Eder Rosa) | [rossark0/rossark-motion-skill](https://github.com/rossark0/rossark-motion-skill) | MIT | 9 | Could not verify any record; personal site did not load. Single-skill method for animating SVG characters, no evals. |
| Kelvin Adithya (kelvinkn17) | [kelvinkn17/skills](https://github.com/kelvinkn17/skills) | MIT | 4 | No record in interface or motion design; one skill imitates another product's sticker style. Two effect generators, no rules of general use. |
| 'tylerj' (tjcages) | [tjcages/linear](https://github.com/tjcages/linear) | MIT | 3 | Out of scope for UI/UX: it is project-tracking process for the Linear app, not Linear-style interface design. 'A proven methodology' is asse |
| 'cyw' (oso95) | [oso95/scroll-world](https://github.com/oso95/scroll-world) | MIT | 3 | No real name or design record. One skill reproducing a single scroll-flight effect seen on another site. |
| Sam Yost (samyost1) | [samyost1/3dicon](https://github.com/samyost1/3dicon) | MIT | 2 | No verifiable record. A generation pipeline for animated icons; contains no design rules to back. |
| Appllama (Antmind Ventures Pvt Ltd) | [Appllama/appllama-skills](https://github.com/Appllama/appllama-skills) | MIT | 0 | No named practitioner; the skill leads to a paid MCP product. Original Expo and React Native navigation and motion laws, unchecked against platform docs. Named in disagreements only (MOT-02). |

## Primary references

Most-cited reference sites behind `std` and `research` rules:

- w3.org: 437 references
- developer.apple.com: 309 references
- developer.mozilla.org: 251 references
- nngroup.com: 165 references
- web.dev: 109 references
- github.com: 81 references
- design-system.service.gov.uk: 60 references
- developer.chrome.com: 28 references
- guidance.publishing.service.gov.uk: 28 references
- developer.android.com: 27 references
- practicaltypography.com: 25 references
- learn.microsoft.com: 21 references
- designsystem.digital.gov: 16 references
- google.github.io: 16 references
- html.spec.whatwg.org: 14 references
- lawsofux.com: 13 references
- developers.google.com: 13 references
- baymard.com: 11 references
- react.dev: 9 references
- ftc.gov: 8 references
- designtokens.org: 8 references
- carbondesignsystem.com: 8 references
- raw.githubusercontent.com: 7 references
- gov.uk: 7 references
- help.figma.com: 7 references
- threejs.org: 7 references
