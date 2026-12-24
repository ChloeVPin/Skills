# Verification log: motion

134 rules (122 rules checked, 12 added).

Basis at the time: standard 19, research 6, consensus 73, practice 33, opinion 3.

## (a) Corrections

| Rule | Was | Now | Source |
|---|---|---|---|
| MOT-33 | values: allow-discrete must be its own declaration after the shorthand; no support note | allow-discrete may sit in the shorthand per property, or as a longhand after it; @starting-style Baseline Aug 2024, transition-behavior limited availability, overlay Chrome 117 | https://developer.mozilla.org/en-US/docs/Web/CSS/transition-behavior ; https://developer.mozilla.org/en-US/docs/Web/CSS/@starting-style ; https://developer.chrome.com/blog/entry-exit-animations |
| MOT-35 | values: interpolate-size listed as a plain CSS-only option | marked experimental, limited availability, enhancement only; grid 0fr to 1fr is the portable option | https://developer.mozilla.org/en-US/docs/Web/CSS/interpolate-size |
| MOT-84 | values: no support information | same-document Baseline Oct 2025; cross-document limited availability (Chrome/Edge 126, Safari 18.2), same-origin only | https://developer.mozilla.org/en-US/docs/Web/API/Document/startViewTransition ; https://developer.mozilla.org/en-US/docs/Web/CSS/@view-transition ; https://developer.chrome.com/docs/web-platform/view-transitions/cross-document |
| MOT-87 | level must | level should (one credible voice, visual preference) | count of vetted voices |
| MOT-90 | level must | level consider, basis opinion (zero credible voices, no primary source) | count of vetted voices |
| MOT-47 | values: CSS transitions and springs retarget automatically (implying both keep velocity) | CSS transitions keep the current value but restart velocity; springs keep velocity | https://developer.apple.com/videos/play/wwdc2023/10158/ |
| MOT-104 | values: auto-advancing carousels pause on hover and focus | stop on hover and focus entry, plus a stop button first in tab order; hover/focus pause alone fails 2.2.2 | https://www.w3.org/WAI/ARIA/apg/patterns/carousel/ ; https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html |
| MOT-105 | values: 'animation-duration: 1ms for Firefox'; no support status | 1ms as in MDN's examples; scroll-driven animations Baseline newly available since Oct 2026 | https://developer.mozilla.org/en-US/docs/Web/CSS/animation-timeline |
| MOT-117 | unless: loaders and progress indicators that end when the work ends; values silent on hover-only pause | unless: essential motion and loaders shown as the only content; hover/focus-only pause does not qualify; Level A stated | https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html |
| MOT-119 | level must | level should (one credible voice; other restart methods exist) | count of vetted voices |

Annotations that add primary-source context without changing a value (recorded in [Disagreements](../disagreements.md)): MOT-11 (300ms cap is stricter than NN/g 100-400ms and Material), MOT-12, MOT-13 (NN/g 300ms in, 200-250ms out confirms the 60-80% ratio), MOT-16 and MOT-17 (Material 1 and 3 use accelerating curves for exits; the ease-out exit default is practitioner preference), MOT-50 (Apple spring guidance: bounce 0 default, about 0.3 after a gesture), MOT-69 (NN/g scrolljacking study), MOT-73 (WCAG 2.3.3 is AAA; its motion definition excludes colour and opacity), MOT-08 (0.2Hz from Apple HIG, 5s from WCAG 2.2.2), MOT-106 (unless clause added: higher specificity also works, per MDN).

Verified as stated, no change: MOT-85 (Chrome skips cross-document transitions after more than four seconds, TimeoutError), MOT-37 (duplicate view-transition-name skips the transition), MOT-33 placement of @starting-style after the open rule or nested, MOT-106 (animation shorthand resets animation-timeline), MOT-48 (transitionend does not fire on cancel or display none), MOT-121 (linear() Baseline Dec 2023), MOT-117 5-second threshold, MOT-77 (transform and opacity stay on the compositor).

## (b) Could not verify

