# Interaction: Feedback, loading, empty and error
Tell the truth about what is happening, where the user is looking, without moving the page.

- **INT-49** `must` `research` Answer every action visibly: pressed state at once, progress after one second, then the result, a confirmation, or an error with a next step.
  values: Press under 100ms; progress indicator past 1s; the visible result or a confirmation on completion; error plus recovery on failure; raphaelsalaja/skill sets 400ms as the limit for any response without interim feedback
  why: Silence after an action reads as failure and makes users repeat it.
  check: Trigger each action on a throttled network: a pressed state shows at once, progress shows if there is no result after one second, and then the result, a confirmation, or an error with a next step follows.
- **INT-50** `should` `consensus` Show feedback at the element that caused it before reaching for a toast.
  values: Order of preference: inline at the control, then the component, then a page banner, then a toast or system notification
  why: Feedback where the user is already looking needs no shift of attention and ties the result to its cause.
  check: For each toast call, ask whether the trigger itself could show the result.
  unless: Use a toast when the trigger leaves the screen or the result needs an Undo.
- **INT-51** `should` `consensus` Show no loading indicator for the first 300ms, and once one is shown keep it visible for at least 300ms.
  values: Show delay 300ms (Vercel: 150-300ms; NN/g: no looped indicator under 1s); minimum visible 300-500ms; after about 5s add a still-working message; past 10s show determinate progress, or a status line where the amount of work is unknown (PRF-10), with a cancel or background option
  why: A loader that flashes for a few frames reads as a glitch on fast responses.
  check: Throttle a request to 100ms and confirm no spinner or skeleton appears; throttle to 400ms and confirm that a loader, if one appears, comes no earlier than 300ms and stays at least 300ms.
  unless: Press feedback on the trigger is still immediate.
- **INT-52** `should` `consensus` Use a skeleton that matches the final layout for loading regions, and reserve spinners for buttons and small inline waits.
  values: Render the real component in a loading state; row count equals page size; text bars sit in a box with the full line-height; one indicator per region; 3-6 placeholder rows when the count is unknown; crossfade skeleton and content stacked in one grid cell; aria-hidden on the skeleton; the loading state covers only the region waiting for data, and navigation and other actions stay usable meanwhile (Apple HIG)
  why: A skeleton with the real geometry holds the space, so nothing jumps when content arrives.
  check: Record the transition from loading to loaded and compare frames; nothing outside the placeholders moves. A blank screen during load is a failure. While a region loads, use the navigation and another control: both respond.
  unless: Use a determinate progress bar when progress is measurable.
- **INT-53** `should` `practice` Keep the previous results on screen with a quiet pending cue while filtering, sorting, paginating or refetching.
  values: Dim to about 0.7 opacity and set aria-busy="true"; library idioms: keepPreviousData, placeholderData; if a background refetch fails, keep the loaded data and report the failure quietly
  why: Clearing the list to a spinner collapses the layout and then expands it again.
  check: Change a filter on a slow network; the old rows stay until the new ones replace them.
- **INT-54** `should` `consensus` Never let feedback or new content shift what the user is reading or about to click.
  values: Status text in reserved space or a fixed overlay; pending results at final size; new feed items behind a "3 new posts" pill; on prepend add the scrollHeight delta to scrollTop; animate a live insert only when the user is at the top; a chat log follows new output only while within about 24px of the end; or, as an alternative chat model, glide a sent message to the top of the view with about 16px of the previous message showing and let the reply grow beneath it, with a spacer below keeping that position reachable while the reply is short; wheel, touch, pointer-down or a scrolling key stops the glide where it is, and under reduced motion it jumps (fluid-functionalism)
  why: Content that moves after the user stops expecting it causes lost place and wrong clicks.
  check: Trigger "Saved" and "Copied" messages and incoming list updates while watching the surrounding elements; none move. Send a chat message and scroll while the reply streams: the view stops moving at once and stays where the reader left it.
- **INT-55** `must` `consensus` Apply optimistic updates only to low-risk, reversible actions, and on failure roll back visibly and tell the user.
  values: Suited to toggles, likes, reordering and text edits. Not for payments, bookings or deletions; define the pending look, duplicate guard, failure message and rollback before shipping; a deleted row stays dimmed until the server confirms
  why: Instant response is worth it only when a failure can be undone without the interface having lied.
  check: Block the network and perform each optimistic action; the UI returns to the old state and shows an error with Retry.
