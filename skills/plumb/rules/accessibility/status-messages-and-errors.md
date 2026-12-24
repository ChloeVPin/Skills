# Accessibility: Status messages and errors
Changes that happen away from focus must be announced, and errors must be tied to their fields.

- **A11-63** `must` `std` Choose the announcement by case: none when focus moves there, aria-describedby for field messages, status for updates, alert for urgent errors.
  values: WCAG 4.1.3 (AA). role="status" is polite and atomic; role="alert" is assertive and atomic. Announce counts as a full phrase, such as "12 results". Never move focus to a toast. A step that becomes active through passive scrolling is not an update to announce: Meng To marks it with aria-current="step" alone and adds no live region.
  why: Overusing assertive alerts interrupts speech, and using nothing leaves changes silent.
  check: Trigger each toast, save, filter and async result with a screen reader on: one announcement, and focus has not moved. Markup proves only that a live region exists; whether it speaks needs a real screen reader.
- **A11-64** `should` `std` Render live regions empty at page load and change only their text.
  values: <div role="status" class="sr-only"></div> present from first render; set textContent to announce. To repeat or replace a message, clear the region, then write the text on the next animation frame. Our addition: a live region carries messages, not a value that keeps changing on its own; a playing clock, a running timer or a frame counter goes in a plain element with no live role, and never in output, which is a polite live region (A11-90). Meng To's html-demo shows the failure: it rewrites an output element with the playback time on every 40ms tick.
  why: Many screen readers ignore a region that is inserted already filled.
  check: View source or the initial DOM: the status container exists before any message is shown. grep output elements and live regions whose text is written from a timer or a frame loop; expect none.
- **A11-65** `should` `practice` Mark a region aria-busy while it loads, and announce both the loading state and the result politely.
  values: aria-busy="true" on the updating region; status text "Loading…" then "Loaded, 12 results".
  why: A spinner is visual only, so screen reader users cannot tell that work started or finished.
  check: Start a slow fetch with a screen reader on: you hear the start and the outcome.
- **A11-66** `must` `std` Put each error message next to its field, link it with aria-describedby, and set aria-invalid on the field.
  values: WCAG 3.3.1 (A), 1.3.1 (A). <input id="email" aria-invalid="true" aria-describedby="email-error"><p id="email-error">Enter an email address, such as name@example.com.</p>
  why: An error far from its field, or unlinked, leaves screen reader users guessing which input failed and why.
  check: Submit an empty form: every invalid field has aria-invalid="true" and a describedby id that resolves to visible text.
- **A11-67** `should` `research` After a failed submit, move focus to the first invalid field, or to a linked error summary.
  values: Summary: a focusable container (tabindex="-1") above the form listing each error as a link to its field.
  why: Without a focus move, the user stays on the submit button.
  check: Submit with errors: document.activeElement is the first invalid field or the summary, and each summary link focuses its field.
- **A11-72** `should` `practice` When a submit control is disabled, state the reason in visible text next to it.
  values: <p id="why">Add a payment method to continue.</p> with aria-describedby="why" on the button. Keeping the button enabled and validating on submit also satisfies this.
  why: A dead button with no explanation leaves people stuck, and screen reader users may never find it.
  check: Find every disabled or aria-disabled submit button: visible text nearby says what is missing.
- **A11-73** `should` `practice` Never make a toast the only place where critical information appears.
  values: Repeat errors and results that need action inline, in the page or beside the control. Toasts sit in a labelled region, such as aria-label="Notifications".
  why: Toasts vanish on a timer and are easy to miss with magnification or a screen reader.
  check: Trigger each toast, wait for it to leave, then look for the same information on the page.
- **A11-82** `should` `practice` Keep a copy button's accessible name fixed while its icon swaps, and announce "Copied" through a polite live region.
  values: <button aria-label="Copy link">; an empty <span class="sr-only" aria-live="polite"></span> that gets the text "Copied" after the copy succeeds
  why: A live region lets assistive technology present the result without moving focus.
  check: Activate the copy button with a screen reader: you hear "Copied" once, and the button name is unchanged.
- **A11-94** `should` `practice` Have exactly one element announce each status message.
  values: When live text announces the state, set aria-hidden on the adjacent animated indicator. In scrolling stories announce the scene only once navigation settles. We never copy a focused native control's own value into a live region: the control already announces its value changes, so the copy doubles every step; announce only a consequence the control does not voice itself, once input settles. Two Meng To demos (falling-leaves, add-mouse-driven-orbit) show the failure, writing each range-input step into a polite status region.
  why: A spinner label, a live region and a toast that all speak the same event read it three times.
  check: Trigger each status with a screen reader on and count the announcements: one per event.
- **A11-110** `must` `std` When an input error has a known fix, state the fix in the error message.
  values: WCAG 3.3.3 (AA). "Enter a date after 1 March 2026", never "Invalid date".
  why: Naming the error without the remedy leaves users with cognitive or visual disabilities guessing at the format.
  check: Trigger each validation rule; every message says what to enter.
  unless: The suggestion would weaken security or defeat the purpose, as with a wrong password.
- **A11-111** `must` `std` For legal, financial or data-changing submissions, make the action reversible, checked for errors, or confirmed on a review step.
  values: WCAG 3.3.4 (AA). At least one of: the submission can be undone, input is validated with a chance to correct it, or a review page precedes the final submit.
  why: A slip on a purchase, contract or deletion costs the most and is hardest to recover from.
  check: Walk each payment, legal and delete flow; confirm an undo, a correction step or a review page exists.
