# WP5: UI UX Pro Max stack tables and fluid-functionalism craft (2026-12-08)

Closes the two reading gaps left open in notes/wp5-reading-gaps.md sections 5 and 6. Canon compared: canon_snapshot.json, 1,455 rules. Positions already recorded in docs/disagreements.md are cited by line ("disag L231") and not repeated as new findings.

## 1. Method

**Sources, pinned**

- UI UX Pro Max: nextlevelbuilder/ui-ux-pro-max-skill at `9ea32acb021f2a8cc1389cc941f9219c75d16e8e` (2026-12-09T01:09:35Z). Tier C in sources.md.
- fluid-functionalism: mickadesign/fluid-functionalism at `d26eb157fa690d337a4a481f628d90c402b575c8` (2026-12-08T23:46:33Z). Tier B, one voice.
- All files came from raw.githubusercontent.com at those commits. Directory listings and commit metadata came from the GitHub API, 4 calls. Requests ran one at a time with pauses; no logins.

**Saved files** (under wp5-cache/promax-fluid/)

- `promax/*.csv`: 23 stack CSVs from `.claude/skills/ui-ux-pro-max/data/stacks/`, plus `react-performance.csv`.
  - Note that `react-performance.csv` lives in `data/`, not `stacks/`; the earlier note filed it as a stack file.
- `fluid/craft.md`: 207,074 bytes, 858 lines.
- `fluid/prompt-entries.ts`: 282,531 bytes. This is the generator source. Every fluid finding cites its entry key and line in this file.
- `docs/`: 25 Docs URL fetches. All returned HTTP 200.
- Listings and commit JSON sit beside these.

**Rows read**

- All 1,390 data rows across the 24 CSVs: 1,346 stack rows and 44 react-performance rows.
- The earlier note's counts (react 67, swiftui 51, html-tailwind 60) included the header line. The true counts are 66, 50 and 59.
- Status column: 1,275 rows are active and 71 deprecated. The deprecated rows are all 55 UWP rows plus 16 others.

**How rows were classified**

- Each row was classified once.
- A row is **interface** when its claim has a user-visible consequence (accessibility, input, feedback, layout, motion, perceived speed, rendering correctness) and either:
  - it can be stated without the framework API, or
  - it maps to the canon's library-specific entries, the way GSAP and three.js are handled (MOT-109 to MOT-111, VIS-48/49/67/74/75, PRF-85/86).
- A row is **framework** when it is about code organisation, state, APIs, typing, testing, tooling, build, dependency versions, data-fetching internals or code-level JS performance.
- Consistency calls:
  - Every stable-key or list-identity row counts as interface → PRF-82. PRF-82 is scoped to "declarative native UI", but its key clause is general.
  - Virtualisation counts as interface → PRF-53.
  - Code-splitting and lazy-component rows count as interface → PRF-32, PRF-27, PRF-57. Data-fetch API rows count as framework.
  - Theming-token rows count as interface → SYS-10.
  - Background-thread rows on desktop stacks count as interface (UI responsiveness) → PRF-50.

**Docs URLs**

- 335 interface rows. 286 carry a Docs URL; 49 carry none. react-performance has no Docs URL column, and astro, nextjs, swiftui, react-native, html-tailwind and others leave some blank.
- Almost every URL is the framework's or library's own documentation, which is first-party for the API. The exceptions among interface rows:
  - 7 PySide6 rows link the qfluentwidgets.com home page. That is a third-party widget library's landing page, not documentation for the claim.
  - 3 three.js rows link MDN; 1 links npmjs.com; 1 links w3.org.
  - 1 JavaFX row links w3.org and 1 links kordamp.org (Ikonli, first-party for that library).
  - 1 Laravel row links tailwindcss.com.
- First-party API pages almost never argue the UX claim itself. They show the mechanism.
- Fetches were made only for rows proposed as new, refines or conflicts.
  - winui#56's page was fetched while it was still a candidate; the row was then reclassified as covered.
  - uwp#40 was not fetched: deprecated, no rule proposed.
- Tailwind's gray-400 was read from `packages/tailwindcss/theme.css` on main (not a pinned tag), because the html-tailwind CSV targets Tailwind 4 (58 mentions of "tailwind 4"). Contrast was computed from OKLCH to sRGB with the WCAG luminance formula.

**Fetch failures and limits**

- No HTTP failures.
- threejs.org/docs/#… URLs return a client-rendered shell that lists API names only. The fragment is never sent, so the lerp, PerspectiveCamera and Timer claims could not be checked on that site.
- Two pages redirected:
  - livewire.laravel.com/docs/validation → /docs/4.x/validation.
  - MDN /Web/CSS/cursor → /Web/CSS/Reference/Properties/cursor.

**Data-quality notes**

- In pyside6-qss.csv the Code Good and Code Bad columns appear swapped on some rows. Example: #10's "Code Bad" holds the guard that the row recommends. Only Do/Don't text was used.
- fluid craft.md contradicts itself in four places (§3.3).

**Quotes**

- Every quote is copied from the saved files: CSV cells, craft.md, or the fetched page text with tags stripped.
- craft.md line numbers are given as `md:L`. TS lines are given as `ts:L`.

## 2. UI UX Pro Max

### 2.1 Counts per file

| File | Rows | Interface | Framework | Interface: covered / finding |
|---|---|---|---|---|
| angular | 50 | 5 | 45 | 5 / 0 |
| astro | 53 | 6 | 47 | 5 / 1 |
| avalonia | 56 | 10 | 46 | 10 / 0 |
| flutter | 52 | 11 | 41 | 11 / 0 |
| html-tailwind | 59 | 40 | 19 | 36 / 4 |
| javafx | 75 | 27 | 48 | 23 / 4 |
| jetpack-compose | 52 | 9 | 43 | 9 / 0 |
| laravel | 50 | 8 | 42 | 7 / 1 |
| nextjs | 60 | 11 | 49 | 11 / 0 |
| nuxt-ui | 83 | 8 | 75 | 6 / 2 |
| nuxtjs | 67 | 4 | 63 | 4 / 0 |
| pyside6-qss | 68 | 40 | 28 | 33 / 7 |
| react-native | 51 | 19 | 32 | 19 / 0 |
| react-performance (data/) | 44 | 8 | 36 | 8 / 0 |
| react | 66 | 11 | 55 | 11 / 0 |
| shadcn | 68 | 10 | 58 | 10 / 0 |
| svelte | 55 | 6 | 49 | 6 / 0 |
| swiftui | 50 | 11 | 39 | 10 / 1 |
| threejs | 53 | 21 | 32 | 18 / 3 |
| uno | 59 | 17 | 42 | 14 / 3 |
| uwp (all deprecated) | 55 | 16 | 39 | 15 / 1 |
| vue | 49 | 5 | 44 | 5 / 0 |
| winui | 59 | 17 | 42 | 15 / 2 |
| wpf | 56 | 15 | 41 | 15 / 0 |
| **Total** | **1,390** | **335** | **1,055** | **306 / 29** |

These tables are mostly framework how-to. The interface share is highest in html-tailwind (68%), pyside6-qss (59%), threejs (40%) and javafx (36%), and lowest in nuxt-ui (10%) and nuxtjs (6%).

### 2.2 Findings (interface rows not simply covered)

Basis follows sources.md. Pro Max alone is opinion and at most `consider`. A rule rises only where a first-party page or other canon sources back it (§2.3).

