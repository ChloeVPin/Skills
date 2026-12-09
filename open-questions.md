# Open questions

Facts this research pass could not settle, with the conflicting or incomplete sources side by side. Nothing here was guessed into a rule. All items dated 2026-12-08.

## 1. INT-98 (`must`/`std`): primary reference is an expired Internet-Draft

- The canon keeps INT-98 at `must` "on the strength of the IETF Idempotency-Key draft and Stripe API guidance" (docs/disagreements.md).
- Fetched 2026-12-08: draft-ietf-httpapi-idempotency-key-header-07, published 15 October 2025, **"Expires: 18 April 2026"** — expired now. Its own status text: "It is inappropriate to use Internet-Drafts as reference material or to cite them other than as 'work in progress.'" The draft does support the rule's claim ("the request timed out. The client is left uncertain about the status of the resource.").
- The repo's own log (docs/verification/interaction.md) already records: "RFC 9110 section 9.2.2 could not be reached (page too long for the fetcher)."
- Unsettled: whether the draft has since been replaced by an RFC (check https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ — not fetched this session), and whether the owner wants INT-98 rebased from `std` to `research`/`consensus` or re-cited to RFC 9110 plus Stripe. WP1 verdict: partly supported; not downgraded (a reference exists and supports the claim), flagged for owner decision.

## 2. SYS-73, SYS-111, SYS-112, SYS-113, SYS-114: `std` on a draft community-group report

- Reference: Design Tokens Format Module, https://www.designtokens.org/tr/drafts/format/ — fetched 2026-12-08.
- The document's own status: "Draft Community Group Report ... It is not a W3C Standard nor is it on the W3C Standards Track ... Do not attempt to implement this version of the specification. Do not reference this version as authoritative in any way." (Version 2025.10, dated 08 September 2026.)
- The content does match every rule (character restrictions, circular-reference errors, `$deprecated`, `$extensions`, `{value, unit}` dimensions, `{group.token}` aliases) — verdict partly supported, flagged.
- Unsettled: owner decision whether a CG draft counts as "a specification" for the `std` basis, or whether these five rebase to `research`/`consensus` with a draft-status note.

## 3. APCA sign convention in COL-27

- Canon: "white on #f97316 is Lc 58 but 2.8:1".
- The official apca-w3.js (fetched from apcacontrast.com and run) returns **−58.41** for white-on-#f97316; APCA's own docs: "The minus sign merely indicates negative contrast, which means light text on a dark background."
- The canon's 58 is correct as a magnitude; whether the canon should state the sign convention is an owner taste call. WCAG half confirmed at 2.8031:1 by computation.

## 4. Baseline date caveats (status confirmed, exact months not re-derivable from badges)

- SUR-28 / disagreements: "unprefixed mask-image is Baseline since December 2023". MDN today: "Baseline Widely available" (no date in the banner I extracted). BCD property-level data showed only Firefox 53; Chrome/Safari unprefixed support is recorded under sub-features I did not fully trace. Status confirmed; the December 2023 date unverified.
- SYS-21: "color-scheme is Baseline since January 2022". MDN today: "Baseline Widely available". BCD: Chrome 81, Firefox 96, Safari 13. Plausible; exact date unverified.
- COL-35: "oklch Baseline since May 2023" — MDN banner confirms "available across browsers since May 2023" (agent-verified). Confirmed.
- MOT-105/108: scroll-driven animations "Baseline 2026" — MDN banner: "Baseline 2026 Newly available" (no month extracted); BCD lists Firefox 159, which may be a future-dated entry. Status confirmed; month unverified.
- LAY-43: anchor positioning "Newly available in January 2026 with Firefox 147" — MDN banner: "Baseline 2026"; BCD: Firefox 147 confirmed. Month unverified.

## 5. INT-108: `closedby` Safari support is in motion

- Canon (corrected entry): "the closedby attribute was given with no support caveat. Safari does not support it."
- Fetched 2026-12-08: BCD lists Safari 27.3 as `version_added` (no notes); caniuse shows "Safari 27.3 - TP: Supported" and 27.2-and-below not supported; MDN's closedBy page still says "Limited availability"; web-platform-dx explorer says "Baseline availability blocked since July 2025 by Safari". A WebKit commit (5c29ff6, Tim Nguyen) enables closedby "in stable".
- Unsettled: whether Safari 27.3 has shipped stable by the time the owner applies patches. The canon's statement is true for stable Safari ≤ 27.2 as of today; a dated note ("Safari 27.3 TP adds it; re-check at GA") is the honest patch. Third-party reporting expects a December 2026 GA — unconfirmed by Apple.
- **Settled in the fifth round (2026-12-08):** Apple's Safari 27.3 Beta Release Notes list closedby, and Safari 27.2 is the current release, so 27.3 is in beta, not shipped. The patch says Safari supports it only from 27.3 and to re-check when that ships.

## 6. The brief's "149 std rules" could not be reproduced exactly

