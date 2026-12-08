# Process: Tells of generated UI
The visible patterns that mark a page as machine-made, each with its fix.

- **PRO-18** `should` `consensus` Flag a pattern as a tell only when applied by reflex and carrying no information, state, action, hierarchy or brand meaning.
  values: Reflex signs: pasteable into an unrelated product unchanged, repeats a familiar generated pattern, conflicts with the local system, competes with content. When unsure whether it is a tell or a decision, treat it as a decision. Pair each banned pattern with five fields: default, why, detect, exceptions, repair.
  why: Banning whole techniques flattens deliberate work; the fault is the unmotivated use.
  check: For each flagged element, state the job it claims to do. No job means a tell.
  unless: The brief or the project's design system asks for it.
- **PRO-19** `should` `consensus` Remove purple-to-blue and violet-to-pink gradients, gradient text and tinted glow backgrounds; use the product's neutrals plus one accent.
  values: Tell: gradient ground on a white page, background-clip: text headlines, gradient-tinted cards, radial spotlights behind the hero. One unaudited gallery survey (filipwojda) reports gradient fills on 22% of top-scored sites against 52% of weak ones; gradient text 2% against 13%.
  why: These gradients are the most recognised signature of generated pages and carry no product meaning.
  check: grep "linear-gradient|radial-gradient|bg-gradient|background-clip: *text|from-(purple|violet|indigo|fuchsia)". Each hit needs a stated job.
  unless: The brief pins it.
- **PRO-20** `should` `consensus` Replace grids of identical icon, heading and blurb cards with structure that follows the content, and never nest cards.
  values: Fix: one lead item at larger span, then a list, table or comparison for the rest. Flatten card-in-card to spacing or a single rule.
  why: Equal tiles claim every item matters equally, which hides the one that does.
  check: Three or more siblings with the same child structure (icon, heading, paragraph) forming the page's main layout; any card element inside a card.
  unless: The items are true peers the user scans as a set, such as a product catalogue.
- **PRO-21** `should` `consensus` Stop wrapping every block in a rounded, shadowed box; vary radius and elevation by hierarchy or drop the box.
  values: Tell: one border-radius plus a soft grey shadow near rgba(0,0,0,.1) on every container, padding: 24px everywhere, borders doing the work of space.
  why: One container treatment on everything removes the difference between levels of importance.
  check: Count distinct box-shadow, border-radius and padding values on the page. One of each across all containers is the tell.
- **PRO-22** `should` `consensus` Delete eyebrow labels and 01/02/03 markers unless they carry real metadata or a real sequence.
  values: Tell: small uppercase letter-spaced text directly above h1 to h3 that restates the heading; numbered section labels on items with no order. Count check: small uppercase tracked labels above headings <= ceil(sectionCount / 3), hero included. Also remove version or beta badges in a hero and "01 / 4" counters on tiles.
  why: Tracked capitals above every heading and numbers on unordered items add texture without information.
  check: grep "uppercase|text-transform: *uppercase" near headings; grep "0[1-9]" in labels. Confirm each is a date, category, status, step or timeline entry.
  unless: The label encodes metadata, or the numbers mark actual steps.
- **PRO-23** `should` `consensus` Drop the hero-metric template: giant number, tiny label, row of supporting stats, gradient accent.
  why: The template appears on generated pages regardless of whether the product has a number worth leading with.
  check: A first viewport whose largest element is a number above a label under 14px, followed by a three or four stat row.
  unless: The brief supplies sourced figures and the number is the page's main claim.
- **PRO-24** `must` `consensus` Never ship invented numbers, testimonials, customer logos, awards, product screenshots or a made-up logo mark.
  values: Tell: uptime and user counts with no source, quotes from unnamed people, a fake dashboard in browser chrome, a letter in a coloured square as the logo. Use the real mark or a plain text wordmark. Never build a product preview from styled divs: use a real screenshot, a real component, or nothing. If a logo cannot be sourced, stop and ask. With no photographs, say so and supply a shot list.
  why: Fabricated proof is deceptive and the first thing a client must hunt down and remove.
  check: Trace every figure, quote, logo and screenshot to the brief or a source. List untraceable ones in the report as stand-ins to replace.
  unless: Clearly labelled sample data inside a preview route.
- **PRO-25** `should` `opinion` Do not accent one headline word with italic, a second colour or a gradient as a default move.
  why: The single highlighted word is a stock flourish that appears whatever the sentence says.
  check: An em, i or span with a different colour or font-style inside an h1 or h2.
  unless: The emphasis changes the meaning of the sentence.