| File#row | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| html-tailwind#1 | "Built-in animations are optimized and respect reduced-motion" | A11-57, A11-58, A11-60 | conflicts | None. The row is factually wrong: Tailwind's page makes reduced motion opt-in through variants, and theme.css defines `--animate-spin` and the others with no reduced-motion query. Keep A11-57. | — |
| html-tailwind#29 | "placeholder:text-gray-400" | A11-40 (must/std), COL-23 | conflicts | None. Tailwind 4 gray-400 is `oklch(70.7% 0.022 261.325)`, which is about #99a1af and 2.60:1 on white (computed). That fails the 4.5:1 that A11-40 sets for placeholders. | — |
| html-tailwind#27 | "h-10 px-3 for inputs" | INT-36, INT-15, A11-49 | conflicts (low) | None. 40px suits pointer-only UI; canon wants 44px fields on touch. | — |
| html-tailwind#38 | "hover:shadow-lg transition-shadow" | MOT-06, INT-07 | conflicts (low) | None. Canon limits hover on repeated cards to colour, background or opacity. | — |
| swiftui#29 | "Real-time validation feedback" | INT-40 (should/research) | conflicts | None. Keep validate-on-leave, re-checking live only while a field shows an error. | — |
| laravel#10 | "Validate on input rather than only on submit" | INT-40 | conflicts | None. The Livewire page offers both `wire:model.live` and `wire:model.live.blur`. The `.blur` form matches INT-40, so the conflict is the row's, not the framework's. | — |
| javafx#31 | "TextFormatter prevents invalid edits before they enter the model" | INT-46 (should/research) | conflicts | None. Canon accepts any reasonable format and normalises it, instead of blocking keystrokes. Masks for truly fixed formats stay a judgement call. | — |
| pyside6-qss#52 | "Attach a QIntValidator or QDoubleValidator and show the reason inline" | INT-46, INT-43 | conflicts (partial) | None. The inline reason matches INT-43, and the row's "Do not silently coerce a bad value" matches INT-46. Blocking characters with a validator conflicts with INT-46. | — |
| pyside6-qss#10 | "Ignore a trigger while an animation is still running" | MOT-31 (must/consensus), MOT-47 | conflicts | None. Retarget from the current value instead of dropping the input. Qt's `start()` does nothing while an animation runs. That explains the advice but is not a UX reason. | — |
| pyside6-qss#37 | "Render each category as a card with an icon a title and a summary line" | PRO-20, SUR-07 | conflicts (low) | None. Canon goes the other way: identical icon-title-summary cards become a list or table unless the items are true peers. | — |
| threejs#32 | "An alpha of 0.03–0.1 produces organic easing for camera follow pointer-tracking and hover scale effects" | VIS-23 (should/std), MOT-81 | conflicts | None. A fixed per-frame alpha changes speed with refresh rate. The same file's threejs#31 makes that point about fixed increments. Keep VIS-23's time-based factor. | — |
| uno#35 | "Render a splash overlay in wwwroot/index.html that hides on first XAML navigation" | UXF-93, PRF-14 | conflicts (low) | None now. UXF-93 bans a branding splash but does not separate it from a loading screen for a WASM runtime that has nothing to paint yet. Possible unless-clause for UXF-93. | — |
| javafx#37 | "Provide a setting to disable decorative animations" | A11-57, A11-91, SYS-120 | refines | Where the toolkit cannot read the system's reduce-motion setting, add an in-app switch that applies the same reduced variants. | accessibility / should / std (WCAG 2.3.3, already cited in A11-57) |
| javafx#61 | "Menus toolbars and shortcuts should reflect the same permission model" | INT-91, INT-114 | refines | Drive every entry point to a command (button, menu item, shortcut) from one enabled state, so a shortcut never runs where its button is unavailable. | interaction / consider / opinion |
| nuxt-ui#81 | "unchecked items get aria-disabled but stay focusable so tell users about the limit" | INT-91, A11-37 | refines | When a group caps how many items can be picked, state the cap beside the group. Once it is reached, keep the remaining items focusable but unavailable. | interaction / should / practice (Nuxt UI docs agree) |
| nuxt-ui#82 | "reject emits the dropped files that fail accept; without a handler the user gets no feedback" | INT-94, INT-82, INT-60 | refines | Tell the user which dropped files were refused and why; never discard them silently. | interaction / should / practice (Nuxt UI docs agree) |
| pyside6-qss#3 | "Let content cards take their natural height and absorb leftover space with one trailing stretch" | LAY-32 | refines | Let cards keep their content height and put spare space after the last one. Do not stretch cards to fill a column. | layout / consider / opinion |
| pyside6-qss#14 | "Batch progress updates and emit at most every 100 ms" | PRF-49, INT-100 | refines | Throttle progress updates from background work to about ten a second. | performance / consider / opinion |
| winui#52 | "Mica on root window backgrounds and Acrylic on flyouts and overlays" | none; COL-24 and COL-76 cover translucency contrast only | new | On Windows 11, put Mica behind the main window and keep Acrylic for transient, light-dismiss surfaces such as flyouts and context menus. | surfaces / should / std (Microsoft materials page) |
| winui#33 | "Tab navigation and access keys for all controls" | UXF-20, INT-114, A11-26 | new | In desktop apps, give menus and frequent commands access keys (Alt mnemonics) that are unique within their scope, alongside shortcuts. | accessibility / should / std (Microsoft keyboard-interactions page) |
| javafx#29 | "Enable mnemonicParsing and choose unique mnemonic letters" | UXF-20, A11-26 | new | Same proposal as winui#33. | same |
| uno#47 | "AccessKey and KeyboardAccelerator on Skia and WinAppSDK targets" | UXF-20, A11-26 | new | Same proposal as winui#33. | same |
| uno#52 | "x:Uid on every user-facing string with matching .resw entries per language" | A11-09, LAY-68 | new | Keep every user-facing string in keyed resource files, never in markup or code, so the product can be translated. | writing / consider / opinion |
| pyside6-qss#64 | "An icon that reads as a pencil suggests editing even when the button deletes" | SUR-43, A11-16 | new | Choose icons whose common meaning matches the action, and word the tooltip the same way. | surfaces / consider / opinion |
| pyside6-qss#68 | "Set a minimum size that fits the narrowest supported layout" | A11-52, LAY-56 | new | Set a desktop window's minimum size to the narrowest layout that still fits, so resizing never clips or overlaps content. | layout / consider / opinion |
| astro#30 | "transition:persist for media players" | UXF-91, A11-61 | new | Keep a playing audio or video player alive across in-app navigation. | ux / consider / opinion |
| threejs#10 | "Start at 75 for general interactive scenes; use 45–55 for product close-ups" | VIS-28 | new | Keep a perspective camera's vertical field of view between about 45 and 75 degrees, at the narrow end for product shots. | visual / consider / opinion |
| threejs#29 | "Without cursor feedback users cannot discover that 3D objects are interactive." | A11-92, MOT-06, INT-82 | new | In canvas and WebGL scenes, change the cursor over objects that respond to a click, because nothing in the DOM marks them. | interaction / consider / practice (MDN states the general purpose) |
| uwp#40 | "Tab navigation XYFocus and access keys" | A11-26 | new | No rule proposed. The row is deprecated, gamepad focus is out of the canon's scope, and access keys are covered by the winui#33 proposal. | — |

### 2.3 Docs URL check for the 29 finding rows

