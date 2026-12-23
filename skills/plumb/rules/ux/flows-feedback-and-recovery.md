# UX: Flows, feedback and recovery
Every action gets an answer, every state has an exit and every flow has an end.

- **UXF-36** `must` `research` Give every screen and state a next step or a way out.
  why: A dead end forces users to guess, reload or leave.
  check: Walk each route and each empty, error and success state. Each must contain at least one link or button that moves forward or back.
- **UXF-37** `must` `consensus` Design separate states for empty, loading, failed, partial and no-permission, and never reuse one for another.
  values: also distinguish 'unavailable' from 'not applicable' where the difference changes what the user does; list every state before building: populated, first run, cleared, filtered to zero, loading, partial, each error kind, stale, end of list; mark any that cannot occur n/a with a reason
  why: A failed request that looks like 'no data' tells users something false.
  check: Force each condition (empty array, pending promise, 500, 403, one of two requests failing) and confirm five visibly different renders.
- **UXF-38** `should` `research` Act at once with undo for reversible actions, and confirm only actions that cannot be undone or have serious consequences.
  values: toast: "Project archived. Undo"; a confirm dialog names the object and the consequence; no alert for a common undoable action, and no warning when the loss is the stated result of the command
  why: Frequent confirmations train people to click through, which removes protection where it counts.
  check: List every confirm dialog and check each guards something that cannot be undone or has serious consequences.
  unless: Never remove a required approval or review step to save time.
- **UXF-39** `must` `research` Answer every action visibly: status while working, confirmation when done, a warning before risk and an error with a fix.
  values: four kinds: status, completion, warning, error NN/g limits: 0.1 s feels instant; 1 s keeps the flow of thought and needs a working signal beyond it; past 10 s show percent done, or a status line where the amount of work is unknown (PRF-10), and a way to cancel.
  why: Without feedback users repeat the action or assume it failed.
  check: Trigger each async action with throttled network. A status must appear, and success or failure must be stated.
- **UXF-40** `should` `research` Show progress in multi-step flows with a step label and a bar that shows the distance left.
  values: 'Step 2 of 4' plus a progress bar; group long processes into 3 to 5 named phases
  why: The closer people are to finishing a task, the faster they work.
  check: Open each step of every wizard and confirm the current step, total and progress indicator are present.
  unless: The form is simple enough without one. GOV.UK says to test without a progress indicator first.
- **UXF-41** `should` `research` End each flow on an explicit success state that names the next step, scaled to the effort involved.
  values: milestone: full confirmation screen with next steps; routine save: inline 'Saved'; transactional completion: reference number, what happens next and when, a downloadable record, and a page that survives reload
  why: People judge an experience largely by its peak and its ending.
  check: Complete each flow and confirm the final render states the outcome. Flows must not end on an error or setup screen.
- **UXF-42** `should` `consensus` Write each critical flow as numbered steps: happy path first, then decision branches, error recovery and exits.
  values: label every transition with its trigger and every decision with its criteria; note background work, async delays and notifications
  why: Branches left undrawn turn into unhandled states in the build.
  check: For each decision in the written flow, find the screen or state that implements each branch.
- **UXF-43** `should` `consensus` Preserve drafts and typed input across refresh, interruption and tab switches.
  values: autosave drafts; restore on return; resume prompts link to the exact step; save free text longer than one line while typing; show a quiet "Draft restored" marker; never clear a form on a server error
  why: Interruptions are normal, especially on mobile, and lost input is rarely re-entered.
  check: Fill half a form, reload, switch tabs and return. The input must still be present.
  unless: Do not persist passwords, payment card data or other sensitive fields.
- **UXF-44** `should` `research` When one error keeps recurring, redesign the step so it cannot occur.
  values: pickers and constrained inputs in place of free text; disable impossible dates; autocomplete known values
  why: Good error messages matter, but the best designs prevent the problem from occurring.
  check: For each validation message, ask whether a constrained input or default would remove the need for it.
- **UXF-45** `should` `research` Ask only for what the current step needs.
  values: Baymard: the average US checkout shows 23.48 form elements; 12 to 14 is achievable. GOV.UK: add a question only when you know why you need it and what you will do with the answer.
  why: Each field adds effort and a reason to abandon.
  check: List the fields in each form and name the feature that consumes each value now. Delete or defer those with none.
- **UXF-81** `should` `research` Use a modal only for a short, self-contained task, and never stack modals or open one on page load.
  values: title names the task; one path; visible exit; try inline editing or in-place disclosure first; repeated input-and-watch work such as find and replace goes in a non-modal panel; startup problems show as an inline marker over cached content
  why: A modal hides its context, so one that lingers, branches or arrives unasked traps and annoys people.
  check: Load each route and expect no open dialog. Trigger every dialog and confirm none opens a second dialog above it, other than a single alert.
  unless: A single alert that warns about or confirms an action inside the open modal may appear above it (INT-67); never more than one alert at a time.
- **UXF-82** `must` `research` Show the empty state only after the first fetch has resolved with zero items.
  values: condition: status === 'success' && rows.length === 0 NN/g: a 'no records' message shown while content loads misleads; use a progress indicator until the fetch resolves.
  why: A length of zero is also true before data arrives, so the empty message flashes on every load.
  check: Throttle the network and reload each list. The empty state never appears before the response.
