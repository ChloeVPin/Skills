# Writing: Headlines and page copy
On a page that sells or reports, headings carry the content for readers who only scan.

- **WRI-50** `should` `practice` Make the h1 say what the product is and who or where it is for, in 2 to 8 words.
  values: Accepted shapes: the name, what it is, a claim no competitor could sign, a verb-first instruction, the place. The first screen answers the visitor's first question: for an event what, when and where; for a product what it is and what it costs or does. One to three lines.
  why: A visitor must learn what is offered before anything else.
  check: Show the hero to someone for 5 seconds; they can say what is sold.
- **WRI-51** `should` `std` Write headings that name the thing or state the finding, never a genre title or a line that needs the body.
  values: Section heads of at most 6 words. Accepted forms: the section's name plus a one-line claim beneath, a verb and its object, a plain claim with its noun, or a figure. Questions stay in the FAQ. Name steps by their verb ('Install'), never 'Step 1' or 'Phase 02'. WCAG 2.4.6 (AA): headings and labels describe topic or purpose. GOV.UK: avoid generic headings such as "Introduction" and question headings.
  why: Headings are the scan path and must carry content alone.
  check: List every heading: flag genre titles, questions outside an FAQ, and 'Step 1' or 'Phase 02' numbering; steps are named by their verb. Section heads run at most 6 words. Each heading must state its topic or purpose and read alone, without the body (WCAG 2.4.6).
- **WRI-52** `should` `research` State each benefit as a concrete outcome with a sourced number and its unit.
  values: Describe a feature as a mechanism in verb-led steps or as an outcome in a concrete moment. A hero figure always sits beside a worded line saying what the number means. Values are stated as behaviors with numbers ('We pay growers twice the market price'). NN/g 1997: objective wording in place of promotional claims raised measured usability by 27%.
  why: Specific outcomes persuade, and abstract verbs fit any product.
  check: For each benefit claim, check it states a concrete outcome with a number and its unit, that the number is sourced, and that a worded line says what the number means. Flag unsourced figures; where no sourced number exists, the copy states the plain fact without one.
  unless: No sourced number exists; then state the plain fact without one.
- **WRI-53** `should` `consensus` Hold page copy to a word budget per slot and cut anything beyond it.
  values: Hero sub-line 1-2 sentences, 15-30 words, saying what it is and for whom; text under a heading 10-40 words; card body up to 25 words; no paragraph over 5 lines at desktop width For a physical place the sub-line gives one fact plus today's hours in 80 characters or fewer. Scroll chapter: headline 3-8 words, body one sentence under 24 words. The budgets are house numbers. Primary guidance gives only: paragraphs of at most 5 sentences (GOV.UK) and about half the words of print (NN/g).
  why: Short blocks keep one idea per screen, and long tile or card copy goes unread.
  check: Count words per slot in the rendered page.
- **WRI-54** `consider` `opinion` Write form errors, confirmations and thank-you lines in the same voice as the page.
  values: A sent message says what happens next and when; a 404 points somewhere useful.
  why: A tuned hero above stock form messages exposes a template.
  check: Read form errors, confirmations and thank-you lines next to the page's own copy: flag a voice or register mismatch. A sent message says what happens next and when; a 404 points somewhere useful.
- **WRI-84** `consider` `practice` Treat title and description lengths as lint hints, about 60 and 160 characters, since search engines set no limit.
  values: title 50-60 characters (GOV.UK: 65 or less including spaces); description 150-160; Google states no length limit for either and truncates to fit the device width; URLs lowercase, hyphenated, under 75 characters
  why: Search results cut long text to fit the device, so the cut point varies and no fixed length is safe.
  check: Read document.title.length and the content length of meta[name=description].
- **WRI-85** `consider` `practice` Write a changelog entry with the new name as subject and the new state first, in at most two sentences.
  values: At most 25 words per sentence; no 'now', 'has been' or 'we'; a breaking entry ends with what to write to keep the old behavior
  why: Readers scan a changelog for what to do now, and the old name is the part they already know.
  check: Search entries for ' now ', 'has been' and 'we '.
- **WRI-102** `should` `research` Put the most important information first, and start headings, links and list items with the words that carry the meaning.
  values: NN/g eyetracking: the F-shaped scan appears on unformatted text and skips content on the right. Remedies: key points in the first two paragraphs, informative headings, bullets, bold key terms. GOV.UK: inverted pyramid.
  why: Readers scan the top and the left edge of text, so words placed later or further right are often never seen.
  check: Read only the first two words of each heading and link; the topic must still be clear.
- **WRI-105** `should` `research` Cut promotional copy to about half its length, format it for scanning, and state claims in neutral language.
  values: Nielsen 1997: 79% of test users scanned and 16% read word by word; concise text scored 58% higher, scannable 47%, objective 27%, all three 124%. GOV.UK cites 20 to 28% of words read.
  why: In Nielsen's study, text that was concise, scannable and objective together scored 124% higher on measured usability.
  check: Compare word counts before and after; search for boastful adjectives.
- **WRI-109** `should` `research` Use a numbered list for steps in a sequence, and bullets under a lead-in line for unordered items.
  values: GOV.UK: bullets always have a lead-in line; more than one bullet; at most one sentence per bullet; no 'and' or 'or' after items; numbered steps end with a full stop.
  why: Numbers tell the reader that order matters, and a lead-in line makes each bullet a complete thought.
  check: Find bulleted lists whose items describe a sequence, and lists with a single item.
- **WRI-111** `should` `research` Give every page a unique title that makes sense alone in a tab, a bookmark or a search result.
  values: GOV.UK: unique and informative, 65 characters or less including spaces. Google: distinct, descriptive, concise title text on every page; no fixed limit.
  why: Titles are read out of context, and duplicates make pages impossible to tell apart.
  check: Collect document.title for every route; flag duplicates and bare titles such as 'Home'.
