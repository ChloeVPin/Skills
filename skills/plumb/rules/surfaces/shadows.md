# Surfaces: Shadows
Shadows imitate one light source, quietly.

- **SUR-11** `should` `consensus` Build every shadow from at least two layers: a tight contact shadow and a wider ambient one.
  values: 0 1px 2px rgba(0,0,0,.06), 0 4px 8px rgba(0,0,0,.04), 0 12px 24px rgba(0,0,0,.03)
  why: A single shadow looks flat, while stacked layers imitate how light falls off.
  check: Count comma-separated layers in each light-theme shadow token; expect 2 or more.
- **SUR-12** `should` `practice` Give every shadow the same light direction, with positive y offsets that grow with elevation.
  values: x offset 0; y offset and blur increase per level
  why: Shadows falling in different directions imply several light sources and look broken.
  check: Parse all shadow tokens; on outer layers x is 0 and y is never negative, and a stack with blurred layers has a positive y on at least one of them.
- **SUR-13** `should` `consensus` Keep shadow layers at low alpha in a neutral near-black.
  values: alpha 0.03-0.12 per layer; e.g. rgba(17,24,39,.08); on a coloured surface tint toward its hue
  why: Heavy shadows look dated and dirty, and many faint layers read as precise.
  check: Grep shadow alphas above 0.15.
- **SUR-14** `should` `consensus` Remove coloured glow shadows and chromatic halos.
  why: A zero-offset coloured blur has no light source, so it reads as an effect and a template habit.
  check: Grep box-shadow: 0 0 with a blur above 0 and a non-neutral colour, and radial-gradient halos behind heroes or buttons.
- **SUR-15** `consider` `practice` Avoid hard offset shadows outside a deliberately neobrutalist design.
  values: box-shadow: 4px 4px 0
  why: Out of context they are a recognisable template look.
  check: Grep outer shadows with zero blur and non-zero offset.
- **SUR-16** `should` `consensus` Draw the edge of a shadowed surface as a translucent 1px ring in the same box-shadow declaration.
  values: light: 0 0 0 1px oklch(0 0 0 / .06), 0 1px 2px -1px oklch(0 0 0 / .06), 0 2px 4px oklch(0 0 0 / .04); hover alphas .08/.08/.06; three-layer floating recipe: 0 4px 42px rgba(0,0,0,.06), 0 2px 6px rgba(0,0,0,.05), 0 0 0 1px rgba(0,0,0,.06)
  why: An opaque border under a wide soft shadow sits as a separate flat layer and produces a muddy ghost card.
  check: Grep elements with both a solid border colour and a blur over 20px.
  unless: Inputs and other elements that need a real border.
- **SUR-17** `should` `consensus` In dark themes, replace depth shadows with one translucent white ring or a lighter fill.
  values: 0 0 0 1px oklch(1 0 0 / .08); hover oklch(1 0 0 / .13); or inset 0 0 0 1px var(--rule) with inset 0 1px 0 rgba(255,255,255,.04) as a top highlight
  why: Light-theme shadows are invisible or muddy on dark surfaces.
  check: Shadow tokens have separate dark values.
- **SUR-18** `should` `practice` Keep a 1px transparent border under any box-shadow ring.
  values: border: 1px solid transparent; box-shadow: var(--shadow-border)
  why: Forced-colors mode removes box-shadow, and the transparent border becomes the visible edge there.
  check: Emulate forced-colors: active and confirm every surface still has an edge.
- **SUR-19** `should` `consensus` Scale shadow size with the element: tight on chips and controls, deeper on large floating panels.
  values: small: 0 2px 3px -1px rgba(0,0,0,.1), 0 0 0 1px rgba(25,28,33,.08)
  why: Small elements need definition more than lift, and a large shadow on a tiny control smears.
  check: No control under 40px tall uses the largest shadow token.
- **SUR-20** `should` `practice` Apply the shadow to the element that owns the radius, never to a wrapper.
  why: A wrapper shadow ignores the shape's corners and shows as a square.
  check: Inspect the node carrying box-shadow; it also carries the border-radius.
- **SUR-21** `consider` `practice` Transition box-shadow by name when a surface lifts on hover.
  values: transition: box-shadow 150ms ease-out; for large cards: fade the opacity of a ::after that holds the raised shadow, e.g. box-shadow: 0 8px 24px rgba(0,0,0,.12); opacity 0 to 1 over 200ms
  why: A named property gives a smooth lift without the cost and side effects of transition: all.
  check: Grep transition: all on shadowed elements.
- **SUR-67** `should` `practice` Pad a scroll container and pull it back with an equal negative margin so child shadows are not clipped.
  values: padding: 8px; margin: -8px (match the largest shadow extent)
  why: A scroll container clips at its padding edge, which cuts off the shadows of the cards inside it.
  check: Scroll a list of shadowed cards; no shadow ends in a straight line at the container edge.
- **SUR-86** `should` `std` Never carry meaning in a box-shadow, text-shadow or gradient background alone.
  values: @media (forced-colors: active) { .button { border: 2px solid ButtonText } }; forced to none: box-shadow, text-shadow, background-image without url()
  why: Forced-colors mode sets shadows and non-image backgrounds to none, so an edge or state drawn with them vanishes.
  check: Emulate forced-colors: active in devtools and confirm every control edge, focus ring and state is still visible.
