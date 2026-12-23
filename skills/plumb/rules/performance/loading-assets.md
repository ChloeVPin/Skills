# Performance: Loading assets
Send fewer bytes, in the right order, to the device that asked.

- **PRF-27** `should` `practice` Prioritise the largest above-the-fold image and lazy-load every image below the fold.
  values: Hero: fetchpriority="high" and no loading attribute. Others: loading="lazy" decoding="async". Preload only the next likely image in a gallery. Give fetchpriority="high" to at most two images per page; more than that cancels the benefit. A hero video takes autoplay muted loop playsinline and a preloaded poster.
  why: The hero image usually decides LCP, and eager off-screen images compete with it for bandwidth.
  check: The LCP element in the trace is not lazy; every img below the first viewport has loading="lazy".
- **PRF-28** `should` `practice` Serve images with srcset width descriptors and sizes, and use picture for different crops per breakpoint.
  values: srcset="a-400.jpg 400w, a-800.jpg 800w, a-1200.jpg 1200w" sizes="(max-width: 768px) 100vw, 50vw" A full-bleed hero uses sizes="100vw", never a vh term. Use picture to serve a separate 4:5 phone crop.
  why: One fixed file is either oversized on phones or soft on large screens.
  check: Content images above icon size carry srcset and sizes; currentSrc changes between 390px and 1440px viewports.
- **PRF-29** `should` `consensus` Serve AVIF or WebP at no more than twice the displayed width.
  values: Quality 80 to 85. Full-bleed hero: 2880w at 1440px, 780w at 390px.
  why: AVIF can save more than 50% against JPEG, and WebP 25 to 34% at equal quality, before any saving from smaller dimensions.
  check: For each img load currentSrc in a new Image and compare its naturalWidth with twice the clientWidth; naturalWidth on the img itself is density-corrected and hides oversized files.
- **PRF-30** `should` `std` Serve fonts as woff2, subset to the scripts in use, with the fewest weights and axes that the design needs.
  values: format('woff2'); unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+2000-206F, U+20AC, U+2122, U+2212 for Latin with punctuation; drop unused variable axes.
  why: Font files block text rendering, and most ship glyphs the page never uses.
  check: The network panel shows only .woff2 fonts; count the files and compare against the weights used in CSS.
- **PRF-31** `should` `practice` Preconnect to the origins that serve critical fonts, images and API data.
  values: <link rel="preconnect" href="https://cdn.example.com" crossorigin>; keep it to the two or three origins used in the first viewport; browsers close an unused preconnection after 10s. Fonts need the crossorigin attribute.
  why: DNS, TCP and TLS setup can add hundreds of milliseconds to the first request on each origin.
  check: Each third-party origin in the critical path has a preconnect in head; none is unused.
- **PRF-32** `should` `practice` Split code by route and load heavy components on demand.
  values: Dynamic import() for editors, charts, maps and modals; start the import on hover or focus of the trigger.
  why: Users should not download and parse an editor, chart or map on pages that never show one.
  check: The first-load JavaScript for a route contains no chart, editor or map library; coverage shows under half the bytes unused.
- **PRF-33** `should` `std` Load analytics, tag managers and other third-party scripts with defer or async, and delete the ones nobody uses.
  values: <script defer src="…">; load after hydration or on idle. defer keeps execution order and suits scripts that depend on the DOM or each other; async suits independent scripts such as analytics. type="module" defers by default.
  why: Third-party scripts block the main thread during load and rarely matter for first render.
  check: grep head for script tags with src and neither defer, async nor type="module".
- **PRF-34** `should` `practice` Ship the CSS each route needs in the head, and extract CSS-in-JS on the server.
  why: Styles that arrive with JavaScript produce an unstyled first paint followed by a jump.
  check: Disable JavaScript and reload: the first viewport is fully styled.
