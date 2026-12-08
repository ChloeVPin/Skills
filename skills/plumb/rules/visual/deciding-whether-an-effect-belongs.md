# Visual effects, imagery and 3D: Deciding whether an effect belongs
Start by asking what the effect does for the reader, then cut whatever has no answer.

- **VIS-01** `should` `consensus` Give every gradient, glow, blur, texture and glass layer a stated job, and delete any that has none.
  values: Valid jobs: separate a surface from its ground, show state, direct the eye to the subject, encode a continuous data scale.
  why: Decoration with no meaning makes a working tool look like a marketing template and costs paint time.
  check: grep for linear-gradient, backdrop-filter, blur(, box-shadow with colour, background-clip: text. Name the job of each hit or remove it. Toggle each effect off in turn; keep it only if depth, focus or meaning gets worse without it.
  unless: The brief or design system specifies the effect by name.
- **VIS-02** `should` `opinion` Reserve shaders, WebGL scenes, particles and looping backgrounds for technical subjects; give places, services and ordinary products photographs, flat colour and type.
  values: Technical subjects: software, AI, developer tools, gaming, fintech, hardware. Others: 12 to 20 real photographs, flat grounds.
  why: A particle field on a guesthouse or law firm page reads as a template in the wrong costume.
  check: If the page has a <canvas>, autoplay <video> or scroll library, confirm the business falls in the technical list.
  unless: The client's own brand already uses the effect in its real materials.
- **VIS-03** `should` `consensus` Express a visual concept through one dominant move, and keep every other region still at normal reading size.
  values: At most two textured or moving grounds per page, never adjacent, one loud at most. Do not repeat the hero effect in the cards and again in the closing section. Effect-filled type: two or three words of one headline, held still.
  why: A second element competing at the same scale makes the page busy and weakens the first.
  check: Screenshot each viewport and count animated or high-saturation regions; more than one per viewport fails.
- **VIS-04** `should` `consensus` When you adopt a named style, apply its type, palette, spacing, depth and motion together, and remove cues from other styles.
  values: Brutalist: mono or system type, visible borders, square corners, hard cuts. Swiss: grotesque, flat colour blocks, rules, no shadows. Japanese minimal: line-height 1.8 to 2.0, fades 400 to 600ms, margins 2 to 3x. Scandinavian: radius 8 to 12px, charcoal text, soft low-opacity shadows. Editorial: display serif, hero 72 to 120px, 3 to 5 columns. Neubrutalist: border 3px solid, box-shadow 4px 4px 0 with no blur, press translates by the shadow offset. Industrial brutalist: one substrate per project (paper #F4F4F0 with ink #111, or #0A0A0A with #EAEAEA) and one accent red. Terminal: one mono family at 12/14/16px, radius 0.
  why: A style reads through its whole system, so one contradicting cue makes it look accidental.
  check: List the style's rules for type, colour, depth and motion; grep the CSS for the opposite (box-shadow blur in Swiss, easing in brutalist, #000 text in Scandinavian).
- **VIS-05** `must` `std` Build a visual concept from the page's working parts: real links, live text and a real button, never a painted poster.
  values: Keep generated background images free of lettering and set all copy in HTML over them. Draw technical overlays on an image in HTML and CSS, about one target box and three labels, using only supplied values.
  why: A viewport rendered as a picture cannot be read by assistive technology, translated, selected or clicked.
  check: Disable images and canvas: navigation, headline, body copy and primary action must still be present and focusable.
  unless: Logotypes, and text inside a picture with significant other visual content such as a screenshot or diagram; WCAG 1.4.5 (AA) exempts both.
- **VIS-06** `should` `practice` Write a spec for each effect before building it: trigger, duration, meaning, spawn cap, cleanup rule and reduced-motion equivalent.
  values: Fields: trigger, owner, duration, meaning, silhouette at viewing distance, colour hierarchy, spawn cap, cleanup, reduced-motion equivalent.
  why: An effect without a cap and cleanup rule leaks memory, and one without a meaning is noise.
  check: Each effect module has a comment or config naming all fields; search for a dispose or cleanup path and a prefers-reduced-motion branch.
- **VIS-07** `should` `practice` Never use emblems tied to militarism, supremacy or hate movements as ornament; pick neutral geometric forms.
  why: These symbols carry harm whatever the decorative intent.
  check: Review radiating-ray, eagle, rune and cross motifs against known flags and insignia before shipping.
- **VIS-61** `must` `std` Never let any content flash more than three times in one second.
  values: A general flash is a pair of opposing luminance changes of 10% or more where the darker state is below 0.80; saturated red flashes count separately. Exempt only when the flashing area stays under 25% of any 10 degree visual field; that field is about 341 x 256 CSS px
  why: WCAG 2.3.1 (Level A) sets this limit because faster flashing can trigger seizures.
  check: Step through strobes, glitch effects and fast cuts frame by frame and count opposing luminance changes per second.
