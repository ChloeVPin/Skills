# Process: Prototype to production
What a demo needs before it can ship, and how to hand it over.

- **PRO-78** `should` `consensus` List a component's states from the branches in its code and render each one behind a switcher.
  values: Data: loading, empty, error, one item, typical, long, partial, stale refetch. Interaction: default, hover, focus, active, disabled, selected. Account: role, plan, feature flag. Switch with ?state=<name>. Feed fixtures at the data boundary without editing the component. Build a dev-only page crossing every variant with every state forced open. Enumerate from union props, boolean props and selectors: :hover, :active, :focus-visible, :disabled, [data-state=open], [aria-expanded], [aria-invalid], [aria-busy]. Review a list with every status in its enum present at once. Use fixed seeds and a pinned clock.
  why: States that are hard to reach never get looked at, and those are the ones that ship broken.
  check: Every conditional render in the component maps to a named state that opens from a URL.
- **PRO-79** `must` `consensus` Design loading, empty and error states to the same standard as the main flow before any handoff.
  values: Required per interactive surface: loading, empty, error, success, disabled, validation. Resolve unclear copy, weak actions and missing states before adding visual effects.
  why: Users meet some of these states when something has already gone wrong.
  check: The handoff or pull request lists each state with a capture.
- **PRO-80** `must` `consensus` Test every rendered value with realistic worst-case data, and every list at zero, one and its upper bound.
  values: A 40+ character hyphenated name with diacritics, a 60+ character email, a one-letter name, missing optional fields, one unbreakable string, emoji, RTL text. Lists at 0, 1, page size, page size + 1 and 1,000+ rows. Take limits from the schema or maxLength, never random filler. For translation growth use the W3C and IBM table: English up to 10 characters grows to 200 to 300%, 11 to 20 to 180 to 200%, 21 to 30 to 160 to 180%, 31 to 50 to 140 to 160%, 51 to 70 to 151 to 170%, over 70 to 130%. Test at the real limit and one past it. Strings: a 64-character email, a long filename whose extension must stay visible, a 30-letter word, a UUID, a URL with a query string, script tags, entities, embedded newlines, whitespace-only and zero-width titles, CJK text without spaces. Test user-generated and server-provided content hardest.
  why: Demo data is short and tidy; real data overflows, wraps and goes missing.
  check: A worst-case fixture exists and loads through the same boundary as demo data, e.g. ?data=worst.
- **PRO-81** `must` `consensus` Check each surface at 320px, the widest layout, 200% zoom, dark mode, RTL and a long-string locale.
  values: 320px; 2560px, or 50% zoom to simulate ultra-wide; zoom 200%; dir="rtl"; pseudo-localisation or German; largest system text size; landscape on phones. Use fixed-width containers to test a component at its real container width. Emulate safe-area insets at phone sizes. Check interactive figures at 390px in active states as well as at rest. WCAG 2.2 AA requires three of these: reflow at 320 CSS px (1.4.10, equal to 1280px at 400% zoom), text resize to 200% (1.4.4) and use in either orientation (1.3.4). The rest are practice.
  why: Each environment breaks layouts in a different way that a default desktop viewport hides.
  check: document.documentElement.scrollWidth > document.documentElement.clientWidth at 320px, measured as in LAY-41, means horizontal overflow.
  unless: RTL and extra locales when the product does not support them.
- **PRO-82** `should` `consensus` Stress interactions with rapid clicks, fast typing, interrupted animations, close-while-opening, slow network and offline.
  values: Also: keyboard only, screen reader, touch, combined loading and error, reload, back and deep link. Test error paths as thoroughly as the happy path. Report only breaks actually seen. For scroll-driven pages: slow forward, slow reverse, fast flick, scrollbar drag, anchor jumps, reload mid-segment, resize mid-segment, a tab hidden for 10 seconds. Sweep the pointer slowly across a strip of items and watch for the active state dropping out.
  why: Real use is faster and messier than a careful demo click-through.
  check: Each interactive component has a recorded pass or a concrete observed break for each stress.
- **PRO-83** `should` `consensus` Keep the worst-case fixture as a regression test and re-walk every state after any visual change.
  values: After a fix, re-check the demo state too. Where a quality bar is machine-checkable, add a test. After a fix, re-test the exact failing case, typical content and one neighbouring boundary. Before a refactor, list existing features, buttons and states, then check each afterwards.
  why: A fix for one state often breaks a neighbouring one that looked fine before.
  check: The fixture file is committed with the tests, and the state switcher was walked after the last edit.