| Row | Docs URL (saved as) | First-party | Supports the row's claim |
|---|---|---|---|
| html-tailwind#1 | tailwindcss.com/docs/animation (01) | yes | **Contradicts it.** The page says "you can conditionally apply animations and transitions using the motion-safe and motion-reduce variants". theme.css (02) has 0 `prefers-reduced` matches. |
| html-tailwind#29 | none; value from theme.css (02) | yes | Value only: "--color-gray-400: oklch(70.7% 0.022 261.325);" |
| html-tailwind#27, #38; swiftui#29; astro#30 | none | — | — |
| laravel#10 | livewire.laravel.com/docs/validation (03) | yes | Documents the feature, including "using wire:model.live or wire:model.live.blur to instruct Livewire". No UX argument. |
| javafx#31 | openjfx.io TextFormatter (04) | yes | API only: a filter that "can intercept and modify user input". |
| pyside6-qss#52 | doc.qt.io QValidator (05) | yes | API only: Invalid, Intermediate and Acceptable states. |
| pyside6-qss#10 | doc.qt.io QAbstractAnimation (06) | yes | API fact, no UX reason: "If the animation is already running, this function does nothing." |
| pyside6-qss#37 | doc.qt.io QObject (08) | yes (Qt), unrelated | No. Says nothing about cards or tables. |
| threejs#32, threejs#10 | threejs.org/docs/#… (07) | yes | Not checkable: client-rendered shell. |
| uno#35 | platform.uno … runtime-execution-modes (23) | yes | No. Page is about runtime modes and has no splash guidance. |
| javafx#37 | openjfx.io Animation (14) | yes | No. 0 matches for reduce, motion or accessibility. |
| javafx#61 | openjfx.io MenuItem (13) | yes | API only (disable and accelerator properties). |
| nuxt-ui#81 | ui.nuxt.com checkbox-group (15) | yes | **Yes**: "the unchecked checkboxes get aria-disabled but stay focusable, so consider telling users about the limit". |
| nuxt-ui#82 | ui.nuxt.com file-upload (16) | yes | **Yes**: "Dropped files that do not match the accept prop are ignored. Listen to the reject event to display an error message." |
| pyside6-qss#3 | doc.qt.io QBoxLayout (19) | yes | API only: "Any excess space is shared according to the stretch factors". |
| pyside6-qss#14 | doc.qt.io QThread (22) | yes | No throttling guidance. |
| winui#52 | learn.microsoft.com materials (09) | yes, platform owner | **Yes**, for Acrylic: "Acrylic is used only for transient, light-dismiss surfaces such as flyouts and context menus." Mica is described as opaque, tinted by the desktop and showing window focus. |
| winui#33 | learn.microsoft.com keyboard-interactions (10) | yes, platform owner | **Yes**: "Provide access keys to navigate your application's UI". |
| javafx#29 | openjfx.io Labeled (12) | yes | API only (mnemonicParsing property). |
| uno#47 | platform.uno NavigationView (25) | yes | No. 0 matches for access key or keyboard. |
| uno#52 | platform.uno working-with-strings (20) | yes | Supports the mechanism: "Resources are then referenced using x:Uid". |
| pyside6-qss#64 | qfluentwidgets.com (18) | **no**: third-party library home page | No. |
| pyside6-qss#68 | doc.qt.io QWidget#sizeHints (17) | yes | API only (minimumSizeHint and related). |
| threejs#29 | developer.mozilla.org cursor (21) | reference, not three.js | Partly: "The cursor setting should inform users of the mouse operations that can be performed at the current location". |
| uwp#40 | learn.microsoft.com … uwp/design/input/keyboard-interactions | yes | Not fetched (deprecated row, no rule proposed). |

### 2.4 Covered interface rows (row → canon ID)

An asterisk marks a covered row whose value differs from the canon. The difference is already recorded: html-tailwind#17's leading-relaxed is disag L29 (TYP-17), and html-tailwind#26's `focus:ring-2` box-shadow ring is disag L462 (A11-31).

- **react** (11 of 11): #10 PRF-82; #28 PRF-49; #35 PRF-01; #36 PRF-32; #37 PRF-53; #39 SYS-89; #40 INT-60; #43 A11-01; #44 A11-34,INT-64; #45 A11-63; #46 A11-19
- **swiftui** (10 of 11): #14 PRF-53; #16 LAY-01; #25 PRF-82; #31 INT-49; #35 A11-57; #39 PRF-82; #41 PRF-01; #42 A11-16; #43 TYP-69,TYP-105; #44 A11-93
- **html-tailwind** (36 of 40): #2 MOT-50,A11-57; #3 MOT-11,MOT-12; #4 MOT-06; #5 SUR-06; #6 SUR-06; #8 LAY-92; #9 LAY-17; #10 LAY-01; #12 LAY-48; #13 SUR-61; #14 LAY-48,PRF-19; #15 LAY-56; #17 TYP-17*; #18 TYP-01; #19 LAY-40; #21 SYS-19,COL-60; #22 SYS-10,COL-72; #23 LAY-01; #26 A11-30,A11-31*; #28 INT-09,A11-37; #30 LAY-56; #31 LAY-65,PRO-43; #33 LAY-01; #34 INT-15,A11-49; #35 INT-42; #36 A11-16; #37 SUR-07; #39 LAY-01; #40 A11-21; #41 A11-30; #42 A11-57; #48 LAY-57; #55 PRF-19; #57 TYP-33; #58 LAY-37,LAY-40; #59 LAY-40,LAY-37
- **vue** (5 of 5): #28 PRF-82; #33 PRF-32; #38 PRF-32; #46 A11-01; #47 A11-15
- **react-native** (19 of 19): #9 LAY-56; #12 UXF-77; #13 INT-23,UXF-76; #18 PRF-53; #19 PRF-82; #29 LAY-48,PRF-19; #30 SUR-61; #32 LAY-90,LAY-63; #33 INT-37; #35 INT-06; #36 INT-15; #38 PRF-89; #40 INT-49; #41 SYS-89; #43 A11-16; #44 A11-93; #45 A11-68; #47 PRO-86; #51 INT-105
- **react-performance** (8 of 8): #5 PRF-14; #7 PRF-32; #8 PRF-33; #9 PRF-32; #10 PRF-16; #25 PRF-88; #26 PRF-54; #28 PRF-24
- **nextjs** (11 of 11): #5 INT-52,PRF-14; #6 INT-60,SYS-89; #10 PRF-14; #18 PRF-19; #21 PRF-27,PRF-70; #22 PRF-26,TYP-61; #24 TYP-64; #26 SYS-124,SYS-106; #39 PRF-32; #40 PRF-21,INT-52; #44 A11-35
- **astro** (5 of 6): #18 SYS-10; #23 PRF-26; #25 PRF-28; #26 PRF-27,PRF-57; #31 A11-59
- **angular** (5 of 5): #9 PRF-32; #26 INT-40; #28 PRF-82; #29 PRF-27,PRF-57; #43 SYS-10
- **svelte** (6 of 6): #30 SYS-10; #32 MOT-13; #39 PRF-82; #40 INT-62,INT-49; #52 A11-01; #53 A11-63
- **flutter** (11 of 11): #13 LAY-57; #15 PRF-53; #17 PRF-82; #21 INT-23,UXF-76; #25 INT-62,INT-60; #30 SYS-19; #37 INT-40; #42 PRF-01; #43 A11-93; #44 TYP-69,A11-53; #45 A11-68
- **jetpack-compose** (9 of 9): #19 PRF-82; #20 PRF-82; #22 SYS-10; #23 SYS-19; #28 PRF-53; #29 LAY-84; #34 TYP-01; #40 A11-16; #41 A11-93
- **laravel** (7 of 8): #13 PRF-27; #15 INT-42; #27 SYS-10; #35 INT-44; #36 INT-43; #39 INT-50; #42 UXF-34
- **shadcn** (10 of 10): #5 SYS-09,COL-72; #6 SYS-19; #13 A11-34; #38 INT-111; #40 INT-52; #41 PRF-11; #42 INT-58,UXF-38; #54 A11-19; #56 PRF-32; #67 A11-02
- **nuxtjs** (4 of 4): #16 INT-62,INT-49; #33 SYS-124; #39 SYS-89; #56 PRF-32,PRF-27
- **nuxt-ui** (6 of 8): #16 INT-40; #39 PRF-53,PRF-01; #40 A11-34,INT-67; #41 A11-19; #50 INT-42; #70 A11-09,LAY-68
- **winui** (15 of 17): #12 SYS-19; #16 UXF-76,INT-23; #17 UXF-77; #22 PRF-53; #23 UXF-34; #27 PRF-50; #28 PRF-50; #32 A11-16; #34 A11-05; #35 A11-45,COL-83; #36 PRO-138,A11-68; #47 INT-100,MOT-133; #48 LAY-56; #51 UXF-91; #56 INT-114,UXF-20
- **uwp** (15 of 16, all deprecated): #12 SYS-19; #18 UXF-76; #19 UXF-77; #26 PRF-53; #27 UXF-34; #30 PRF-01; #31 PRF-50; #33 PRF-50; #34 INT-100; #35 LAY-56; #39 A11-16; #41 A11-45; #42 A11-68,PRO-138; #47 UXF-91; #52 PRO-86,LAY-65
- **wpf** (15 of 15): #16 LAY-45; #17 A11-52; #27 INT-09,INT-91; #29 INT-42; #31 INT-114,UXF-20; #32 PRF-53; #35 PRF-50; #36 PRF-01; #39 PRF-50; #40 INT-100; #42 A11-16; #43 A11-26,A11-28; #44 A11-45,COL-83; #45 A11-01; #46 A11-53,PRF-29
- **uno** (14 of 17): #11 UXF-76,INT-23; #12 UXF-77; #15 PRO-43; #20 PRF-01; #22 SYS-19; #24 PRO-43; #30 A11-16; #31 A11-68; #32 A11-53,TYP-69; #41 INT-48; #44 UXF-91; #46 PRF-53; #51 PRF-50; #58 UXF-91,INT-45
- **avalonia** (10 of 10): #10 SYS-19; #19 PRO-43; #22 PRF-53; #25 PRF-01; #30 A11-16; #31 A11-26,A11-28; #32 A11-01; #39 UXF-76; #50 PRF-50; #52 INT-114,UXF-20
- **pyside6-qss** (33 of 40): #4 LAY-01; #8 MOT-16,MOT-07; #11 PRF-50; #16 TYP-13,TYP-14; #18 TYP-01; #21 PRF-53; #23 COL-71,INT-10; #24 INT-14,INT-57; #25 INT-109,A11-34; #26 INT-100,MOT-133; #27 INT-15; #28 A11-16; #29 A11-30,A11-26; #30 A11-19; #32 SUR-43; #33 A11-57,A11-91; #34 MOT-07,MOT-02; #35 MOT-11,MOT-12; #36 LAY-26; #38 LAY-26,PRO-33; #44 INT-109,A11-34; #45 INT-58,WRI-29; #51 A11-19; #53 INT-100; #54 INT-100; #55 PRF-12; #56 A11-07; #57 A11-86; #58 A11-34,INT-112; #60 PRF-29; #62 PRF-52; #63 SUR-43; #65 A11-52
- **javafx** (23 of 27): #2 PRF-50; #4 INT-100; #10 SYS-10; #11 SUR-07; #13 LAY-45; #15 LAY-01; #19 PRF-53; #20 UXF-51,INT-61; #26 A11-19; #27 A11-16; #28 A11-30,A11-28; #30 A11-66,WRI-26; #36 MOT-11; #49 SYS-10; #51 COL-25; #54 SUR-43; #62 A11-15,INT-91; #63 LAY-10,INT-113,LAY-85; #64 INT-05,UXF-02; #66 A11-98; #67 A11-67,WRI-26; #68 INT-100; #69 INT-44,INT-99
- **threejs** (18 of 21): #6 VIS-28; #7 PRF-58; #9 VIS-49; #15 VIS-74,PRF-61; #16 PRF-85,PRF-60; #20 VIS-74,PRF-61; #23 PRF-86; #30 PRF-46; #31 VIS-23,MOT-81; #34 PRF-52; #38 MOT-109; #39 PRF-85; #40 VIS-75,VIS-49; #44 PRF-60,PRO-86; #48 INT-116; #49 A11-60,MOT-126; #50 A11-92; #53 PRF-85