- Material Design 3 site (m3.material.io) and the Apple HIG HTML page need JavaScript. Material tokens were taken from Google's material-components-android Motion.md; HIG from Apple's own Markdown rendering of the Motion page. Web-specific M3 guidance (for example the 'emphasized' default) was not read first hand.
- MOT-86: pointer-events: none on ::view-transition. Chrome's guide does not discuss pointer handling during a transition. Left as practice.
- MOT-109, MOT-110: GSAP 'scrub or toggleActions, never both' and 'never animate the pinned element'. GSAP's mistakes page confirms MOT-111 and MOT-112 but does not list these two. Left as practice without refs.
- MOT-105: the claim that Firefox needs a non-zero animation-duration. MDN's examples use 1ms without naming Firefox; wording changed to match.
- MOT-33: whether overlay is Chromium-only. Sources confirm only that it shipped in Chrome 117. MDN's 'limited availability' label on transition-behavior was taken as given; per-browser tables did not load.
- MOT-84: Chrome's page lists a Firefox version for cross-document transitions that I could not confirm; MDN still says limited availability, which is what the rule now states.
- MOT-88: view-transition-name: match-element support per browser (table did not load).
- MOT-53, MOT-54: the projection formula (d = 0.998) and rubber-band constant 0.55 are attributed by practitioners to Apple; no Apple page was fetched for them.
- MOT-99 (pathLength), MOT-80 (transform-box), MOT-91 (offsetTop unaffected by transforms), MOT-120 (individual transform properties), MOT-114 (scroll-behavior): standard platform features, believed accurate, not fetched in this pass, so basis stays consensus or practice with no refs.
- All per-component millisecond, pixel and scale values (MOT-22, 25, 27-29, 38-41, 45, 56, 94-103): no primary source exists. NN/g and Material only bound the overall range.

## (c) Weakest rules

- MOT-90, MOT-98, MOT-115: zero credible voices and no primary source. Now opinion, consider.
- MOT-17 (exit half): contradicts Material 1 and 3; sources split evenly. Kept as should with the disagreement recorded.
- MOT-11 as a must: the 300ms cap is tighter than NN/g and Material; it holds only because of its long exemption list.
- Must-level rules resting on one or two voices: MOT-86, MOT-109, MOT-110, MOT-111, MOT-118, MOT-120, MOT-122. Correctness rules, mostly GSAP-specific; candidates for should.
- MOT-87, MOT-119: lowered from must to should (single voice, nothing breaks).
- MOT-93 (opacity sum 0.95-1.05), MOT-113 (1.15 screens dwell), MOT-70 (5% parallax), MOT-08 (caret blinks at most 5 times), MOT-07 (280ms): precise numbers from one author each.
- MOT-18: the 'stronger custom curves' are taste; three different ease-out curves are in circulation and Material uses a fourth.

## Rules added (MOT-123 to MOT-134)

123 three-flash limit (WCAG 2.3.1); 124 auto-updating content control (WCAG 2.2.2); 125 interaction motion can be disabled (WCAG 2.3.3, AAA); 126 matchMedia change listener (web.dev, MDN); 127 no autoplay under reduced motion (web.dev); 128 will-change as last resort (MDN, web.dev); 129 transform avoids layout shifts (web.dev CLS); 130 startViewTransition feature detection (MDN); 131 Material 3 duration tokens; 132 Material 3 easing tokens; 133 response-time limits and progress indicators (NN/g); 134 carousel rotation control (WAI-ARIA APG).

## Second pass, 8 December 2026