- Measured 2026-12-08 from the files: 391 `std` rules, all with an evidence.md reference. Rules whose own text+values name no standard: 230 under a strict filter (no WCAG/ARIA/RFC/ISO/spec/Baseline/module names), 165 under a broader filter (also not naming Apple/Google/Microsoft/platforms). The prior audit's 149 presumably used a different keyword list; without it, the exact set is unknown. This pass adjudicated the 37 `std` rules whose references are not specs/platform-owner documents (the highest-risk subset) — see notes/wp1-verdicts.md.

## 7. WCAG "motion animation" definition (MOT-73's exclusion claim)

- Canon: WCAG 2.3.3's "definition of motion animation excludes colour and opacity changes" (also recorded in docs/verification/motion.md).
- The definition was not found on the WCAG 2.2 Recommendation page itself (grepped "purposeful animation", "not considered motion animation", "Motion animation:"). It likely lives in the Understanding document or the WCAG 2.0 glossary. Not fetched this session; the repo's earlier log claims it was verified. Low risk, recorded for completeness.

## 8. WRI-20's Apple HIG Writing sentence

- Reference resolves (200) and HIG Writing is platform guidance, but I did not read the specific sentence about linking directly to a setting this session (it was not in the WP3b fetch list). Verdict recorded as "supported (sentence-level read pending)". Owner may want a spot check before treating it as re-verified.

## 9. The public repo has no `source/` directory

- The brief describes `source/canon/*.json`, `source/cred/sources.json` and `source/scripts/` as the build inputs. `git ls-files` on origin/main (checked 2026-12-08, commit 705742d) lists 136 files: no `source/` tree. All patches in this deliverable are written as complete rule objects per topic (patches/<topic>.json) so the owner can apply them to the private canon JSON; the generated Markdown under skills/plumb/ was not hand-edited.
- Unsettled: whether the owner wants the source tree published, or whether the brief describes a private working copy.

## 10. WP5 reading gaps — status after the re-attempt (2026-12-08)

Full log with enumerations and samples: `notes/wp5-reading-gaps.md`.

1. **Material Design 3** — partially closed: developer.android.com confirms "13 tones", key-colour scheme generation, on-role pairings and labelSmall 11/16 first-party. m3.material.io itself remains JS-walled; two pages were read through a render proxy (marked as such). Web-specific M3 guidance (e.g. the "emphasized" default) stays unverified.
2. **~45 skipped Apple HIG topics** — the skip list is not in the repo, so the 45 cannot be enumerated from here; 16 specific HIG claims were verified instead (all confirmed; scope notes on SUR-74, MOT-08 and INT-41, items 12–13). HIG was read through Apple's first-party `.md` alternates.
3. **Hallmark's individual themes** — closed: 50 themes enumerated at `site/themes/<name>/tokens.css` (readable raw); dusk sampled. The specific themes the prior pass skipped are unknown (list not in repo); a full extraction is unblocked.
4. **~60 remaining Meng To effect recipes** — closed: 277 SKILL.md files, 115 web-design skills enumerated; all readable. The ~60 specific skips are unknown (list not in repo). Note: the repo grew from 274 to 277 skills since sources.md's audit.
5. **UI UX Pro Max's per-framework tables** — closed and read: `.claude/skills/ui-ux-pro-max/data/stacks/{react,swiftui,html-tailwind,vue,react-native}.csv` + react-performance.csv; schema carries Do/Don't/Code/Severity/Docs URL/Verified At per row.
6. **fluid-functionalism long components file** — closed: `skills/fluid-functionalism/references/craft.md` (206KB, generated from `lib/docs/prompt-entries.ts` — cite the TS source for any extraction); registry component files (data-table.tsx 379KB etc.) also readable.
## 11. PRF-81: "first interactive frame" merges two Apple targets

- Rule text: "reach the first interactive frame about 400ms after a cold launch". docs/disagreements.md: "WWDC 2019 sets 400ms to the first frame" (accurate).
- WWDC 2019 session 423: "we need to hit the goal of rendering our first frame within 400 milliseconds ... by the time that launch animation is complete, your app is interactive and responsive."
- So 400ms is the target for the first frame, and interactivity is due by the end of the launch animation. The rule's wording joins them. Owner wording decision; no patch proposed, because the value (400ms) is right.

## 12. MOT-08: the 0.2 Hz guidance is visionOS-scoped in the HIG

- Rule values: "loaders avoid slow sway near 0.2Hz". docs/disagreements.md: "The 0.2Hz limit comes from Apple's HIG."
- HIG Motion places the sentence ("avoid showing an oscillation that has a frequency of around 0.2 Hz because people can be very sensitive to this frequency") under Platform considerations > visionOS.
- The value is faithful; applying it to loaders on every platform is the canon's generalisation. Owner may want "(visionOS comfort guidance)" added to the disagreements note. Not an error, so no patch.

## 13. INT-41: "a sheet's Done" inactive rests on HIG illustrations

- docs/disagreements.md: "Apple HIG keeps Continue and a sheet's Done inactive until required data is present."
- Continue: HIG Entering data says so in prose. Done: HIG Sheets only shows "an inactive Done button" on the first and middle steps of a multi-step sheet, in illustrations, with no sentence tying it to required data.
- Supported, but by pictures for the Done half. If the owner wants every disagreements claim backed by prose, narrow the note to "Next or Continue".

