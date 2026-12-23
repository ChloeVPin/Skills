# Writing: Errors
An error message decides whether the user recovers or leaves.

- **WRI-22** `must` `std` Write every error as what happened, why if known and useful, and what to do next.
  values: Three answers: what happened, what is affected, what to do next. Match the recovery to the cause: edit, retry, reconnect, wait, change permissions, use another method, contact support. Never promise a resolution time the system cannot verify. A dialog title is never just 'Error'; it fits two lines. WCAG 3.3.1 (A): identify the item in error and describe the error in text. WCAG 3.3.3 (AA): give the known correction unless that would harm security or purpose.
  why: Users need a path forward at the moment of failure.
  check: Read every error string; each has a clause with an action verb (check, try, enter, choose, contact).
  unless: Omit the cause when the system cannot know it; never guess one.
- **WRI-23** `must` `std` Word a validation message as the fix, using the field's own label and the expected format.
  values: One message per failure kind: empty ('Enter your full name'), too long ('Summary must be 400 characters or less'), wrong format. No 'valid', 'invalid' or 'you forgot'. GOV.UK: reuse the words of the field label, and leave out an example the hint already shows.
  why: A message that only says 'invalid' leaves the user guessing.
  check: Find strings starting with 'Invalid' or ending in 'is invalid' that carry no instruction.
- **WRI-24** `must` `research` Keep blame, 'Oops', exclamation marks and raw error codes out of error text.
  values: A code may follow the message in small text when support needs it
  why: Blame and forced cheer add frustration, and a code is a diagnosis the user cannot act on.
  check: Search error strings for 'Oops', '!', blame phrasing (user-directed fault) and bare error codes inside the message. Each failure is a violation; a support code may appear only after the message, in its own small-text slot.
- **WRI-25** `must` `research` Tell the user what happened to their work, and keep everything they entered.
  why: Kept entries let people see what went wrong, edit their answer and avoid typing it again.
  check: Trigger each error; form fields still hold the entered values.
- **WRI-26** `should` `research` Show each error beside the field or control that caused it.
  values: GOV.UK adds an error summary at the top of the page that repeats each message.
  why: A message far from its source forces the user to hunt for the problem.
  check: Submit a form with errors: each error renders beside the field or control that caused it (and is programmatically tied to it). A GOV.UK-style summary at the top may repeat the messages; a message with no field adjacency is a failure.
- **WRI-106** `should` `research` On a form with errors, repeat each field message in a summary at the top, using the same words.
  values: GOV.UK: error summary at the top, even for one error, the same wording beside each field, and 'Error: ' prefixed to the page title. GOV.UK moves focus to the summary; A11-67 also allows the first invalid field.
  why: A summary tells screen reader users that the submission failed and takes them to each field.
  check: Submit an empty form; compare summary text with inline text, and read document.title.
