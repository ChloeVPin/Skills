# UX: Consent, permissions and notifications
Consequential choices stay honest, symmetric and reversible, and every interruption is earned.

- **UXF-94** `must` `research` Give accepting, refusing, deferring and revoking a choice comparable visibility and effort.
  values: same button style and size for Accept and Decline; neutral option labels; audit the whole path: entry, disclosure, choice, commitment, confirmation, exit, revocation
  why: When one branch takes one tap and its opposite takes five screens, the design is making the decision.
  check: Count steps and compare button styles for each pair: accept and refuse, subscribe and cancel, grant and revoke.
  unless: Keep friction that guards a concrete risk, is the least restrictive option and leaves a clear exit, such as confirming account deletion.
- **UXF-95** `must` `research` Show total cost, renewal terms, data use and conditions before the commitment step.
  values: trial timeline before it starts: today, reminder date, charge date; one line of terms under a 'Start free' button; a paywall keeps its close button visible and sits beside the paid feature, never at launch
  why: Information revealed after commitment cannot inform the decision.
  check: Read the screen that holds the final Pay or Subscribe button. Total, recurrence and cancellation terms are on it.
- **UXF-96** `must` `std` Leave opt-ins, data sharing, marketing messages and paid add-ons unchecked until the user chooses them.
  values: <input type="checkbox"> with no checked attribute; promotional notifications need explicit opt-in on a screen that says what will be sent, plus an in-app setting to reverse it GDPR Recital 32: silence, pre-ticked boxes or inactivity do not constitute consent. Consumer Rights Directive Art. 22: a trader needs the buyer's express consent to any extra payment, and one taken through a default option the buyer had to reject must be refunded.
  why: A pre-ticked box turns inattention into consent.
  check: Grep consent and add-on checkboxes for checked or defaultChecked. Expect none.
- **UXF-97** `must` `research` Replace each deceptive pattern with its honest counterpart: neutral labels, real deadlines, accurate stock and sourced social proof.
  values: confirmshaming: neutral option labels; fake urgency: a real deadline with its reason; fake scarcity: dated stock or nothing; fake social proof: source, period and method; currency confusion: real-money total; forced action: make it optional or deferrable; addictive loops: pause, limits and completion cues
  why: The legitimate goal survives and only the exploitation goes, which protects trust and legal standing.
  check: Search copy for countdown timers, 'Only N left', 'No thanks, I don't want' and viewer counts, and trace each to real data.
- **UXF-98** `must` `std` Offer cancellation and account deletion inside the product, in no more steps than sign-up, and state when it completes.
  values: a direct path from account settings; show the completion date; offer data export in settings and in context Apple requires in-app account deletion wherever accounts can be created: easy to find, full deletion, no support-only flow, a stated completion time. Apple HIG also asks: where deletion can be scheduled for later, offer immediate deletion beside it; notify people when deletion has finished; in the deletion flow, say whether deleting the account stops billing, and where a store such as Apple bills the subscription, say it continues until cancelled there and describe how to cancel or request a refund.
  why: A buried exit is a dark pattern and breaks app store rules.
  check: From account settings, count the steps to Delete account and Cancel plan. Both exist and finish without contacting support.
- **UXF-99** `should` `research` Ask for a permission at the moment a feature needs it, state the benefit, and design the denied state.
  values: never at first launch; a pre-prompt screen has one button labelled Continue that leads to the system prompt, with no incentive, no imitation of the system dialog, no picture of the system prompt and no arrow or 'Choose Allow' note aimed at it (Apple HIG names all four as grounds for App Review rejection of a tracking pre-prompt); prefer APIs that need no permission, such as a system photo picker or one-time location
  why: A request with no context gets denied, and permission is revocable, so denied is a real state.
  check: Launch fresh and expect no permission prompt. Deny each permission and confirm the feature explains how to turn it on. On any pre-prompt screen, find no image of the system prompt and no arrow or text telling people which button to choose.
  unless: Ask at launch only when the product cannot function without the permission.
- **UXF-100** `should` `std` Send one notification per event, never repeat it, and never use notifications for errors or to prompt opening the app.
  values: title in title case with no end punctuation; up to 4 actions with labels that describe the result, none that only opens the app; a generic body for hidden previews, such as 'Friend request'; no sensitive details; background work: notify on completion only for an important or time-sensitive task the person started and then left; a routine or secondary task's completion sends nothing and is seen when the person returns (Apple HIG Multitasking)
  why: Repeats and nagging get notification permission revoked.
  check: Review each notification type for one trigger event, no resend logic, no error or 'come back' copy, and no completion notice for routine background work.
- **UXF-101** `must` `std` Give each notification an honest urgency level, and reserve time-sensitive delivery for events now or within an hour.
  values: passive: read at leisure; active: the default; time-sensitive: breaks through focus modes, now or within 1 hour; critical: health and safety only, needs an entitlement; marketing never uses time-sensitive and needs explicit opt-in
  why: Inflated urgency trains people to mute every notification from the product.
  check: List notification types with their level. Any time-sensitive message that is promotional, or not about something happening now or within an hour, fails.
- **UXF-102** `should` `std` Use an app icon badge only for the count of unread notifications, clear it when they are opened, and keep another route to the content.
  why: Other numbers on a badge erode its meaning, and people can switch badges off.
  check: Open all unread items and confirm the badge clears. Confirm the same items are reachable with badges disabled.
- **UXF-103** `should` `std` When a notification's event arrives while the app is open, update the view in place and show no banner.
  values: increment a badge or insert the item into the list
  why: The person is already there, so a banner repeats what the screen can show directly.
  check: Trigger an event with the app in the foreground. The list or badge updates and no system banner appears.
- **UXF-133** `should` `std` Ask for a rating only after real engagement and at a natural pause, never at first launch, during onboarding or mid-task.
  values: Engagement: a finished game level or a significant task (Apple HIG). Apple suggests at least a week or two between requests, and asking again only after further engagement. On iOS, iPadOS and macOS prefer the system rating prompt (Apple HIG).
  why: People asked before they have used the product have no opinion yet and may be more likely to leave negative feedback, and a prompt in the middle of a task interrupts it.
  check: Install fresh and go through first launch, onboarding and the middle of a task: no rating prompt appears. Trigger it after a finished significant task, then confirm the code records the date and will not ask again within a week or before further engagement.
