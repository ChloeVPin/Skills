# Writing

Writing governs every word the interface shows: labels, errors, states, formatted values and page copy. The canon favors specific, plain, consistent strings and treats unsupported claims and generic phrasing as defects.

Principles:
- Every string has one job, and the shortest true wording wins.
- One concept has one name across the whole product.
- A message about a problem always includes the next step.
- Specifics come from the source material; nothing factual is invented.
- Generic copy is fixed with facts, never with different adjectives.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/writing/vocabulary-and-voice.md` | Vocabulary and voice: Settle the words and the register before writing any single string. | 20 | 3 |
| `rules/writing/buttons-links-and-form-text.md` | Buttons, links and form text: Labels are promises about what happens next. | 16 | 5 |
| `rules/writing/errors.md` | Errors: An error message decides whether the user recovers or leaves. | 6 | 4 |
| `rules/writing/empty-loading-success-and-confirmation-states.md` | Empty, loading, success and confirmation states: Each state gets its own short, parallel wording. | 10 | 2 |
| `rules/writing/numbers-dates-and-translation.md` | Numbers, dates and translation: Let the platform format values, and write strings that survive other languages. | 11 | 3 |
| `rules/writing/honest-content.md` | Honest content: Nothing on the page may claim more than the source material supports. | 9 | 2 |
| `rules/writing/headlines-and-page-copy.md` | Headlines and page copy: On a page that sells or reports, headings carry the content for readers who only scan. | 11 | 0 |
| `rules/writing/tells-of-generated-copy-and-their-fixes.md` | Tells of generated copy and their fixes: Each rule names a pattern readers associate with machine-written text and the edit that removes it; no standard defines these, and each also occurs in good human writing. | 32 | 0 |

Quick tells:
- Buttons reading Submit, OK, Yes, Learn more or Click here
- 'Something went wrong' or 'Invalid input' with no next step
- 'Are you sure?' dialogs with Yes and No
- 'successfully', 'Oops' or exclamation marks in system messages
- Two words for one object (project / workspace)
- Hype words: seamless, robust, powerful, unlock, supercharge, elevate
- Residue: '[Company Name]', lorem ipsum, '**', href="#"
- Concatenated strings: '1 members', 'NaN', '0 seconds ago'
- Announcing frames: 'It's worth noting', 'Here's the thing', 'The result?', 'not X, it's Y'
- Every bullet opening with a bold lead-in, or three short fragments in a row
