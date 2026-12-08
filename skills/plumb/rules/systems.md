# Design systems

This topic governs tokens, theming, shared components and the documents that tell people and agents how to use them. The canon treats the system as a contract: named by role, defined once, enforced by checks and readable from inside the repository.

Principles:
- Components read decisions, never raw values.
- There is one of everything: one token source, one component per intent, one word per concept.
- A rule a machine can check belongs in a check.
- An agent uses only what it can find, load and paste from the repository.
- When the system has no answer, the gap is reported and decided, never improvised around.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/systems/token-structure.md` | Token structure: Tokens are the contract between design and code, so their layers, names and source must be unambiguous. | 36 | 14 |
| `rules/systems/theming.md` | Theming: A theme is a remapping of semantic tokens, applied before paint and checked in every mode. | 11 | 3 |
| `rules/systems/components.md` | Components: Components carry the system's decisions, so there is one of each, with a small typed surface. | 26 | 3 |
| `rules/systems/changing-the-system.md` | Changing the system: A shared component has many consumers, so each change states its type, proves it and leaves a path forward. | 10 | 1 |
| `rules/systems/design-files-and-handoff.md` | Design files and handoff: A design file is evidence for the code contract, so both sides name things the same way and reuse what exists. | 8 | 0 |
| `rules/systems/enforcement.md` | Enforcement: A rule a machine checks holds every time; a sentence holds only when someone reads it. | 4 | 1 |
| `rules/systems/documentation-that-agents-can-read.md` | Documentation that agents can read: An agent builds from what it can load and paste, so the system's answers live in the repository in a fixed place and form. | 24 | 4 |
| `rules/systems/page-metadata-and-installability.md` | Page metadata and installability: Metadata and install assets are defined once, agree with each other, and reach crawlers and devices that carry no session. | 5 | 3 |

Quick tells:
- Hex, rgb() or palette classes such as text-gray-600 inside component files.
- Arbitrary values (w-[312px], mt-[6px]) with no reason comment.
- Two or more components for one job, or one component imported from several paths.
- className overrides that set colour, radius or padding at call sites.
- Utility class names built with template strings.
- Several near-identical cubic-bezier curves or z-index values like 9999.
- Dark theme tokens missing for some roles, or a flash of the wrong theme on load.
- Agent rules containing 'appropriate', 'if needed' or 'use your judgment'.
- data-*="false" attributes in rendered HTML.
- Token names ending in -light or -dark.