- **PRO-26** `should` `consensus` Remove fade-and-rise entrances on every section and hover lifts on every card; keep one deliberate reveal.
  values: Tell: the same opacity 0 to 1 plus translateY entrance on each section, scroll-reveal classes on everything, translateY(-4px) on every card hover. These do not count as a motion concept.
  why: Uniform entrance motion delays reading and signals a template; it expresses nothing about this product.
  check: Count elements sharing one entrance animation or reveal class. More than one section is the tell.
- **PRO-27** `should` `consensus` Choose the typeface from the subject and treat the usual generated-page fonts as defaults that need a reason.
  values: Overused: Inter, Roboto, Geist, Space Grotesk, Plus Jakarta Sans, Fraunces.
  why: The same handful of faces on every generated page makes them indistinguishable before a word is read.
  check: grep font-family and font imports for the list; each hit needs a reason tied to the subject or the existing system.
  unless: The project already uses the font, or the brief names it.
- **PRO-28** `should` `opinion` Mark AI features with a plain label naming the action; drop sparkle, wand and star icons and purple as the AI colour.
  why: The sparkle says a model is involved and nothing about what the feature does.
  check: grep icon imports for sparkle, sparkles, wand, magic, stars next to AI features.
- **PRO-29** `should` `consensus` Strip template chrome: middle-dot meta strings, arrows appended to every link, monospace micro-labels, tinted near-black as the only dark.
  values: "A · B · C" meta lines; "Learn more →"; labels shaped as WORD, spaced dash, fragment; #0B0B0B or #111 standing in for black; monospace for small data labels; decorative grid backgrounds. Allow at most one middle dot per metadata line.
  why: These details appear on any subject, so they mark the page as a template.
  check: grep "→|&rarr;| · " in markup; inspect font-family on labels under 12px.
  unless: The content needs the device, such as monospace for code.
- **PRO-30** `should` `consensus` Treat the four stock looks of generated interfaces as defaults that need a reason from the brief.
  values: (1) Cream ground near #F4F1EA, high-contrast serif display, terracotta accent near #D97757. (2) Near-black ground, one acid-green, vermilion or neon accent, glowing edges. (3) Broadsheet: hairline rules, border-radius 0, italic serif display, tracked mono labels. (4) Flat saturated colour, black boxes, hard offset shadows, heavy condensed display type.
  why: Generated pages cluster on a few complete looks, so arriving at one unprompted is a default.
  check: Compare the direction note with the four clusters. A match needs a line in the brief that asks for it.
  unless: The brief pins the look.
- **PRO-31** `should` `consensus` Reject stock page skeletons however they are skinned: split hero with badge row, centred headline over three cards, alternating text-image rows.
  values: Also: centred everything, dark centred hero, giant rounded section containers. Name the layout the category would obviously suggest and compare it with a second, materially different structure before coding.
  why: A new palette on the same skeleton still reads as the same generated page.
  check: Describe the page as boxes only. If the description matches one of these skeletons, restructure from the content.
  unless: The material earns the structure.
- **PRO-32** `should` `consensus` Fill empty areas with authored content, never with glow, glass, gradient blobs, emoji, badge rows or generic icon tiles.
  values: Read a request to make it bolder as strengthening what the page already owns: display type, proportion, density, the signature motif.
  why: Decoration standing in for content shows that nobody decided what the area is for.
  check: Each badge or pill encodes a state, count or category that changes with data. Each decorative layer has a stated job.
- **PRO-33** `should` `consensus` Give each screen one focal point, then blur the render and confirm it still stands out.
  values: Squint test: filter: blur(6px) on the page, or a 200px-wide thumbnail. Text-mask test: with words blurred, grouping and emphasis still read. Thumbnail: 480px wide for 3 seconds on desktop, 180px for a phone shot. The blurred page should reduce to two or three masses of clearly different size. Delete the hero picture mentally; if the screen says the same thing, the picture is too weak.
  why: Flat hierarchy, where every block weighs the same, is the highest-ranked compositional tell.
  check: In the blurred render, the primary element and the section breaks remain visible and nothing else competes.
- **PRO-34** `must` `std` Replace hard-coded colours, div click handlers and transition: all with tokens, native elements and named properties.
  values: Also flag: linear timing on interactive motion, list keys that remount, outline removed with no replacement, images without dimensions, inputs without labels, icon buttons without an accessible name, zoom disabled. WCAG 2.2 backs the access items: a click-only div fails 2.1.1 (A, F54), a removed focus outline fails 2.4.7 (AA, F78), disabled zoom blocks the 200% resize WCAG requires. Tokens and transition: all are practice.
  why: These code defaults break theming, keyboard access and animation performance.
  check: grep "#[0-9a-fA-F]{3,8}|rgb\(" in components; grep "<div[^>]*onClick"; grep "transition: *all|transition-all"; grep "user-scalable=no|outline: *none".