16 `std` rules whose own text names no standard were read sentence by sentence against their references: 12 supported, 4 partly supported, none unsupported. The `must` rules only partly supported are MOT-46, MOT-73. The quotes are in the [research trail](../how-it-works.md#research-trail).

### Corrections

- **MOT-131**: this pass kept a sentence on MaterialFade's durations. The second check found it wrong and removed it: the Android library uses its medium4 token (400ms) in and short3 (150ms) out.
- **MOT-88**: view-transition types shipped in Safari 18.2 and Firefox 147; the versions given before belong to a neighbouring selector.
- **MOT-84**: Firefox 162, in beta on 8 December 2026, adds cross-document view transitions.

### Level and basis

- MOT-127: `std` to `practice`, because the reference behind it is not a standard.

### Checks added

MOT-21.

### Detail added

The level and basis did not change unless listed above.

- Apple HIG: MOT-02.
- Material 3: MOT-50, MOT-132.
- Meng To: MOT-48, MOT-69, MOT-74, MOT-81, MOT-83, MOT-109, MOT-112, MOT-113, MOT-114, MOT-115, MOT-134.

### Confirmed as stated

| Rule | Claim | Source |
|---|---|---|
| MOT-08 | avoid oscillation around 0.2 Hz | Apple HIG Motion: "avoid showing an oscillation that has a frequency of around 0.2 Hz because people can be very sensitive to this frequency" (scope note: the sentence sits under Platform considerations > visionOS; the rule applies it to loaders everywhere) |
| MOT-50 | bounce 0 by default; bounce near 0.3 suits the end of a gesture; caution above about 0.4 | WWDC23 "Animate with springs" transcript: "When you're not sure, use a spring with bounce 0"; "you should be cautious about using values higher than around 0.4". The rule already cites this session, not HIG Motion |
| MOT-104 | auto-advancing carousels need a stop button; hover/focus pausing alone does not meet 2.2.2 | APG Carousel pattern: "If the carousel can automatically rotate, it also: Has a button for stopping and restarting rotation."; WCAG 2.2 Understanding 2.2.2 (both fetched) |
| MOT-33 | @starting-style shipped broadly; transition-behavior limited availability | BCD: @starting-style Chrome 117 / Firefox 129 / Safari 17.5; MDN transition-behavior still "not Baseline" |
| MOT-35 | interpolate-size experimental, limited availability | MDN "Limited availability"; BCD Chrome 129, Firefox false, Safari preview |
| MOT-73 | 2.3.3 is AAA; motion can be disabled unless essential | WCAG 2.2 2.3.3 (Level AAA): "Motion animation triggered by interaction can be disabled, unless the animation is essential..." |
| MOT-105/108 | scroll-driven animations Baseline 2026, newly available | MDN animation-timeline banner: "Baseline 2026 Newly available" (October 2026 in web-features 3.49.0) |
| MOT-117 | 2.2.2 (A): automatic, >5s, parallel with other content; essential-motion and loaders-shown-alone exempt | WCAG 2.2 2.2.2 text + exemption clause |
| MOT-131/132 | Material 3 duration and easing tokens | material-components-android docs/theming/Motion.md (github.com, 200 OK), Google's official repo, the same source the first pass used after m3.material.io proved JS-walled. All five MOT-132 beziers match the table exactly: (0.2, 0, 0, 1), (0, 0, 0, 1), (0.3, 0, 1, 1), (0.05, 0.7, 0.1, 1), (0.3, 0, 0.8, 0.15). Emphasized on-screen is the stated two-segment path |

### Notes

- m3.material.io was read first hand through the content files its own pages load: easing, durations and the motion physics system. This closes the first pass's gap on web guidance.
- MOT-08's 0.2 Hz sentence sits in Apple's visionOS section; the rule applies it to loaders everywhere.

## Fact check, 22 December 2026

- **MOT-53**: dismissal at 200px or 40% of travel had no primary source. It is now 500 px/s or half the travel, two of the tests in Material's BottomSheetBehavior.
- **MOT-69**: reading the position once per frame is allowed where no timeline exists.
- **MOT-81**: only reveal-ink-on-hover follows the pointer 1:1 under reduced motion.
- **MOT-84**: cross-document view transitions became Baseline on 8 December 2026.

## Second check, 22 December 2026

- **MOT-45**: the zoom times had no source and were removed.
- **MOT-53**: the two thresholds are tests in Material's code, not its default behaviour on their own.
- **MOT-131**: the sentence on MaterialFade was wrong and was removed.

References added: MOT-69, MOT-88, MOT-131, MOT-132.

## Two-checker pass, 23 December 2026

- **MOT-01**: "teaches them to ignore movement" had no source, and the last check step deleted correct animations. The same words left the principles in `rules/motion.md`.
- **MOT-11**: no research sets 300ms, but three practitioners do, so the basis is now `consensus`. The 400ms click sentence had no source.
- **MOT-19**: the check now skips the linear() function, which MOT-121 asks for.
- **MOT-22**: the second list of start scales contradicted the first and was cut.
- **MOT-24**: a computed transform-origin is in px, so a test for 50% 50% could never fail.
- **MOT-32**: a delayed animation is invisible with either form, so only a failed one is the reason.
- **MOT-47**: an interrupted CSS transition restarts its easing curve, so the rule asks for velocity only with a spring.
- **MOT-51**: the exceptions for boundaries and for a locked axis were missing.
- **MOT-65**: the 700ms timeout was in no source.
- **MOT-71**: document.getAnimations() does not list requestAnimationFrame loops, so the check says where to look for them.
- **MOT-85**: the new view is live, so late content also appears during the morph.
- **MOT-117**: "from reading at all" went further than WCAG 2.2.2.
- **MOT-123**: a flash is a pair of opposing changes, so the check counts pairs.
- **MOT-124**: WCAG 2.2.2 applies when the content is shown beside other content.

References added: MOT-52, MOT-85.

## Third check, 23 December 2026

- **MOT-47**: a Motion spring set with duration ignores velocity, so it is named as the exception.
- **MOT-50**: the default is such a spring, so the values say what to use after a gesture or an interruption.

References added: MOT-47, MOT-50.

## Second round, 23 December 2026

- **MOT-06**: MOT-45 lifts a linked card by 2px, which this check failed.
- **MOT-12**: 200 to 400ms for a page change broke the 300ms limit of MOT-11.
- **MOT-13**: the 60-80% band comes from practitioners, so the basis is `consensus`. The spring pair overshot by 8.8% and the panel pair stood at 87.5%.
- **MOT-14**: the press and hover times had no source. The check now looks at deliberate actions only, since a plain press may use one duration.
- **MOT-17**: the check flagged the skill's own ease-in-out curve.
- **MOT-25**: full travel is for edge-attached toasts. Floating ones rise 12 to 16px (MOT-96).
- **MOT-29**: the ease keyword breaks MOT-16.
- **MOT-30**: Firefox does not transition display.
- **MOT-35**: the check failed interpolate-size, which the values allow.
- **MOT-41**: the example used a bare ease-out, which MOT-18 rejects.
- **MOT-43**: 80ms had no source. NN/g's 0.1s stays.
- **MOT-56**: a 300ms fade did not fit the 300ms total for product UI.
- **MOT-59**: the numbers come from a page intro, so they are limited to marketing and first-run sequences.
- **MOT-66**: nobody backs a second moment on a long page or the count of eight sections.
- **MOT-91**: offsets ignore a running transform, and in a test the element jumped 54px. Reading the rect gave no jump.
- **MOT-133**: NN/g allows an indeterminate indicator when the amount of work is unknown.

References added: MOT-77.

## Second round, third check, 23 December 2026

- **MOT-12**: no vetted source sets a duration by pixel size.
- **MOT-25**: no vetted source gives 20px as a limit for a hover lift.
- **MOT-30**: Base UI and Headless UI document a conditional render as the way to animate an exit, so the ban on one was too wide.
- **MOT-41**: only the values for icon buttons and text buttons have a vetted source.

## Second round, confirmation, 23 December 2026

- **MOT-133**: the source calls feedback under 1 second not necessary, which does not forbid it, so INT-51 may show a loader from 300ms.

## Third round, 23 December 2026

- **MOT-68**: "at most four chunks" contradicted three to five, and 400 to 800ms had no source.
- **MOT-72**: all of it is one practitioner's, so the basis is `practice`.
- **MOT-86**: `pointer-events: none` works only with the root unnamed, and focus moves only for a new view.
- **MOT-87**: with only the old image hidden, the new one still faded in.
- **MOT-88**: the same half recipe as in MOT-87.
- **MOT-89**: a radius on the captured element did not keep corners in Chromium, and Motion needs no motion value.
- **MOT-92**: neither time had a source, and a rail of bare icons breaks UXF-28.
- **MOT-93**: two layers whose opacities sum to 1 still let the background through with plain blending.
- **MOT-94**: closing at once took the tooltip away before the pointer could cross the gap (WCAG 1.4.13).
- **MOT-98**: one vetted practitioner, so the basis is `practice`.
- **MOT-99**: animations inside an SVG file do play in an `img`, and the check failed the rule's own alternative.
- **MOT-101**: the limit of one loop is only in an unverified file, so the basis is `opinion`.
- **MOT-103**: moving the dragged row can break the drag; moving its neighbours does not.
- **MOT-110**: GSAP turns `pinSpacing` off by default in a flex container.
- **MOT-120**: LAY-75 bans the translate trick for overlays.
- **MOT-121**: a `linear()` curve can hold velocity, a CSS transition cannot. 20 to 30 points had no source.

References added: MOT-80, MOT-86, MOT-87, MOT-89, MOT-93, MOT-94, MOT-99, MOT-110.

## Fourth round, 23 December 2026

- **MOT-08**: the check failed the idle cue, the glow and the ambient loop that the values allow.
- **MOT-33**: nested before the open declarations, `@starting-style` does nothing. Nested after them it works.
- **MOT-49**: a CSS transition retargets smoothly too; only carrying speed is special to a spring. The check flagged springs that also move something.
- **MOT-70**: an image with extra height shows a gap unless it is centred in its frame, and not every parallax causes discomfort.
- **MOT-75**: MOT-73 and A11-57, both `must`, show the query on a component, so "never" had to go.
- **MOT-96**: the source fades to 0.64 at depth 2, a toast does cover content, and the eviction is not in the source.
- **MOT-116**: one and a half turns pass a test for equal ends and still jump.
- **MOT-120**: Tailwind 4 writes the `translate` property for that class, so it is a hit only in version 3.

## Fifth round, 23 December 2026

- **MOT-21**: the 80ms is one practitioner's tooltip delay and contradicts INT-65, and the check failed staggers and tooltip delays.
