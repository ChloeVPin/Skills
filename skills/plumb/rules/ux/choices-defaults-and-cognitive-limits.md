# UX: Choices, defaults and cognitive limits
Working memory is small, so reduce what users must weigh, recall and format.

- **UXF-11** `should` `research` Keep the options compared at one decision point few, highlight a recommended one, and group or disclose the rest.
  values: No fixed count. Hick-Hyman: RT = a + b x log2(n + 1), a logarithmic rise measured on simple, practised choices. Cowan 2001 puts working memory at about 4 chunks; that limits what users must remember, never what a menu may show.
  why: Decision time rises with the number and complexity of choices, while visible options are recognised and need no memorising.
  check: Count sibling choices in each ungrouped radio set, card row, menu level and pricing table.
  unless: Familiar ordered sets such as months, countries or an alphabetical list are scanned, so the limit does not apply.
- **UXF-12** `should` `research` Show common options first and place advanced ones behind a labelled disclosure that expands in place.
  values: <details><summary>Advanced</summary>...</details> NN/g: keep to 2 disclosure levels, put everything frequently needed on the first, and label the control so users know what is behind it. Apple HIG: no more than one disclosure button per view, the control that expands the view with more options, as in the macOS Save sheet, placed next to what it reveals; disclosure triangles, each with a descriptive label such as 'Advanced Options', show and hide sections of a list or view.
  why: Most users need a few options, and inline expansion keeps them in context.
  check: Confirm no primary action and no frequently used option sits inside a collapsed element, tab or modal. Count controls that expand the whole view with more options: at most one per view.
  unless: Never hide primary actions, critical decisions or options that expert users reach for often.
- **UXF-13** `should` `consensus` Split any flat list of ten or more items into labelled groups of three to five.
  values: 10+ items: group; 3 to 5 items per group; describe a 12-step process as 3 to 5 named phases
  why: Named groups let users skip whole chunks, which a long flat list never allows.
  check: Count direct children of each nav, menu and settings list. 10 or more without group headings fails.
  unless: Lists users scan by a known order, such as alphabetical or chronological.
- **UXF-14** `should` `consensus` Ship a working default for every setting, pre-fill known values and remember the user's last choice.
  why: Each blank field or undecided preference hands the product's work to the user.
  check: Open each form in a fresh session and a returning session. Count empty fields the system could have filled.
  unless: Do not pre-select or persist destructive, sensitive or consent choices. Keep every remembered value visible and editable before it takes effect. Decide whether a remembered value belongs to the task, session, project, device or account, and show a remembered destination before an action where a stale one would matter.
- **UXF-15** `should` `research` Let the system absorb formatting work: accept several input formats, derive dependent fields and ask only what the user alone knows.
  values: accept '+1 (555) 010-9999' and '5550109999'; derive city from postcode; suggest the correction in the error text; never ask again for information already given WCAG 3.3.7 (A): information already entered in a process is auto-filled or offered for selection.
  why: Unavoidable complexity must go somewhere, and software handles parsing more cheaply than people do.
  check: Paste differently formatted phone numbers, dates and card numbers into each field. All valid values must be accepted.
- **UXF-16** `must` `research` Use standard patterns for frequent and high-stakes interactions, and keep novelty to rare, low-stakes moments.
  values: logo top-left links home; magnifier means search; X closes; cart leads to checkout; labelled links in navigation
  why: Users arrive with habits from other products, and each broken habit costs errors where they matter most.
  check: List each custom control on sign-in, checkout, navigation and forms, and state why the standard one fails.
  unless: Depart when the convention fails the use case, a stronger domain convention exists, or testing shows the new pattern performs better.
- **UXF-17** `should` `research` Make elements that do the same job look and behave the same on every screen.
  why: Sameness lets users predict a control from one encounter with it.
  check: Collect every instance of one action (delete, save, filter) across screens and compare label, style, position and result.
- **UXF-18** `should` `research` Make the one important or destructive action look different from its neighbours.
  values: danger colour for destructive actions; filled style for the primary action
  why: An item that differs from its group is the one people notice and remember.
  check: In each button group, confirm at most one item differs in colour or fill, and that it is the intended one.
