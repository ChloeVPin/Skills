# Process: Setting a direction
Decide who the work is for and what it should look like before any code exists.

- **PRO-01** `must` `consensus` Read the project's tokens, components, design docs and stack before proposing any visual change.
  values: Look in: tailwind.config theme, :root custom properties, components/ and ui/ folders, DESIGN.md, AGENTS.md, CONTRIBUTING.md, Storybook. Detect the package manager from the lockfile. If docs and files disagree, trust the files and report the drift. For the package manager read the packageManager field, then the root lockfile, then the README. Never flag a value that sits on the project's own scale.
  why: A direction that ignores the existing system creates a second system that competes with it.
  check: The plan names at least three existing tokens or components it will reuse, by exact name.
  unless: The project has no UI yet.
- **PRO-02** `must` `consensus` Write down who uses the surface, the one task they must finish, and what success looks like.
  values: Three lines: person and situation, the verb they must complete, the observable sign that it worked.
  why: Every later choice of hierarchy, density and tone needs a named person and task to be judged against.
  check: The three lines exist in the brief or plan before the first component is written.
- **PRO-03** `should` `consensus` Describe the intended feel in words specific enough that a screenshot could contradict them.
  values: Turn a feeling into a promise with a check, e.g. confidence that work is saved: accurate saving states, preserved input, recoverable failure.
  why: Vague adjectives fit every design, so they steer nothing and allow any default.
  check: A reviewer can look at the render and say whether it matches the description.
- **PRO-04** `should` `consensus` List the subject's own concepts, colours and objects before choosing a look, and draw the palette and signature from that list.
  values: Floor: 5 domain concepts, 5 colours that occur in that world, 1 signature element, 3 named defaults to avoid. For a brand-new visual world: 7 candidate worlds spanning 3 or more material families, 3 presented.
  why: Visual choices taken from the subject's world are the ones a generic prompt cannot produce.
  check: The direction note contains the list, and each palette colour traces to an item on it.
  unless: The brief pins the look (see PRO-08) or the surface extends an existing one (see PRO-09).
- **PRO-05** `should` `consensus` Name the page this product category always ships and its predictable opposite, then exclude both.
  values: Usual defaults: split hero, three numbered steps, label and value rows between hairlines, closing form band, dark footer with a huge wordmark. Two of these in one plan means restart from the idea.
  why: The category default and its deliberate inversion are both guessable, so neither says anything about this product.
  check: Ask someone to guess the look from the product category alone. A correct guess means rework.
  unless: The user picks the category standard on purpose; then build it at full quality without irony.
- **PRO-06** `should` `consensus` Reread the plan with the product name removed and revise every part another product could use unchanged.
  values: Swap test: replace the typeface with the usual one and the layout with a stock template; list where nothing would feel different. Sentence test: write "on this page, [something of the subject] becomes [a device]", then substitute the nearest competitor. Flag any heading a competitor could run unchanged.
  why: Interchangeable parts are the parts that were defaulted instead of decided.
  check: Each of palette, type, layout and signature has a one-line reason that mentions this product or audience.
- **PRO-07** `should` `consensus` Commit to one memorable element and keep everything around it quiet.
  why: Several competing bold moves cancel out and read as noise.
  check: Name the element and its selector. A second element of equal visual weight is a finding.
- **PRO-08** `must` `consensus` Follow the brief wherever it pins a look, even a common one, and avoid defaults only on axes it leaves open.
  values: A product cited as a reference sets the quality bar. Only an explicit statement of the look pins the look. A named style, brand or medium fences palette, material, type and components; layout, scale and motion stay open. A framework's stock font or gradient is never the brand.
  why: Anti-default rules exist to fill gaps in a brief and have no authority over what the user asked for.
  check: Every colour, font or era named in the brief appears in the result.