- **PRO-84** `should` `practice` Before release, replace every prototype shortcut: mock data, client-only auth, happy-path forms, index keys, hard-coded values, desktop-only interaction.
  values: Mock data becomes real loading, error and empty states. Client-only auth becomes server session and permission checks. Happy-path forms gain validation and recoverable errors. Index keys become stable ids. Literals become tokens. Add keyboard, touch and reduced-motion paths. GOV.UK Service Manual: prototype code skips production concerns such as security and scale, and must not simply be copied into production.
  why: Each shortcut that made the demo fast becomes a defect under real users and data.
  check: grep -E "key=\{(i|idx|index)\}"; grep for mock and fixture imports outside tests and stories.
- **PRO-85** `must` `consensus` Remove demo code, debug hooks, placeholder copy, dead links and secrets, and label any remaining sample data as synthetic.
  values: Ship no non-functional controls or missing assets. In development, outline bracketed placeholders and failed visuals in red. Give a real 404 page that links home, a favicon and a social preview image near 1200x630. Grep the diff for added console.* and debugger lines, and git status for untracked scratch files. For a marketing site also check privacy and terms links, title, description, a skip link and a way back from every page.
  why: Leftover scaffolding leaks keys, misleads users and makes the product look unfinished.
  check: grep -iE "TODO|lorem|\[placeholder\]|console\.log|debugger"; grep 'href="#"'; scan the repo for keys.
- **PRO-86** `should` `consensus` Test touch and gesture work on a physical phone, and label emulated captures as emulated.
  values: At least one real iPhone and one low-cost Android, reached through the dev server's local IP. Check with the keyboard open and in landscape. Say what produced the evidence: emulated viewport, synthesized touch, or device. Record OS build and date for device checks. Chromium mobile emulation is not Safari or a phone.
  why: Emulation misses real touch, slow processors, browser chrome and the on-screen keyboard.
  check: The report names the device, or states that no physical device was tested.
- **PRO-87** `should` `practice` Specify handoff in token names, with every state, transition timing, content limit, truncation rule and keyboard behaviour.
  values: Per transition: duration, easing, properties. Per text slot: character limit, truncation, minimum and maximum content, RTL and text expansion. Tab order, shortcuts, ARIA and screen reader text. Behaviour at each breakpoint. Component API, files to change, tokens to add. Give each readiness gate one state: pass, conditional (with owner and timing), blocked, unknown, or not applicable (with reason). Never turn an unknown into a pass.
  why: Anything the spec leaves out gets decided by whoever implements it, usually by default.
  check: grep the spec for raw hex and px values; each should be a token name.
- **PRO-88** `should` `consensus` Make a UI pull request state what changed, the change type, where it renders, and what was and was not checked.
  values: Change type: styles only, markup and styles, copy, or behaviour (any change to props, state, handlers, conditionals or data). Touched components and tokens with consumer counts. Before and after pairs cropped to the change per width and theme. Side effects seen. Lint, typecheck and test commands with results; failures also on the base marked pre-existing. Attach a screenshot to every pull request that changes UI. Watch checks to completion: gh pr checks --watch.
  why: A reviewer needs to know the blast radius and the evidence without re-running everything.
  check: The description has sections for change type, surfaces, states checked, not checked and out of scope.
- **PRO-89** `should` `consensus` Put two edits in one pull request only when a reviewer needs both to understand either, and strip noise.
  values: Noise: whitespace-only diffs, lockfile churn without a dependency change, debug output, commented-out code, scratch routes, screenshots, local config. Stage explicit paths, never git add -A. Take screenshots from commits and keep them out of the branch. Follow the repo's commit conventions; never pass --no-verify. Detect whitespace churn by comparing git diff --stat with git diff -w --stat. One commit per logical change, in the convention visible in recent history. Scan the staged diff for secrets. Google's guide: about 100 lines is a reasonable change, 1,000 is usually too large, and refactors usually go in their own change.
  why: Unrelated edits and churn hide the real change and make reverts harder.
  check: git diff -w --ignore-blank-lines prints nothing for files claimed as noise; the diff contains no screenshot or scratch route.
- **PRO-90** `should` `consensus` Open the final report with the result and how to view it, then list assumptions, unverified items and decisions made.
  values: First line: URL, command or file path. Then the verdict at its scope. Then assumed facts, stand-in assets to replace, waivers with reasons, open failures and what was not checked. Call work live only after opening the public URL signed out. Report four things separately: source complete, rendered output checked, system complete, human accepted.
  why: The reader's first need is to see the result; the second is to know what to distrust.
  check: The first line contains a path, URL or command, and a not-checked list is present.
