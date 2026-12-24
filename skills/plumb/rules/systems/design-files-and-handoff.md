# Design systems: Design files and handoff
A design file is evidence for the code contract, so both sides name things the same way and reuse what exists.

- **SYS-92** `should` `practice` Before writing markup from a design, search the project for a mapped component, asset or token and reuse it.
  values: a design node mapped to a code component uses that component unless it cannot express the design; identify library components by key or id and treat names as hints
  why: Rebuilding an element that already exists creates a duplicate that drifts from the original.
  check: For each element in the design, record the existing component used or the search that found none.
- **SYS-93** `should` `practice` In the design file, bind every fill, stroke, radius, padding and gap to a variable and every text layer to a style.
  values: scope each variable to what it colours (fill, text or stroke), never all scopes; keep a foundations frame whose samples are bound to the tokens; under 50 tokens one collection with light and dark modes, 50 to 200 split primitives from semantic collections
  why: An unbound value cannot follow a token change and reaches code as a raw number.
  check: Inspect a sample of layers for raw hex fills and detached text styles. Expect none.
- **SYS-94** `should` `practice` Name variants as Property=Value pairs, and match each design property to its code prop where one exists.
  values: Size=Medium, Style=Primary, State=Default; icons through an instance-swap property, never a variant per icon; split a variant matrix above about 30; resolve a swappable nested instance from its component property, not from its layer name
  why: Matching names let a design-to-code mapping translate properties directly, with no guessing.
  check: Compare the component's design properties with its code props. Each design property maps to a prop or is recorded as having none.
- **SYS-95** `should` `practice` Design a component's code API from what an engineer needs, and treat the design file's property names as evidence only.
  values: drop transient states such as hover and pressed from props; expose persistent states as booleans or an enum; promote a nested child setting that changes the parent; check variable modes such as density that do not appear as variants; record each mapping from design name to prop
  why: Design-tool properties encode drawing convenience, such as one State axis, that makes a poor code interface.
  check: The spec holds a table of design property, code prop and the reason for any difference.
- **SYS-96** `should` `practice` In a component spec, label each dimension with its token name and draw slots with sizing words, never sample copy.
  values: a table of code, variable and value; derived values as formulas with the result: r-inner = r-outer - border - gap = 11; slots: 'TITLE, flex', 'ACTION, hug', 'CONTENT, fill'; mark anything absent from the source as TBD
  why: A bare number hides which token produced it, and real copy implies a width the component does not have.
  check: Search the spec for dimensions with no variable name and for values the source does not contain.
- **SYS-97** `should` `practice` When swapping in a library component, choose the variant that matches the original's role and appearance, never the default.
  values: classify each section first: already connected, exact swap, compose from primitives, or blocked; say so when the match is ambiguous; carry over position and size when the parent has no auto layout
  why: A default variant dropped over a secondary or destructive action changes the screen's hierarchy.
  check: Compare before and after screenshots of each swapped element for fill, weight and size.
- **SYS-98** `should` `practice` Audit drift from the system by structure: rebuilt primitives, repeated siblings, raw values beside tokenised peers, and custom global navigation.
  values: usual targets: buttons, cards, alerts, chips, avatars, tab bars, nav bars, list rows; each finding states its structural evidence and its cost for theming or maintenance; omit findings below 0.7 confidence; flag navigation drift first
  why: Structural drift spreads through copies, while a taste note fixes one screen.
  check: Each finding names the node or file, the system component it should be, and the evidence.
- **SYS-123** `should` `std` Set each design variable's code syntax to the token name the code uses.
  values: Figma: one name per platform (Web, Android, iOS) in the variable's Code syntax field; aliases link only to variables of the same type; types: color, number, string, boolean, timing, easing
  why: Dev Mode shows the code syntax in snippets, so engineers copy the real token and not a design-tool name.
  check: In Dev Mode inspect a bound layer; the snippet shows the same token name as the codebase.
