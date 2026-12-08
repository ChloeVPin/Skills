# UX: AI and automated features
Generated output is uncertain, so people need to see it, steer it and take it back.

- **UXF-104** `should` `practice` Label AI output as AI, put Edit, Undo and Retry beside it, and confirm before any hard-to-undo automated action.
  values: match safeguards to the stakes; show the automated steps so people can refine them; let corrections change later behaviour; earn autonomy in stages, from showing all reasoning to acting alone with light confirmation
  why: Output is non-deterministic, and one unrecoverable mistake ends trust in the feature.
  check: Generate content and run an automated action. Expect an AI label, three adjacent controls, and a confirmation before anything destructive.
- **UXF-105** `should` `practice` When a product remembers things about the user, show what it holds, how it shaped the result, and a forget control.
  why: Invisible memory feels like surveillance, and visible, editable memory builds trust.
  check: Find a memory view that lists stored items with delete per item and delete all. A personalised result links to the memory it used.
- **UXF-106** `should` `practice` Offer starter prompts and state limits beside an open AI input, and keep the product usable without AI.
  values: curated starter prompts; when output is blocked, say why and suggest a better request; ask for personal attributes of people and never infer them; show confidence with reasoning on expand for uncertain suggestions; stream responses and show progress at once
  why: A blank prompt box and a silent refusal leave people guessing what the feature can do.
  check: Open the AI input empty and expect examples. Disable the AI service and confirm core tasks still complete.
