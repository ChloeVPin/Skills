# Design systems: Components
Components carry the system's decisions, so there is one of each, with a small typed surface.

- **SYS-25** `must` `consensus` Pick controls in this order: native element, proven headless primitive, hand-built last.
  values: <button>, <a>, <input>, <select>, <dialog>; a headless library for combobox, menu, tabs, date picker, drawer; prefer what is installed
  why: Native elements and primitives bring focus, keyboard and ARIA behaviour that hand-built versions usually miss.
  check: rg -n '<div[^>]*onClick|role="button"' and review each hit.
- **SYS-26** `should` `practice` Import the repository's wrapper component, never the underlying library component.
  values: Restricted-import lint rule on the library path, scoped to feature code
  why: The wrapper holds the system's styling and API decisions, which a direct import skips.
  check: Grep feature code for imports from the underlying library; expect none outside the wrapper directory.
- **SYS-27** `must` `consensus` Keep one canonical component per intent at one import path.
  values: 0 unresolved duplicate groups; 95% or more of imports on the canonical path; 10% or less raw-element bypass
  why: Agents and people copy the code beside them, so two buttons imported three ways multiply.
  check: Count components by name and by import path; list duplicates and their consumers.
- **SYS-28** `should` `consensus` Expose visual options as typed variants, and accept only placement classes from call sites.
  values: variant: 'default' | 'outline' | 'ghost'; call sites may pass margin, width and flex classes, never colour, radius, type or padding; merge order: base, variant, then the call site className last
  why: If the only route to a pill button is a class override, every author invents a different pill.
  check: Grep call sites for className values containing colour, radius or padding utilities; target 10% or less.
- **SYS-29** `should` `consensus` Turn a visual override into a named variant once three call sites repeat it with the same intent.
  values: 3 or more call sites, same intent
  why: A repeated override is an undeclared variant, and extracting earlier creates abstractions nobody needed.
  check: Group call-site overrides by class set and count; any group of three or more becomes a variant proposal.
  unless: Lookalikes with different jobs, which stay separate however often they occur.
- **SYS-30** `should` `consensus` Model modes as named variants or separate components, never as stacked boolean props.
  values: kind="summary"; <ThreadComposer /> and <EditComposer /> built from shared parts; merge a boolean plus a type prop into one enum whose off value is none
  why: Each boolean doubles the state space and permits combinations that make no sense.
  check: Flag components with three or more boolean props that change appearance or mode.
- **SYS-31** `should` `practice` Add a variant when a shared component does not fit; leave its default unchanged.
  values: Order of preference: reuse, compose, add a variant, change the contract, add a new pattern
  why: A changed default reaches every bare usage, while a new variant reaches only the places that opt in.
  check: Diff the component's default styles; a change there needs the consumer evidence in SYS-40.
- **SYS-32** `should` `consensus` Style state from the real state: native pseudo-classes first, then the primitive's own data attributes.
  values: :disabled, :checked, :invalid, :open, :focus-visible; else [data-state="open"], [data-checked] from the primitive
  why: A selector bound to the true state cannot drift from behaviour, which a mirrored boolean or class can.
  check: Grep for local state that mirrors a primitive's open or checked state, and for data attributes that restate a native state.
- **SYS-33** `should` `practice` Check that every wrapper and polymorphic component renders a semantic element and forwards ref and props.
  why: Polymorphism can produce a div without notice, and a dropped ref breaks composition in ways screenshots never show.
  check: Inspect the rendered DOM for the expected tag and run a keyboard test on each wrapped primitive.
- **SYS-34** `should` `consensus` Offer a closed set of button variants, each tied to one use.
  values: Start with primary, secondary, ghost and destructive; add link or outline only for a named need
  why: A fixed vocabulary keeps action rank consistent, and each extra variant adds upkeep and choice.
  check: List button variants in use; each must map to a documented purpose.
- **SYS-35** `should` `practice` Specify every state of a component: default, hover, focus, active, disabled, loading and error.
  values: A table of properties against states; behaviour for keyboard, touch, overflow and failure; parts marked required or optional
  why: States left out of the specification get invented differently by each implementer.
  check: Open the component's examples and confirm each state has one; missing rows fail.
  unless: States that cannot occur for that component.
- **SYS-36** `should` `practice` Make a component's defaults correct for the common case, with no required configuration.
  why: Most consumers never change the defaults, so the defaults are the product.
  check: Render the component with no props beyond content; it must look and behave as specified.
- **SYS-37** `should` `practice` On task surfaces, keep layout, navigation and controls standard, and limit style to type, palette, density and one signature.
  values: Standard buttons, tabs, inputs, selects, tables and navigation; no restyled scrollbars or novelty controls
  why: People using a tool should know where everything is before they notice the styling.
  check: Check each control on a working screen maps to a system component.
  unless: Marketing and editorial pages, which have more freedom.
