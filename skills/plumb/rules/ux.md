# UX

UX governs what each screen is for, how people move between screens, and how a team finds out whether it works. The canon favours one clear task per screen, familiar structure, honest states, and evidence over opinion.

Principles:
- Every screen has one job and one primary action, and visual weight follows importance.
- Working memory holds about four things, so the product does the remembering, formatting and defaulting.
- Users always know where they are, what just happened and how to get out.
- Familiar patterns win for frequent and risky actions, and novelty must be earned with evidence.
- A review by an agent finds likely problems, and only real users confirm them.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/ux/hierarchy-and-focus.md` | Hierarchy and focus: Decide what each screen is for, then make that the most visible thing on it. | 11 | 3 |
| `rules/ux/choices-defaults-and-cognitive-limits.md` | Choices, defaults and cognitive limits: Working memory is small, so reduce what users must weigh, recall and format. | 16 | 2 |
| `rules/ux/navigation-and-information-architecture.md` | Navigation and information architecture: Structure follows what users do, and navigation always shows where they are. | 23 | 7 |
| `rules/ux/flows-feedback-and-recovery.md` | Flows, feedback and recovery: Every action gets an answer, every state has an exit and every flow has an end. | 23 | 6 |
| `rules/ux/onboarding-and-empty-states.md` | Onboarding and empty states: First use should reach real value fast and teach in context. | 10 | 3 |
| `rules/ux/consent-permissions-and-notifications.md` | Consent, permissions and notifications: Consequential choices stay honest, symmetric and reversible, and every interruption is earned. | 10 | 6 |
| `rules/ux/ai-and-automated-features.md` | AI and automated features: Generated output is uncertain, so people need to see it, steer it and take it back. | 3 | 0 |
| `rules/ux/landing-and-pricing-pages.md` | Landing and pricing pages: Pages that sell follow the same focus rules, with a few fixed structures. | 7 | 1 |
| `rules/ux/reviewing-a-design-without-users.md` | Reviewing a design without users: Checks an agent can run alone on a rendered screen before any person tests it. | 7 | 0 |
| `rules/ux/research-and-testing-with-real-users.md` | Research and testing with real users: Methods a human team runs; an agent can plan them and prepare materials but cannot supply the results. | 12 | 0 |

Quick tells:
- More than one filled primary button in a single view
- A list or table that renders blank when it has zero items
- A failed request that shows the same screen as 'no data'
- Desktop layout with primary navigation hidden behind a hamburger icon
- No aria-current or active style on the current navigation link
- Filters or tabs that reset on reload because the URL never changes
- The same action labelled differently in nav, hero and footer
- An onboarding tour with no Skip control
- An empty-state message that flashes before the first fetch resolves
- The text undefined, NaN or Invalid Date in the rendered page
