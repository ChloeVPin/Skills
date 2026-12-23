# UX: Onboarding and empty states
First use should reach real value fast and teach in context.

- **UXF-46** `must` `consensus` Name the first action that proves the product's value and make onboarding the shortest path to it.
  why: New users stay when they see value early, and lessons delay it.
  check: Count screens and required fields between sign-up and the first-value action. Justify each one.
- **UXF-47** `should` `research` Defer account creation details, profile, billing and preferences until after the first value.
  values: explain why each requested item is needed at the point of asking. Baymard: 18% of US shoppers abandoned a cart because the site wanted an account.
  why: People give information more readily once the product has earned it.
  check: Confirm the first session can reach the core feature without entering billing or profile data.
  unless: Ask early when the product cannot work without the data, such as a bank connection for a budgeting tool.
- **UXF-48** `must` `consensus` Make every onboarding step the product does not require skippable, never show it again to returning users, and keep it replayable from help.
  values: visible Back on each step and Skip on each optional one; a completion flag stored per user
  why: Forced tours block people who already know what they want.
  check: Find Skip on each optional step. Finish or skip onboarding, reload, and confirm it does not reappear.
- **UXF-49** `should` `consensus` Limit a product tour to five steps and three concepts, each anchored to a real interface element.
  values: 5 steps or fewer; 1 to 3 concepts; spotlight real elements; allow free click-through; intro screens: at most 3 value points and one button
  why: People retain little from a tour, so a short one tied to live controls is what survives.
  check: Count tour steps. Each must target an element that exists on the page.
- **UXF-50** `should` `consensus` Teach each feature in context at first use, inside the real product, in place of an upfront tutorial.
  values: a first-use hint pointed at the element, with a short benefit, dismissible for good
  why: Help is remembered when it arrives at the moment of need.
  check: Confirm there is no separate tutorial mode and that each hint stores its dismissal.
  unless: Do not rely on hints to teach a custom pattern. Use the convention if the custom one confuses people.
- **UXF-51** `must` `research` Give every empty state a one-line explanation and, where possible, one primary action that fits it; on first use, the one that creates the first item.
  values: types to handle differently: first use (value plus action or template), user cleared (light touch), no results (alternatives, clear filters), no permission (reason, how to get access), error (what happened, retry); filtered-to-zero names the active query and offers Clear filters; no permission names who can grant access and offers to request it
  why: An empty screen is the first thing new users see, and an explanation alone leaves them stuck.
  check: Render each list with zero items in each of the five types. Confirm a heading, one sentence and the action named for that type; a cleared list may go without one.
  unless: Keep lasting information out of empty states, since it disappears once content exists.
- **UXF-52** `consider` `consensus` When an empty product is hard to understand, pre-fill clearly labelled sample data that users can clear.
  values: label: 'Sample data'; one action removes all of it
  why: Some tools only make sense with content in them.
  check: Confirm sample items carry a visible label and that a single control deletes them.
  unless: Skip sample data when creating the first real item takes under a minute.
- **UXF-53** `should` `consensus` Remind users only about tasks they started, show at most two at once, and link each to the exact step.
  values: 1 to 2 unfinished tasks; neutral tone; deep link to the step
  why: Open loops pull people back only when they are real, few and easy to close.
  check: Check each reminder maps to a stored in-progress record and that its link opens the stopped step.
- **UXF-92** `should` `std` Keep a feature tip to two sentences, show it only to people who have not used the feature, and space tips out.
  values: 1 to 2 action-led sentences; only for features completable in about 3 actions; a set cadence, for example one tip every 24 hours; store dismissal for good
  why: Tips shown in bursts, or to people who already know the feature, become noise.
  check: Use a feature, reload, and confirm its tip never shows. Make two tips eligible and confirm the second waits for the set cadence.
- **UXF-93** `should` `practice` Show real content first: no preloader, branding splash, entry gate or pop-up before the first screen.
  values: put branding in the welcome or onboarding screen; show an install or add-to-home-screen hint only after a second visit, never when already installed, never again once dismissed
  why: A gate before any content delays the task and gives people a reason to leave.
  check: Load the product cold. No overlay, splash or modal precedes the first meaningful content.
  unless: Legally required age or consent gates.