- **PRO-35** `should` `opinion` Restyle stock library components in the page's own vocabulary once a direction is committed.
  why: One default-styled control inside an authored page exposes the template under it.
  check: Compare computed radius, font, border and focus style of every control with the direction note.
  unless: The project's design system defines the control (see PRO-09).
- **PRO-36** `must` `consensus` Keep process narration and direction notes out of everything delivered to the browser.
  values: Covers visible copy, HTML comments, hidden DOM, data attributes, serialized props and metadata.
  why: Rationale left in markup leaks working notes to users and to anyone viewing source.
  check: grep the built output for "THESIS", "design note", "we chose" and for comments that explain design rationale.
- **PRO-37** `should` `consensus` Clean up generated-looking work by subtraction: fix composition in the render first, then line-level tells, and add nothing new.
  values: Composition order: no focal point, flat hierarchy, monotone layout, timid colour, borders doing the work of space. Removal test: name the element, state its job, delete it if meaning, state, action and hierarchy survive. When removal would lose something, make the smallest correction with existing tokens. Four tests per element: can it go without losing meaning, would a user need telling it exists, does it feel inevitable, is its weight proportional to its importance. Leave a surface that already serves its brief unchanged.
  why: Laying a new style over the old one swaps one set of tells for another.
  check: The cleanup diff adds no new section, effect, colour, font, asset or dependency.
  unless: A removal exposes a real gap; rebuild only that part.
- **PRO-38** `should` `consensus` Stop removing when the product loses character; grey text on white with one sans and thin rules is also a template.
  values: Keep deliberate contrast, asymmetry, density, humour and expressive motion that has a reason. Check: the page stays recognisable with its most conspicuous effect removed.
  why: Overcorrecting slop produces a sterile page that is just as interchangeable.
  check: After cleanup, the signature element from PRO-07 is still present and the main task takes no more steps.
- **PRO-39** `should` `opinion` Review generated code and CSS as a draft, and defend every remaining default before shipping.
  values: Six lenses: semantics, tokens, layout hierarchy, motion, states (empty, error, disabled, reduced motion), fit with neighbouring surfaces.
  why: A preview that looks right can still hide missing states, wrong semantics and values no one chose.
  check: For each lens, the review names one piece of evidence inspected.
- **PRO-98** `should` `opinion` When removing a default, derive its replacement from the subject and references; never swap in another named font, colour or component.
  values: Lists of tells date quickly. Replace with a procedure, never a name. Allow a normally banned device only when a studied reference uses it, you have written what it becomes for this subject, and it carries information; record the exception.
  why: A list of banned defaults with stock substitutes creates the next recognisable template.
  check: Each replacement in the plan cites a fact about the subject or a named reference.
- **PRO-99** `should` `opinion` Remove decorative data: coordinates, version strings, clocks, status dots, crosshairs and rotated labels that report nothing real.
  values: Tell: build or version strings in a marketing footer, weather or locale strips, a coloured dot beside a label with no state behind it, grid hairlines and crosshair marks, vertical rotated text, a chart with no data.
  why: Fake telemetry imitates precision and teaches users that the interface's small text carries no information.
  check: For each small label or indicator, name its data source; delete those with none.
  unless: The value is live and useful to the visitor.
- **PRO-100** `consider` `opinion` Scroll the page one viewport at a time and confirm each screen holds one large element and a composition unlike its neighbour.
  values: At 1440x900. Summarise each screenful's composition in one word; flag the same word twice in a row or three times overall.
  why: Pages built section by section repeat one layout and leave screens with nothing to look at.
  check: Screenshot each viewport step and list the one-word compositions.
- **PRO-101** `consider` `opinion` When generating many pages over time, log each page's structure and make a new one differ from the last three.
  values: Fingerprint six axes: heading placement, body composition, divider language, button voice, image treatment, reveal pattern. Share at most 3 of 6 with any of the last three builds. Design the page first, then name the shape; never start from a catalogue.
  why: An agent with no memory of earlier builds converges on one skeleton across every project.
  check: The build log holds a fingerprint per page and the newest differs on 3 or more axes.
  unless: Pages of one product, which share a system (see PRO-09).
- **PRO-102** `should` `std` On native platforms, flag reinvented navigation bars, custom back gestures, web-shaped buttons and hover-dependent actions as signs of a ported website.
  values: Test: would a fluent user of this OS trust the screen. Replace web navigation with the platform model, HTML-style controls with system controls, px type with Dynamic Type or sp. A Material-styled codebase on iPhone still honours safe areas, Reduce Motion and edge-swipe back. Custom UI must keep focus rings, keyboard navigation, selection, drag and drop and undo.
  why: Users trust an app that behaves like their OS, and custom replacements drop system behaviour such as edge-swipe back and Dynamic Type.
  check: Each custom control names the system control it replaces and why.
  unless: Scope: Apple platforms per the HIG; apply the Android equivalents from Material guidance.
