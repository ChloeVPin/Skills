# Design systems: Page metadata and installability
Metadata and install assets are defined once, agree with each other, and reach crawlers and devices that carry no session.

- **SYS-105** `must` `std` Define each page's metadata in one place, and make title, description, canonical and og:url agree.
  values: og:url equals the canonical URL; one title, description and canonical per page; sanitise user-generated strings; hreflang only for pages that exist, each locale canonical to itself; preview and staging deployments default to noindex
  why: Duplicate or conflicting tags let each crawler and share card pick a different answer.
  check: Fetch the rendered HTML and count title, meta description and canonical tags. Each appears once, and og:url equals the canonical.
- **SYS-106** `should` `practice` Use absolute URLs for Open Graph and Twitter images, and verify the preview on a deployed URL.
  values: twitter:card=summary_large_image; og:type website or article
  why: The Open Graph protocol defines a URL as one that uses http:// or https://, so a relative path is not a valid image value.
  check: Grep og:image and twitter:image content for values that do not start with http:// or https://.
- **SYS-107** `must` `std` Add JSON-LD only for content the page renders, and never invent ratings, reviews, prices or organisation details.
  values: JSON-LD is the format Google recommends; several items per page are fine, nested or linked by @id; include every required property of the type
  why: Structured data the page does not show breaks Google's guidelines and can cost the page its rich results.
  check: For each name, price, rating and review in the JSON-LD, find the matching visible text on the rendered page.
- **SYS-108** `must` `std` Serve icons, the web manifest and startup images without authentication.
  values: curl -I with no cookies returns 200 and image/png; detect installed mode with matchMedia('(display-mode: standalone)'); iOS ignores manifest background_color, orientation and maskable icons, honours theme_color from Safari 15, and takes the label from short_name; a manifest that needs credentials requires crossorigin="use-credentials" on its link
  why: The operating system fetches them without cookies, so a login redirect leaves a blank icon.
  check: Request each manifest icon URL with no cookies and expect 200 with an image content type.
- **SYS-124** `should` `std` Set og:title, og:type, og:image and og:url on every shareable page, and add og:image:alt.
  values: og:url is the canonical URL; og:image:width and og:image:height are optional pixel sizes
  why: The Open Graph protocol requires those four properties and says any page with an image should describe it.
  check: Parse the head for the four properties and og:image:alt; all present and non-empty.