- **PRO-09** `must` `consensus` When extending an existing surface, inherit its palette, type, radii and components and add nothing new without asking.
  values: Refinement keeps identity, copy and behaviour. Redesign keeps content, function and constraints and replaces the look. Decide which job it is and keep them apart. Offer three redesign depths and never blend them: full (system and composition), restyle (system only), polish (named defects only). "Make it modern" with no named source keeps the current look until the owner decides.
  why: A new section with its own identity makes the product look assembled from unrelated parts.
  check: The diff adds no colour literal, font-family, radius or shadow value absent from the surrounding surface.
  unless: The user asked for a redesign.
- **PRO-10** `should` `consensus` Ask only questions whose answer would change the work, at most three per round, in one message.
  values: 2 to 3 related questions, 1 round by default. Answer from the codebase first. Attach a recommended answer to each question. For anything else, state the assumption and continue. Scale to the brief: ask broadly for a bare request, nothing when a PRD and audience are supplied. Infer preferences and state them; never infer facts.
  why: Long intake forms stall the work, and most answers already sit in the codebase or the brief.
  check: No question asks for a CSS value or for a fact the repository already answers.
  unless: A wrong guess could change legal, privacy, commercial or numeric meaning; then ask before building.
- **PRO-11** `should` `consensus` Write a brief that states the problem as user friction, the success criteria, the scope and an explicit out-of-scope list.
  values: Parts: job and audience; outcome and proof; direction; scope and anti-goals; states and content ranges (minimum, typical, maximum for each dynamic value); constraints and open decisions. Use 3 to 5 bullets for a settled task. Mark confirmed facts and assumptions separately.
  why: A written scope stops later rounds from quietly changing the subject or growing the job.
  check: The brief has an out-of-scope section with at least one specific item.
  unless: A one-line fix.
- **PRO-12** `should` `consensus` List each reference with the specific aspect borrowed from it, plus anti-references for what the result must avoid.
  values: Take structure, pacing and measured values. Never copy code, copy, images, licensed fonts or a signature effect. Per reference write three fields: takes, leaves, becomes. Drop a reference whose "becomes" cannot be filled from the subject. Keep at most one per site, and study full-page captures.
  why: A bare product name invites copying its whole identity instead of the one thing worth learning.
  check: Each reference line names one aspect such as button hierarchy, table density or type pairing.
- **PRO-13** `should` `practice` Classify the surface by what the visitor does there and scale visual ambition to that job.
  values: Persuade (landing, pricing): expressive. Operate (apps, dashboards, tools): restrained, fast. Read (docs, articles): typographic. Experience (portfolios, galleries): immersive.
  why: Art direction that suits a landing page slows people down on a screen they operate all day.
  check: The direction note names the mode.
- **PRO-14** `should` `consensus` Write the real copy before planning layout and build with real content throughout.
  why: Layouts built around filler break when real words, names and numbers arrive.
  check: grep -i "lorem|placeholder|feature one|your text here" returns nothing in the build.
- **PRO-15** `should` `consensus` Write a short direction note before code and check it against the brief.
  values: About 150 words: the one idea and the default it refuses, palette, type roles, first-viewport composition, signature move, exit condition. The note doubles as the user's redirect window: state shape, theme, hero composition, signature and sections once, before building.
  why: Reviewing a plan costs minutes; discovering a wrong direction in built code costs the build.
  check: The note exists in a dev-only file and every brief requirement maps to a line in it.
  unless: A narrow edit inside an existing surface.
- **PRO-16** `should` `consensus` At the end of a session, turn each design correction the user made into a written rule with its reason.
  values: Signals: explicit correction, silent edit of your output, repeated nudge, revert, confirmed non-obvious choice. Record only what the user said, edited or confirmed. Mark any inferred reason for confirmation. Move a taste comment that recurs in every review into the design docs. Propose a rule when the same correction arrives twice. Record the value the user landed on.
  why: Corrections that are not written down get made again in the next session.
  check: Each stored rule cites the message or edit it came from.