## 3. fluid-functionalism

### 3.1 Scope

- craft.md was read in full, lines 1-858. It is built by `scripts/build-skill-craft.mjs` from the `craft` arrays in `lib/docs/prompt-entries.ts`.
- Every finding cites `lib/docs/prompt-entries.ts`, the entry key, and the line in the cached copy at the pinned commit. Every quote was confirmed in both files (the TS escapes ✕, →, − and – as `\u` sequences).
- Entries: 8 system entries (fluid-hover, motion, reveal, scrollbars, icons, sizes, typography, surfaces) and 40 component entries, three of them blocks (queued-stack, sidebar-app, dialog-sidebar). The data-table entry alone holds 15 sub-sections.

### 3.2 Findings per entry

| Entry (prompt-entries.ts key, line; craft md line) | Quote | Nearest canon rule(s) | Class | Proposed rule (own words) | Topic dir / tier / basis |
|---|---|---|---|---|---|
| `fluid-hover` ts:33 (md:95); also `tabs` ts:1561 | "A selected item takes no part in hover." | COL-71, INT-10, MOT-95 | new | Draw no hover fill over the selected item of a list or tab row: keep its selected fill at full strength and let hover resume on either side of it. | interaction / consider / practice |
| `motion` ts:80 (md:76); also `sidebar` ts:1408 | "Never stack two measured-height collapses" | MOT-35 | refines | When a measured collapse sits inside another, animate only the one the user toggled and snap the outer height to follow. The source measured 218ms against 326ms, about 80px apart mid-flight. | motion / should / practice |
| `motion` ts:83 (md:79) | "No sibling selector that ends in a bare `*`" | PRF-74 | refines | Extend PRF-74: avoid sibling and child selectors that end in a bare universal selector, because each portal mounted into body restyles the page. Name what can follow instead. | performance / consider / practice |
| `motion` ts:87 (md:83) | "Don't switch a container's `display` (block to flex) in the frame a transition starts" | PRF-39, MOT-33 | new | Give an animating container its final display value from the start and change only sizes. | performance / consider / practice |
| `motion` ts:84 (md:80) vs `tooltip` ts:1692 (md:820) | "a filled chip with a 5px radius" vs "an 18px filled cap with no outline (2px corners" | SUR-70 (radius 4-5px); disag L231 | conflicts | No new rule. The source contradicts itself. The Tooltip entry (2px corners, mono 11px, sans only for glyph keys) disagrees with its own Motion entry and with SUR-70. Disag L231 records "sans" and should be checked against the shipped KeyCap. | surfaces / — |
| `reveal` ts:114 (md:162); `banner` ts:435 (md:233); `thinking-steps` ts:1649 (md:807); `input-message` ts:1301 (md:686) | "scale in from 0.94 on first paint"; "grows from 40%, from its top edge"; "scale 0.85→1"; "scale 0.9, 4px rise" | MOT-22 (must/consensus 0.95-0.98) | conflicts | None. Four entrances start below MOT-22's floor. The Banner's 40% follows its row's height, so it reads as a size reveal, but it still starts far below the floor. Record in disagreements. | motion / — |
| `reveal` ts:114 (md:162) | "Leaving at the top mirrors it" | MOT-67 (should/consensus) | conflicts | None. `reveal-landing` scroll-reveals every later section and replays it on the way out; MOT-67 says play once and not on every section. `reveal-product` agrees with MOT-67. | motion / — |
| `reveal` ts:117 (md:165) | "for 8 steps" | MOT-56 (items past the 5th share its delay) | conflicts | None. At product steps of 0.06s, the 8th item starts at 0.42s, against MOT-56's cap at the 5th item and roughly 300ms total. | motion / — |
| `scrollbars` ts:157 (md:151) | "The thumb rests narrow and low-contrast (4px wide, 8% overlay tint)" | SUR-97 (should/std) | conflicts | None. A resting thumb at 8% tint will not have "clear contrast against its track". It darkens to 12% on hover and 16% while dragging. | surfaces / — |
| `typography` ts:243 (md:132); `badge` ts:399 | "micro 11/14 (10/12)" | TYP-14 (should/consensus, 12px floor); disag L25 | conflicts | None. Disag L25 records the 11px micro role. Not recorded: the compact step takes micro to 10px and caption to 11px, and compact badges and key caps run at 11px. Extend L25. | typography / — |
| `accordion` ts:327 (md:191); same in `checkbox-group`, `radio-group`, `ask-user-questions`, inline `dropdown` | "the keyboard focus ring is one shared rect that springs (spring.fast) between rows at a −2px inset, only on :focus-visible" | MOT-03 (must/consensus), A11-31 (should/std) | conflicts | None. Canon draws the focus ring at once on the next frame. A ring that glides between rows trails the key press. Record in disag (MOT-03 lists others, not fluid). | accessibility / — |
| `ask-user-questions` ts:359 (md:196) | "Digits 1-9 answer options from a document-level listener (no focus in the card needed)" | A11-104 (must/std, WCAG 2.1.4) | conflicts | None. Single-key shortcuts must be focus-scoped, remappable or switchable off. Ignoring them while typing (INT-63) is not enough. | accessibility / — |
| `ask-user-questions` ts:367 (md:204) | "Question changes restore keyboard focus to the new question's first row only when the user was actually keyboard-driving" | A11-86 | refines | After content changes, move focus to the new content only when the user was driving by keyboard; after a pointer action, leave it. | accessibility / should / practice |
| `ask-user-questions` ts:368 (md:205) | "Footer Back/Skip show ←/→ icons as keyboard hints on desktop only" | INT-04 | new | Show key-cap hints only where a hardware keyboard is likely (fine pointer). Keep tap affordances on every device. | interaction / consider / practice |
| `banner` ts:432 (md:230) | "Each action orders itself by variant with CSS `order`" … "Tab order follows the markup, so write primary first." | A11-07, LAY-35 (must/std) | conflicts | None. CSS `order` puts the primary action visually last on one line while it stays first in the DOM, so visual and tab order differ. | accessibility / — |
| `banner` ts:449 (md:247) | "The title is phrased so the buttons answer it (\"Run pnpm build?\")" | WRI-29, INT-58, A11-63 | new | Ask for an agent's approval inline, as a question its buttons answer. Once answered, replace the buttons with the answer at the same height and leave the question in the transcript. | ux / should / practice |
| `breadcrumb` ts:490 (md:259) | "color, not weight, marks where you are" | INT-10 (must/std: two cues) | conflicts | None. Colour is the only visual cue for the current page (aria-current is not stated in craft.md). Canon needs a second cue. | interaction / — |
| `breadcrumb` ts:493 (md:262) | "useBreadcrumbCollapse({ count }) hides middle steps while the trail is wider than its Breadcrumb" | UXF-31, LAY-40 | refines | When a breadcrumb runs out of width, fold the middle steps into one menu whose label states how many it holds. Keep the first step, the last link and the current page. | ux / consider / practice |
| `button` ts:528 (md:272) | "icons also sit 4px closer to their edge than text" | LAY-23 (consider/consensus, 1-2px) | conflicts (low) | None. Canon trims 2px on the icon side; fluid trims 4px. | layout / — |
| `calendar` ts:565 (md:287); `date-picker` ts:1029 | "Escape before the second pick restores the range that was there before." | INT-64, INT-108 | new | In a two-step pick such as a date range, commit only the finished pick. Escape mid-pick restores the previous value, and a second Escape closes. | interaction / should / practice |
| `carousel-dots` ts:654 (md:311) | "Each 6px dot sits in a button with 6px of padding on every side: an 18px round click area" + "The buttons touch (no gap)" | A11-48, INT-15 (must/std) | conflicts | None. The targets are 18px and touch each other, so WCAG 2.5.8's spacing exception cannot apply. | accessibility / — |
| `carousel-dots` ts:657 (md:314) | "`paused` holds the fill in place" | A11-61 (must/std) | conflicts | None. Built-in autoplay ships with no visible pause control, only a prop. Turning autoplay off under reduced motion does not satisfy A11-61 ("required whatever prefers-reduced-motion says"). | accessibility / — |
| `checkbox` ts:729 (md:338); also `breadcrumb`, data-table headers, `field` choice card | "Keyboard focus shows the 1px --focus-ring" | A11-31 (should/std, 2px) | conflicts | None. 1px rings against the canon's 2px floor (WCAG 2.4.13 AAA). | accessibility / — |
| `checkbox` ts:729 (md:338) | "disabled dims to 50% with no pointer events" | INT-09 (canon keeps pointer events) | conflicts (low) | None. INT-09's disagreement note names ibelick; add fluid there. | interaction / — |
| `checkbox-group` ts:752 (md:345) | "Contiguous checked rows merge into one rounded selection block" | INT-10, COL-71 | new | Draw adjacent selected rows as one continuous fill, so a run of picks reads as one selection. | surfaces / consider / practice |
| `code-block` ts:1743 (md:362) | "Long lines scroll sideways by default, because wrapped code misreads" | A11-78, TYP-16 | new | Scroll long code lines sideways instead of wrapping them; wrap only logs and command output. | typography / consider / practice |
| `color-picker` ts:791 (md:375) | "Hue-like fields wrap modulo instead of clamping" | INT-68 | new | Wrap circular values such as hue at their ends instead of clamping them. | interaction / consider / practice |
| `combobox` ts:822 (md:384) vs `dropdown` ts:1128 (md:617) | "The first row is highlighted the moment the list opens" vs "Enter in the field picks nothing" | A11-29, INT-124 | new | In a value-picking combobox, highlight the first match as the list opens so Enter always has a target. In a menu's search field, act on Enter only for a row the user moved to. | interaction / consider / practice |
| `combobox` ts:824 (md:386) | "closing without a pick reverts the field to the selection and clears the query" | INT-44 | new | When a combobox closes without a pick, restore the field to the current selection and drop the typed query. | interaction / should / practice |
| `command-menu` ts:1803 (md:398); `dialog` ts:1082 (md:598) | "so no ✕ button is rendered"; "drop it when the content has its own way out" | INT-67 (should/research), A11-34 values ("Escape and a visible cancel") | conflicts | None. Canon wants a visible exit on every modal; Escape and a pick are invisible exits. | interaction / — |
| `command-menu` ts:1809 (md:404) | "never re-sorts, so rows don't move under the cursor as the query grows" | INT-54 | refines | Filter a command list without re-ranking it as the query grows, so rows stay where the pointer and eye left them. | interaction / should / practice |
| `dialog` ts:1080 (md:596); `command-menu` | "anchors the panel 12dvh from the top instead of centering" | LAY-63, INT-54 | new | Pin a filtering dialog by its top edge, not its centre, so the search field stays still as results shrink. | layout / should / practice |
| `context-menu` ts:1775-1776 (md:411-412) | "Text fields always keep the browser's menu"; "Shift + F10 or the Menu key opens it under the focused element" | INT-23, INT-05 | refines | Replace the browser's context menu only on elements that have their own actions, never in text fields. Open the custom menu from Shift+F10 and the Menu key too, and mirror its items in a visible menu. | interaction / should / practice |
| `dropdown` ts:1123 (md:612); `context-menu`, `select`, `tooltip` | "The popup enters/exits on the fast tier (0.08s spring in, 0.06s tween out)" | MOT-04 (should/consensus: open instantly) | conflicts (low) | None. Fluid animates the open of high-frequency menus, including the context menu; MOT-04 animates only their close. | motion / — |
| `dropdown` ts:1121 (md:610) | "nothing else on the page hovers" | INT-108, PRF-75, INT-10 | new | While a menu or picker is open, stop the rest of the page reacting to hover, and treat a press outside only as a dismissal. | interaction / should / practice |
| `data-table` ts:871 (md:434) | "Every column is left-aligned." | LAY-22 (must/research), TYP-44 (must/consensus) | conflicts | None. Canon end-aligns numbers and dates in tables. Strong. | layout / — |
| `data-table` ts:903 (md:478); `table` ts:1523 (md:762); `dialog-sidebar` ts:1922 (md:856) | "A focused row looks hovered, never ringed"; "the highlight goes to that row, so the fill is the focus mark" | A11-30 (must/std), A11-32 | conflicts | None. A 4-10% overlay fill is not an "equally visible replacement" for a ring. Menus driven by aria-activedescendant are the accepted exception; table rows and settings lists are not. | accessibility / — |
| `data-table` ts:904 (md:479) | "It applies while focus rests on the page" | A11-104 (must/std) | conflicts | None. Row keys, including the bare X, act on the row under the pointer while focus is elsewhere. That makes them page-level single-key shortcuts. | accessibility / — |
| `table` ts:1524 (md:763); `data-table` ts:906; `command-menu` | "a single press, and the pointer, still glide" | MOT-03 (must/consensus) | conflicts | None. The highlight springs on each arrow press and snaps only on auto-repeat. Canon shows a keyboard step on the next frame. | motion / — |
| `data-table` ts:939 (md:526) | "While any editor has focus or an open popup the rows hold their order (and their page)" | UXF-78 | refines | Extend UXF-78 to inline editing. While a cell editor is open, hold the rows' sort, filter and page, and let the edited row settle when the user leaves it. | ux / should / practice |
| `data-table` ts:869 (md:429) | "The page holds through data changes" | UXF-32, INT-53 | new | Keep a paginated table on its page when rows are edited, moved, deleted or restored. Return to page 1 only for a new search, filter or sort, and step back a page when the current one empties. | ux / should / practice |
| `data-table` ts:969 (md:571) | "A cell typed in a burst (same row and fields within 1s) merges into one step" | INT-57, UXF-38 | refines | Make undo steps match intent: merge one burst of typing into one step, bind undo to the region that changed, and leave text fields their own undo. | interaction / should / practice |
| `data-table` ts:918 (md:496); also ts:884, `input-message`, `queued-stack` | "From the keyboard, Alt + ↑ / ↓ moves the selection when there is one" | A11-50, INT-25 (must/std) | conflicts | None as written. Rows, columns, view tabs and queued messages reorder by drag or by Alt+arrows. craft.md names no single-pointer path (Move up or Move down), and INT-25 notes "a keyboard path alone does not pass". Check the component before recording. | accessibility / — |
| `data-table` ts:946 (md:536) | "Sub-rows don't indent" | LAY-14 values (16px indent per level) | conflicts (low) | None. Fluid marks depth with a guide line instead of an indent. | layout / — |
| `data-table` ts:924 (md:505) | "so they are never hidden unmarked" | UXF-32, WRI-28 | new | Never hide active filters without a mark: when the filter row is collapsed, badge the control that shows it. | ux / should / practice |
| `data-table` ts:920 (md:498) | "Never drop a sort unasked, and never leave the handle doing nothing." | INT-57, UXF-38 | new | When a sort makes a manual reorder impossible, ask before clearing the sort. Never clear it silently, and never leave the drag handle inert. | ux / consider / practice |
| `data-table` ts:872 (md:435) | "Select all 35 / Unselect all 35" | A11-63 ("Announce counts as a full phrase") | new | Label bulk toggles with the count they will act on, matching the count shown elsewhere. | writing / consider / practice |
| `data-table` ts:935 (md:522) | "Editors look like the cell, not like fields: no border and no fill at any state" | A11-41, COL-23 | conflicts (low) | None. Grid convention, but editable cells carry no 3:1 boundary or fill in any state, only the caret. | accessibility / — |
| `select` ts:1365 (md:703); `date-picker` ts:1027 (md:578) | "picking an item holds the popup open 300ms"; "A single pick holds the popover 200ms" | INT-124, MOT-21 | new | Consider holding a picker open 200-300ms after a pick so its check is seen, and closing at once on Escape, an outside press or the trigger. | interaction / consider / practice |
| `dialog` ts:1084 (md:603) | "Every field is optional: a blank name saves as \"Untitled\"" | INT-44, UXF-14 | new | Let a quick-create dialog save with every field blank, defaulting the name to Untitled and dates to today. | ux / consider / practice |
| `field` ts:1202 (md:632) | "Keyboard focus rings the card's outline in --focus-ring and the checkbox's own ring steps aside" | A11-30, INT-17 | new | When a whole card is the target for a checkbox or radio, draw the focus ring on the card, not on the small control inside. | accessibility / consider / practice |
| `input` ts:1227 (md:638); `input-group`, `textarea` | "focus darkens the border to a neutral foreground/40 instead of an accent ring" | A11-31 unless-clause (needs a soft ring, and an outline in forced colours), A11-32 | conflicts | None. Focus is a border darkening only, with no ring. Whether the change reaches 3:1 depends on the token values, which craft.md does not give. | accessibility / — |
| `input` ts:1228 (md:639); `input-group` ts:1252 (md:660) | "Focus wins over aria-invalid's red while the value is being fixed" | INT-40 | refines | Consider muting the error colour on an invalid field while it has focus, keeping the message, and restoring the colour on blur if the value is still invalid. | interaction / consider / practice |
| `input-copy` ts:1176 (md:653) vs `code-block` ts:1741 (md:359) | "Accessible name reflects state (\"Copied\" / \"Copy failed\" / \"Copy\")" | A11-89 (never write state into the name), A11-63 | conflicts | None. InputCopy writes the result into the button's name. CodeBlock keeps the name and announces through a live region, as A11-89 asks. The source disagrees with itself. | accessibility / — |
| `input-message` ts:1291 (md:676) | "While streaming, a submit enqueues the draft"; "error holds the queue so a failed reply never sends the next message" | INT-42, A11-63 | new | Let a chat composer queue messages sent while a reply streams and send them in order when it ends. Hold the queue after an error, and announce what was sent. | ux / should / practice |
| `input-message` ts:1298-1299 (md:683-684) | "glides to the top of the view when it arrives, leaving `peek` (16px)"; "the reader always wins" | INT-54 (already holds the 24px follow) | refines | When the user sends a message, scroll it to the top of the transcript with a sliver of the previous one showing, and let the reply grow below it. Any scroll by the reader cancels the glide. | interaction / should / practice |
| `input-message` ts:1293 (md:678) | "History recall is readline-style: plain ArrowUp only when the caret is on the first line" | INT-63 | new | Recall earlier messages with Up only when the caret is on the first line, and restore the draft after walking past the newest. | interaction / consider / practice |
| `sidebar` ts:1402 (md:715) | "Toggle shortcut is a bare `[` (left side) / `]` (right side)"; "else the outermost mounted one" | A11-104 (must/std) | conflicts | None. A single-character shortcut answers even when focus is outside the sidebar, and only a developer prop turns it off. | accessibility / — |
| `sidebar` ts:1403 (md:716) | "hover mode arms the peek after a 150ms intent delay and dismisses after 250ms" | INT-66, MOT-94, A11-27 | new | Open a hover-peek panel after about 150ms of rest at its edge, close it about 250ms after the pointer leaves, and share one timer across edge, trigger and panel. | interaction / consider / practice |
| `switch` ts:1485 (md:741) | "The thumb is draggable, not just clickable" | INT-48, INT-88 | new | Let a switch thumb be dragged as well as clicked, toggling when it is released past the midpoint. | interaction / consider / practice |
| `tabs` ts:1567 (md:776) | "Activation is manual" | A11-29 | new | Canon has no activation rule. Propose choosing by panel cost: activate on focus when panels render at once, manually when switching is slow. Verify against the WAI-ARIA APG tabs pattern, which was not read in this pass. | accessibility / should / std (pending verification) |
| `textarea` ts:1601 (md:782) | "from three lines (76px, 64px compact) to ten (216px, 190px), then scrolls" | INT-36 | new | Let a multi-line field grow with its text from about three lines to about ten, then scroll inside it, so a paste never pushes the form off screen. | interaction / consider / practice |
| `thinking-steps` ts:1643 (md:801) | "a reader who opened or closed it by hand is never overridden when the stream ends" | UXF-14, A11-86 | new | When streamed work ends, leave a disclosure the reader opened or closed by hand in that state. Auto-collapse only the ones they never touched. | ux / should / practice |
| `thinking-steps` ts:1644 (md:802) | "only http(s) addresses and site paths are linked, since the value often comes from a model" | none | new | Turn model-supplied addresses into links only when they are http(s) URLs or same-site paths. | ux / should / practice |
| `tooltip` ts:1685 (md:813) | "Hover delay defaults to 200ms" | INT-65 (should/consensus, 300-500ms) | conflicts | None. Below the canon range. InputCopy's tooltip uses a 500ms delay ("re-arms normal 500ms-delay behavior", md:650), so the source is inconsistent. | interaction / — |
| `tooltip` ts:1686 (md:814) | "glides the same bubble there on the fast tier (0.08s)" | INT-65 ("0ms transition while warm"), MOT-94 | conflicts (low) | None. Warm neighbours glide over 80ms instead of appearing at once. | motion / — |
| `tooltip` ts:1687 (md:815) | "Grouped bubbles are not hoverable" | INT-111, A11-36 (must/std, WCAG 1.4.13) | conflicts | None. Hover popups must be hoverable; the source gives a reason (bubbles covering neighbour triggers), but 1.4.13 has no exception for it. | accessibility / — |
| `tooltip` ts:1686 (md:814) | "Every bubble of a group sits on the same side of its trigger, always" | INT-111 | new | Keep every tooltip in a group on the same side of its trigger. | interaction / consider / practice |
| `queued-stack` ts:1844 (md:831) | "snap to y -7, spring-settle back (0.42s, bounce 0.5)" | MOT-50 (bounce 0.1-0.3, only after a drag or a rare celebration) | conflicts (low) | None. A bounce of 0.5 with no user force behind it. Disag L323 records fluid's 0.12 for dialogs but not this. | motion / — |