## 14. Nineteen `std` rules rest mainly on non-standard sources (WP1 full pass)

- INT-35, MOT-127, PRF-02, PRF-27, PRF-28, PRF-31, PRF-32, PRF-35, PRF-37, PRF-80, PRF-93, PRF-97, PRF-98, PRF-99, SYS-88, SYS-115, SYS-121, TYP-104, WRI-29.
- Their cited sources are tool docs (Lighthouse), general web.dev articles, library docs (react.dev) or practitioners (NN/g, GOV.UK outside UK government services). Each rule's note in `notes/wp1-batch-N.md` names the source and what it lacks.
- None qualifies as a WP1 downgrade: every one has a reference that supports its core claim. The question is the label. `practice` or `consensus` fits better, but five are `must` (INT-35, PRF-02, PRF-37, SYS-88, WRI-29), which `practice` cannot carry; `consensus` needs three vetted tier A/B voices. INT-35 can stay `std` if the owner cites the HTML Standard: "The placeholder attribute should not be used as an alternative to a label."
- Batch 1 drew the line for web.dev at its "Learn Core Web Vitals" and "How to optimize INP" collections and the metric pages. Moving that line changes the performance half of this list.

## 15. PRF-93, PRF-53, PRF-80, PRF-97: Lighthouse 13 retired the cited audits

- The Lighthouse pages now carry notices: DOM size "has moved into the Optimize DOM size insight", text compression "has moved into the Document request latency insight", third-party facades "has been removed", animated content "has moved into the Improve image delivery insight" (all "as of Lighthouse 13").
- Patched: the stale tool facts in PRF-93, PRF-53, PRF-97 values and VIS-64's check (`patches/performance.json`, `patches/visual.json`).
- Owner decision: PRF-93's rule text keeps "stay under about 800 nodes … 1,400 as the failure line". The new DevTools insight has no node count (it flags layout or style work over 40ms touching more than 100 layout objects or 300 elements). Keep 800/1,400 as the canon's own line under `practice`, or restate the rule around the insight.
- PRF-80's pattern (facades) still stands; its only reference is now a removed audit page.

## 16. LAY-98 and LAY-107 pull in different directions on short messages

- LAY-98 (W3C i18n): `dir="auto"` on user-supplied text, including one-line chat messages.
- LAY-107 (Apple HIG): blocks of three lines or more align by their own direction; one- and two-line blocks stay aligned to the context. `dir="auto"` with `text-align: start` aligns any length by its first strong character, so it does not implement the three-line split.
- Both rules are supported by their sources; the conflict is between the sources. Owner picks one for the web, or scopes LAY-107 to Apple platforms.

## 17. TYP-99: does a rem term reach 200%?

- F94 backs the prohibition (no viewport-only font sizes). Neither reference says adding a rem term is enough.
- Batch 6 reader's arithmetic, not a source claim: `calc(1rem + 1vw)` grows about 1.56x at 200% zoom on a 1280px-wide viewport; the `clamp()` example about 1.6x. If that holds, the values do not meet 1.4.4 on their own and the check ("confirm text grows") would not catch it. Worth a rendered test before any edit.

## 18. Values stricter than, or contrary to, the platform owner (left unpatched)

These are wording or design choices, not stale facts, so no patch was written. Each is in its batch notes with the quote.

- **INT-109:** "never make a destructive button the default". Apple keeps a chosen destructive action (Empty Trash) as the Return default; its only prohibition is making Cancel the default.
- **INT-34:** "medium for heavy or destructive". Apple defines medium and heavy impacts by object weight and says to use each pattern only for its documented meaning.
- **INT-89:** "exactly one `type=submit` per form" is the canon's constraint; HTML supports several submit buttons (`formaction`, `formmethod`).
- **INT-64:** refocusing the trigger after an outside click has no source; MDN describes the return for keyboard close only.
- **SUR-57:** "avoid hand gestures" vs Apple's own `hand.thumbsup` / `hand.thumbsdown` for Like and Dislike.
- **SUR-43 (must):** "every icon from one set" vs Apple's explicit allowance for mixing custom and system icons.
- **UXF-74 (must):** "badge only for an unread count" vs Apple's "critical information".
- **A11-11:** "media controls" stay unflipped, but Apple flips the speaker icon and volume slider.
- **A11-64:** "inject on the next animation frame" vs MDN's "a later event-loop task, for example using setTimeout()".
- **COL-69:** pale gridlines (about 1.2:1) conform to WCAG 1.4.11 only when the values are also shown as text (Fig. 20).
- **PRF-35:** adds `poster`, which its own web.dev source advises against for GIF-style video.
- **WRI-08:** the Title Case lowercase list is narrower than both Apple's and Microsoft's (both lowercase from, into, onto, out, over, up, with).
- **SYS-107 (why):** Google says a structured-data manual action "doesn't affect how the page ranks"; the why implies a search penalty.

## 19. Evidence gaps from WP1

