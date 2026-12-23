# UX: Research and testing with real users
Methods a human team runs; an agent can plan them and prepare materials but cannot supply the results.

- **UXF-63** `consider` `research` Run usability tests with about 5 participants per user group on 5 to 8 goal-worded tasks that name no on-screen label.
  values: start from 3 to 5 research questions; each task has a realistic scenario, a success criterion and an expected time; NN/g: 5 users find about 85% of problems in a model where one user finds 31%; with several distinct groups, 3 to 4 per group; treat success, time and errors as observations, since a score such as SUS (average 68) is imprecise with few users (sample sizes: PRO-137); pilot one session first
  why: Small samples reveal most serious problems, and tasks that quote the interface give the answer away.
  check: Search the task script for any string that appears as a button or link label in the product.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results.
- **UXF-64** `consider` `research` Validate navigation labels with card sorts, tree tests and first-click tests before building the navigation.
  values: open card sort to generate, closed sort to validate, then tree test the resulting hierarchy; card sort: at least 15 participants per user group (0.90 correlation with a large sample; 30 give 0.95); first-click test: define correct targets beforehand
  why: Labels that look obvious to the team often fail with users, and a wrong first click usually means a failed task.
  check: Confirm participants are users, with no colleagues among them, and that target areas were fixed before the test ran.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results.
- **UXF-65** `consider` `practice` In interviews, ask about the last real occurrence and remove leading, hypothetical and yes/no questions.
  values: 'When did you last...?', 'What were you trying to do?', 'What happened next?'; order from broad context to specific features; mark each insight as stated or inferred
  why: People describe past events accurately and predict their own future behaviour poorly.
  check: Scan the guide for questions starting 'Would you', 'Do you' or 'How much do you like'. Rewrite each.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results.
- **UXF-66** `consider` `practice` Build personas only from observed behaviour of real users, and list what remains unknown.
  values: 2 to 4 personas; 1 primary; each with goals, frustrations, current behaviours and design implications
  why: Invented audience details look like evidence and steer decisions with none behind them.
  check: Every persona attribute traces to a research record. Unsourced attributes are deleted or marked as assumption.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results.
- **UXF-67** `consider` `practice` Take what, how often and where from behavioural data, take why from qualitative research, and trust behaviour over stated preference.
  values: illustration, not a study: 9 of 10 say they would use it weekly and measured weekly use is 4%. Split aggregates by platform, and never design for the mean of a two-peaked distribution
  why: Each method answers a different question, and people misreport their own habits.
  check: For each finding, name the method behind it and confirm that method can answer that kind of question.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results.
- **UXF-68** `consider` `practice` Use surveys to size a known need: one topic per question, labelled scale ends, under five minutes.
  values: 10 to 15 questions; 5- or 7-point scales with both ends labelled and one direction throughout; about 385 responses for +/-5% at 95% confidence; pilot with 3 to 5 people; NPS = % promoters (9-10) minus % detractors (0-6)
  why: Surveys count how many people share an attitude but cannot discover problems nobody thought to ask about.
  check: Search questions for 'and' joining two topics and for loaded adjectives. Confirm each question maps to a decision.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results.
- **UXF-69** `consider` `practice` Change one variable per A/B test, fix sample size and one primary metric beforehand, and run whole weeks without stopping early.
  values: hypothesis: 'If we [change], then [outcome] will [move] because [reason]'; 95% significance; 80% power; minimum 1 to 2 weeks in full-week multiples; add guardrail metrics
  why: Stopping at the first positive reading produces false wins.
  check: Confirm the written plan predates the launch and lists sample size, primary metric and end date.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results. Skip A/B tests with very low traffic or when the change is foundational.
- **UXF-70** `consider` `consensus` Record a baseline before shipping a change and tie each metric to a design hypothesis.
  values: 3 to 5 primary metrics mixing behavioural (completion, time on task, error rate) and attitudinal (SUS, CSAT); onboarding: activation rate, time to activation, drop-off by step, day-7 and day-30 retention SUS averages 68 across about 500 studies; compare against that, with a confidence interval.
  why: Without a before-measure, nobody can tell whether the change helped.
  check: Each metric has a definition, source, baseline value, target and owner written down before release. Read what each analytics event really fires on.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results.
- **UXF-111** `should` `std` Define usability for a named user group, goal and context, and measure effectiveness, efficiency and satisfaction for it.
  values: ISO 9241-11:2018: the extent to which specified users can achieve specified goals with effectiveness, efficiency and satisfaction in a specified context of use. Measures: completion rate, time on task, a satisfaction score.
  why: ISO 9241-11 defines usability only relative to specified users, goals and context, so a product has no single usability.
  check: Each usability claim names the user group, the task and the setting it was measured in.
- **UXF-114** `consider` `research` Score SUS as published, on ten items from 0 to 100, and read 68 as average, never as 68 percent.
  values: odd items: response minus 1; even items: 5 minus response; sum x 2.5. Mean 68; above 80.3 is the top 10%; below 51 is the bottom 15%. Report a confidence interval, since small samples give imprecise means.
  why: A raw SUS score is no percentage: 68 sits at the 50th percentile of about 500 studies.
  check: Recompute one respondent by hand; the report gives the mean, n and an interval.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results.
- **UXF-115** `consider` `research` Use five-user tests to find problems, and never report percentages or benchmarks from them.
  values: Model: found = N(1 - (1 - L)^n) with L = 31% on average, so 5 users find about 85% and 15 find nearly all. Three rounds of 5 beat one round of 15. NN/g recommends 40 participants for most quantitative studies; eyetracking heatmaps: 39.
  why: Five users expose most problems in Nielsen's model, but statistics need far more participants.
  check: Reports from small tests list problems and who met them, with no 'x% of users'.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results.
- **UXF-122** `consider` `research` Write each user need as 'I need to ... so that ...', from research, describing the problem and no solution.
  values: GOV.UK Service Manual: 'I need/want/expect to [do what], so that [why]'; sounds like a real user; based on research; treat opinions that do not come from users as assumptions to test.
  why: A need that names a solution closes off better designs, and one with no evidence is an assumption.
  check: Read each user need: it is written as 'I need (or want, or expect) to do what, so that why', comes from research rather than opinion, and names no solution. Opinions without user evidence are marked as assumptions to test. An agent proposes these to the team; it does not run them or invent results.
  unless: Needs real users, so an agent cannot run it alone. Propose it to the team and do not invent results.