### 3.3 Inconsistencies inside craft.md

These are worth flagging to the source; they are not canon findings.

- **Key cap:** the Motion entry says 5px radius and the sans font (md:80). The Tooltip entry says 2px corners and mono at 11px, with glyph keys in sans (md:820).
- **Tooltip delay:** the Tooltip default is 200ms (md:813). InputCopy uses "500ms-delay behavior" (md:650).
- **Copy button naming:** InputCopy changes the accessible name (md:653). CodeBlock keeps the name and uses a live region (md:359).
- **DataTable sub-rows:** one bullet says "Opening and closing don't slide" (md:538). The Loading section says "Sub-rows open and close in 120ms" with "the rows below slide from where they were" (md:546).

### 3.4 Covered or already recorded, per entry

Each item is a behaviour or value from craft.md mapped to the canon rule that already states it. Disag L# means the difference is already in docs/disagreements.md.

- **fluid-hover:** gap clicks routed to the lit item → INT-17; one highlight, only click targets register → MOT-06; whole-pixel offsets → LAY-75; reduced motion snaps travel and keeps the fade → A11-57.
- **motion:** speed tiers → MOT-12; exits one tier quicker → MOT-13; springs for every enter → disag L321; icon swap at scale 0.6 → MOT-38, disag L305; reduced motion keeps fades → A11-57; transform and opacity only → PRF-37; `:has()` on toggling state → PRF-74; one key-cap style, no outlined caps → SUR-70, disag L231; inherited props during a gesture → PRF-75; no per-frame reads → PRF-45; long work off-thread → PRF-50.
- **reveal:** product preset has no rise and nothing on scroll → MOT-67, MOT-02; hero steps 0.1s × 4 → MOT-56 unless / MOT-68; skeleton waits 160ms then fades in over 250ms → INT-51; skeleton and data crossfade in one cell → MOT-102, PRF-11; overflow: clip and fixed elements outside → LAY-80.
- **scrollbars:** native on touch → INT-04; 48px edge fade → disag L225; focusable viewport with inset outline → A11-78.
- **icons:** one grid and stroke → SUR-43, SUR-73.
- **sizes:** 36/28 density ladder → LAY-10, disag L711 (which also records that the touch set is larger in canon).
- **typography:**
  - six named roles → TYP-01
  - 13px body → disag L23
  - 11px micro → disag L25
  - whole-pixel line heights → disag L29
  - 16px fields on coarse pointers → INT-18
  - no uppercase or eyebrows → disag L47
  - heading spacing → disag L19
  - weight change without width change → TYP-43
  - streamed text spaced with margin-top and no balance → TYP-84
  - text-box trim → TYP-54
