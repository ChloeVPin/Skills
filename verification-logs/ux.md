# Verification log: ux

Research pass 2026-12-08 (second verification round). Canon measured from the generated Markdown: 122 rules. Verbatim sentences live in notes/wp1-verdicts.md and notes/wp3b-platform-guidance.md.

## (a) Corrections

None.

## Confirmed as stated (fetched 2026-12-08)

| Rule | Claim | Source |
|---|---|---|
| UXF-25 | mobile bottom bar 3 to 5; Apple suggests five or fewer tabs (disagreements note) | Android "Layouts and navigation patterns" (the cited reference): "The navigation bar can hold three to five navigation destinations across the same hierarchy level."; Apple HIG Tab bars: "aim for a default list of five or fewer" (in the customisable-tab-bar paragraph). The desktop 7 stays convention, as the canon already says |
| UXF-63 | about 5 participants per user group; 3 to 4 per group when groups overlap | NN/g How Many Test Users (the canon's second reference): "you'll need close to 5 users per group. Typically, you can get away with 3–4 users per group because the user experience will overlap somewhat between the two groups." An addendum verdict that called "5 per group" wrong read only the first reference; see notes/wp3b-platform-guidance.md X2 |
| UXF-98 | account deletion inside the product, easy to find, completion time stated | Apple Developer 5.1.1(v): "Apps ... that support account creation must also let people initiate deletion of their account within the app."; "Make the account deletion option easy to find in your app."; "If your process ... takes a reasonable amount of time ... Inform the person how long it will take"; "apps that make it unnecessarily difficult ... will not pass review." The "no more steps than sign-up" test stays a practitioner yardstick (already recorded in disagreements.md) |
| UXF-98 (second ref) | FTC dark patterns report | https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers — live (title confirmed via the fetch tool; curl is bot-blocked with a misleading 404) |
| UXF-101 | marketing barred from Time Sensitive only | Apple HIG Managing notifications: "Never use the Time Sensitive interruption level to send a marketing notification." |
| UXF-107 | real materials only for logos, testimonials, stats, screenshots | FTC final rule (14 Aug 2024, 16 CFR Part 465): "announced a final rule ... prohibiting their sale or purchase and allow the agency to seek civil penalties against knowing violators." |
| UXF-116 | 3-5 evaluators, 1-2 hours each, independent | NN/g Heuristic Evaluations: "Ideally, three to five people should independently evaluate the same interface."; "We recommend reserving about 1–2 hours."; corroborated by Nielsen 1994: "My recommendation is normally to use three to five evaluators" |
| UXF-120 | Jakob's law wording | NN/g End of Web Design: "Users spend most of their time on other sites. This means that users prefer your site to work the same way as all the other sites they already know." (note: https://www.nngroup.com/articles/jakobs-law/ 404s; the wording lives on end-of-web-design and related pages) |
| UXF-122 | user needs as "I need/want/expect to … so that …" | GOV.UK Service Manual: "User needs are usually written in the format: I need/want/expect to… [what does the user want to do?] So that… [why does the user want to do this?]" |

## (b) Could not verify

- Nothing in this topic ended unverified this pass.

## (c) Changes made

- WP2: 3 ux rules received their missing `check:` lines (patches/ux.json): UXF-116, UXF-120, UXF-122. No tier, basis, text or value changes.

## WP1 full pass (2026-12-08)

11 `std` rules in this topic name no standard in their own text; all were read at sentence level against their cited references. Supported 7, partly supported 4, not supported 0, no reference 0. Downgrades: none.

- `must` rules only partly supported: UXF-74, UXF-96. Reasons in notes/wp1-verdicts.md ("Full sentence-level pass").
- Quotes and per-rule notes: notes/wp1-batch-2.md, notes/wp1-verdicts.md (first pass).

## WP5 adoptions (2026-12-08)

Adopted proposals from the second- and third-round reading, written as patches in `patches/ux.json` (triage and decisions: `proposals-triage.md`; third-round pids start with Q). 17 rules refined, 26 rules added with the next free IDs. Every entry's supporting sentence was checked by script against the saved source page (Apple HIG Markdown, m3.material.io content files, the Meng To, Hallmark, Pro Max and fluid-functionalism repos, and the first-party pages Pro Max cites); the quotes and links are in each entry's `evidence`.

Refined:

- **UXF-100** (should/std; P059; Apple HIG): changed values, check.
- **UXF-104** (should/practice; P228, P239; Apple HIG): changed values, check.
- **UXF-105** (should/practice; P237; Apple HIG): changed values, check.
- **UXF-106** (should/practice; P235; Apple HIG): changed values, check.
- **UXF-109** (consider/opinion; P262, P266; Meng To): changed values, check.
- **UXF-12** (should/research; P093; Apple HIG): changed values, check.
- **UXF-31** (should/consensus; P138, P337; Apple HIG, fluid-functionalism): changed values, check.
- **UXF-35** (should/consensus; P075, P141; Apple HIG): changed values.
- **UXF-72** (should/practice; P192; Apple HIG): changed values, check.
- **UXF-73** (should/practice; P076; Apple HIG): changed values, check.
- **UXF-75** (should/std; P110, P185; Apple HIG): changed values, check.
- **UXF-78** (should/practice; P348; fluid-functionalism): changed text, values, check.
- **UXF-91** (should/consensus; P067; Apple HIG): changed values, check.
- **UXF-98** (must/std; P053, P054; Apple HIG): changed values. `must` rule; delegated review: accept.
- **UXF-99** (should/research; P021; Apple HIG): changed values, check.
- **UXF-81** (should/research; P057; Apple HIG): changed check, unless.
- **UXF-96** (must/std; delegated re-check): changed values. Re-checked 2026-12-08: Re-sourced to the law itself: the GDPR reference was a private consultancy's copy (gdpr-info.eu).

Added:

- **UXF-123** (consider/std; P230; Apple HIG): Where a single generated result may miss what the person meant, offer a few meaningfully different results to choose from..
- **UXF-124** (consider/std; P231; Apple HIG): Put a voluntary feedback control beside AI output, with positive and negative choices and a way to send details, placed where it never interrupts..
- **UXF-125** (should/std; P233; Apple HIG): When people mark content as unwanted, hide it at once, keep it out of every other part of the product, and remember the choice..
- **UXF-126** (consider/std; P234; Apple HIG): Withhold recommendations drawn from private or sensitive behaviour, since accounts and devices are often shared..
- **UXF-127** (should/std; P236; Apple HIG): Where confidence is known to track result quality, show no proactive suggestion below a set confidence threshold..
- **UXF-128** (consider/practice; P259; Meng To): On pages selling automation or agents, say per capability what it changes, what needs approval, where actions are logged and how they are undone..
- **UXF-129** (consider/practice; P358; fluid-functionalism): Queue chat messages sent while a reply streams, send them in order when it ends, and hold the queue after a failed reply..
- **UXF-130** (should/practice; P366; fluid-functionalism): Turn a model-supplied address into a link only when it is an http or https URL or a path on the same site..
- **UXF-131** (consider/std; P071; Apple HIG): Where a setting changes how something looks, show its effect in a live preview before the person commits..
- **UXF-132** (consider/std; P193; Apple HIG): Present nested settings as checkboxes indented under the setting that governs them, not as a stack of switches..
- **UXF-133** (should/std; P072, P073; Apple HIG): Ask for a rating only after real engagement and at a natural pause, never at first launch, during onboarding or mid-task..
- **UXF-134** (consider/std; P160; Apple HIG): Show details of the current selection in a non-modal inspector that updates as the selection changes..
- **UXF-135** (should/practice; P257; Meng To): In a booking flow, give a slot taken before confirmation its own state, and keep every other selection through it, Back and retry..
- **UXF-136** (should/practice; P365; fluid-functionalism): When streamed work ends, leave any disclosure the reader opened or closed by hand as they left it; auto-collapse only untouched ones..
- **UXF-137** (consider/practice; P256; Meng To): On a portfolio or studio site, move from the opening line straight into selected work, and explain the studio after it..
- **UXF-138** (consider/practice; P260; Meng To): Beside a demo, waitlist or contact-sales form, say who receives the request, when to expect a reply and how the details are used..
- **UXF-139** (should/std; P087; Apple HIG): In an embedded web view where people may follow links to other pages, provide Back and Forward controls..
- **UXF-140** (should/std; P111; Apple HIG): Switch between a few panels of related content with visible tabs, not a select or pop-up menu..
- **UXF-141** (consider/std; P130; Apple HIG): List recent items by names people recognise, most recently opened first, with a command that clears the list..
- **UXF-142** (consider/std; P143, P144; Apple HIG): On Apple platforms, put search at the bottom on iPhone when there is room, and at the toolbar's trailing end on iPad and Mac..
- **UXF-143** (consider/std; P145; Apple HIG): Let people choose which destinations a sidebar shows and the order they appear in..
- **UXF-144** (should/std; P155, P157; Apple HIG): Use page dots only for a flat, ordered sequence of up to about 10 peer pages..
- **UXF-145** (should/std; P176; Apple HIG): Open content in the current window or tab by default, and leave opening a new one to the person's explicit choice..
- **UXF-146** (consider/opinion; P327; UI UX Pro Max): Keep a playing media player alive across in-app navigation instead of restarting it on each page change..
- **UXF-147** (should/practice; P349; fluid-functionalism): Keep a paginated table on its page through edits, moves, deletes and undo; return to page 1 only for a new search, filter or sort..
- **UXF-148** (should/practice; P351; fluid-functionalism): When active filters are out of sight in a collapsed filter row, mark the control that reopens it..
