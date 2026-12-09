# WP5 — reading gaps: re-attempt log (2026-12-08)

> **Superseded by the second round (2026-12-08):** every gap below was then read in full; see open-questions.md, "WP5 reading gaps, second round", and notes/wp5-hig-m3.md, notes/wp5-mengto-hallmark.md, notes/wp5-promax-fluid.md.

The brief lists six known reading gaps and asks for a re-attempt in order, recording what could and could not be read. Items 1-2 were covered by the verification pass (see notes/wp3b-platform-guidance.md and verification-logs/); items 3-6 were re-attempted directly against the public repos on 2026-12-08. All four were readable; the owner's prior gap lists (which specific themes/recipes/tables were skipped) are not in the repo, so this log records what is there and what was read, not a reconstruction of the skip lists.

## 1. Material Design 3 (JS-walled site) — partially closed

- m3.material.io remains a JS shell for direct fetching. developer.android.com/develop/ui/compose/designsystems/material3 (476KB, first-party) was fetched and read: it confirms "a tonal palette of 13 tones, which are used by Material 3 components", the key-colour scheme generation, the on-role pairings, and the type scale including "labelSmall ... Roboto Medium, 11/16".
- Two m3.material.io pages (styles/color/system/overview and m3/pages/color/how-the-system-works) were read through a render proxy (r.jina.ai) against their official URLs; the tone-value enumeration there ("0 to 100 in increments of 10, as well as 95, 98, and 99") is recorded as proxy-read, first-party-unconfirmed. The canon does not state that enumeration, so no patch follows from it. Re-checked first-hand later the same day from the site's own content files (`wp5-cache/m3-site/`); the enumeration holds.
- The /material3/typography and /material3/color-scheme subpages 404 on developer.android.com; all M3 content lives on the main page. m2.dev now redirects to an unrelated site (m360.newbuilds.com) and is unusable as a source; no canon reference uses it (checked).
- Web-specific M3 guidance (e.g. the "emphasized" default curve) was not read first hand; recorded as unverified in verification-logs/motion.md.

## 2. ~45 skipped Apple HIG topics — partially closed

- The skip list lives in the owner's prior research, not in the repo, so the 45 cannot be enumerated from here. This pass verified 13 specific HIG claims instead (COL-88, COL-89, COL-91, TYP-95, TYP-106, TYP-107, SUR-74, INT-13, INT-14, WRI-16, UXF-101, PRF-81, MOT-08), all confirmed, one scope note (SUR-74's 80%/10% margin sentence sits in the macOS document-icons section).
- Method note: HIG pages are JS shells; Apple serves a first-party markdown alternate at <page-url>.md, which is what was fetched (curl/webfetch, no proxy). The slugs `performance` and `user-experience` return only the JS shell (invalid pages).

## 3. Hallmark's individual themes — closed (readable, enumerated)

- Repo nutlope/hallmark (already tiered in sources.md): 860 files on main. The themes live at `site/themes/<name>/` with `tokens.css`, `style.css`, `base.css` (some with `page.js`), plus `site/js/themes.js`.
- **50 themes enumerated**: almanac, arcade, atelier, bloom, blueprint, broadside, brutal, carnival, cobalt, console, coral, darkroom, dose, dusk, editorial, formwork, furrow, garden, grid, halftone, hedgerow, hum, ink, kiln, loom, lumen, manifesto, midnight, newsprint, overprint, pasteup, piste, refract, ribbon, rim, riso, solstice, specimen, spore, sport, squeeze, sticker, studio, terminal, terrazzo, ultraviolet, vantage, vellum, wayfind, werkstatt.
- Sample read: `site/themes/dusk/tokens.css` — a full dark token set (space scale 2px-144px; text scale 0.8125rem-2.375rem plus clamp() display/section/title/lead tokens; ease tokens). Readable raw via raw.githubusercontent.com.
- Not done: reading all 50 themes' tokens and comparing them against canon rules (that is an extraction task for a later pass, now unblocked).

## 4. ~60 remaining Meng To effect recipes — closed (readable, enumerated)

