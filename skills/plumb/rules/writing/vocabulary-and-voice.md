# Writing: Vocabulary and voice
Settle the words and the register before writing any single string.

- **WRI-01** `must` `std` Use one word for each object and action everywhere, from button to confirmation to toast.
  values: Keep a glossary: concept, its one label, the reason. Give each repeated fact (a price, an opening time) one value and one wording. One label per intent on a page: three buttons that all open signup share one wording, and the closing section repeats the hero action word for word. In prose, repeat the right noun; never rotate agent, assistant and tool for one thing. WCAG 3.2.4 (AA): components with the same function are identified consistently across pages.
  why: Two words for one thing make users think there are two things.
  check: Search string files for synonym pairs (project/workspace, delete/remove, archive/move to storage); each concept returns one term. List every button and link by destination; one destination has one label.
- **WRI-02** `should` `consensus` Before writing, search existing strings and locale files, and reuse their nouns, verbs and casing.
  values: Search for t(, i18n., <FormattedMessage, $t( and locale files; edit copy in the locale file; flag legal, pricing and consent text for its owner When editing a string in source, keep interpolation tokens, plural branches, ICU syntax, rich-text tags and keys intact.
  why: Copy that ignores established terms creates a second voice, and a literal string in markup bypasses translation.
  check: New user-visible strings appear in the locale file, with no new literals in templates. Diff the placeholders ({name}, {count}, <b>) before and after each edit; the sets match.
- **WRI-03** `must` `research` Name things in the user's words, and describe what a thing does instead of selling it.
  why: Interface vocabulary is navigation, and internal names or marketing terms slow recognition.
  check: List every user-visible noun (navigation, buttons, menu items, settings rows) beside the term the code or team uses for it. Flag internal names, marketing adjectives and sales phrasing; each label must name what the thing is or does in the user's words.
- **WRI-04** `should` `research` Write in plain words a tired reader understands on first pass, and cut idioms, jargon and filler.
  values: Test: a stranger understands the line in 5 seconds Expand an acronym on first use. Present tense. GOV.UK: check any sentence over 25 words. NN/g: aim at grade 6 to 8 for general audiences. WCAG 3.1.5 (AAA) asks for a lower secondary reading level or a simpler version.
  why: Interface text is read while doing something else, and plain copy survives translation.
  check: Score body copy with a readability formula against grade 6 to 8 for general audiences; flag sentences over 25 words; list idioms, jargon and filler for cutting; expand each acronym on first use; keep present tense. Spot-check: a stranger understands a sample line within 5 seconds.
- **WRI-05** `should` `research` Write instructions in active voice, imperative mood, addressed to 'you'.
  values: Never mix 'my' and 'your' in one flow; drop the possessive where the noun works alone ('Favorites') 'We' is for something a person on the team does; otherwise drop it ('Couldn't save').
  why: Active imperatives are shorter and say who does what.
  check: grep instructions for passive constructions and mixed person ('my' beside 'your' in one flow): rewrite in active voice, imperative mood, addressed to 'you'. 'We' appears only where a person on the team acts; a possessive is dropped where the noun works alone.
- **WRI-06** `should` `std` Hold voice constant and set tone by stakes: warm for success, neutral for routine, calm and plain for errors.
  values: Record voice as 3 to 5 traits, each with a limit ('confident, not arrogant'), plus person, sentence length and banned words One register per page: do not mix telemetry-style fragments, editorial prose and sales punch. Pick the register from the buyer, the price and the client's character, and borrow at most one move from a second.
  why: Voice is the product's identity, while tone answers the user's state in the moment.
  check: Confirm a voice record exists: 3 to 5 traits, each with a limit, plus person, sentence length and banned words. Sample strings per stake: success reads warm, routine neutral, errors calm and plain. Flag a page mixing registers (telemetry fragments, editorial prose, sales punch) or borrowing more than one move from a second register.
- **WRI-07** `must` `research` Never joke in messages about loss, money, privacy or blocked work.
  values: Humor, where used, is aimed at the product itself, stays in asides, and is absent from money and health purchases.
  why: Humor trivializes a moment the user experiences as serious.
  check: Classify each message template by situation (loss, money, privacy, blocked work). Zero humor in those classes: no jokes, puns or playful asides in errors, billing, permission or lockout strings. Humor elsewhere stays product-directed and out of the message body.
- **WRI-08** `should` `std` Use sentence case for all interface text and capitalize only proper nouns.
  values: If the product uses Title Case: lowercase only a, an, the, and, but, or, nor, for, so, yet, as, at, by, in, of, off, on, per, to, via (unless first or last), and capitalize verb particles ('Log In', 'Turn Off'). Microsoft and GOV.UK use sentence case throughout. Apple uses title-style capitals for button, menu and notification titles and asks only that one style per element type is applied consistently.
  why: Sentence case reads as natural language, and mixed casing reads as carelessness.
  check: Find labels with two or more capitalized words that are not proper nouns; flag mixed casing among sibling buttons.
  unless: The product or platform already uses Title Case consistently; then apply that one policy to every instance.
- **WRI-09** `should` `consensus` Give each string one job and say each idea once; delete text that repeats a label, heading or visible state.
  values: Jobs: orient, decide, act, recover, reassure Show a number alone where a heading already names the noun ('12' under 'Items'). State each fact (a price, a date, a count) once where it does work; four or more sections repeating it is a defect.
  why: A string without a job is filler, and repeated words add reading time without information.
  check: Flag helper text or subheads that share most words with their label or heading, and any literal shown 3 or more times in one card.
- **WRI-10** `should` `std` Describe the outcome in a label, never the gesture; where a gesture must be named, match the device.
  values: 'tap' on touch, 'click' with a pointer, 'select' when both apply GOV.UK: write "select", never "click", because not every user clicks.
  why: A gesture word says nothing about the result and is wrong on the other input type.
  check: grep copy for gesture words: 'click' and 'tap' are replaced by the outcome ('Save', 'Select'). Where a gesture must be named, it matches the device: 'tap' on touch, 'click' with a pointer, 'select' when both apply. GOV.UK-facing copy never says 'click'.
- **WRI-11** `should` `research` Write counts as numerals.
  values: NN/g: use digits even for the first word of a sentence; write big numbers as a numeral plus a word (24 billion).
  why: Digits scan faster than spelled-out numbers.
  check: grep copy for spelled-out counts: each becomes a numeral, including at the start of a sentence; big numbers read numeral plus word ('24 billion'). Vague quantities stay words ('thousands of users'); GOV.UK copy spells 'one' where a digit reads oddly.
  unless: Vague quantities stay as words ("thousands of users"). GOV.UK spells "one" where a digit reads oddly.
- **WRI-71** `should` `practice` Keep verbs with different consequences distinct: Create makes a new thing, Add places an existing one, Delete destroys, Remove detaches.
  why: A 'Remove' that permanently deletes costs the user data they expected to keep.
  check: For each destructive or creating action, compare the label with what the code does to the record.
- **WRI-72** `should` `research` Write two-word verbs as two words on controls; the joined form is the noun or adjective.
  values: log in, sign up, set up, check out, back up; 'Log in to', never 'Log into' GOV.UK labels the call to action "Sign in" and keeps "log in" for running text.
  why: 'Login' is a thing and 'log in' is an action, so the joined form on a button is a spelling error.
  check: Match button and link text against ^(Login|Signup|Setup|Checkout|Backup)\b.
- **WRI-73** `should` `research` Put the distinguishing word first in navigation, settings and headings, and never start sibling labels with the same word.
  why: People scan the first two words of each row, so a shared first word hides every difference.
  check: Take the first word of each item in a menu or settings list; flag a word shared by three or more.
- **WRI-103** `should` `research` Check every sentence over 25 words and split it, and keep paragraphs to five sentences or fewer.
  values: GOV.UK: split sentences over 25 words; no more than 5 sentences per paragraph. NN/g: 15 to 20 words per sentence at most for web copy.
  why: Long sentences bury the actor and the action, and readers with low literacy lose the thread.
  check: Count words per sentence in body copy; flag any over 25.
  unless: Legal text that must be quoted exactly.
- **WRI-104** `consider` `std` Write general-audience text at a lower secondary reading level, and add a plain summary when the subject needs harder language.
  values: WCAG 3.1.5 (AAA): text that needs more than lower secondary education (about 7 to 9 years of school) gets a simpler version or a supplement. NN/g: grade 6 to 8 for general readers, 10 to 12 for experts.
  why: WCAG 3.1.5 sets this level at AAA, and usability studies find that experts also prefer plain text.
  check: Score body copy with a readability formula; treat the grade as a hint and confirm with readers.
- **WRI-110** `consider` `research` Reserve 'must' for legal requirements, use 'need to' for administrative steps and 'can' for options.
  values: GOV.UK: 'must' for a legal duty, 'need' for an administrative step with no criminal consequence, 'can' for an optional action.
  why: Readers decide what to do from these words, so each has to signal one level of obligation.
  check: List obligation words in copy: 'must' appears only for a legal requirement (or a recorded hard-constraint exception such as a password rule), 'need to' for administrative steps, 'can' for options. Flag each misuse.
  unless: Products with no legal duties may keep 'must' for hard constraints such as password rules.
- **WRI-112** `consider` `research` Write 'for example' and 'that is' in place of 'eg' and 'ie'.
  values: GOV.UK: use 'for example', 'such as', 'like' or 'including'; replace 'ie' with 'meaning' or 'that is', or rewrite the sentence.
  why: Some screen readers say 'egg' for 'eg', and many readers confuse the two abbreviations.
  check: Search copy for \b(e\.?g\.?|i\.?e\.?)\b.
- **WRI-113** `consider` `research` Use simple contractions for a conversational voice, and write 'cannot' or 'do not' where a missed negative would mislead.
  values: Microsoft: use it's, you'll, you're, we're, let's. GOV.UK: 'you'll' is fine; avoid can't, don't, should've, could've, would've.
  why: Contractions sound like speech, but a negative contraction is easier to misread as its opposite.
  check: grep copy for contractions: simple ones (it's, you'll, you're, we're, let's) pass. Flag can't, don't, should've, could've and would've wherever a missed negative would mislead; expand those to 'cannot' or 'do not'.
- **WRI-115** `should` `std` Start an instruction with the user's goal, then give the action.
  values: 'To save your changes, select Save.' Name a control by its label without its type: 'Select Save', not 'Select the Save button'.
  why: A reader who sees the goal first can skip an instruction that does not apply.
  check: Inspect each instruction: it opens with the user's goal, then the action ('To save your changes, select Save.'). Controls are named by their label without the type: 'Select Save', never 'Select the Save button'. Flag goal-last or type-named instructions.
- **WRI-121** `should` `std` Refer to unspecified people without gendered words, using plural or role nouns, and show a generic person with a non-gendered figure.
  values: Apple HIG: 'Subscribers can post recipes to your shared folder', not 'You can let a subscriber post his or her recipes to your shared folder'; dropping his and her also keeps the sentence inclusive when localised into languages with gendered pronouns. Generic person glyphs: SF Symbols figure and person. Avatars, emoji and characters: let people customise them rather than fixing a gender.
  why: Gendered references to an unknown person exclude some readers and carry needless gender into translations.
  check: Search copy for he, she, him, his, her, he or she, his or her and s/he referring to an unspecified person; check that the icon for a generic user is not gendered.
  unless: Copy about a specific person uses the pronouns that person gives.
- **WRI-122** `should` `std` Never use a disability to stand for a fault, and write about people's goals and achievements before any disability they have.
  values: Words to replace when used for a fault: crazy, insane, blind to, cripple, dumb (Google style guide); fell on deaf ears, turned a blind eye to (Apple Style Guide). Google's example: "crazy outliers" becomes "baffling outliers". Ordinary phrases such as "I see your point" are fine (Apple Style Guide). Include people with disabilities when you represent a variety of people (Apple HIG).
  why: Disability used as a byword for failure tells disabled readers the product thinks less of them.
  check: Search copy for crazy, insane, crippl, dumb, blind to, blind eye and deaf ears used for a fault; in copy about a person with a disability, confirm the disability is not the first thing said.
  unless: Writing about a specific person or community uses the terms they use for themselves.
