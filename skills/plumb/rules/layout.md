# Layout

Layout governs where things sit: spacing, grouping, alignment, grids, overflow, stability and adaptation across widths and languages. The canon treats space as information and requires every value to come from a scale and every layout to hold with real content.

Principles:
- Distance states relationship: closer means related, further means separate.
- Every spacing value comes from one scale and every edge aligns with another edge.
- Size comes from content plus constraints, so layouts survive long text, missing data and translation.
- Nothing moves unless the user moved it.
- Each width gets its own composition, chosen by available space.

Sections. Open only the ones the task touches.

| File | Covers | Rules | Must |
|---|---|---|---|
| `rules/layout/spacing-scale-and-rhythm.md` | Spacing scale and rhythm: Spacing is the first grouping tool, so every value comes from one scale and every gap states a relationship. | 16 | 6 |
| `rules/layout/alignment-and-grid.md` | Alignment and grid: Shared edges make a page look deliberate; a single wrapper and grid produce those edges. | 18 | 4 |
| `rules/layout/hierarchy-and-composition.md` | Hierarchy and composition: A layout succeeds when the eye lands on the main thing first and can find the rest in order. | 13 | 2 |
| `rules/layout/overflow-and-resilient-sizing.md` | Overflow and resilient sizing: Real content is longer, shorter and stranger than the mock-up, so sizes come from content and constraints. | 21 | 9 |
| `rules/layout/layout-stability.md` | Layout stability: Nothing on the page should move unless the user moved it. | 11 | 4 |
| `rules/layout/responsive-adaptation.md` | Responsive adaptation: Each width gets its own composition, built from the narrowest upward and driven by available space. | 28 | 9 |
| `rules/layout/direction-and-translation.md` | Direction and translation: A layout must survive right-to-left scripts and longer words without per-locale patches. | 5 | 1 |

Quick tells:
- The same gap or section padding on every element (grep one repeated value such as py-24 or gap: 24px).
- Off-scale spacing values: 13px, 17px, 22px, or arbitrary utility values such as p-[13px].
- Horizontal page scroll at 375px, or overflow-x: hidden on body.
- 100vh or 100vw in styles; fixed bars with no env(safe-area-inset-*).
- Fixed width or height in px on buttons, tabs and other text containers.
- Cards inside cards, or a border around every group.
- Images and embeds with no width, height or aspect-ratio.
- margin-left, padding-right and text-align: left where logical properties belong.
- More than one element with position: sticky; top: 0 in the same scroller.
- max-width: 767px paired with min-width: 768px; transform: translate(-50%, -50%) used to centre a dialog.