- **UXF-83** `should` `practice` Never render undefined, null, NaN or Invalid Date, and never show an unknown count as 0.
  values: blank title renders 'Untitled'; a failed count is hidden or marked 'Unavailable'; {count && <Badge/>} renders a stray 0; clamp a bar at 100% and keep the true label, such as 142%; round float error such as 0.30000000000000004
  why: Raw values leak the implementation, and a zero states a fact the system does not know.
  check: Search rendered text for 'undefined', 'null', 'NaN' and 'Invalid Date' with fields missing and requests failed.
- **UXF-84** `should` `practice` Show a failed fetch inside the region it would have filled, with a Retry control there.
  values: background failures such as autosave: a persistent marker; 403, 404 and deleted pages: a way back; the rest of the page stays usable
  why: A toast expires and sits apart from what failed, while an inline error stays beside the gap it explains.
  check: Fail one widget's request with a 500. The error and Retry render inside that widget and the other widgets still work.
- **UXF-85** `should` `practice` Give each failure kind its own path: offline waits, 5xx offers Retry, 429 counts down, 401 asks to sign in.
  values: auto-retry reads only on network failure, 5xx or 429: up to 3 tries, jittered backoff from 1 s, honour Retry-After; never retry other 4xx; auto-retry writes only with an idempotency key; 401 keeps typed input; offline resumes on the online event
  why: One generic error gives no way forward, and repeating a bad request fails the same way.
  check: Simulate offline, 500, 429 and 401 on one action and confirm four different messages and recoveries. Grep retry loops for a status check.
- **UXF-86** `should` `practice` Send the loaded version with each save, and on conflict show who changed the record and when.
  values: If-Match header carrying the loaded version; server answers 412; offer Reload and Overwrite; never merge silently
  why: Silent last-write-wins destroys a teammate's work without either person knowing.
  check: Edit one record in two tabs and save both. The second save shows a conflict message naming the other change.
- **UXF-87** `should` `practice` Show when cached or live data was last updated, and label data live only when a current source backs it.
  values: 'Updated 2 min ago'; a stale state once the refresh interval lapses; offline: disable or visibly queue network actions
  why: Stale prices, balances or statuses presented as current lead to wrong decisions.
  check: Cut the network and wait past the refresh interval. A timestamp or stale marker appears and any 'Live' badge goes.
- **UXF-88** `must` `std` Warn before a session expires, give at least 20 seconds to extend in one action, and keep input after re-login.
  values: 'Session ends in 60s' with Stay Signed In; at least 20 s to respond; after sign-in, return to the same route with fields intact WCAG 2.2.1 (A): the user can extend at least ten times, or turn off or adjust the limit beforehand; limits over 20 hours are exempt. Keeping input after sign-in is 2.2.5 (AAA).
  why: WCAG 2.2.1 requires adjustable timing, and an unannounced sign-out discards work in progress.
  check: Shorten the session lifetime in a test build. Expect the warning, a one-click extension, and restored input after a forced re-login.
  unless: Sessions with no time limit. A limit that is essential or part of a real-time event needs no extension.
- **UXF-89** `should` `practice` When a process waits on the user, show its Approve and Reject actions in place of a spinner.
  why: A spinner says wait while the system is in fact waiting on the person looking at it.
  check: Put a workflow in each pending state. Any state that needs user input shows its action buttons and no progress indicator.
- **UXF-90** `consider` `research` For long, unfamiliar flows, ask one question per page and end on a review page with per-field Change links.
  values: the question is the page h1; each Change link names its field and returns to the review; a skipped optional answer reads 'Not provided'
  why: One question at a time lowers load, and a review page lets people verify before they commit.
  check: Count inputs per step, and confirm the final step lists every answer with a Change link that returns to it.
  unless: Short or frequently repeated forms work better on one page.
- **UXF-91** `should` `consensus` On relaunch, restore the task the user was in, with scroll position, drafts, filters and window arrangement.
  values: store an item identifier per window; restore deliberate arrangement such as sidebar state, split positions and sort order; save irreplaceable state to the server because browsers evict local storage; media resumes from its saved position, with no prompt asking whether to resume (Apple HIG Playing video, in its guidance for apps the TV app opens)
  why: People expect to continue where they stopped, and long-lived work depends on the workspace staying as arranged.
  check: Quit mid-task and relaunch. The same item, scroll offset and panel layout return.
  unless: Do not restore transient state such as an open menu or tooltip.
- **UXF-112** `should` `research` Respond within 0.1 s to feel instant, show activity after 1 s, and show progress with a cancel past 10 s.
  values: NN/g, after Miller 1968 and Card 1991: 0.1 s instant; 1 s unbroken flow of thought; 10 s limit of attention, then a percent-done indicator.
  why: These three limits come from human perception and attention and have held since the 1960s.
  check: Throttle the network and time each action; any wait over 1 s shows a working state and any over 10 s shows progress.
  unless: The amount of work is unknown: show an indeterminate indicator, a status line and a way to cancel (PRF-10).
- **UXF-118** `must` `std` Never ask for the same information twice in one process: fill it in or offer it for selection.
  values: WCAG 3.3.7 Redundant Entry (A). A 'Same as shipping address' checkbox; carried-over name and email.
  why: WCAG 3.3.7 requires it at level A, since re-entry strains memory and invites errors.
  check: Walk each multi-step flow and list every field whose value was given on an earlier step.
  unless: Re-entry is essential, protects security (confirming a password), or the earlier value is no longer valid.
