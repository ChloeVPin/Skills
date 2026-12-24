# Surfaces: Radius
Corners form one family and nest concentrically.

- **SUR-30** `must` `consensus` Set a nested shape's outer radius to its inner radius plus the gap between them.
  values: outer = inner + padding + border width; e.g. inner 12 + padding 8 = outer 20; border-radius: calc(var(--inner-radius) + var(--padding)); written from the outside in: border-radius: max(var(--card-radius) - 8px, 2px)
  why: Equal radii on parent and child pinch the inner corner and make the gap uneven.
  check: For each nested pair, compute outer - inner; it equals padding plus border width.
  unless: Gaps over about 24px or uneven padding (SUR-31), and inner radii held at their floor.
- **SUR-31** `consider` `consensus` Skip concentric maths when the gap exceeds about 24px or padding is deliberately uneven, and floor inner radii at 2px.
  values: gap > 24px: independent radii; inner radius >= 2px
  why: Layers far apart read as separate surfaces, and tiny computed radii look sharp by accident.
  check: For each nested radii pair, compute inner = outer minus the gap. Flag any computed inner radius below 2px, and any gap above 24px that still uses concentric maths instead of independent radii.
- **SUR-32** `must` `consensus` Define a radius scale mapped to component types.
  values: sharp 4/6/8 or soft 8/12/16 for controls / cards and menus / dialogs; 9999px for avatars and pills
  why: Radius chosen per component drifts, and a mapped scale keeps families consistent.
  check: Collect distinct border-radius values; all belong to the scale.
- **SUR-33** `should` `consensus` Keep one radius family per view, and never give a child a rounder corner than its container.
  why: Mixed sharp and round corners on neighbours look accidental.
  check: On each screen, a nested element's radius is at most that of the card, floating panel or floating dialog it sits in.
  unless: Fully round avatars and pills.
- **SUR-34** `should` `consensus` Use pill shapes only for compact statuses, tags, filters and small actions.
  values: menus and popups stay at the rounded step even in a pill-shaped theme
  why: Pills imply status or interactivity, so wrapping plain metadata in them misleads.
  check: List every 9999px radius; each is a tag, badge, filter, avatar, small button, progress bar or a control part such as a switch track.
- **SUR-35** `consider` `practice` Pick the radius family to fit the product's tone.
  values: sharp: fintech and developer tools; soft: default; round: consumer apps
  why: Sharp corners read precise and technical, and round ones read friendly.
  check: Confirm the project records one radius family (sharp, soft or round) matched to its tone, and that every radius token derives from it. Flag one-off radii outside the family.
