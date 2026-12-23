# UX: Landing and pricing pages
Pages that sell follow the same focus rules, with a few fixed structures.

- **UXF-54** `should` `practice` Build a landing page around one offer, one audience and one primary action, worded identically wherever it appears.
  values: at most 2 actions in the hero; the same action label in nav, hero and closing section; repeat the primary action after the proof section; at most 2 instances visible on one screen; when traffic comes from an ad, mirror its headline and promise in the hero
  why: Competing offers split attention, and a button that changes its name reads as a different action.
  check: Collect the text of all primary-styled buttons on the page. Expect one distinct label.
  unless: A multi-product homepage routes visitors and may carry several destinations.
- **UXF-55** `should` `practice` Fill the first viewport with an outcome headline, a clarifying subheadline, the primary action, one proof signal and the product itself.
  values: 5 items; show a real or clearly labelled sample workflow; place proof beside the claim it supports
  why: Visitors decide in seconds, and seeing the product at work persuades more than claims.
  check: At 1280x800 and 375x667, confirm all five items render without scrolling.
- **UXF-56** `should` `consensus` Offer at most three plans, mark exactly one as recommended and show real prices.
  values: 3 plans; 1 recommended; 3 to 6 limits and 3 to 6 inclusions per plan card; state annual savings as 'Save X%'
  why: Three options are easy to compare, and a recommendation removes the hardest part of the choice.
  check: Count plan cards and recommended markers. At least one plan must show a number as its price.
  unless: A separate enterprise tier may use contact sales if the other plans show prices.
- **UXF-107** `must` `std` Include logo rows, testimonials, statistics and product screenshots only when real material exists, and omit the section otherwise.
  values: sections that need no invented material: spec sheet, worked example, dated changelog, comparison with the current way of working, real pricing, FAQ; show proof as a named quote, a footnoted figure or real customer logos; add a steps section only for a process the visitor goes through
  why: Invented marks, names, quotes and figures are fabricated proof.
  check: Trace every logo, quote and number on the page to a supplied source. Delete any that has none.
- **UXF-108** `should` `practice` End a page on the visitor's task, and add an email sign-up only when a mailing list is the job.
  values: closers by job: booking times, buy box, store buttons, next date and address; an email close fits subscribe, join, attend, listen and visit jobs
  why: A newsletter field as the universal closer ignores why the visitor came.
  check: Read the last section before the footer. Its action matches the page's primary action.
- **UXF-109** `consider` `opinion` Answer the top buying objections in an FAQ of five to eight questions, with answers visible on load.
  values: questions in the buyer's words, 60 characters or fewer; answers under 50 words that begin with the answer; at least one risk reducer such as a free trial, no card or cancel anytime; move the FAQ earlier for high-friction offers; on a pricing page, answer refunds, trial length, cancellation, what counts as a seat or usage unit, and enterprise procurement (Meng To pricing-page); link each ambiguous plan term or usage unit in the plan comparison to the FAQ answer that defines it (Meng To product-proof-saas)
  why: Unanswered objections stop sign-ups, and an accordion hides exactly what an anxious buyer came for.
  check: Count FAQ items and confirm the answers are in the rendered text without a click. Each limit or usage unit in the plan comparison that needs explaining links to its answer.
  unless: A support FAQ with dozens of entries may collapse answers and add search.
- **UXF-110** `should` `practice` On venue and event pages, put today's hours and address, or the date and place, in the nav or hero.
  values: restaurant or shop: today's hours and address; event: date and place as the headline with Tickets in the nav; booking sites: repeat the booking action beside the menu or class list
  why: These are the facts a visitor needs before acting, and hidden or outdated hours are the top failure of local sites.
  check: At 375px wide, confirm the hours or date and the address render in the first viewport.
