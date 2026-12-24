# UX: Hierarchy and focus
Decide what each screen is for, then make that the most visible thing on it.

- **UXF-01** `must` `consensus` Give each screen one primary action and make every other action visibly weaker at rest.
  values: 1 filled primary per view; secondary as outline or ghost; tertiary as text; destructive in the danger colour. Apple HIG allows one or two prominent buttons per view.
  why: Two equally loud actions force the user to stop and choose before doing anything.
  check: Count elements with the primary button style in each rendered view. Expect exactly 1, or none where the screen asks for no action.
  unless: A dense tool with independent regions may carry one primary action per region. Native Apple apps, where Apple allows up to two prominent buttons per view.
- **UXF-02** `should` `consensus` Show at most one primary and two secondary actions; move the rest into an overflow menu.
  values: 1 primary + up to 2 secondary visible; remainder in a labelled menu; use a menu only when it holds 3 or more items
  why: A short visible set keeps the main action findable.
  check: Count visible buttons in each action group. More than 3 fails.
  unless: Keep an action visible if most users need it in most sessions, even when that exceeds the budget.
- **UXF-03** `must` `consensus` Rank content as primary, secondary or tertiary, and assign visual weight in that order.
  values: primary: the main task or reading; secondary: labels, help, descriptions; tertiary: metadata, timestamps
  why: Equal weight on unequal content hides the thing the user came for.
  check: For each view, write the first, second and third thing the eye should reach, then confirm size, weight and contrast descend in that order.
- **UXF-04** `should` `consensus` Check hierarchy with a blur test: the primary action must be identifiable within five seconds.
  values: 5 seconds; Gaussian blur of about 8px on a screenshot as a proxy
  why: If the main action is hard to spot at a glance, real users will hesitate or leave.
  check: Screenshot the view, apply filter: blur(8px), and confirm one element still dominates. Repeat with long, short and missing content.
- **UXF-05** `should` `consensus` Build emphasis with position and grouping first, then size and weight, then colour, and add borders or shadows last.
  values: order: 1 position and grouping, 2 size and weight, 3 contrast and colour, 4 space, 5 chrome
  why: Layout and type carry hierarchy with less noise than boxes, pills, eyebrows and badges.
  check: For each border, card, eyebrow or badge, name the true property of the content it encodes. Remove those with no answer.
- **UXF-06** `must` `research` Keep the facts users need in order to act visible on the page, never in tooltips, collapsed panels or faint text.
  why: Hidden or low-contrast content is missed by touch users, keyboard users and anyone who does not explore.
  check: List the facts needed to complete the primary task. Confirm each renders without hover or click at 375px and 1280px wide.
- **UXF-07** `should` `consensus` Set hierarchy with realistic, uneven content: long and short titles, missing fields, and zero, one and many records.
  values: test set: longest plausible title, one-word title, missing image, missing optional field, near-identical names, 0 / 1 / 1,000 records; a missing optional field drops its line and shows no dash
  why: Layouts tuned on tidy placeholder text break as soon as real data arrives.
  check: Render the view with the test set and confirm the order of importance stays the same.
- **UXF-08** `should` `consensus` Match density to the task: denser for expert, repeated or comparative work, sparser for first-run and high-stakes decisions.
  why: Experts lose time to extra clicks, and newcomers lose their place in crowded screens.
  check: Name the user and frequency of use for the screen, then confirm comparison data sits side by side for repeated work.
- **UXF-09** `should` `practice` Show each fact or status signal once per screen, in one primary home.
  why: Repeating a signal in the header, a card and every row adds noise and makes none of them the reference.
  check: Search the rendered view for the same value or badge appearing more than once at equal prominence.
  unless: A long report may restate its conclusion once at the end.
- **UXF-10** `should` `research` Remove elements that serve no stated task, but keep labels, navigation, status and safeguards on destructive actions.
  why: Cutting clutter helps only while the user can still see where they are and what each control does.
  check: List what the screen must accomplish and map every element to an item. After removal, confirm icons still have labels and destructive actions still have undo or confirmation.
- **UXF-71** `should` `practice` Lead a dashboard with one headline figure, one supporting chart and one table built around the product's core object.
  values: core objects: ledger, timeline, queue; show several numbers as one ruled strip, a table or a sentence; app screens carry no hero, greeting banner or reveal on load
  why: A wall of equal stat cards spreads attention across numbers nobody acts on.
  check: Count equal-sized stat cards above the first table. Four or more with no dominant figure fails.
  unless: A monitoring wall whose users watch many live figures at once.
