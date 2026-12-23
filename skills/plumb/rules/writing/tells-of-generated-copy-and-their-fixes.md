# Writing: Tells of generated copy and their fixes
Each rule names a pattern readers associate with machine-written text and the edit that removes it; no standard defines these, and each also occurs in good human writing.

- **WRI-55** `should` `practice` Fix generic copy by adding a fact or a decision, never by swapping in a synonym.
  values: Take every specific from the brief or the client's words; where no fact exists, shorten or remove the section Where the source gives only an abstract benefit, name the missing mechanism, owner, metric or evidence, or ask for it. Replacing one formula with another (clipped aphorisms, tidy triads, dramatic fragments) fixes nothing.
  why: Generic copy comes from missing input, so a synonym is only the next tell.
  check: For each fix to generic copy, check the diff: a fact or decision was added, or the section was shortened or removed. A synonym swap, or a swap to another formula (clipped aphorism, tidy triad, dramatic fragment), is a failure. Where the source gives only an abstract benefit, the missing mechanism, owner, metric or evidence is named or requested.
- **WRI-56** `should` `practice` Ship no generation residue: chatbot phrases, bracketed placeholders, lorem ipsum, template tokens, markdown syntax, TODOs or dead links.
  values: 'Certainly!', '[Company Name]', '{{token}}', '##', '**', 'TODO', 'Coming soon', href="#", a stale copyright year Also: 'Great question', 'I'd be happy to', 'I hope this helps', 'I hope this email finds you well', 'Let me know if'; stacked Moreover, Furthermore, Additionally; sentences addressed to the editor echoed into the output; unrendered markdown in an email, DM or SMS.
  why: A conversation or template pasted into the page is the strongest single tell.
  check: Search rendered HTML for: Certainly, lorem, TODO, {{, **, bracketed Title Case words, href="#" and empty href. Also search for: Great question, happy to, hope this, Moreover, Furthermore, Additionally.
  unless: Markdown in a surface that renders it, and "Coming soon" beside a real, dated launch.
- **WRI-57** `should` `consensus` Replace hype vocabulary with the specific verb, noun or number it stands in for.
  values: delve, tapestry, testament, realm, embark, myriad, plethora, elevate, unlock, unleash, empower, harness, supercharge, streamline, seamless, effortless, cutting-edge, revolutionary, transformative, holistic, next-generation, world-class, enterprise-grade, game-changing, synergy, leverage, reimagine, powerful, robust, unparalleled Further flags: utilize, pivotal, crucial, foster, multifaceted, meticulous, landscape, navigate (as metaphor), blazing, delightful, beautiful, revolutionize. Plain swaps: leverage and utilize become use; delve into becomes look at. Trade stock phrases: AI 'magic' and 'superpowers'; guesthouse 'boutique' and 'curated experiences'; fitness 'the best version of yourself'; trades 'quality you can trust'.
  why: Each of these words takes the place of a fact the reader wanted.
  check: Case-insensitive whole-word search for the list across all copy.
  unless: The word is literal for the trade (a climbing harness, a seamless knit), or it is the plain accurate term. Each is an ordinary English word; one use is no defect.
- **WRI-58** `should` `practice` Delete stock openers and frames that would fit any business, and start with the category and a fact.
  values: 'In today's fast-paced world', 'Unlock the power of', 'The future of X is here', 'Say goodbye to', 'Whether you're A or B', 'Join thousands of', 'Imagine a world where', 'X made simple', 'at your fingertips', 'in just a few clicks', 'It's not just X, it's Y' Also the three-beat headline ('Fast. Simple. Secure.'), 'X, reimagined', 'Meet X'. Three tests per line: the reader can picture it, it could be proven false, only this business could say it.
  why: A sentence a competitor could publish unchanged says nothing about this product.
  check: For each sentence ask if a competitor, or a business in another trade, could publish it unchanged; if yes, rewrite it with a fact.
- **WRI-59** `should` `consensus` Cap manufactured contrasts and rebuttal fragments at two per page, and state the positive claim instead.
  values: 'Not X. Y.', 'X. No Y.', 'X. Just Y.', 'not just X but Y', and 'rather than', 'instead of', 'without the' used the same way; 'no … theater' Also: 'The question isn't X. It's Y.'; 'stops being X and starts being Y'; a run of negations before the claim ('It wasn't luck. It wasn't timing. It was distribution.'). Fix: state Y directly.
  why: Used once the device lands; repeated across sections it reads as machine cadence.
  check: Count the patterns per page; flag three or more.
  unless: A contrast that corrects a real and common misreading; antithesis is ordinary rhetoric and one instance is no defect.
- **WRI-60** `should` `consensus` Keep em dashes rare in body copy, and rewrite with a period, colon or parentheses.
  values: Flag 8 or more on a page, or about one per 500 characters Prose: at most one per 500 words; none in short interface or marketing copy.
  why: People use em dashes too, so only density marks a text as generated.
  check: Count U+2014 in body text and divide the character count by it.
  unless: Writers and house styles that use the em dash by habit. It is standard punctuation: Microsoft's style guide uses it unspaced.
- **WRI-61** `should` `consensus` Remove trailing '-ing' riders, self-answered questions, colon reveals and puffed verbs.
  values: ', ensuring a smooth start'; 'The result? Three hours back.'; 'One thing changed: X'; 'serves as', 'stands as', 'plays a key role' Fixes: a '-ing' rider (highlighting, underscoring, reflecting, showcasing, ensuring) becomes the actual consequence or is cut; a self-answered question becomes a statement; a colon reveal becomes a plain sentence (colons stay for lists, labels and quotes); 'serves as', 'stands as', 'represents' and 'marks' become 'is' or 'has'.
  why: Models produce these sentence shapes by default, and people rarely do.
  check: Search for ', [a-z]+ing ' before a sentence end, '? ' followed by a fragment, 'serves as', 'stands as', 'testament'.
  unless: A participial phrase that states a real consequence, and a colon that introduces a list, quote or definition.
- **WRI-62** `should` `consensus` Replace abstract container words with the concrete noun.
  values: landscape, ecosystem, journey, 'in the X space', hub, 'the world of', 'where X meets Y', 'in the heart of'
  why: Dead metaphors hide the thing the sentence is about.
  check: grep copy for the container words (landscape, ecosystem, journey, 'in the X space', hub, 'the world of', 'where X meets Y', 'in the heart of'): each is replaced with the concrete noun unless used literally (ecology, an actual trip, a transport hub), which is recorded.
  unless: The literal sense: an ecosystem in ecology, a journey that is a trip, a transport hub.
- **WRI-63** `should` `consensus` Delete virtue words about the product or company, and show the quality with a fact.
  values: honest, thoughtful, passionate, genuinely, truly, simply, carefully, intentional, dependable Also condescending words: just, easy, obviously, clearly, basically; intensifiers: really, fundamentally, actually; the house-voice sincerity set: calm, quiet, quietly. Fix: show what makes the thing hard, honest or careful.
  why: A page that calls itself honest proves nothing.
  check: grep copy for the virtue, condescending and intensifier lists (honest, thoughtful, passionate, genuinely, truly, simply, carefully, intentional, dependable; just, easy, obviously, clearly, basically; really, fundamentally, actually; calm, quiet, quietly): each is deleted and the quality shown with a fact. An adverb that changes meaning, or a third-party attested quality, is kept and recorded.
  unless: An adverb that changes the meaning ("partly refunded") or a quality a named third party attests.
- **WRI-64** `should` `practice` Remove decorative invented specifics and neat round figures; keep only numbers the source gives, with units.
  values: '3x faster', '10,000+ teams', '98% satisfied', 'Batch No. 047', '6:12 a.m.'
  why: Models add detail because detail persuades, which makes unsourced detail fabrication.
  check: List every figure on the page and match each to the brief.
  unless: A round figure that is the true figure, such as a 50-seat room.
- **WRI-65** `should` `opinion` Replace the stock cast of placeholder names with names that fit the product's place and audience.
  values: People: Priya, Marcus, Dana, Aisha, Maya, Theo, Elara, Amara Okafor. Companies: Fieldnote, Kestrel, Halcyon, Brightloop Also the stock companies Acme, Nexus, Flowbit, Quantumly, NovaCore.
  why: The same few names recur across unrelated generated pages.
  check: Search mock content for the listed names.
  unless: The name belongs to a real person, or it fits the audience and place.
- **WRI-66** `should` `consensus` End paragraphs on information, and cut wry closers, footer sign-offs and puns.
  values: Covers the 'This/That plus verdict' fragment ('That is the whole point.', 'This is where the risk hides.') and the closing aphorism. Fix: delete the line and end on the clearest concrete sentence already there; do not swap in a better metaphor.
  why: A dry quip closing every paragraph is a recognizable machine rhythm.
  check: Read only the last sentence of each paragraph; flag any that adds no fact.
  unless: A closing line that adds a consequence or instruction; ending on a strong sentence is ordinary good writing.
- **WRI-67** `should` `consensus` Remove copy that narrates the page or how it was made.
  values: 'This section shows', 'Below, you'll find', 'Here are 3 reasons', 'We've added' Also: 'In this section we'll', 'As we'll see', 'Let me walk you through', 'In this post I'll cover', 'The key point is', 'As you can see', 'Plot twist:'; First, Second, Finally over a short passage; parallel openers that hide a list ('The first wall… The second wall…').
  why: Meta-narration is an assistant habit that leaked into the page.
  check: Search copy for 'this section', 'below', 'here are', 'we've added'. Also search for 'in this', 'as we', 'walk you through', 'key point', 'as you can see'.
  unless: Long documents, tutorials and docs, where a summary or a line of signposting helps readers who scan.
- **WRI-68** `should` `practice` Let length follow the material: unequal cards and sections, and lists with as many items as exist.
  values: A list has as many items as are true; never pad to three.
  why: Identical card lengths and reflexive lists of three show that form came before content.
  check: Compare word counts of sibling cards; identical counts across all cards deserve a second look.
  unless: Three items that are all true and all needed; the list of three is ordinary rhetoric.
- **WRI-69** `should` `practice` Drop exclamation marks, question headlines, hero greetings and invented capitalized concepts from page copy.
  values: Budget for prose: at most one exclamation mark per 1,000 words and one ellipsis per piece. Semicolons and colons are fine.
  why: Each substitutes tone for information.
  check: Count per piece: at most one exclamation mark per 1,000 words and one ellipsis. Flag question headlines outside an FAQ, hero greetings, and invented capitalized concepts. Allowed exceptions are recorded: a user-typed question on a help page, one congratulation exclamation.
  unless: Questions inside an FAQ. A congratulation may carry one exclamation mark, as Apple's own Activity message does. A question a user would type is a fair heading on a help page.
- **WRI-70** `should` `practice` Judge tells by clusters and repetition, and recheck after editing for the habit each fix breeds.
  values: Severity: ban (one is a tell), cap (fine once), context (counts only beside others). Side effects: no em dashes breeds comma splices; 'be specific' breeds invented numbers; short sentences breed a drumbeat of fragments; 'add personality' breeds a joke per section. Leave alone: correct grammar, a real list of three, the client's own wording. Mark exact spans (span, pattern, reason); a critique that cannot point to a span is too vague. For each flagged phrase ask: does cutting it lose meaning, would the author defend it as a choice, does it announce or deliver.
  why: One instance proves little, and a banned habit usually returns in a new uniform shape.
  check: Inspect the critique: each flagged phrase carries an exact span, pattern and reason; a finding with no span is rewritten. Severity classes (ban, cap, context) are applied. After editing, re-scan for the side effects the rule names: comma splices, invented numbers, fragment drumbeats, a joke per section.
- **WRI-86** `should` `consensus` Cut openers that announce a point before making it, and state the point.
  values: 'Here's the thing', 'Let me be clear', 'It's worth noting', 'The truth is', 'Let's dive in', 'Make no mistake'. Lone-expert setups: 'What most people get wrong', 'Here's what nobody tells you', 'The part everyone misses'. Staged sincerity and teaching voice: 'I'm going to be honest', 'Think about it:', 'Let's break this down', 'And that's okay'.
  why: An announcement frame delays the content and reads as padding.
  check: Search for the listed phrases; delete each and confirm the sentence still stands.
  unless: Spoken scripts and long tutorials, where a short signpost helps the listener.
- **WRI-87** `should` `consensus` Replace sentences that declare importance with the fact that makes the thing matter.
  values: 'marks a pivotal moment', 'stands as a testament', 'plays a vital role', 'This matters.', 'The implications are significant', 'The stakes are high', 'changes everything', 'will define the next decade'
  why: A line that tells the reader what to feel commits to nothing and lowers trust in the lines around it.
  check: Search for pivotal, testament, vital role, implications, stakes, changes everything.
  unless: The sentence also gives the reason the thing matters.
- **WRI-88** `should` `practice` Give actions a human actor; do not let abstractions emerge, shift or tell us things.
  values: 'the decision emerges', 'the data tells us', 'the culture shifts', 'X becomes Y'. Fix: name who did it, or use 'you' or 'we' when no person fits.
  why: An inanimate subject hides who acted, which is usually the fact the reader needs.
  check: grep copy for inanimate subjects that emerge, shift, become or tell ('the decision emerges', 'the data tells us', 'the culture shifts'): each names the human actor, or uses 'you' or 'we' where no person fits. Status text and technical or scientific prose are exempt and recorded.
  unless: Status text and technical or scientific prose, where an abstract subject is normal ("Sales rose", "The build failed").
- **WRI-89** `should` `practice` Name the source behind 'studies show', 'experts agree' and 'many argue', or cut the claim.
  why: An authority that cannot be named is not a source.
  check: Search for 'studies show', 'research shows', 'experts', 'many argue', 'it is widely'; each needs a named, dated source.
- **WRI-90** `should` `opinion` Drop 'from X to Y' ranges that span no real scale, and coined labels such as 'the X paradox'.
  values: Coined-label suffixes: paradox, trap, creep, divide, gap attached to a domain word. Fix: name the two things, or describe the mechanism.
  why: Both sound like analysis while naming two loose things or nothing at all.
  check: For each 'from … to …', name a midpoint; if none exists, rewrite.
  unless: A real range with units ("from 5 to 500 seats") and an established term ("pay gap", "Simpson's paradox").
- **WRI-91** `should` `opinion` State the point plainly; use no performed-wit metaphor, and no metaphor more than twice.
  values: At most two uses of one metaphor per piece; no stacked historical analogies
  why: A showy figure of speech reads as a model performing, and the plain version is shorter.
  check: Count each metaphor's uses per piece: more than two is a failure. Flag stacked historical analogies and performed-wit metaphor; keep a metaphor that explains a mechanism faster than the literal description, recorded as the unless.
  unless: A metaphor that explains a mechanism faster than the literal description.
- **WRI-92** `should` `consensus` End on the last concrete point: no 'In conclusion', no recap paragraph, no preview-then-recap at every level.
  values: 'In conclusion', 'Ultimately', 'Overall', 'In summary'; a paragraph whose last line restates it; one argument restated several ways. One point per section.
  why: The reader was just there, and a summary of a summary adds length with no content.
  check: Delete the final paragraph; if nothing is lost, keep it deleted.
  unless: Reports and long docs, where a summary helps; put it first, as the inverted pyramid does, never as a recap at the end.
- **WRI-93** `should` `consensus` Vary sentence and paragraph shape, and connect runs of three short declaratives into one sentence.
  values: Flag three consecutive sentences of matching length, a run of paragraphs built the same way (topic, explanation, example, transition), and every paragraph ending on a punchy line. One earned short beat after a long sentence is fine.
  why: Uniform rhythm is a tell even when no flagged word appears, and stacked fragments manufacture emphasis.
  check: Count words per sentence down the piece; flag three in a row within two words of each other.
  unless: Instructions, steps and interface strings, where short parallel sentences are correct.
- **WRI-94** `should` `consensus` Cut empty hedges and both-sides wrap-ups, and keep qualifiers that carry scope, uncertainty or risk.
  values: Cut: 'It's important to consider', 'on one hand… on the other' when the author has a view, 'could potentially perhaps'. Keep: 'untested above 10k rows', 'I think' when it marks real doubt. A counterpoint gets one sentence.
  why: Symmetric hedging commits to nothing, while a real caveat is information the reader will act on.
  check: grep copy for empty hedges ('It's important to consider', 'could potentially perhaps') and both-sides wrap-ups where the author has a view: cut them. Qualifiers carrying scope, uncertainty or risk ('untested above 10k rows', a real 'I think') are kept. A counterpoint runs at most one sentence.
- **WRI-95** `should` `research` Use the direct verb, lead with the subject, and cut scaffolding phrases.
  values: 'made a decision' becomes 'decided'; 'has the ability to' becomes 'can'; cut 'in order to', 'in terms of', 'when it comes to'; 'What makes this hard is the memory limit' becomes 'Memory is the limit'.
  why: Noun-heavy verb phrases and wind-up openers add words with no meaning.
  check: Search for 'in order to', 'in terms of', 'when it comes to', 'the ability to', and sentences opening with What, Why or How that are not questions.
  unless: A noun phrase that is the established term ("make a payment" on a payments screen).
- **WRI-96** `should` `practice` Cut or merge any sentence that adds no claim, example, number, name, decision, constraint or consequence.
  values: Density test: cut the passage by half; a strong passage loses specific ideas at once, a weak one loses little.
  why: A sentence that carries only rhythm or a transition makes the reader work for nothing.
  check: Delete the sentence and reread; if the paragraph says the same thing, leave it out.
- **WRI-97** `should` `consensus` Use no bold lead-in on every bullet, no bold scattered mid-sentence, no emoji in headings and no decorative arrows.
  values: Lists only for parallel items. Social posts: no emoji used as bullets, at most 2 emoji and 2 hashtags.
  why: Bold-first bullets are rarely written by hand and are among the strongest formatting tells.
  check: Search for list items matching ^[-*] \*\*[^*]+:\*\* and for emoji inside h1 to h4.
  unless: Reference docs and definition lists, where a bold run-in term is a normal scanning aid; NN/g recommends highlighted keywords and bullets.
- **WRI-98** `should` `practice` Put no heading over a two-sentence section, and cap a run of bullets at about seven.
  values: Bullets of uneven length, 5 to 7 at most in a row; if it fits a sentence, write a sentence. No headings, bold or asterisks in email, DM, SMS or social posts.
  why: Structure heavier than its content fragments an argument that a paragraph would carry.
  check: Count sentences under each heading; flag sections of two or fewer.
  unless: Reference pages built for lookup, where short headed sections help scanning.
- **WRI-99** `should` `practice` When editing someone's draft, make the smallest edit that works, keep their voice, and say what changed.
  values: Keep: their vocabulary, cadence, bluntness, humor, an earned fragment after a long sentence, deliberate parallelism, a strong closing line. 'Leave this alone' can be the right answer.
  why: Rewriting strong human text into uniformly tidy prose is its own failure.
  check: Diff the edit; every changed span maps to a named problem.
- **WRI-100** `consider` `opinion` Never add contractions, fragments, friction or personal asides only to make text seem human.
  why: A trick that makes text less true or less like its author swaps one formula for another.
  check: Diff copy edits for text that gained contractions, fragments, friction or personal asides without a content change: each is a failure unless it serves the author's real voice. The check is the diff itself: style-only 'humanising' edits are reverted.
- **WRI-101** `should` `consensus` When judging whether text reads as machine-written, name each pattern, quote the line and give the fix.
  values: Finding format: quoted line, pattern name, fix. Never state that text is or is not detectable.
  why: An authorship percentage is a guess, while a quoted line with a named pattern can be acted on.
  check: Inspect the critique output: every finding quotes the exact line, names the pattern and gives a fix. Any statement about whether text is detectable as machine-written, or any authorship percentage, is a failure.