- 49 uncited URLs were needed to settle verdicts; the std-grade ones are listed in `evidence-additions.md` section E2 for the owner to add to `docs/evidence.md`.
- 26 cited references redirect to moved paths (24 MDN, Carbon tokens, Microsoft dialogs): section E3. They still resolve, so nothing is broken today.
- UXF-96 cites gdpr-info.eu, a private consultancy's copy of the GDPR; EUR-Lex is the primary host. EUR-Lex answered automated requests with a bot challenge (HTTP 202), so the Directive Art. 22 quote is the batch reader's and was not re-checked here. **Settled in the fifth round:** both texts were read in their Official Journal versions through the EU Publications Office (Regulation 2016/679 Recital 32; Directive 2011/83/EU Art. 22), saved in `wp5-cache/round5/`. UXF-96 now cites those and the EDPB consent guidelines, and the gdpr-info.eu link is swapped for EUR-Lex in `patches/evidence.md.diff`.

## Owner decisions, 2026-12-08

Walked through with the owner after the WP1 pass. Rule changes are in `patches/*.json`; reference and disagreement changes are in `patches/evidence.md.diff` and `patches/disagreements.md.diff` (both checked with `git apply --check`, not applied).

| Item | Decision | What was done |
|---|---|---|
| 1. INT-98 | Re-cite; keep `must`/`std` | Checked: the draft is not an RFC; it is live again as -09 (21 November 2026, expires 25 May 2027). RFC 9110 section 9.2.2 backs the rule: "A client SHOULD NOT automatically retry a request with a non-idempotent method unless it has some means to know that the request semantics are actually idempotent, regardless of the method, or some means to detect that the original request was never applied." Evidence diff swaps the expired -07 link for RFC 9110 plus the current draft. **Closed.** |
| 2. DTCG draft (SYS-73, SYS-111–114) | Keep `std`, mark as draft | Evidence diff labels the reference "draft report, not a W3C Standard". **Closed.** |
| 3. COL-27 APCA sign | Leave as 58 | No change. **Closed.** |
| 4. Baseline months | No decision asked | Still open: re-check when the months can be read from MDN. |
| 5. INT-108 closedby | Dated note | INT-108 values now say Safari only from 27.3, in Technology Preview as of 2026-12-08, re-check when it ships. **Closed until Safari 27.3 ships.** |
| 6. "149 std rules" | Superseded | WP1 now covers all 230 rules of the strict set. **Closed.** |
| 7. MOT-73 motion animation | Fact check | WCAG 2.3.3 Understanding: "Motion animation does not include changes of color, blurring, or opacity which do not change the perceived size, shape, or position of the element." (An erratum stops it excluding blurring.) Canon confirmed. **Closed.** |
| 8. WRI-20 | Fact check | HIG Writing: "If you need to direct someone to a setting, provide a direct link or button, rather than trying to describe its location." Confirmed. **Closed.** |
| 9. No `source/` tree | Private by design | Patches stay as rule objects for the private canon. **Closed.** |
| 14. 19 `std` labels | Case by case | INT-35 keeps `std`/`must`, re-cited to the HTML Standard. The other 18 become `practice`; four `must` rules drop to `should` (PRF-02, PRF-37, SYS-88, WRI-29). |
| 15. PRF-93 | Keep 800/1,400 as the canon's own line | Basis `practice`; values say the numbers are the canon's own and name the Lighthouse 13 replacement. PRF-80 relabelled `practice` with the rest of item 14. |
| 16. LAY-98 vs LAY-107 | LAY-98 wins on the web | LAY-107 scoped to Apple platforms (text, values, check); disagreements entry added. |
| 17. TYP-99 | Browser test, patch if it fails | Measured in Chromium: at 1280px wide and 200% zoom (page or text-only), calc(1rem + 1vw) grows 1.556x, the clamp() example 1.6x, plain rem 2x. It fails, so the values and check are patched. Settled in the fourth round: WCAG's wording puts the 200% on the text, not on the zoom step, so the check now asks for double size by 300% zoom, which both examples reach (2.11x and 2.13x, measured). |
| 18. 13 platform conflicts | Record as the canon's choice | Three existing disagreements entries extended (INT-109, WRI-08, SYS-107) and ten added. INT-109's existing note was also wrong: it said Apple gives a destructive alert no default, but Apple's Empty Trash example keeps it as the Return default. |
| 19. Evidence gaps | Add std-grade sources, fix moved links | Evidence diff adds 30 citations and updates every moved MDN, Carbon and Microsoft link (66 replacements across the file). |

### Second round: the remaining open items (2026-12-08)