- **PRF-35** `should` `practice` Use muted looping video in place of animated GIFs, with a still under reduced motion.
  values: <video autoplay muted loop playsinline poster="…">; long or spoken video stays click-to-play with preload="none".
  why: A video of the same clip is a fraction of the GIF's size and decodes on the GPU.
  check: grep for .gif sources larger than 200 KiB.
- **PRF-36** `consider` `practice` Import icons and components from their own module paths when the bundler cannot tree-shake a barrel file.
  values: import Check from 'lucide-react/dist/esm/icons/check'
  why: A single import from a large index file can pull hundreds of unused modules into the bundle.
  check: Inspect the bundle analyser for whole icon or component libraries in a route chunk.
  unless: The bundler is confirmed to tree-shake the package.
- **PRF-70** `must` `std` Put the LCP image in the initial HTML as an img element; preload it there if it must be a CSS background.
  values: <img src="/hero.webp" fetchpriority="high" width="…" height="…">. Add <link rel="preload" as="image" imagesrcset imagesizes> only when a trace still shows late discovery.
  why: The preload scanner reads only the markup, so an image named only in CSS or JavaScript is found later.
  check: View source, with no script run: the LCP image URL appears in an img tag or a preload link.
- **PRF-71** `must` `std` Keep the LCP element out of opacity-0 entrance animations.
  values: The hero image and main headline start at full opacity. Animate secondary elements instead.
  why: An element at opacity 0 is not an LCP candidate, so a fade-in leaves empty frames and can delay the metric or hide the element from it.
  check: At first paint, read the computed opacity of the hero image, the headline and their ancestors at 390, 768, 1024 and 1440px: 1 in each.
- **PRF-80** `should` `practice` Replace heavy third-party embeds with a static facade and load the real widget on first interaction.
  values: Video: thumbnail plus play button, swapped for the iframe on click. Chat: a button that loads the widget. Show a loading state at once on that first click.
  why: A video or chat embed can cost more script than the rest of the page for a widget most visitors never use.
  check: Load the page without interacting: no requests go to the embed origin.
- **PRF-83** `should` `consensus` Decode and downsample images to their display size off the main thread, and cache the result.
  values: A 1718 by 2048 image decodes to about 14 MB at 4 bytes per pixel. Request thumbnails at about twice the displayed point size: 200 by 200 for a 100pt slot. Web: createImageBitmap for canvas textures and decoding="async" on img.
  why: Decoded size follows pixel dimensions, so a full-size photo in a thumbnail costs megabytes and stalls scrolling.
  check: Compare decoded image dimensions with the rendered size in the memory debugger; scroll a photo grid and watch for dropped frames.
- **PRF-97** `should` `practice` Serve every text response compressed with Brotli, with gzip as the fallback.
  values: content-encoding: br or gzip. Since Lighthouse 13 the compression check sits in the Document request latency insight: it looks only at the main document and flags it when estimated savings reach 1,400 bytes, with no percentage threshold.
  why: HTML, CSS, JavaScript, JSON and SVG shrink sharply under compression at almost no cost.
  check: Response headers on text assets include content-encoding: br or gzip.
- **PRF-98** `should` `practice` Cache fingerprinted static assets for one year, and make HTML revalidate on every request.
  values: Hashed JS, CSS, fonts and images: Cache-Control: max-age=31536000 (immutable is optional and ignored by some browsers). HTML: Cache-Control: no-cache with ETag or Last-Modified.
  why: A hashed file never changes, so a year-long cache is safe, while HTML must point at the newest hashes.
  check: Reload with a warm cache: hashed assets come from cache with no request, and the document returns 304 or fresh HTML.
- **PRF-99** `should` `practice` Set loading="lazy" on every iframe below the first viewport.
  values: <iframe loading="lazy" width="560" height="315" src="…">. Supported in Chrome 77, Edge 79, Safari 16.4 and Firefox 121. Browsers without support ignore the attribute.
  why: An off-screen embed can pull about 500 KB of script and media that most visitors never scroll to.
  check: Every iframe outside the first viewport has loading="lazy" and explicit dimensions.
  unless: An iframe in the first viewport, which loads eagerly.
