# Writing: Empty, loading, success and confirmation states
Each state gets its own short, parallel wording.

- **WRI-27** `must` `std` Write an empty state as what belongs here plus the first action, with a button or link for it.
  values: An empty state holds a next step, never information the user needs later.
  why: An unexplained empty screen leaves people wondering whether it is still loading or failed, and without a way forward.
  check: Render every list with zero items; the text names the object and one action is present.
  unless: The action may be left out where the work is done or the person cannot fill the view; the text stays.
- **WRI-28** `should` `practice` For a filtered or search empty state, name the query and offer a way out.
  why: The user must see that the filter caused the emptiness and how to undo it.
  check: Render a filtered or search empty state with a query that matches nothing: the empty state names the active query or filter and offers a way out (clear the filter, broaden, or a suggested result). An empty state that explains neither is a failure.
- **WRI-29** `should` `practice` In a destructive confirmation, name action and object in the title, state what is lost, and repeat the action on the button.
  values: Title: 'Delete "Q3 report"?' Body: 'This permanently deletes the report and its 4 comments.' Buttons: 'Delete report' / 'Cancel'. One question, one consequence sentence, two buttons. Buttons are one or two words taken from the title's verb. Use OK only on a purely informational alert. Add a confirmation only where the risk warrants it, and scale friction to risk, never to dramatic wording. NN/g and Apple HIG: skip the dialog for common, undoable actions and offer undo.
  why: The dialog must be answerable from the buttons alone, and Yes or No forces a re-read.
  check: Search for 'Are you sure'; no dialog button reads Yes, No or OK.
- **WRI-30** `should` `consensus` Write status strings as a parallel set: verb-ing plus object while working, object plus past participle when done.
  values: 'Saving changes…' then 'Changes saved'. Failure: 'Changes not saved. Check your connection and try again.' Partial: '9 of 12 files uploaded. Retry 3 failed files' Tense matches the moment: never 'Searched' while still searching. An inline approval replaces its buttons with the answer ('Approved') in the same slot.
  why: Parallel phrasing lets the user see one message resolve into the next.
  check: For each async action, list its status strings as a set: working is verb-ing plus object ('Saving changes…'), done is object plus past participle ('Changes saved'), failure offers recovery, partial reports counts ('9 of 12 files uploaded'). Flag tense mismatches. An inline approval replaces its buttons with the answer in the same slot.
- **WRI-31** `should` `practice` Cut 'successfully' from confirmations and 'please' from routine instructions.
  values: GOV.UK drops "please" from error messages because it implies a choice.
  why: Those words add length without information.
  check: Case-insensitive search for 'successfully' and 'please' in UI strings.
- **WRI-32** `should` `consensus` Show a success message only when the result is not already visible; name what changed and offer undo or the next step where there is one.
  values: For an action with no visible effect (copy, background save, send), the message states the result itself: 'Copied: sk-…4f2a'. An undo label names what it reverses ('Undo typing').
  why: Confirming something the user can already see is noise.
  check: Enumerate action confirmations: any action whose effect is already visible on screen gets no success message. Actions with no visible effect (copy, background save, send) show a message stating the result itself and offering undo or the next step where there is one; an undo label names what it reverses.
  unless: The message carries an Undo.
- **WRI-33** `should` `consensus` Name the real operation in loading text for waits long enough to notice, and never invent progress.
  why: Honest loading text sets expectations; text that flashes or progress that is faked does the opposite.
  check: grep loading strings for waits long enough to notice: each names the real operation. Flag generic text that does not say what is happening. Inspect progress indicators for faked or time-based fills not tied to real progress; invented progress is a failure.
- **WRI-34** `should` `practice` Write onboarding copy about what the user can now do, one concept at a time, with a way to skip.
  why: Reading without doing does not stick, and forced tours are resented.
  check: Walk the onboarding: each step says what the user can now do, covers one concept, and offers a visible skip. A step that only describes a feature, stacks concepts, or cannot be skipped is a failure.
- **WRI-78** `should` `std` Write notification bodies as complete sentences without the app name or sensitive details, and supply generic text for hidden previews.
  values: Apple HIG: a short title in title-style capitals with no end punctuation; body in complete sentences, sentence case; hidden-preview text such as "Friend request".
  why: Notifications show on lock screens next to the app icon, where private details are visible to anyone nearby.
  check: Send each notification type to a locked device with previews hidden and with previews shown; read both.
- **WRI-79** `consider` `opinion` Show a missing value as 'None' or the specific absence, never as a lone dash.
  values: 'None', 'Not set', 'No due date', 'Never'
  why: A dash gives no reason for the gap.
  check: Render a record with every optional field empty; no cell holds only a dash or hyphen.