| Item | What was done |
|---|---|
| 4. Baseline months | Read from web-features 3.49.0 (the dataset behind MDN's Baseline badges; browser data to 24 November 2026), cached at `wp5-cache/baseline/` outside the repo copy. Confirmed: masks 7 December 2023 (SUR-28), oklab/oklch 9 May 2023 (COL-35), scroll-driven animations 27 October 2026 (MOT-105, MOT-108), text-box 18 August 2026 (TYP-54), anchor positioning's core properties (anchor-name, position-area, position-try-fallbacks) 13 January 2026 with Firefox 147 (LAY-43). **Wrong:** color-scheme became Baseline on 3 February 2022, not January (SYS-21's disagreements note; fixed in `patches/disagreements.md.diff`). Side notes: the anchor-positioning feature as a whole is not Baseline (two `position-visibility` values lack support) and `position-anchor` only became Baseline on 14 September 2026; LAY-43 uses neither, so no change. **Closed.** |
| 11. PRF-81 | Rule text now separates Apple's two targets: first frame about 400ms after a cold launch, interactive when the launch animation ends. Also scoped to Apple platforms, since both sources are Apple's (`patches/performance.json`; disagreements entry updated). **Closed.** |
| 12. MOT-08 | Disagreements note now says the 0.2Hz guidance is visionOS comfort guidance that the canon applies on every platform. **Closed.** |
| 13. INT-41 | Disagreements note now credits Continue to HIG prose and the inactive Done to HIG Sheets illustrations. **Closed.** |
| three.js (WP1 first pass) | The manual still serves each page directly at `https://threejs.org/manual/pages/<name>.html` (same file as `manual/pages/` in mrdoob/three.js). All three pages read 2026-12-08: VIS-67's 3840 × 2160 cap and sqrt scaling are in the responsive page's code (`maxPixelCount=3840*2160`); VIS-74's dispose list, `ImageBitmap.close()` and "Instances of these classes can not be used after `dispose()`" are on the dispose page; VIS-75's glTF 2.0, `THREE.ColorManagement is enabled by default` and the darker/lighter symptoms are on the colour page; VIS-48's sRGB / NoColorSpace / Linear-sRGB split is there (sheen, specular, matcap and video maps are not named); VIS-49's OutputPass and `colorspace_fragment` steps are there. Evidence diff now points the five rules at the direct URLs instead of hash routes. The rules keep `std`: they are about three.js itself, and its manual is that library's owner documentation (unlike SYS-88, a framework-neutral rule resting on react.dev). **Closed.** |
| 10. WP5 reading gaps | See "WP5 reading gaps, second round" below. |


### WP5 reading gaps, second round (2026-12-08)

The owner's skip lists are not in the repo, so each gap was closed by reading everything the canon does not already use. Three readers worked in parallel; every quote in their notes was checked by script against the saved source files (`wp5-cache/`, outside the repo copy). Their classifications were spot-checked here, not redone row by row.

| Gap | What was read | Findings | Notes file |
|---|---|---|---|
| 1. Material Design 3 | Google's material-web token files and androidx `MotionTokens.kt`, first party, no proxy | All five MOT-132 cubic-beziers confirmed on web and Android. The two-segment emphasized curve exists on Android only; material-web sets its emphasized token to the standard curve. Six spring tokens are new to the canon. MOT-131's 150/75ms fade was a library default, not a token value: **patched** (`patches/motion.json`). m3.material.io itself still needs JavaScript and was not read. | notes/wp5-hig-m3.md |
| 2. Apple HIG | 158 topics enumerated; 131 not cited by the canon (so the gap was wider than ~45); 72 read, 59 skipped with a reason each (visionOS, tvOS, hardware, payments …) | 439 findings: 185 covered, 90 refine a rule, 159 new, 5 conflict. 242 distinct proposals. | notes/wp5-hig-m3.md |
| 3. Hallmark | All 50 themes' tokens.css and base.css, 16 style.css | One shared system: 4px spacing base in 50/50, 1.25 type ratio in 46, one easing set in 50. Computed contrast of body text passes in every theme. Theme values that break canon rules: manifesto (vw-only display size, TYP-99), terminal (15px body, TYP-13), blueprint and squeeze (light color-scheme on dark grounds, COL-59), carnival (1.19:1 accent marquee text if on the page ground). | notes/wp5-mengto-hallmark.md |
| 4. Meng To | 115 web-design recipes: 21 already reflected, 94 read in full | 220 rows: 57 covered, 52 refine, 13 new, 98 conflict (mostly recipes breaking canon motion and accessibility rules). 67 proposals, all practice. | notes/wp5-mengto-hallmark.md |
| 5. UI UX Pro Max | 1,390 rows in 24 CSVs: 335 interface guidance, 1,055 framework usage | Of 335 interface rows: 306 covered, 12 conflict, 6 refine, 11 new. Several rows are wrong against their own docs (e.g. html-tailwind#1 says Tailwind animations respect reduced motion; Tailwind's docs make that opt-in with `motion-safe`/`motion-reduce`). | notes/wp5-promax-fluid.md |
| 6. fluid-functionalism | All of craft.md, cited to `lib/docs/prompt-entries.ts` | 194 behaviours covered; 69 findings: 31 conflict (14 against `must` rules, e.g. single-key shortcuts acting on a hovered row, 18px touching carousel dots, colour-only current breadcrumb), 10 refine, 28 new. | notes/wp5-promax-fluid.md |

Corrections to the canon's own records found while reading, all applied as patches or diff entries:
- MOT-131's fade value (above).
- disagreements.md said "MengTo caps parallax below 5%"; its cinematic recipes use 16-18% of the viewport (`parallaxSpeed || 0.18`). Entry corrected in `patches/disagreements.md.diff`.
- disagreements.md said nutlope swaps dark-theme shadows for rings; 5 of Hallmark's 14 dark themes keep heavy drop shadows (dusk: 0.7 alpha). Entry qualified in the same diff.

Not read: m3.material.io (JavaScript only); 59 HIG topics outside interface design (listed with reasons); files Meng To recipes point to outside SKILL.md; 34 of 50 Hallmark style.css files.

## 20. VIS-21 and PRF-52 / MOT-81 clamp the same time step differently

- VIS-21: "Cap each simulation step at 64ms so a resumed tab does not jump." PRF-52 and MOT-81: clamp the delta to 1/30s (about 33ms).
- Same mechanism, two numbers. Owner picks one; two rules already agree on 1/30s.

## 21. TYP-17 vs TYP-18 on display headings that wrap

- TYP-17 (must): display line-height 1.0-1.1. TYP-18 (must): any text that wraps gets at least 1.3, except one or two lines "in a height-limited row".
- A two-line hero heading at 1.05 satisfies TYP-17 and breaks TYP-18 unless it sits in a height-limited row. Owner decides whether display headings are an exception to TYP-18.

## 22. A11-58 keeps spinners; VIS-21 freezes "every animated effect"

- A11-58 (must): under reduced motion keep spinners, progress and press feedback. VIS-21: show a static frame under reduced motion for every animated effect.
- VIS-21 sits in the visual-effects topic and probably means decorative effects; saying so in its text would remove the overlap.

## 23. PRF-48 vs VIS-26 on reading scroll position

- PRF-48: never animate from a scroll listener or polled scrollY. VIS-26: compute each frame from progress p derived from section position.
- Compatible if VIS-26's progress comes from a CSS scroll timeline or an IntersectionObserver-driven read, but VIS-26 does not say so. A clause in VIS-26 would settle it.

## 24. Proposals from the reading gaps (owner adoption)

- 364 proposed rules or refinements across the three WP5 notes files: 242 from Apple HIG (std), 67 from Meng To (practice), 17 from UI UX Pro Max (6 refine, 11 new) and 38 from fluid-functionalism (10 refine, 28 new). Conflict rows are listed separately in each file. Each has a short verbatim quote, the nearest canon rule and a suggested topic, tier and basis.
- None was added to the canon: new rules need IDs in the private canon, and most single-source ideas are `practice` and need the owner's taste call. Strongest candidates to start with: HIG rating prompts, in-page tab limits, popover limits, passkeys, and the generative-AI and machine-learning pages (a platform-owner source for UXF-104 to UXF-106); fluid-functionalism's edit-stable table rows and burst-merged undo; Meng To's rule against clipping a focusable element's own focus outline.
- LAY-12's 12px and 24px spacing match Apple's pointer padding figures, which are padding around a hit region rather than gaps between controls. LAY-12 does not cite Apple, so this is a coincidence of numbers, not a misreading; no change made.

## Owner decisions, third round (2026-12-08)

Items 20-23 walked through with the owner. Rule changes are in `patches/visual.json`, `patches/typography.json` and `patches/performance.json`.

| Item | Decision | What was done |
|---|---|---|
| 20. Resume time step | 1/30s everywhere | VIS-21's values now clamp each step with `dt = Math.min(dt, 1/30)`, as PRF-52 and MOT-81 already did. No source set 64ms. **Closed.** |
| 21. Display headings that wrap | Exempt display headings of up to two lines | TYP-18 gains an `unless`: a display heading of up to two lines may keep TYP-17's 1.0-1.1; at three lines TYP-18 applies. Its values and check say the same. The two-line limit follows the Apple HIG Typography sentence TYP-18 already cites ("If you need to display three or more lines of text, avoid tight leading"). **Closed.** |
| 22. Spinners under reduced motion | Scope VIS-21 | VIS-21's text now freezes decorative effects only, its values say spinners, progress and press feedback keep moving (A11-58), and its check tests both. **Closed.** |
| 23. Scroll position | A clause in both rules | VIS-26's values now say where p comes from: `animation-timeline: view()` for CSS; for canvas or WebGL, a `ViewTimeline`'s `currentTime` read once per frame (divide by 100 and clamp), or the section's position read once per frame only while an IntersectionObserver reports it on screen; never a scroll event listener. PRF-48 gains the matching `unless`. Browser test (Chrome 156): `ViewTimeline.currentTime` equalled VIS-26's formula times 100 at five positions in range and ran past 0-100 outside it. `ViewTimeline` is Baseline newly available since 27 October 2026 (web-features 3.49.0). **Closed.** |
| 24. Proposals from the reading gaps | Triage all of them | `proposals-triage.md` (and `.json`) sorts every proposal: 367 once Material and Hallmark rows are counted and repeats merged, of which 170 adopt, 90 maybe, 105 drop and 2 already done. Three readers worked from one rubric; 12 verdicts were spot-checked against the canon and held. Nothing is in the canon yet: adopts need IDs in the private canon, and the 13 maybes that would change a `must` rule are listed first. **Triaged; adoption is the owner's.** |

## Must-rule maybes (2026-12-08)

The 13 triaged proposals that would change a `must` rule were decided in a review the owner delegated. Each decision rests on a sentence read in the saved source page; every quote was re-checked against that page. Full table and the drafted new rules: `proposals-triage.md`, "Must-rule maybes, decided".

| Outcome | Proposals | Where |
|---|---|---|
| Rule patched | INT-10 (P097: an option list may mark its choice with a checkmark alone), INT-72 (P196: Apple custom keyboards play the system key click), COL-87 (P216: ink drawn over a PDF or photo keeps fixed colours), A11-85 (P219: controls that fade during playback, when any input brings them back), INT-16 (P221: Apple's 12 and 24 points are hit-region padding, not gaps; P222: pointer bar buttons' hit regions may meet), INT-23 (P346: right-click always opens a context menu; a custom one only on elements with their own actions, with keyboard access and a visible second path; text fields keep the system menu) | `patches/interaction.json`, `color.json`, `accessibility.json` |
| New rule drafted, `must` rule untouched | P013 (humour in translated or repeated strings, consider/std), P064 (video at its own aspect ratio, no baked-in bars, should/std), P191 (Shift-click on desktop steppers, consider/std), P247 (drop decoration before shrinking type at narrow widths, consider/practice) | `proposals-triage.md`; IDs assigned in the fourth round: WRI-120, SUR-111, INT-137, LAY-123 |
| Recorded only | P299: VIS-12 keeps its ban; an approved photo of a real person is cropped or isolated, never regenerated | `patches/disagreements.md.diff` |
| Dropped | P255: SUR-59 already records source and licence for found images | — |

## Fourth round: the rest of the proposals, written as patches (2026-12-08)

The owner asked for everything still open to be finished, with the remaining calls delegated rather than brought back one by one. Every decision below was made in that delegated review against the saved source pages; quotes were re-checked by script.

| Item | Decision | What was done |
|---|---|---|
| The 77 remaining maybes | 36 adopt, 15 record, 26 drop | Adopts written with the rest (below). The 15 records are new or extended entries in `patches/disagreements.md.diff`. Each decision and reason is in `proposals-triage.md` (reasons starting "Maybe in triage"). **Closed.** |
| Sources from the WP4 audit | Four voices added; shiftnudge B; eight not added | antfu (A), s0xDk (B), diip3sh (B) and Appllama (C) get `sources.md` rows (`patches/sources.md.diff`, "Rules citing" 0), because disagreements entries now name them. shiftnudge is plain B but gets no row until something cites it. Reasons: `source-audit-additions.md`, "Decisions". **Closed.** |
| Candidate rule ideas from that audit | Four recorded, one already in the canon | MOT-12 (physics-only motion), TYP-45 (monospace for technical values), LAY-01 (spacing steps) and MOT-02 (frequency gate) recorded in disagreements; PRO-30 already says the dickwu point. **Closed.** |
| MOT-02 and platform transitions | Add an `unless` | Apple's Motion page sets its frequent-interaction advice under custom motion and says the system already animates standard elements. MOT-02 now keeps animations the platform supplies on standard, unmodified components and adds nothing to them; its check skips those but still counts any added or swapped-in motion. Android's predictive back page agrees: back-to-home, cross-task and cross-activity animations are system animations once an app opts in. **Closed.** |
| m3.material.io | Read first-hand | Its content files are public JSON (allowed by robots.txt). Findings: `notes/wp5-m3-site.md`. MOT-132 now says emphasized for most transitions and standard for small ones, with Material's starting durations and its legacy status; MOT-131 notes the legacy status; MOT-50 gains an `unless` for M3 Expressive; the springs are a new rule, MOT-138, with Material's web curves. **Closed.** |
| Writing the adopted proposals | 205 of 206 adopts written | They became 186 entries: 60 refinements and 126 new rules. With the four drafted rules from the must-rule maybes and the MOT-02 follow-up, the patches refine 61 rules and add 130. New IDs run from the next free number in each topic: A11-112 to A11-117, COL-92, INT-130 to INT-171, LAY-113 to LAY-123, MOT-135 to MOT-138, PRF-100 to PRF-102, SUR-99 to SUR-111, TYP-108 to TYP-110, UXF-123 to UXF-148, VIS-76 to VIS-88, WRI-116 to WRI-123. Each pid's rule is in the "Written as" column of `proposals-triage.md`. P363 was not written: INT-125 already says it. **Closed.** |
| Refinements that touch a `must` rule | 3 accept, 7 soften, 1 split | Eleven refinements added detail to `must` rules. Where the detail would have become a new pass/fail line (A11-15, A11-20, A11-63, COL-32, INT-14, INT-45, VIS-25), it now reads as attributed guidance and the check is unchanged. A11-24's self-playing demo transcript became its own `should` rule, A11-117, and A11-24 is untouched. INT-11, LAY-58 and UXF-98 were accepted as written. **Closed.** |
| Consistency fixes found while writing | Done | UXF-81 allows a single alert above a modal, as INT-67 now does. INT-109's disagreements note drops the action-sheet sentence, because the rule now includes Apple's order. INT-11's point that `clip-path` clips the element's own outline was confirmed in a browser test (`wp5-cache/browser-test/clip.html`). P301's point-size advice was checked against three.js r180's source. |

Left open at the end of this round, and answered in the fifth round below:

- 23 new or refined rules contained a detail the saved sources do not give, such as a web API name or how a CSS property computes, labelled "the canon's own reading" in their values.
- Item 5's dated note (INT-108 and Safari 27.3) and UXF-96's EUR-Lex page (behind a bot check).

## Fifth round: every remaining question answered (2026-12-08)

The owner asked for every question left after the fourth round to be answered, and the work completed as far as it goes. Judgement calls were again delegated; facts were checked against first-party pages, saved under `wp5-cache/round5/` and `wp5-cache/ownreading/`.

| Item | Answer | What was done |
|---|---|---|
| The 23 details labelled "the canon's own reading" | 13 facts checked, 10 scope calls decided | 11 facts confirmed and 2 partly confirmed against first-party documentation (HTML, URL, CSS, Pointer Events and WebAuthn specs, Microsoft Learn, Android and Apple developer docs, Next.js docs). UXF-145 drops the context-menu detail and WRI-117 says the site, not the browser, cannot tell Face ID from Touch ID. Each now cites its source. The 10 scope extensions were kept (9) or reworded (UXF-143) in the delegated review and are stated as the canon's own choice. No rule carries the label now. **Closed.** |
| Browser-version and Baseline claims | All 46 checked, 5 fixed | Compared with web-features 3.49.0 and MDN browser-compat-data: MOT-88 (types are Safari 18.2 and Firefox 147, Baseline 13 January 2026), PRF-48 (Safari never made wheel listeners passive by default), COL-77 (accent-color fully supported only from Safari 26.2, not Baseline), SUR-28 (the -webkit- mask prefix only for Chrome before 120 and Safari before 15.4), COL-45 (color-mix()'s oklab default came with CSS Color 5 in 2025). MOT-84 notes Firefox 162 in beta. SUR-72's check no longer depends on Safari 26 tinting, which no Apple or WebKit page describes. **Closed.** |
| 5. INT-108 and Safari 27.3 | Still in beta | Apple's Safari 27.3 Beta Release Notes list closedby; Safari 27.2 is current. The patch says Safari supports it only from 27.3, to re-check when it ships. |
| 19. UXF-96's EU sources | Read in the Official Journal text | Regulation 2016/679 Recital 32 and Directive 2011/83/EU Art. 22 fetched through the EU Publications Office (EUR-Lex's bot check was not worked around). UXF-96 cites them with the EDPB consent guidelines; the gdpr-info.eu link is swapped for EUR-Lex. **Closed.** |
| Proxy reads (REPORT section 9) | Re-checked first-hand | Apple HIG Color, Typography and Materials from Apple's own Markdown (all 15 TYP-95 table rows match), m3.material.io's content files, USWDS direct. No verdict changed (`notes/wp3b-platform-guidance.md`, addendum 4). **Closed.** |
| Inferred details (REPORT section 9) | Tested | COL-48's `@supports (color: oklch(0 0 0))` works in a browser test; A11-48's 4px gap follows from WCAG 2.5.8's circle rule (computed). **Closed.** |
| danielwh2's licence name | Explained | The LICENSE was committed by the publisher's own account, whose commits are signed "Daniel" and "Daniel White"; the grant comes from the publisher (`source-audit-additions.md`). **Closed.** |
| PRF-52 and the 30fps cap | Fixed, owner's 1/30s kept | Gating at exactly 1/30s and then clamping ran animation 4-17% slow on 75Hz and 144Hz screens (simulated). The cap now sums clamped per-frame deltas; VIS-21 agrees. MOT-81 needed no change. **Closed.** |
| A11-58 against MOT-74 | Reworded | "Scroll stories still advance with the user's own scrolling" now says a scroll story becomes a stacked document read by ordinary scrolling; neither `must` rule's requirement changes. **Closed.** |
| Reading gaps: the last unread files | All read | 333 files beside the `SKILL.md` of Meng To's web-design skills and the 34 remaining Hallmark stylesheets (12 Meng To files left out: licence texts, vendored addons, a base64 font). 166 findings, each re-read in the delegated review: 54 adopted and written (41 refinements and 11 new rules, A11-118, INT-172, LAY-124, LAY-125, MOT-139, PRF-103, SUR-112, TYP-111, VIS-89 to VIS-91), 24 recorded as disagreements, 88 dropped. Four existing disagreements entries were corrected where the sources' own files contradict them (TYP-27, A11-29, LAY-61, LAY-42). Table: `proposals-triage.md`, "Third-round reading". **Closed.** |

Still open, by nature rather than for lack of work: Safari 27.3 and Firefox 162 have not shipped (INT-108, MOT-84), and MDN browser-compat-data contradicts itself on Firefox's `<text-edge>` type, which keeps the text-box feature off Baseline although the property itself is Baseline (TYP-54). Re-check those when they move (REPORT.md section 11, item 6).