- Repo MengTo/Skills: 2,340 files, **277 SKILL.md files** across 12 categories (3d, codex, game-combat, game-development, illustration, mac-development, media, procedural-film, ui, video-editing, web-design, workflow). The web-design category holds exactly **115 skills**, matching sources.md's audit note ("274 skills (115 web-design)") — the repo has grown from 274 to 277 skills since that audit, which the owner may want to note.
- The effect-recipe gap is targetable inside web-design (names extracted: add-mouse-driven-orbit, shader-cursor-trail, ambient-section-particles, animation-on-scroll, atmosphere-background, beam-glow-states, beautiful-shadows, css-alpha-masking, css-border-gradient, dither-background, ... 115 total).
- Not done: reading the ~60 specific recipes the owner's prior pass skipped (list not in the repo). All are publicly readable now.

## 5. UI UX Pro Max's per-framework tables — closed (readable, read)

- Repo nextlevelbuilder/ui-ux-pro-max-skill: the per-framework tables are at `.claude/skills/ui-ux-pro-max/data/stacks/`: **react.csv (67 rows), swiftui.csv (51), html-tailwind.csv (60), vue.csv, react-native.csv**, plus `react-performance.csv`. All readable raw.
- Schema confirmed by reading the headers: `No, Category, Guideline, Description, Do, Don't, Code Good, Code Bad, Severity, Docs URL, Applies To, Status, Verified At`. Rows carry their own Docs URL and a "Verified At" column — the repo self-dates its verification, which is useful for WP7-style freshness checks.
- Sample rows read: react.csv #1 "Use useState for local state" (Severity column, Docs URL present); swiftui.csv #1 "Use struct for views"; html-tailwind.csv #1 "Use Tailwind animate utilities ... respect reduced-motion".
- Note for the owner: these tables are framework-usage guidelines (like the canon's GSAP/three.js entries), not general interface rules; any adoption should follow the same treatment.

## 6. The long components file in fluid-functionalism — closed (readable, located)

- Repo mickadesign/fluid-functionalism: the long file is `skills/fluid-functionalism/references/craft.md` (**206,486 bytes**). Its header states it is GENERATED from `lib/docs/prompt-entries.ts` by `scripts/build-skill-craft.mjs` and must not be hand-edited — so the canonical source for any rule extracted from it is `lib/docs/prompt-entries.ts`.
- Content confirmed by reading the head: "The interaction-design decisions built into each component and system — exact behaviors, exact values, and the why. Read the relevant section before composing with, wrapping, extending, or imitating that component: these are constraints to compose around, not suggestions."
- The repo also carries large registry components (`registry/default/data-table.tsx` at 379KB, `color-picker.tsx` 104KB, `slider.tsx` 82KB) — if the owner's gap meant a component source file rather than the craft reference, both are readable.
- Not done: extracting specific craft entries against canon rules (extraction task, now unblocked).

## Summary

Could read: everything above — all six gap areas are publicly accessible and were located, enumerated and sample-read on 2026-12-08. Could not read: the owner's prior skip lists (which specific themes/recipes/topics were skipped), the paywalled shiftnudge method (recorded in WP4), and first-party M3 web-specific guidance (JS-walled; proxy-read only, marked as such). No gap was filled with a guess.

## Later rounds (2026-12-08)

- Second round: all six gaps read in full (`notes/wp5-hig-m3.md`, `wp5-mengto-hallmark.md`, `wp5-promax-fluid.md`).
- Fourth round: m3.material.io read first-hand from its public content files (`notes/wp5-m3-site.md`), which closes gap 1, including the web-specific M3 easing guidance noted above as unverified.
- Fifth round: the files beside the `SKILL.md` of Meng To's 115 web-design skills (333 of 345; licence texts, vendored addons and one base64 font left out) and the 34 Hallmark theme stylesheets not yet read were read in full ("Third round" sections of `notes/wp5-mengto-hallmark.md`). Nothing in the six gap areas is left unread, apart from what was set aside with reasons: Apple HIG topics outside interface design, and Meng To's 162 skills outside the web-design category, which the gap never covered.

