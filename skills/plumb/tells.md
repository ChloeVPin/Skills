# Quick tells

Visible or searchable signs of careless work, by topic. Use for a first pass, then confirm each hit against the full rule before reporting it.

## Typography (`rules/typography.md`)
- Five or more near-identical font sizes on one screen (14, 15, 16, 17, 18px)
- line-height set in px, or 1.5 on a 72px headline
- Paragraphs running the full width of a wide screen with no max-width
- A tracked uppercase eyebrow above every section heading
- background-clip: text gradients on headings or metrics
- Gray body text under 14px, or any text under 12px
- Three periods and straight quotes in UI strings
- Numbers that jitter when they update (no tabular-nums)
- A single italic or second-color word inside a headline
- letter-spacing or line-height written in percent, or a literal \u2019 on the page

## Color (`rules/color.md`)
- Purple-to-blue gradient or neon cyan on near-black
- More than one filled accent button in a view
- Grey (chroma 0) text on a coloured panel
- White label on a 500-step or yellow fill
- color: #000 or #fff for body text; #000 as the dark page background
- Raw hex values or opacity-modified text tokens inside components
- Tokens defined under both prefers-color-scheme and .dark
- Status shown by a coloured dot with no icon or label
- Gradient headline whose pale end fails contrast against the ground
- Framework default palette values such as indigo-500 or slate-900 used as brand tokens

## Layout (`rules/layout.md`)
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

## Surfaces (`rules/surfaces.md`)
- Parent and child with the same border-radius and a small gap
- Opaque 1px border plus a wide soft shadow on every card
- Coloured glow: box-shadow: 0 0 Npx with a saturated colour
- border-left: 4px solid accent on a rounded card
- Emoji or Unicode arrows used as icons; two icon libraries imported
- Cards inside cards; every section boxed
- z-index: 9999 and hand-written box-shadow values
- Broken or placeholder image src; photos with no edge on a matching background
- filter: invert() on images in the dark theme; hand-drawn browser chrome with three coloured dots

## Motion (`rules/motion.md`)
- transition: all, or Tailwind transition-all, anywhere in the codebase
- scale(0) or scale below 0.9 as an entrance start state
- ease-in or linear on a menu, modal or button; overshoot curves such as cubic-bezier(0.68,-0.55,0.27,1.55)
- UI durations above 300ms on dropdowns, tooltips or buttons; identical enter and exit durations
- Fade-up on every section (whileInView, data-aos, reveal classes) or content at opacity 0 until script runs
- Popovers scaling from transform-origin: center instead of their trigger
- Infinite pulse, shimmer, glow or marquee on elements that are not loading or live
- No prefers-reduced-motion handling, or a blanket transition: none that also removes feedback
- max-height transitions for accordions; entrances that replay on every re-render or route change
- ScrollTrigger with both scrub and toggleActions, markers: true, or tweens never reverted on unmount

## Interaction (`rules/interaction.md`)
- :hover rules outside @media (hover: hover), so styles stick after a tap
- outline: none with no :focus-visible replacement
- Inputs with a placeholder and no label, or font-size under 16px on mobile
- Submit button disabled until the form is valid, or a paste handler calling preventDefault
- "Are you sure?" dialogs on reversible actions, or a destructive button as the Enter default
- Spinners that flash for a few frames, or a layout jump when content replaces a skeleton
- Icon buttons with a hit area under 24px, or row actions that appear only on hover
- pointerdown drag handlers with no pointercancel cleanup and no touch-action
- Save, delete or send wired to pointerdown or mousedown, or a form button with no type attribute
- body { position: fixed } scroll locks, z-index: 9999 portals, or "No results" flashing before data loads

## Accessibility (`rules/accessibility.md`)
- div or span with a click handler, or role="button" on a non-button
- outline: none with no :focus-visible replacement
- Icon-only button with no aria-label or hidden text
- Input with a placeholder and no label
- user-scalable=no or maximum-scale=1 in the viewport meta tag
- Animations with no prefers-reduced-motion branch, or a global 0.01ms override
- Light grey text below 4.5:1, or status shown by colour only
- tabindex above 0, or headings that skip a level
- aria-label that includes the role or the state, such as "Close button" or "Dark mode, on"
- Fixed height on a text container, or an overflow region no key can scroll

## Performance (`rules/performance.md`)
- transition: all, or transition-all in class lists
- width, height, top, left or margin inside transition or @keyframes
- img without width and height, or loading="lazy" on the hero image
- A state setter inside pointermove, scroll or requestAnimationFrame
- will-change on many elements, or will-change: all
- A spinner that flashes for a few frames, or one centred in an empty page
- Animated GIFs, and script tags in head with no defer or async
- Content that jumps when fonts, images or banners arrive on a throttled load
- A hero that is a CSS background image, or that starts at opacity 0
- A requestAnimationFrame loop with no exit, or a window scroll listener driving animation

## Writing (`rules/writing.md`)
- Buttons reading Submit, OK, Yes, Learn more or Click here
- 'Something went wrong' or 'Invalid input' with no next step
- 'Are you sure?' dialogs with Yes and No
- 'successfully', 'Oops' or exclamation marks in system messages
- Two words for one object (project / workspace)
- Hype words: seamless, robust, powerful, unlock, supercharge, elevate
- Residue: '[Company Name]', lorem ipsum, '**', href="#"
- Concatenated strings: '1 members', 'NaN', '0 seconds ago'
- Announcing frames: 'It's worth noting', 'Here's the thing', 'The result?', 'not X, it's Y'
- Every bullet opening with a bold lead-in, or three short fragments in a row

## UX (`rules/ux.md`)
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

## Design systems (`rules/systems.md`)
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

## Visual effects, imagery and 3D (`rules/visual.md`)
- Gradient text, glow borders or stacked backdrop-filter with no stated purpose.
- A <canvas> that keeps animating offscreen or ignores prefers-reduced-motion.
- Hero scene or 'photo' assembled from SVG circles and rectangles.
- Headline or button text baked into an image or drawn only in canvas.
- Phone or browser mockup with wrong bar heights, a shrunken notification or content under the status area.
- Invented dashboard screenshot filled with made-up names and numbers.
- Images on one page lit from different directions or mixing flat and glossy 3D styles.
- setInterval particle emitters, constant-factor lerps and hard-coded effect coordinates.
- Chart with rotated tick labels, dual y-axes or zeros drawn where data is missing.
- Hard rectangular edge where a shader glow meets the canvas boundary.

## Process (`rules/process.md`)
- grep finds linear-gradient or background-clip: text with purple, violet or indigo stops
- Three or more sibling cards with identical icon, heading, blurb structure form the main layout
- Uppercase letter-spaced eyebrow above each heading, or 01/02/03 on items with no order
- One border-radius, one soft shadow and padding: 24px on every container
- The same fade-and-rise entrance class on every section
- Stats, testimonials or logos that trace to no source
- A review with no file:line or selector, no severity and no not-checked list
- "Build passes" or "no issues found" offered as proof with no capture and no stated scope
- A product preview built from styled divs, or version strings, clocks and status dots that report nothing
- A verdict that says "close enough", "mostly there" or "pass with notes"
