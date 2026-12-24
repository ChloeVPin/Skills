# Writing: Honest content
Nothing on the page may claim more than the source material supports.

- **WRI-43** `must` `std` Never invent proof: customers, logos, testimonials, ratings, awards, statistics, prices or capabilities.
  values: Real proof only: quotes verbatim with name and role, figures with their source, logos of customers who agreed. With no real testimonial, show none. US law since 2024: the FTC rule bans fake reviews and testimonials, AI-generated ones included, undisclosed insider reviews and bought fake followers.
  why: Fabricated proof is deception, and it destroys trust when noticed.
  check: Trace every number, quote and logo on the page to the brief or a cited source.
- **WRI-44** `should` `practice` Invent demo data freely for product mocks, and label it as sample data.
  values: One 'Sample data' label per mock; on live pages mark unverified facts for review: <span data-assumed>3.60 €</span> A missing fact gets a visibly marked slot ('time to be announced'), at most two per page, and never a value a visitor could take as true.
  why: Demo content is needed to show a design, but it must never pass as a real claim.
  check: grep mocks for invented data: each mock carries one 'Sample data' label. On live pages, unverified facts are marked for review (a marked slot such as data-assumed), at most two per page, and no invented value could pass as true. A missing fact reads as a visibly marked placeholder.
- **WRI-45** `should` `practice` Mark data as live only when a current source backs it, and never stage speed or output quality in a demo.
  values: Waitlist counts, subscriber counts, seats left and ratings appear only when current, verified and dated; otherwise omit them.
  why: A fake live feed or a staged demo is deceptive proof.
  check: List every displayed count, rating or seats-left figure: each is backed by a current, verified, dated source, or omitted. Inspect demos for staged speed or output-quality figures; a staged demo metric is a failure.
- **WRI-46** `should` `practice` Claim a measured improvement only with before and after measurements; otherwise write 'should improve'.
  values: Give both ends and the method: 'The bundle went from 212kB to 127kB (measured with the production build)'. Date any claim that will age and mark inferences as guesses.
  why: Precise claim language prevents overclaiming.
  check: grep copy for improvement claims: each measured claim carries both ends and the method ('212kB to 127kB, measured with the production build'). Claims without measurements use 'should improve'. Claims that will age are dated; inferences are marked as guesses.
- **WRI-47** `should` `std` Without real contact details, use reserved example domains and invent nothing that could belong to someone.
  values: Email on a reserved domain (hello@brand.example); street and district without number or postcode; no phone number or tel: link IANA reserves example.com and example.org for documentation (RFC 2606, RFC 6761).
  why: A plausible invented phone number or address can point at a real stranger.
  check: grep mocks for contact details: emails use reserved example domains (example.com, example.net, example.org, .example, .test); streets and districts carry no number or postcode; no phone number or tel: link unless real. An invented plausible number or address is a failure.
- **WRI-48** `should` `practice` Make sample content realistic and coherent: one product, one story, plausible names and lengths, no lorem ipsum.
  values: Irregular values: 1,238 users, +1.83%, and mixed times ('just now', 'yesterday 16:12', '14 Mar').
  why: Real content exposes length problems, and mismatched placeholder content breaks belief faster than a visual flaw.
  check: Read every visible string in order; title, body and metrics describe the same product.
- **WRI-49** `must` `research` State the unit, billing period, inclusions and all fees in pricing, and use 'Starting at' only for variable prices.
  values: Show the actual monthly and annual totals and the real saving. Price each perk literally ('Late checkout until 14:00 for 15 euro'). State a risk reversal beside the button only if it is true. Baymard, on US shoppers who abandoned a cart and were not just browsing: 40% cited extra costs, and 12% could not see the total up front.
  why: Extra costs and a total that is not shown up front make people abandon the cart.
  check: On a pricing page or table, each price shows its unit, inclusions and all fees, and its billing period if it recurs. Flag a pricing table where every tier reads 'Contact sales'.
- **WRI-82** `consider` `opinion` Set a testimonial as a real before-and-after in at most 40 words, attributed with full name and role.
  values: At most 3 lines or 40 words; no praise words; name plus role, company optional; typographic quote marks or none; leave a real quote rough
  why: Praise words with a first name read as invented; a concrete change with a named role can be checked.
  check: Each quote has a full name and role and names something that changed.
- **WRI-83** `should` `practice` When rewriting, lock names, numbers, dates, citations and stated uncertainty, and add no claim the source lacks.
  values: Never added in an edit: examples, statistics, quotes, owners, dates, promises ('we will follow up'), quality labels
  why: Making copy concrete by inventing specifics turns a vague draft into a false one.
  check: Diff every figure, name and date in the rewrite against the source; each must appear in both.
