# Surfaces: Images and media
Every image renders, is framed on purpose and keeps a clean edge.

- **SUR-58** `should` `consensus` Give photos and screenshots a 1px inset outline in pure black or white at 10% alpha.
  values: outline: 1px solid rgb(0 0 0 / .1); outline-offset: -1px; dark theme: rgb(255 255 255 / .1); or outline: 1px solid light-dark(rgb(0 0 0 / .1), rgb(255 255 255 / .1))
  why: It defines the edge on any background without changing layout, and tinted outlines look like dirt.
  check: Inspect img elements for the outline and negative offset.
  unless: Transparent artwork such as logos and illustrations.
- **SUR-59** `must` `consensus` Ship no image with an empty, placeholder or unverified src.
  values: use supplied assets as delivered, stored in the project; no temporary asset URLs; record source and licence for found images
  why: A failed image shows as a broken box.
  check: Request every image URL and expect 200; grep src="" and placeholder hosts.
- **SUR-60** `should` `practice` Give every media element an aspect ratio, object-fit, a text alternative and a load-failure fallback.
  values: aspect-ratio or width and height attributes; object-fit: contain where the whole picture must be seen, cover where cropped edges are acceptable; avatars fall back to initials on error; initials on a colour hashed from the record id
  why: Unspecified media causes layout shift, distortion and inaccessible content.
  check: Block image requests and reload; layout holds and fallbacks appear. Feed each slot a 4000x200 image, a 200x4000 image, a 3 second delay and a 404.
- **SUR-61** `should` `practice` Check each crop at the widest and narrowest placement and keep the subject inside a safe area.
  values: object-position, or a separate source per breakpoint via picture
  why: One crop rarely preserves the subject across aspect ratios.
  check: View each image at 390px and 1440px.
- **SUR-62** `consider` `opinion` Give images in one row the same aspect ratio.
  values: 4:5, 4:3, 3:2, 16:10 or 1:1
  why: Mixed ratios in a row look accidental.
  check: Compare the computed aspect ratio of sibling images.
- **SUR-63** `should` `practice` Show the real product, place or work, and prefer one decisive image to several generic ones.
  why: Category stock photos and mood images prove nothing about the subject.
  check: Each image depicts the actual subject named in the nearby copy.
- **SUR-64** `should` `practice` Check logos and transparent assets on white, black and a busy image at final size.
  why: Fringes, uneven padding and dark-on-dark marks only show against varied backgrounds.
  check: Render each asset on all three backgrounds and in dark theme.
- **SUR-65** `consider` `practice` Keep a tint over an image under about 0.9 alpha.
  values: overlay alpha < 0.9
  why: A near-opaque wash hides the image while still costing its bytes.
  check: Grep background layers that stack an rgba above 0.9 over a url().
- **SUR-66** `consider` `practice` Use an SVG favicon that adapts to the colour scheme.
  values: <style> with @media (prefers-color-scheme: dark) inside the SVG; Safari reads SVG favicons from version 26; keep a PNG or ICO fallback for older Safari
  why: A single-colour favicon disappears against one of the browser themes.
  check: View the tab in light and dark browser themes.
- **SUR-81** `should` `practice` Never apply invert or brightness filters to raster images for dark mode.
  values: Choose images that hold on dark, or seat a light image in a raised well
  why: Inverting a photo or screenshot produces false colours and unreadable interface captures.
  check: Grep for filter: invert and filter: brightness on img and picture elements.
- **SUR-82** `should` `practice` Never hand-draw a browser bar or operating-system window around a mock; use a real screenshot.
  values: Real capture in a figure, or the fragment with no chrome; at most one device frame per page, with real content inside
  why: Fake traffic lights and URL pills mark the content as a mock-up and add chrome with no information.
  check: Grep for three small coloured circles in a row and for a rounded URL bar built in markup.
- **SUR-83** `should` `practice` Ship a 180x180 opaque PNG touch icon and manifest icons at 192 and 512px plus a maskable one.
  values: <link rel="apple-touch-icon" href="/apple-touch-icon.png"> at 180x180, square and unrounded; manifest: 192 and 512 PNG with purpose "any", one with purpose "maskable"; maskable artwork inside a centred circle with a radius of 40% of the icon width; separate files for "any" and "maskable"
  why: iOS ignores SVG touch icons and rounds the square itself; Android crops maskable icons to its own shape.
  check: Fetch the manifest and touch icon; confirm sizes, opaque background and both purpose values.
- **SUR-93** `should` `std` Keep the artwork of a maskable app icon inside a centred circle with a radius of 40% of its width.
  values: Opaque background to the edge; safe zone: circle of radius 0.4 x width; purpose "maskable" on its own file, never "any maskable"
  why: Android crops maskable icons to its own shapes, and anything in the outer tenth can be cut off.
  check: Preview the icon under circle, squircle and rounded-square masks.
- **SUR-95** `should` `std` Set color-scheme: light dark on the root before using light-dark() in any colour.
  values: :root { color-scheme: light dark }; light-dark() is Baseline since May 2024
  why: light-dark() picks its second value only when the element has a dark colour scheme, so without it the dark edge never shows.
  check: Grep light-dark( and confirm a color-scheme declaration applies to the same elements.
- **SUR-98** `must` `std` Give decorative images an empty alt, and never alt text such as "image" or "spacer".
  values: alt="" (WCAG technique H67) or a CSS background (C9); placeholder alt text is failure F39; WCAG 2.2 SC 1.1.1 (A)
  why: An empty alt tells assistive technology to skip the image, while filler text is read out as noise.
  check: List img elements whose alt is missing or equals image, photo, picture, spacer or the file name.
  unless: Images that carry information, which need a real description (SUR-60).
- **SUR-111** `should` `std` Show video at its own aspect ratio: never stretch it, and never export it with letterbox or pillarbox bars inside the frame.
  values: Let the player add any bars. object-fit: contain where the whole frame must be seen; cover only where cropped edges are acceptable, such as a background loop. Apple's system player fits standard video (4:3, 16:9 and anything up to 2:1) and ultrawide video (above 2.40:1) with bars as needed, and fills wide video (2:1 through 2.40:1) with some edge cropping.
  why: Bars baked into the file make the picture smaller in full-screen and fit modes and break edge-to-edge views such as Picture in Picture.
  check: Open a frame of each video file and confirm there are no black bars in the pixels; confirm no video box is styled with object-fit: fill at a ratio other than the file's own.