- **surfaces:** relative elevation ladder → SUR-05, COL-53; hover and selected overlays 4/7% and 6/10% → COL-71 (exact); alpha neutrals → disag L95; concentric radius → disag L235.
- **accordion:** bold-width sizer → TYP-43; measured height → MOT-35; reduced motion → A11-57.
- **ask-user-questions:** ⌘/Ctrl+Enter commits → INT-39, disag L395; digits ignored while typing → INT-63; roving tabindex → A11-29.
- **badge:** tint with foreground text → A11-42; dot variant keeps its label → A11-43; text-box trim → TYP-54.
- **banner:**
  - status colour never behind text at full strength; description in foreground on tints → A11-38, COL-24
  - container query under 24rem → LAY-57
  - sticky bar pushes content down → LAY-49, INT-54
  - under 50% opacity takes no clicks → INT-80
  - focus moves to the next element on dismiss → A11-80
  - alert versus status → A11-63
  - open on first render arrives in place → MOT-83
  - interruptible → MOT-47
  - 0fr-to-1fr row → MOT-35
  - 28px actions → INT-15
  - reduced motion → A11-57
- **breadcrumb:** truncate with a tooltip for the full name → LAY-40, INT-111 unless-clause; hover-open menus pin on click → A11-27; flush crumbs with no dead gap → INT-17.
- **button:** 1px inset press instead of scale → disag L365 (INT-06); fast press, slow release (80/180ms) → MOT-14; loading keeps width → INT-42; spinner slows under reduced motion → A11-58; `active` while its menu is open → INT-10.
- **calendar:** grid roles → A11-03; selection fill with inverted text → INT-10; booked days struck through with ", booked" → A11-43; whole-pixel rows → LAY-75; directional month slide → MOT-36; reduced-motion crossfade → A11-57.
- **card:** transparent and borderless → SUR-07; only clickable cards hover → MOT-06.
- **carousel-dots:** translateX, not scaleX → PRF-39; aria-label and aria-current → A11-16, A11-15.
- **chat-message:** history mounts without entrance → MOT-83 (exact); no text-pretty on streamed replies → TYP-84; meta row reserved and always visible on touch → LAY-49, A11-27; 1px inset image outline → SUR-58 (exact); tabular timestamps → TYP-44; enter from 0.96 → MOT-22.
- **checkbox:** check draws in 0.08s and out 0.04s → MOT-13; no draw at mount → MOT-83; the label is part of the target → INT-17.
- **checkbox-group:** arrows with Home/End → A11-29; label weight with sizer → TYP-43.
- **code-block:** "Copied" for 2000ms → INT-81, disag L373; live region outside the button → A11-63; keyboard-scrollable viewport → A11-78; line numbers aria-hidden → A11-17.
- **color-picker:** thumb tracks the pointer with duration 0 → INT-29; arrow and Shift nudges → INT-68.
- **combobox:** focus stays in the field with aria-activedescendant → A11-29.
- **command-menu:** highlight-only list under activedescendant → A11-29; height to a measured pixel value → MOT-35; mod+K → INT-114, WRI-77; bare keys stay out of fields → INT-63.
- **context-menu:** right-clicked item stays lit → INT-10 values; focus returns on close → INT-64.
- **data-table:**
  - skeleton delay and crossfade, aria-busy → INT-51, MOT-102, INT-53
  - rows keyed by record id → PRF-82
  - batched mounting → PRF-53
  - whole cell is the checkbox's hit area → INT-17
  - boxes always shown on touch → A11-27
  - aria-sort, the whole header as sort control → INT-113, A11-15
  - header hover only where it acts → MOT-06
  - swallow the click after a drag → INT-88
  - 2px accent drop line, Esc puts the row back → INT-82
  - fixed layer for the drag cursor → PRF-75
  - filtered-empty state with Clear filters → INT-61, UXF-35, WRI-28
  - delete with an undo toast → INT-57, UXF-38
  - destructive items in red → INT-14
  - ⌘K bound only while rows are selected → INT-114
  - rolling count is aria-hidden with a plain live copy → MOT-39, A11-63
  - focused row kept clear of the sticky header → A11-33
  - sticky header and frozen first column → LAY-85
  - overscroll-behavior → INT-21
  - 16px typed fields → INT-18