- **INT-56** `must` `consensus` Show "Saved", "Sent" or "Booked" only after the server confirms, and report partial success as partial.
  values: States: no changes, Saving…, Saved, "Saved 3 of 4", Couldn't save. A form with no endpoint behind it shows no success state at all
  why: Claiming completion early turns a later failure into a false confirmation.
  check: Delay or fail the response; the success wording appears only after a 2xx arrives.
- **INT-57** `should` `research` Apply reversible actions immediately with an Undo, and reserve confirmation dialogs for irreversible ones.
  values: Undo toast that stays until dismissed, never on a timer (INT-59, A11-85); soft delete with a grace period where possible
  why: Dialogs on routine actions get dismissed by habit, while Undo repairs the real mistake without slowing anyone down.
  check: List every confirm dialog and check whether the action could be undone instead.
  unless: Payments, sends and permanent deletion keep a confirmation.
- **INT-58** `must` `research` In a confirmation for an irreversible action, state exactly what will be lost and label the button with the action.
  values: "Delete 5 files"; for accounts, workspaces and repositories require typing the object name to enable the button; use role="alertdialog"; hold-to-confirm: a fill advances during the hold and retracts on early release
  why: A vague prompt gets approved without reading, and a specific one makes the cost visible.
  check: Grep for "Are you sure" and for confirm buttons labelled OK or Yes.
- **INT-59** `must` `consensus` Keep errors, and toasts that carry an action, visible until dismissed; auto-dismiss only plain confirmations, after at least 5 seconds.
  values: Minimum 5s; pause the timer on hover, on focus and while document.visibilityState is "hidden"; role="status" or aria-live="polite"; never move focus to a toast; an action toast carries one action of at most two words, and that action is reachable elsewhere; WCAG 2.2.1 (A): a timed message passes only when its information is also available elsewhere, or the timeout can be turned off or extended
  why: A message that vanishes before it is read, or takes the only Undo with it, cannot be acted on.
  check: Trigger an error toast and wait 30 seconds; it remains. Hover a success toast; its timer stops.
- **INT-60** `must` `consensus` Give every error state a plain-language cause, a next step and a way out, scoped to the part that failed.
  values: 400 field errors; 401 sign-in; 403 explain access; 404 not-found view; 429 wait message; 5xx or timeout: Retry plus support path; error boundary per region; after sign-in return the user to the intended destination; present plan, role or region limits as restrictions, never as failures; offer Retry only when it can change the outcome
  why: Raw exception text means nothing to users, and an error with no retry or back is a dead end.
  check: Grep for rendering of error.message; fail each request type and confirm the rest of the page still works and a Retry or Back exists.
- **INT-61** `must` `consensus` Give every empty view a line saying what belongs there and one action that fills it.
  values: Zero search results: repeat the query, suggest a correction, offer a way to clear filters or browse; treat first use, user-cleared, no results, failed load and denied access as five different states with different text and actions
  why: A blank area or bare table header gives no way forward, and new users meet empty views first.
  check: Load each list, table, chart and search with no data; each shows text and one working action.
  unless: The action may be left out where the work is done or the person cannot fill the view; the line stays.
- **INT-62** `should` `practice` Model async UI with one status value so impossible combinations cannot occur.
  values: status: "idle" | "loading" | "success" | "error"
  why: Separate booleans allow contradictions such as loading and error at once, which then render as broken UI.
  check: Grep for components that store isLoading, isError and isSuccess in separate state; flags derived from one status are fine.
- **INT-97** `should` `practice` Never render an empty state or "No results" until the request has resolved.
  values: unknown -> loading -> ideal | empty | error; async selects show loading while a search runs
  why: A flash of "nothing here" before data arrives reads as data loss.
  check: Throttle the network and load each list and combobox; "No results" must not appear before the response.
- **INT-98** `must` `std` Treat a timed-out payment, upload or destructive request as an unknown outcome, never as a failure.
  values: Block duplicate submission, say the result is not known yet, offer a status check, and send an idempotency key on any retry
  why: The server may have completed the action, so inviting an immediate retry can charge or delete twice.
  check: Drop the response of a payment request in a proxy; the UI must not say "Payment failed, try again".
- **INT-99** `should` `practice` Run a retry inside the control that failed, and after three identical failures change the message and offer another route.
  values: Retry button keeps its width; content and scroll position hold; no success toast; escalate at 3 failures; show no Retry when it cannot change the outcome
  why: Repeating the same failing action with the same message traps people in a loop.
  check: Force a request to fail four times; the fourth message differs and offers support or an alternative.
