# UX: Reviewing a design without users
Checks an agent can run alone on a rendered screen before any person tests it.

- **UXF-57** `should` `practice` Score the interface against Nielsen's ten heuristics from 0 to 4 each, marking inapplicable ones n/a.
  values: status visibility, real-world match, user control, consistency, error prevention, recognition over recall, flexibility, minimalism, error recovery, help. Bands out of 40: 36-40 excellent, 28-35 good, 20-27 acceptable, 12-19 poor, 0-11 critical. Renormalise when some are n/a, for example 24/32 Nielsen's own 0 to 4 scale rates the severity of single problems; scoring each heuristic and the bands out of 40 are a house convention. NN/g asks for 3 to 5 independent evaluators.
  why: A fixed checklist catches common failures that an unstructured review misses.
  check: Produce a table of ten rows with score and evidence. Most real interfaces land between 20 and 32.
  unless: A heuristic review finds likely problems. It does not replace testing with users.
- **UXF-58** `should` `practice` Walk the primary task as two or three archetypes and list the exact elements that fail each.
  values: first-timer: first action obvious in 5 s, all icons labelled; power user: core task under 60 s, shortcuts; mobile: primary action in the bottom half, 44x44pt targets; plus stress tester and assistive-technology user
  why: One reviewer's view misses the failures that other kinds of user meet first.
  check: For each archetype, record pass or fail per criterion with the selector of the failing element.
  unless: These archetypes are review lenses. Do not present them as research findings about real users.
- **UXF-59** `should` `consensus` Stress each screen with 0, 1 and 1,000 items, very long text, emoji, right-to-left text, mid-flow refresh, Back and two tabs.
  values: 0 / 1 / 1,000 items; 200-character strings; RTL; pasted spreadsheet cells; batch actions with mixed eligibility and partial success; exactly one page and one item past a page; duplicate names and duplicate ids; an unknown enum value; negative numbers and values over 100%; date-only values near midnight in another time zone
  why: Edge inputs are routine in production and expose states the happy path hides.
  check: Run the list and screenshot each case. No overflow, overlap, lost state or blank screen.
- **UXF-60** `should` `practice` Follow one task from start to finish across screens before polishing any single component.
  values: check terminology, action priority, focus movement and state meanings stay the same; test first use, repeat use, changed context and interrupted return
  why: Problems gather where screens and components meet, and those joins are invisible in isolation.
  check: Record the task as a sequence of screenshots and compare labels and primary action placement between consecutive screens.
- **UXF-61** `should` `practice` Report each issue as observed condition, user consequence, smallest fix and verification, ordered by task completion and accessibility first.
  values: priority: 1 task completion, accessibility, dependable feedback; 2 comprehension and recovery; 3 visual refinement
  why: A fixed format keeps reviews actionable and stops polish from outranking blockers.
  check: Each finding has four parts, and no visual refinement is listed above an open task blocker.
- **UXF-62** `should` `practice` Judge simplicity by task effort and outcomes, never by click or element counts.
  values: outcome measures: error rate, time on task, abandonment, support volume
  why: Three clear clicks beat one confusing one, and removed complexity often moves to support or the user's memory.
  check: After each simplification, state where the removed complexity went: automated, deferred to a later step, or left to the user.
- **UXF-116** `consider` `research` Have three to five evaluators run a heuristic review independently, then merge and rank their findings.
  values: NN/g: 3 to 5 evaluators; about 1 to 2 hours each; first use the product, then walk the task again and note violations; consolidate by grouping similar issues.
  why: Each evaluator misses problems the others find, and working alone stops them steering one another.
  check: Confirm the review records three to five evaluators working independently, each about 1 to 2 hours, using the product first then walking the task again to note violations. Findings are grouped by similarity, merged and ranked. The report notes that this cannot replace research with users.
  unless: A heuristic review cannot replace research with users.
