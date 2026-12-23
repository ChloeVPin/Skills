# Surfaces: Depth model
Decide how the product shows layers before styling any edge.

- **SUR-01** `must` `consensus` Choose one depth strategy for the product and apply it everywhere: borders only, subtle shadows, layered shadows or tonal steps.
  values: borders only for dense technical tools; subtle shadows for approachable apps; layered shadows for dimensional brand work
  why: Mixing strategies case by case makes components look like they come from different systems.
  check: List distinct box-shadow and border treatments on one screen; they follow one scheme.
- **SUR-02** `should` `consensus` Use shadows to show elevation and borders to show structure.
  values: shadow: menus, popovers, dialogs, toasts, dragged items; border: inputs, dividers, table cells, selected states
  why: Each cue then carries one meaning, so a shadow always says this floats.
  check: List every element with box-shadow and every element with a border. Floating surfaces (menus, popovers, dialogs, toasts, dragged items) carry a shadow and no visible structural border; structural elements (inputs, dividers, table cells, selected states) carry a border and no elevation shadow. A visible border together with an elevation shadow is a failure. A transparent border under a ring (SUR-18) and a focus ring do not count.
- **SUR-03** `should` `practice` Keep resting surfaces flat and reserve shadows for things that float or lift on hover.
  values: planes: default (flat), raised (at most one region per screen), overlay (menus, dialogs, toasts, tooltips), sunken (wells)
  why: A shadow on every resting card adds noise and leaves nothing to mark real overlays.
  check: Grep box-shadow on static cards and list rows.
  unless: A product whose chosen strategy is layered shadows.
- **SUR-04** `must` `consensus` Define elevation as three or four named shadow tokens and never hand-write box-shadow in a component.
  values: --shadow-1: 0 1px 2px rgba(0,0,0,.05) card; --shadow-2: 0 2px 8px rgba(0,0,0,.08) dropdown; --shadow-3: 0 8px 24px rgba(0,0,0,.12) dialog
  why: Shadow size communicates height, so it has to come from one scale.
  check: Grep component styles for box-shadow values that are not var(--shadow-*).
- **SUR-05** `should` `consensus` Place each popover, menu and dialog one elevation level above the surface that opens it.
  values: surface stack tokens: base, raised, overlay, modal, with an even contrast step between them; compute the level from the parent surface plus an offset (menus +2, dialogs +4 on an 8-step ladder); never make a raised surface darker than its canvas
  why: An overlay at its parent's level blends in and the layering is lost.
  check: Open each overlay and compare its token level to its trigger's surface.
- **SUR-06** `must` `consensus` Take every z-index from one fixed layer scale.
  values: order: navigation < inline dialogs < popovers < modals < toasts < tooltips; e.g. base 1, raised 10, dropdown 100, sticky 200, modal 400, toast 500, tooltip 600; isolation: isolate on a component root keeps its inner layers local
  why: Ad hoc values cause overlays to render under other content.
  check: Grep z-index for raw numbers; flag 999 and above.
- **SUR-07** `should` `consensus` Pick the lightest container that works: spacing first, then a tint, then a border, then a raised card.
  why: Each heavier container competes with the content, and boxes around everything only hide weak hierarchy.
  check: Remove a border or card; if the group still reads as one unit, leave it out.
  unless: The boundary defines a hit area or must survive collapsed spacing, as in dense tables.
- **SUR-08** `should` `consensus` Limit container nesting to two levels and never place a text card inside a card.
  values: max 2 levels, e.g. card > media panel
  why: Three nested boxes read as frames within frames and flatten the hierarchy.
  check: Count nested elements that each have their own background, border and radius.
- **SUR-09** `consider` `practice` Keep a card within one small tonal step of the page, and keep sidebars on the canvas colour.
  values: light: white card on #f3f3f1, or white page with 1px bordered cards; dark: #151517 on #070708; sidebar: canvas colour plus a subtle border
  why: Strong contrast between page and cards splits the screen into competing regions.
  check: Compare L of page and card backgrounds; the gap is a few percent.
- **SUR-10** `must` `consensus` Dim the page behind every modal with a scrim, and leave non-blocking panels unscrimmed.
  values: dialog::backdrop{background:rgb(0 0 0 / .4)}; retune the opacity for dark themes and busy content; black at 25 to 50%; position: fixed; inset: 0; menus, popovers and tooltips dim nothing
  why: The scrim tells users the page is paused; a parallel panel must keep the page usable.
  check: Open each dialog over the lightest and busiest page; the page clearly recedes.
- **SUR-96** `should` `std` Open blocking dialogs with showModal(), because show() gives no backdrop and no top layer.
  values: dialog.showModal() with dialog::backdrop; popovers and fullscreen elements also get ::backdrop
  why: The ::backdrop box exists only under top-layer elements, so a dialog opened with show() has nothing to dim the page.
  check: Grep .show() calls on dialog elements that are meant to block the page.
  unless: Non-blocking panels, which stay unscrimmed (SUR-10).