- **UXF-19** `consider` `research` Place the most important items first or last in a menu or list, never in the middle.
  values: avoid positions 3 to 5 of a 7-item menu for critical items; home first; account, settings and logout last
  why: People recall the start and end of a sequence best.
  check: Read each nav and button set in DOM order. The primary destination and primary action must be first or last.
  unless: If a key item must sit mid-list, give it a distinct visual treatment.
- **UXF-20** `should` `research` Give experts a faster path such as shortcuts and bulk actions, and keep the ordinary route visible.
  values: keyboard shortcuts for common actions; multi-select with a bulk action bar in tables; Esc closes overlays
  why: Repeated work rewards accelerators, but newcomers must still be able to find the plain path.
  check: Confirm every shortcut and bulk action also has a visible, clickable equivalent.
- **UXF-21** `must` `research` Keep everything a decision needs on the screen where it is made; never make users carry values between screens.
  why: Recognition is easier than recall, and memory across a page change is unreliable.
  check: For each step in a flow, list the inputs to its decision and confirm each is visible on that step.
- **UXF-72** `should` `practice` Pick controls by selection model: switch for instant on/off, checkboxes for multi-select, radios for two to five options, a select beyond.
  values: radios 2 to 5; select or picker for 6 or more; searchable list for very large sets; a Custom entry for rare values; long option lists in a predictable order such as alphabetical; time pickers in 15-minute steps where exact minutes do not matter; a switch sits only in a list or settings row, whose content names what it controls; outside a list, such as a toolbar filter, use a toggle button whose background changes when on (Apple HIG, iOS and iPadOS; we apply it to the web as well), exposed with aria-pressed (A11-15); on macOS, keep switches, checkboxes and radios out of toolbars and status bars (Apple HIG)
  why: Each control signals a different selection model, and its visual weight should match the number of options.
  check: Find radio groups with more than 5 inputs and switches that need a Save button. Both fail. A switch outside a list or settings row, such as in a toolbar, also fails.
- **UXF-73** `should` `practice` Put task-specific options on the screen they affect, and keep only general, rarely changed options in settings.
  values: on the screen: sort order, filters, view toggles; detect appearance mode and connected devices; never duplicate system-wide settings such as text size or reduced motion; offer as few settings as possible, since too many make the product less approachable and each one harder to find; add one only when no single default serves the people who need it (Apple HIG Settings)
  why: Opening settings suspends the task, and every setting is a decision pushed onto the user.
  check: For each settings item, name the screens it affects. An item that affects exactly one screen moves there. Name who needs a value other than the default; an item nobody needs to change is removed.
- **UXF-113** `should` `research` Make frequent targets large, place them near where the pointer or thumb already is, and space them apart.
  values: Fitts 1954. Applies to pointing; it says nothing about how many controls to show. Put the confirm action next to the field or row it acts on.
  why: Fitts's law: the time to reach a target grows with its distance and shrinks with its size.
  check: Measure the distance from each input to the action that follows it, and the size of the primary target.
- **UXF-120** `consider` `research` When redesigning a familiar interface, let users keep the old version for a limited time.
  values: Jakob's law: people spend most of their time on other sites and expect yours to work the same way. Offer a dated opt-out and a short guide to what moved.
  why: Users bring expectations from the product they know, and a forced switch breaks them all at once.
  check: Check the migration plan for a dated opt-out to the old interface and a short guide to what moved. Verify the opt-out is offered at launch, its end date is stated, and after that date the old version is retired.
- **UXF-121** `should` `research` Chunk codes and numbers that users must read or retype, and never cap menus at seven for memory reasons.
  values: Miller 1956: about 7 items in immediate memory span. Cowan 2001: about 4 chunks. NN/g: short-term memory fades in about 20 s; limiting menus to 7 is a misconception. Laws of UX warns against using the number to justify design limits.
  why: Miller's seven and Cowan's four describe recall, while a visible menu is read and needs no recall.
  check: Find codes, card numbers and phone numbers longer than 4 characters shown without grouping.