- **SYS-38** `should` `practice` Render development tools and overlays in development builds only.
  values: process.env.NODE_ENV === 'development' && <DevTool />
  why: Debug interface must never reach users by accident.
  check: Build for production and search the bundle for the tool's name.
- **SYS-82** `consider` `opinion` Expose boolean state as attribute presence and enumerated state as a string value.
  values: data-active={isActive || undefined}; data-state="idle|loading|error"; data-side; data-orientation
  why: data-active="false" still matches [data-active], so styles fire for the off state.
  check: Grep rendered HTML for data-*="false". Expect none.
- **SYS-83** `consider` `opinion` Give every stateful primitive value, defaultValue and onValueChange so it works controlled or uncontrolled.
  why: A primitive that owns its state cannot be driven by a form or URL, and one that owns none needs wiring on every use.
  check: Render each primitive once with only defaultValue and once with value plus a handler. Both behave correctly.
- **SYS-84** `should` `std` Make each custom form control submit with its form through a hidden native input or a form-associated custom element.
  values: an input of type hidden carries name and value but is never validated, so for required fields use a visually hidden native control or setValidity(); or static formAssociated = true with attachInternals(), setFormValue() and setValidity() (Baseline since March 2023)
  why: Without either one the value is missing from form submission and native validation.
  check: Submit a form that contains the control and inspect FormData for the control's name.
- **SYS-85** `should` `practice` Prefix boolean props by meaning: is for state, has for a fixed capability, show for a visibility toggle.
  values: isDisabled, isLoading; hasDivider; showBadge; enums and slots are nouns: validationState, trailingContent; Button takes label, never buttonLabel; variant for visual style, type reserved for the HTML type
  why: A consistent prefix tells the reader what kind of thing a prop controls before they open the docs.
  check: List boolean props across components. Each starts with is, has or show.
  unless: A codebase with an established convention, such as bare disabled and loading, keeps it.
- **SYS-86** `should` `practice` When several props can fill one slot, document which wins as an ordered chain.
  values: trailingContent: isLoading, then showClear when focused and non-empty, then trailingLabel, then none; isDisabled suppresses the slot and its announcement
  why: Without a stated order, each implementation resolves the clash differently.
  check: Set the competing props together in a test and assert the documented winner renders.
- **SYS-87** `should` `practice` Collapse flags that move together into one discriminated status, and end every switch over it with a never check.
  values: type Status = {kind:'idle'}|{kind:'loading'}|{kind:'error',error}|{kind:'done',data}; const _exhaustive: never = status; one writer per status; cross every state with every event and fill each cell with the next state or 'ignored'
  why: Three booleans allow eight combinations when only four make sense, and the other four are bugs.
  check: Grep for sibling isLoading, isError and isSuccess state. Count the combinations they allow against the valid ones.
- **SYS-88** `should` `practice` Store the source value and derive everything else during render; store ids, never copies of objects.
  values: selectedId plus a lookup in place of selectedItem; interpolate scale and opacity from one state value such as pressed
  why: A stored copy goes stale the moment its source changes.
  check: Grep for effects that only set state from props or other state. Each becomes a derived value.
- **SYS-89** `should` `practice` Wrap each independent region in its own error boundary.
  why: One failing widget should blank its own panel and leave the rest of the screen working.
  check: Throw while rendering one region in a test build. Only that region shows a fallback.
- **SYS-90** `should` `practice` Choose the lightest state home that works: local, lifted, context, URL, server cache, then a global store.
  values: lifted for 2 to 3 siblings; context for values read often and written rarely; URL for anything shareable; a server-cache library for remote data; split a component past about 200 lines; stop passing props through more than 3 levels
  why: State placed higher than needed re-renders more of the tree and couples components that share nothing.
  check: For each global store key, name two unrelated consumers. A key with one consumer moves down.
- **SYS-91** `should` `practice` Fix a defect that affects every instance inside the shared component, then list call sites that carry local workarounds.
  values: ask once before removing the local workarounds; scale the evidence as in SYS-40
  why: A fix at one call site leaves every other instance broken and adds an override to maintain.
  check: After the fix, grep call sites for overrides that targeted the defect and list them in the change description.
- **SYS-109** `consider` `opinion` Merge classes in the order base, variant, then the consumer's className last.
  values: cn(base, variants({ size, variant }), className)
  why: tailwind-merge keeps the last conflicting class, so this order lets a call site place the component without fighting its variants. Without it, stylesheet order decides.
  check: Grep component files for the merge call and confirm className is merged last.
  unless: Placement classes only, as SYS-28 requires.
- **SYS-122** `should` `research` Review each component inside a full page with real, representative content, as well as in isolation.
  values: Levels: atoms, molecules, organisms, templates, pages; the model is a way of seeing parts and whole together, with no fixed build order
  why: Atomic design treats pages as the test of the system: real content shows where a component breaks.
  check: Each component has at least one page-level example using production-like content lengths.
