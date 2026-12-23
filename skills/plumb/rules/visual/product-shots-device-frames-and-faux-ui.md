# Visual effects, imagery and 3D: Product shots, device frames and faux UI
Depict the real product, simplified to the story, inside chrome with true proportions.

- **VIS-32** `must` `consensus` Show dashboards, code windows and device mockups only when they depict real product behaviour consistent with the current UI.
  values: Show product UI in a card as live HTML at true size, cropped by the panel edge: 13px text, 12px meta, nothing under 11px. Each fragment shows what the product works on, such as a diff for code review or an invoice for invoicing.
  why: An invented screen is fake proof, and viewers judge the product by it.
  check: Match every depicted screen to an existing route or feature; labels, layout and data types agree with the shipped UI.
- **VIS-33** `should` `practice` In a product illustration keep 3 to 7 real strings on the story, and draw the rest as varied-width placeholder bars.
  values: Real: title, the item acted on, what is typed, the result. Bar widths vary row to row (60, 45, 70, 52). List: 2 or 3 real rows and at most as many placeholder rows. Keep domain content such as avatars, album art and thumbnails.
  why: Real text everywhere competes with the story, and too little makes a wireframe.
  check: Count text nodes in the illustration: 3 to 7. No placeholder bar sits at the focal point or beside a real value as its label.
- **VIS-34** `should` `opinion` Put the darkest ink, strongest colour and largest number on the subject of the scene, and recede everything else.
  values: One large number per scene; inactive windows at about 40% opacity with weaker shadow; hero control stays at real-screen proportion. Launch imagery: saturation 0.6 to 0.8 with at most two signal hues; review at full size and at about 600px wide. A product render fills 80 to 100% of its frame on the long side or crops off the edge.
  why: Weight on filler pulls the eye away from the story.
  check: Blur the screenshot by about 8px: the remaining dark or saturated blob must be the subject.
- **VIS-35** `should` `practice` Never draw device frames, status bars, window chrome or message bubbles from memory; copy geometry from a kit or real screenshot.
  values: macOS window chrome 38px tall (64px only with a real icon-and-label toolbar); iOS banner width = screen width minus 18pt each side; nothing under the Dynamic Island; one home indicator; clock and notifications at true size. Logical points: iPhone Pro 402x874, Pro Max 440x956, iPad Pro 11in 834x1210, MacBook Pro 14in 1512x982, Studio Display 2560x1440. Build the device as separate vector layers (case, bezel, glass, camera, screen), clip the screen to its outline, scale uniformly and fit media with object-fit, never stretch. Label any frame not compared against a front-view reference as approximate.
  why: Remembered proportions are wrong in ways viewers notice at once.
  check: Overlay the mockup on a real screenshot at the same scale and compare bar heights, corner radii and control positions.
- **VIS-36** `should` `practice` Draw browser or app chrome only when it is part of the story; show product names only where the real product does.
  why: A browser bar, logo and sidebar around every crop explain nothing and take space from the subject.
  check: Remove the frame: if the scene still explains the feature, leave it off.
- **VIS-37** `consider` `practice` Build an in-page product demo on a fixed-size stage scaled by one CSS factor, in 3 to 5 steps.
  values: Stage 1200x750; --k: calc(containerWidth / 1200); transform: scale(var(--k)); steps of 4 to 8s each; view = f(t); capture video frame by frame at 2x. A recorded clip shows one claim in 4 to 10s, silent and loopable: open on about 500ms of stillness, leave 400 to 700ms after each action, settle 180ms on hover before a click, type at about 70ms per character, end on a hold matching the first frame. Viewport 1280x800, padding 48px, output 3840px wide. Clicks (Meng To's html-demo contract): the pointer lands on its target 0.3 to 0.6s before the click, the press holds about 0.16s, and what the click causes starts 0.05 to 0.15s after the press begins, never before it (MOT-43); the 180ms hover settle stays the minimum lead.
  why: A fixed stage keeps every position exact at any width and makes frames repeatable for capture.
  check: Resize the container: internal layout never reflows, only scales; calling the view with the same t twice gives the same pixels.
  unless: The demo is the live product embedded and interactive.
- **VIS-38** `should` `consensus` Add an annotation line only to resolve one ambiguous relationship, as a fine line with two clear ends.
  values: 1px line (1.5px at hero scale), straight or one bend, stops 4 to 6px short of the object, ends in a 4px dot; never crosses another surface; shared segments drawn once; one meaning per line style (solid request, dashed acknowledgement). Every line ends on a face, another line or a terminal dot. Arrows mean movement or direction only. A card-sized node diagram holds at most 8 spokes and 12 nodes with labels of one to three words; beyond that use a list.
  why: Thick or tangled leaders compete with the thing they explain.
  check: Each leader's endpoints come from measured element edges (VIS-24); no line passes through a card or runs along a border.
- **VIS-60** `consider` `opinion` In a product film join shots with hard cuts while the camera is moving, and change scale or angle at every cut.
  values: Zoom changes by at least 1.5x, or roll by 15 degrees, per cut. One idea per shot; alternate close and wide. Ease in over the first quarter of a shot, then hold speed to the last frame. No flash, dip or overshoot; dissolve 0.3s only on request. Scroll on camera at 150 to 350 CSS px/s. Cut to a close-up 0.3 to 0.5s before the tap.
  why: A cut between two resting frames of similar scale reads as a glitch, while motion across the cut hides it.
  check: Step through each cut: both frames show motion, and the framing differs in scale or angle.
