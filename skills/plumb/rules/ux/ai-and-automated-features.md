# UX: AI and automated features
Generated output is uncertain, so people need to see it, steer it and take it back.

- **UXF-104** `should` `practice` Label AI output as AI, put Edit, Undo and Retry beside it, and confirm before any hard-to-undo automated action.
  values: match safeguards to the stakes; show the automated steps so people can refine them; let corrections change later behaviour; earn autonomy in stages, from showing all reasoning to acting alone with light confirmation; say beside generated content that it may contain errors; ask the model for factual information, such as dates or facts about people, only when it has verified, up-to-date information for the task, and keep generated content out of uses where a made-up detail could harm someone (Apple HIG Generative AI); where possible, offer guided corrections, a few suggested alternatives to pick from as speech-to-text lists alternative completions, before freeform editing (Apple HIG Machine learning)
  why: Output is non-deterministic, and one unrecoverable mistake ends trust in the feature.
  check: Generate content and run an automated action. Expect an AI label with a note that it may contain errors, three adjacent controls, and a confirmation before anything destructive.
- **UXF-105** `should` `practice` When a product remembers things about the user, show what it holds, how it shaped the result, and a forget control.
  values: state why a result was suggested as an observed fact, such as 'Because you've read nonfiction', never as a feeling or judgement, such as 'Because you love nonfiction'; no reason that implies knowing the person's emotions, preferences or beliefs (Apple HIG Machine learning, Attribution)
  why: Invisible memory feels like surveillance, and visible, editable memory builds trust.
  check: Find a memory view that lists stored items with delete per item and delete all. A personalised result links to the memory it used. Its stated reason names something the person did, not a feeling or belief.
- **UXF-106** `should` `practice` Offer starter prompts and state limits beside an open AI input, and keep the product usable without AI.
  values: curated starter prompts; when output is blocked, say why and suggest a better request; ask for personal attributes of people and never infer them; show confidence with reasoning on expand for uncertain suggestions, expressed as a factual reason such as 'Because you listen to pop music', a ranking, a category such as 'high chance' or 'low chance', or an actionable suggestion such as 'Consider waiting for a better price', never a bare '97% match'; show numbers where people expect them, as in weather, sports statistics and polling (Apple HIG Machine learning, Confidence); stream responses and show progress at once
  why: A blank prompt box and a silent refusal leave people guessing what the feature can do.
  check: Open the AI input empty and expect examples. Disable the AI service and confirm core tasks still complete. Uncertain suggestions show a reason or category, not a bare percentage.
- **UXF-125** `should` `std` When people mark content as unwanted, hide it at once, keep it out of every other part of the product, and remember the choice.
  values: act on explicit feedback immediately and persist the change (Apple HIG Machine learning, Explicit feedback); the item leaves the current view without a reload; it appears on no other surface that lists content; the choice holds after reload and in a new session
  why: Reacting at once and showing the product remembers the choice builds trust that feedback is worth giving.
  check: Mark an item as unwanted, then reload and visit every list, feed, search suggestion and recommendation surface: it appears in none.