- **PRO-17** `consider` `consensus` Find a preference by showing two renders of the same content that differ in exactly one property.
  values: Same content, same size, one variable. Ask which they would keep and why. Separate task requirements from taste choices. Show options without style names or rationales first, collect the reaction, then reveal the reasoning.
  why: People cannot answer abstract taste questions reliably but can pick between two concrete renders.
  check: For each preference question, diff the two renders: same content, same size, exactly one property differs. The ask is which to keep and why. Style names and rationales are revealed only after the reaction is collected; task requirements are marked separately from taste.
- **PRO-91** `consider` `opinion` Plan the page as one claim per section, each with its proof, and delete any section that makes no claim.
  values: Proof: a picture, a number, a name or a demonstration. Order sections by the argument. Per section, one line: its single idea, its picture, its height in screens (1 or 2). Re-plan the screens at 768 and 390.
  why: Sections that exist because pages usually have them pad the page and hide the argument.
  check: Every section in the plan has a claim and a named proof.
  unless: Application screens, where the task sets the structure.
- **PRO-92** `should` `consensus` Treat a direction as chosen only when the user says so explicitly; praise or a shortlist commits nothing.
  values: After faint praise ask which option comes closest and what it lacks. After a full rejection ask for closest and furthest before trying again. Once committed, stop proposing alternatives and record what is fixed and what may vary. If nobody is there to approve, stop and report the review as pending.
  why: Building on faint praise produces a full implementation of a direction nobody picked.
  check: The session shows the user's explicit choice before production code starts.
  unless: The user delegated the choice in writing.
- **PRO-93** `should` `practice` Verify facts about a named product, brand or event from its own sources before designing, and never recall brand colours from memory.
  values: Extract colours from the brand's own CSS: cluster colour literals to 3 to 6 recurring values; primary is the most-used saturated value on interactive elements. Record source URL and date; refresh after about 90 days. Asset order: logo, product imagery or real UI, colour, type. Ask the user when search is ambiguous.
  why: Remembered brand facts are often outdated or wrong, and a wrong colour or product claim reads as carelessness.
  check: The brand spec lists a source URL and date for each colour and asset.
- **PRO-94** `should` `practice` In a redesign, preserve every fact, link, form field, handler, id and test hook; change the system and composition only.
  values: Never drop name, id, key, type, href or data-testid. Before starting, list existing features, controls and states; check each afterwards.
  why: A redesign that drops a field or a link breaks behaviour and tests that nobody asked to change.
  check: Diff the before and after lists of links, form field names and data-testid values; nothing is missing.
  unless: The user asked to remove the item.
- **PRO-95** `should` `practice` Write the product's purpose as one sentence with one core idea, and cut features before quality when scope shrinks.
  values: When two ideas compete, the mission is the one the other cannot exist without. First version: one major feature, a few supporting ones, one polish item. Build at the smallest size that works: local state before a store, a fixed value before a setting.
  why: A smallest version that keeps accessibility and feel can ship; one that keeps every feature half-built cannot.
  check: The brief contains the one-sentence purpose, and each planned feature names how it serves it.
- **PRO-96** `should` `consensus` Before building, write 5 to 15 observable acceptance criteria with pass conditions, and never soften them later.
  values: Each criterion: pass condition and fail signs. Add criteria later with a logged reason; never remove one. For a rebuilt section state tolerances up front, e.g. section height within 2%, column counts exact. Judge each PASS or FAIL with cited evidence; one failing capture fails the criterion.
  why: Criteria written after the build drift toward whatever the build happens to do.
  check: The criteria file predates the first build commit and has only additions since.
  unless: A narrow edit inside an existing surface.
- **PRO-97** `consider` `opinion` Before adopting a visual style, check its accessibility risk, performance cost and fit with the product category.
  values: High accessibility risk: neumorphism, kinetic type, parallax, cursor effects, chromatic aberration. High performance cost: 3D, parallax, maximalism. Finance, legal, healthcare and government: no playful styling and no purple-pink AI gradients.
  why: Some styles fail contrast, motion or frame-rate budgets by construction, and some send the wrong signal in a trust-critical sector.
  check: The direction note names the style's known risk and the mitigation.