- **date-picker:** typed times in several formats → INT-46; widths held with invisible copies → LAY-50; 16px on touch → INT-18; Escape returns focus → INT-64; presets after the calendar in reading order → A11-07.
- **dialog:**
  - scale 0.97 → MOT-22
  - bounce 0.12 → disag L323
  - quicker exit → MOT-13
  - exit fallback of exit + 100ms → MOT-48 (exact)
  - elevation +4 → SUR-05
  - create form in one column → INT-36
  - Enter and ⌘↵ submit → INT-39
  - title and buttons fixed while fields scroll → LAY-63
- **dropdown:**
  - trigger keeps its pressed look → INT-10
  - origin follows the resolved side → MOT-24
  - inline panel is role=group, popup is role=menu → A11-03
  - first row focused on open → INT-124, INT-112
  - safe area, highlight held on the submenu trigger → INT-66
  - a hover-opened submenu takes no focus → INT-124
- **field:** describedby wiring → A11-19, INT-43; error with an icon → A11-43, A11-66; container-query orientation → LAY-57.
- **input:** border never moves → INT-07; 16px on touch → INT-18.
- **input-copy:** reset after 2000ms → INT-81; width held → LAY-50; the whole row is one button → INT-17.
- **input-group:** a click anywhere focuses the input → INT-96 (exact); sr-only label for inline fields → A11-21.
- **input-message:**
  - Enter sends, Shift+Enter adds a newline → disag L395
  - IME composition ignored → INT-39
  - Files-only drags, dropEffect copy, dragleave into children ignored → INT-94 (exact)
  - image outline → SUR-58
  - hover-revealed × kept on touch → A11-27
  - follow within 24px of the end → INT-54 (exact)
  - measured-pixel regions → MOT-35
  - reduced motion jumps → A11-57
  - role=log with aria-busy while streaming → A11-63