- **INT-100** `should` `research` Show measured progress as real counts with Cancel, and never display an invented percentage.
  values: Spinner for 2-10s waits; "Importing 3 of 50" for known size; elapsed time for unknown length; a determinate bar advances evenly, never 90% in five seconds and the last 10% in five minutes (Apple HIG); Pause when cancelling would lose work; never switch from circular to bar mid-task; fail a request with no progress after 30s
  why: Fake progress stalls at 99% and destroys trust in every later indicator.
  check: Grep for timers that increment progress; throttle a long task and confirm the count tracks real work and the bar does not race ahead and then stall on the last step.
- **INT-101** `should` `std` Name the action in every Undo, bind the standard shortcuts, and reveal what changed when the undone item is off screen.
  values: "Undo Delete Row"; Cmd/Ctrl+Z and Shift+Cmd/Ctrl+Z; scroll to and highlight the restored item; batch rapid changes to one property into one step, such as a burst of typing in one cell within 1s, so undo takes back the word, not the letter; bind the shortcuts on the region that owns the history; a document-level listener acts only for the last-used region and only when nothing has focus; leave text fields their own undo (fluid-functionalism); disable controls when nothing can be undone
  why: An unnamed undo makes people guess what will be reversed.
  check: Delete an item, scroll away, press Cmd/Ctrl+Z; the view scrolls to the restored item and highlights it. Type in a text field inside that region and press Cmd/Ctrl+Z: the field undoes its own typing.
- **INT-102** `should` `consensus` Show at most three toasts at once, queue the rest, and update a repeated toast in place by a stable id.
  values: Max 3 visible; 24px from the viewport edge, 16px below 600px wide; one corner for the whole product; toast(msg, { id }) or one promise toast per operation
  why: A pile of identical toasts hides the page and buries the one message that matters.
  check: Trigger the same save five times fast; one toast is visible and its text updates.
- **INT-103** `should` `consensus` Scale success feedback to consequence, and show none when the result is already visible on screen.
  values: Visible result: nothing. Light action off screen: toast. Result that affects later decisions: persistent inline confirmation. Consequential flow: dedicated completion view
  why: Confirming what people can already see adds noise and trains them to ignore messages.
  check: List every success toast; remove each one whose effect is visible where the user acted.
  unless: The toast carries an Undo.
- **INT-104** `consider` `opinion` When the user stops a streaming response, cancel the request at once, keep the partial text, and mark it as stopped.
  values: AbortController.abort() on click; button returns to Send; show streamed text plainly, without per-word fades, shimmer sweeps or a blinking caret at rest
  why: A stop button that keeps printing, or that erases what was read, removes the user from control.
  check: Click Stop mid-stream; output halts within one frame, the partial answer remains, and the network request shows as cancelled.
- **INT-105** `must` `research` Ask for location, notification, camera and similar permissions only after a user action that explains the need.
  values: Call Notification.requestPermission() or geolocation inside a click handler on a control that names the benefit; Chrome data: prompts shown without a user gesture are allowed 12% of the time, against 30% after one
  why: A prompt on page load has no context, gets denied, and browsers then block later requests.
  check: Load every page fresh; no permission prompt appears before the user clicks something.
- **INT-123** `must` `std` Keep the information from any auto-dismissing message available somewhere that persists.
  values: The changed item itself, a notification list, an activity log or an inbox; otherwise let users switch the timeout off or extend it to ten times the default (WCAG 2.2.1, Level A)
  why: A reader who misses a timed message has no other way to learn what it said.
  check: Trigger each toast, wait for it to vanish, then find the same information elsewhere in the interface.
- **INT-130** `should` `std` Let a task the person started, such as an upload, export or processing job, finish when they switch away.
  values: Apple HIG speaks of switching away from the app and names downloading assets and processing a video file. We apply it to moving between views in a web app: run the task outside the view, in an app-level store or a worker, so the view's teardown (PRF-55) aborts only requests the view itself needs. On return, show the result or the current progress.
  why: People expect work they started to carry on, and a task that stops when they look elsewhere has to be started again.
  check: Start a long upload or export, go to another view and switch tabs, then return; the task finished or still shows progress, and was not cancelled.
  unless: Tasks that need more input from the person before they can go on.