- **PRO-122** `consider` `opinion` Verify state work by walking sequences, and test every consequential flow in both directions.
  values: initial > loading > ideal; action > pending > error > retry > success; ideal > offline > reconnect; edit > dirty > leave, cancel or save; optimistic > confirmed or rollback. Both directions: accept and refuse, subscribe and cancel, grant and revoke, delete and recover. Add repeated activation, back and refresh.
  why: Each state can look right alone while the transition between two of them loses input or shows stale data.
  check: The test log lists each sequence walked with its result.
- **PRO-123** `consider` `opinion` Scale verification to risk: one before and after capture for a visual-only change, every width, theme and request body for data writes.
  values: Minimum for any UI change: main flow in the primary viewport, one other viewport, and the riskiest state (longest content, empty or error). Expand for canvas or gesture work, complex multi-column layout, modals with a virtual keyboard and nested scroll. For data-writing surfaces compare request bodies before and after.
  why: Running the full matrix on a colour tweak wastes time, and skipping it on a form that writes data ships bugs.
  check: The report states the risk class and the matrix that was run.
- **PRO-124** `should` `consensus` Write a hand-off plan that an executor with no conversation context can run, pinned to a commit hash with a stop rule.
  values: Include: why it matters, exact file paths, current code excerpts, one exemplar of the repo's conventions, ordered steps each with a verification command and expected output, in-scope and out-of-scope files, done criteria a machine can check. Stop rule, run before any edit: if git diff --stat <hash> -- <scope> lists any file, abort. One plan per change, never per symptom. The advisor stays read-only; the executor works in an isolated worktree.
  why: A plan that leans on chat history fails when another agent or a later session picks it up.
  check: A fresh context given only the plan can state the first command and the done condition.
- **PRO-125** `consider` `opinion` Treat mockups at fixed breakpoints as samples and specify the rule between them for every element.
  values: Per element: fixed, fill, hug, min and max, wrapping, clipping, order.
  why: Three static frames say nothing about what happens at the widths in between.
  check: Each element in the spec has a resize rule; drag the build from 320 to 1440 wide and nothing is undefined.
- **PRO-126** `must` `consensus` Verify a native build from simulator, emulator or device screenshots covering every shipped device class, dark appearance and the largest text size.
  values: xcrun simctl io booted screenshot <path>; xcrun simctl ui booted appearance dark; adb exec-out screencap -p > <path>. Also check the smallest phone at the largest accessibility text size, rotation, RTL, Increase Contrast and Reduce Transparency. State whether evidence came from a simulator or hardware. Design-tool previews are local evidence only.
  why: A browser render of a native design proves only the web runtime.
  check: The report lists each capture with device class, appearance and text size.
- **PRO-127** `consider` `opinion` Migrate onto a design system in order: shared layout alone, one pilot surface by hand, an idempotent codemod, then fan out.
  values: The codemod's second run changes nothing. Before migrating check prop parity with legacy primitives, a behaviour contract per interactive primitive and the hardest call site per family. A different agent verifies each surface using evidence produced after the last edit. Byte-compare payload strings (prompts users copy, API examples, legal text) after any sweep.
  why: Parallel workers editing shared providers collide, and a codemod written before a pilot encodes guesses.
  check: Run the codemod twice; the second diff is empty.
- **PRO-128** `should` `practice` When asked to remove something, delete its code, styles, variables, routes and menu entries; never hide it.
  why: Hidden features still ship, still load and still confuse the next person who reads the code.
  check: grep for the removed component, route and class names returns nothing.
- **PRO-137** `should` `research` Test with about five users per round, fix what they hit, then test again with five more.
  values: One user finds about 31% of problems. Prefer 3 rounds of 5 to 1 round of 15. With two distinct user groups take 3 to 4 from each; with three or more, 3 from each. NN/g recommends 40 participants for most quantitative studies.
  why: Five users reveal about 85% of usability problems on average, so further budget finds more when spent on another round.
  check: The research log shows the round size and the changes made between rounds.
  unless: The study is quantitative.
- **PRO-138** `must` `std` Before release, pair automated accessibility scans with manual keyboard checks and assistive-technology testing.
  values: Manual checks: keyboard access, link text, contrast, alt text quality, labels tied to controls. GOV.UK requires an audit before public beta and testing with disabled users. Deque measured automated coverage at 57% of issues by volume.
  why: Automated tools cannot determine accessibility alone; they miss issues that only a person can judge.
  check: The release record lists the scanner run, the manual checks done and who tested with which assistive technology.
