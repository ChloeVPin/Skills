# Writing: Numbers, dates and translation
Let the platform format values, and write strings that survive other languages.

- **WRI-35** `must` `std` Format numbers, currency, units and lists with the Intl APIs in the user's locale.
  values: Intl.NumberFormat(locale, { style: 'currency', currency }); { notation: 'compact' }; Intl.ListFormat(locale, { type: 'conjunction' }) Also byte counts and measurements (Intl.NumberFormat with style: unit).
  why: Separators, symbols and conjunctions differ by locale, and raw values leak NaN and float artifacts.
  check: Search display code for toFixed(, toLocaleString() without a locale and join(', '); render null and NaN and confirm no 'NaN' or 'undefined' shows.
- **WRI-36** `should` `consensus` Format dates with Intl, show recent times as relative, and switch to an absolute date after 7 days.
  values: Intl.RelativeTimeFormat; Intl.DateTimeFormat; under a minute: 'just now'; handle future dates and time zones Absolute form after 7 days: '12 Dec 2025'. Show the time only for near events.
  why: Hand-built time strings produce nonsense at the edges, and large relative values are hard to interpret.
  check: grep for hand-built date and time strings: formatting goes through Intl.DateTimeFormat and Intl.RelativeTimeFormat. Render timestamps across the boundary: under a minute reads 'just now', relative form up to 7 days, absolute date after. Test future dates and a second time zone.
- **WRI-37** `must` `std` Write each message as one whole string with placeholders and locale plural rules; never concatenate fragments.
  values: ICU: {count, plural, =0 {No new messages} one {# new message} other {# new messages}}; Intl.PluralRules(locale).select(count)
  why: Word order and plural forms differ per language, and many languages have more than two plural forms.
  check: Search for string literals joined with + around variables; render counts 0, 1, 2 and 5.
- **WRI-38** `should` `research` Leave room for translation: about 30% more for long text, double or triple for short labels, and avoid abbreviating to fit.
  values: W3C, citing IBM, new length as a share of the English: up to 10 characters 200 to 300%; 11 to 20: 180 to 200%; 21 to 30: 160 to 180%; 31 to 50: 140 to 160%; 51 to 70: 151 to 170%; over 70: 130%
  why: Translated text expands and breaks fixed-width buttons, headings and column headers.
  check: Pseudo-localize: pad long strings by 30% and double strings under 20 characters, then scan for clipped or wrapped controls.
- **WRI-39** `should` `std` Show currency as whole units or with the currency's full minor units, the same throughout one context.
  values: Intl.NumberFormat takes the digits from ISO 4217: 2 for USD and EUR, 0 for JPY, 3 for KWD. { trailingZeroDisplay: 'stripIfInteger' } drops '.00'. GOV.UK: '£75.50 but not £75.00'.
  why: Mixed precision looks inconsistent and misaligns columns.
  check: List currency renderings per context: minor-unit digits follow the currency's ISO 4217 value (2 for USD and EUR, 0 for JPY, 3 for KWD), and the trailing-zero policy is consistent throughout (stripIfInteger or fixed). Mixed precision inside one context is a failure.
- **WRI-40** `should` `std` Wrap brand names, code tokens and identifiers in translate="no".
  why: Browser auto-translation otherwise rewrites them.
  check: Turn on browser translation; product names, commands and IDs stay unchanged.
- **WRI-41** `should` `research` Take the first language guess from Accept-Language or navigator.languages, never from IP address, and let the user change it.
  values: Store the chosen language in a cookie or profile. W3C: the header is a starting point; it may lack a region, and many users never change it. Google: do not redirect from one language version to another on that guess.
  why: Where a person is does not determine the language they read.
  check: Load with a different Accept-Language; the language follows. Find the language switcher and confirm the choice survives a reload.
- **WRI-42** `should` `practice` Review copy in the running flow at target widths and 200% zoom, with long names and extreme values.
  values: Re-read every visible string before finishing: headings, buttons, captions, alt text, footer, errors. Rewrite any with broken grammar, an unclear referent or wordplay that does not parse.
  why: Strings reviewed in isolation hide truncation, inconsistency and missing context.
  check: Walk the whole path with a 40-character name, a count of 0 and a count of 1,000,000.
- **WRI-80** `must` `research` Write dates so day and month cannot be confused: spell the month or use ISO order.
  values: '3 August 2026', '03-Aug-2026' or 2026-08-03; Intl.DateTimeFormat(locale, { day: 'numeric', month: 'long', year: 'numeric' }). W3C: where readers may differ, use the month name and a 4-digit year, or ISO 8601.
  why: 03/08/2026 is March in one country and August in another.
  check: Search rendered text for \d{1,2}/\d{1,2}/\d{2,4}.
  unless: A numeric date that Intl formats for the reader's own known locale.
- **WRI-81** `should` `practice` Compute initials by grapheme, from the first and last word, skipping suffixes, with an icon for empty names.
  values: Intl.Segmenter(locale, { granularity: 'grapheme' }); skip Jr, Sr, II, III
  why: Indexing a string by code unit splits emoji and some characters, such as 𠮷, into broken halves.
  check: Test '👩🏽‍💻 Priya', 'dana' (D), '王秀英' (王), ' Sam Lee ' (SL) and an empty string.
- **WRI-114** `consider` `research` In running text, write ranges of dates and times with 'to', and write times as 5:30pm, midday or midnight.
  values: GOV.UK: '10am to 11am'; '5:30pm', not '1730hrs'; 'midday' and 'midnight'; '11:59pm' for a deadline; '2 June 2026' with no ordinal and no comma.
  why: GOV.UK rules out dashes in date ranges, and NIST calls 12 a.m. and 12 p.m. ambiguous.
  check: Search running text for two dates or times joined by a hyphen or dash, and for '12am' and '12pm'.
  unless: Tables, schedules and tight labels, which take an en dash (TYP-49). Locales and products on the 24-hour clock; format those with Intl.DateTimeFormat.