- **radio-group:** arrows move and select, roving tabindex → A11-29; dot pop from 0.3 → MOT-38 icon exception; label sizer → TYP-43.
- **select:** fixed-width check slot → LAY-50; ring only from the keyboard → A11-30.
- **sidebar:** no icon rail → disag L671; open state persisted and read on the server → PRF-24, UXF-91; drawer below 768px → LAY-56; reduced motion snaps → A11-57.
- **slider:** the value can be typed → INT-68; aria-valuetext → A11-89; hit area extended 8px → INT-15.
- **switch:** dead zone and suppressed click after a drag → INT-88; hover only for mouse pointers → INT-03; the whole row is the target → INT-17; no animation at mount → MOT-83.
- **table:** 36/28px rows → LAY-10.
- **tabs:** 2px outset ring kept unclipped → A11-31; icon-only tabs keep aria-label → A11-16.
- **thinking-indicator:** static sr-only text with role=status → A11-63; reduced motion shows a static glyph → A11-57; reserved width → LAY-50; looping glyph as a loading indicator → A11-61 unless-clause.
- **thinking-steps:** error label says it failed → A11-43; space opens before content → disag L301; height bounce 0 → MOT-50.
- **tooltip:** one key-cap component → SUR-70; reduced motion snaps the glide → A11-57.
- **queued-stack:** drag lift scale 1.03 locked to the pointer → MOT-51; actions shown on touch, tap pins open → A11-27; nested radii → disag L235.
- **sidebar-app:** shortcut chips fade in on hover or focus-within → A11-27; no icon rail → disag L671.
- **dialog-sidebar:** fixed height with scrolling inside → LAY-63, LAY-84; a Select replaces the nav on narrow screens → LAY-56; title plus sr-only description → A11-34.

**Not compared.** These are implementation detail or values with no canon counterpart:

- framer `"auto"` height and scaled-ancestor workarounds
- Radix and Base UI flavour plumbing
- memoisation and React Compiler notes
- z-index steps
- popup max-heights: min(480px), min(300px)
- dialog widths 400, 540 and 880
- sidebar resize clamp 160-360px with a 56px collapse slop
- calendar ISO week numbering
- ThinkingIndicator word cycle every 4000ms
- queued-stack peek geometry

## 4. Summary counts

| | covered | refines | new | conflicts | rows / items |
|---|---|---|---|---|---|
| Pro Max interface rows | 306 | 6 | 11 | 12 | 335 (plus 1,055 framework rows) |
| fluid-functionalism | 194 mappings in §3.4 | 10 | 28 | 31 | 69 findings plus 194 covered or recorded mappings |

**Pro Max**

- 12 of the 29 findings are low weight: html-tailwind#27 and #38, pyside6-qss#37, uno#35, and all the opinion-basis proposals.
- Three proposals have first-party support:
  - winui#52, Mica and Acrylic (std).
  - winui#33, javafx#29 and uno#47, access keys (std).
  - javafx#37, an in-app motion switch (std via WCAG 2.3.3).
- Two refinements have library-doc support: nuxt-ui#81 and #82 (practice).

**fluid-functionalism**

- 69 findings across 8 system and 40 component entries.
- Many fluid values match the canon exactly, because the canon already cites this source in 96 rules (COL-71, MOT-48, INT-54, INT-94, INT-96, SUR-58, MOT-83).
- 14 of the 31 conflicts are against must-level rules, 10 of them std (WCAG-backed):
  - A11-104 ×3 (single-key shortcuts)
  - A11-48 (target size)
  - A11-61 (pause control)
  - A11-07 (DOM order)
  - INT-10 (two cues)
  - A11-30 (focus visible)
  - A11-50 (drag alternative)
  - INT-111 (hoverable tooltips)
  - LAY-22 (numeric alignment, must/research)
  - MOT-03 ×2 (keyboard focus and highlight glide, must/consensus)
  - MOT-22 (entrance scale, must/consensus)
- Every fluid proposal is at most practice and at most `should`, per the one-voice cap.
