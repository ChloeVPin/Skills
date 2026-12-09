# m3.material.io, read first-hand (2026-12-08)

Closes the last WP5 gap: earlier passes could not read m3.material.io, because its pages render with JavaScript and plain fetches return a shell. The site's robots.txt (`User-agent: *`) disallows only `/archive`, `/search.html` and query URLs.

**How it was read.** Opening a page in a browser shows that it loads its text from a public content file under `/_dsm/content/m3/<build>/<id>.json`. That is the same request the page makes for every visitor, with no login and no challenge. Two such files were fetched once each and saved under `wp5-cache/m3-site/`:

| File | Page | Updated |
|---|---|---|
| `easing-and-duration-applying.json` | Easing and duration: Applying, and Tokens & specs (https://m3.material.io/styles/motion/easing-and-duration/applying-easing-and-duration) | 2026-11-30 |
| `motion-physics-system.json` | Motion physics system: How it works, and Specs (https://m3.material.io/styles/motion/overview/how-it-works) | 2026-07-17 |

Quotes below are exact text from those files, with HTML tags removed.

## Findings

1. **Confirmed: the emphasized set is the M3 default.** The first-round notes left this unverified. The page says: "The emphasized easing set is recommended for most transitions to capture the style of M3." The standard set "can be used for small utility focused transitions that need to be quick".
2. **On the web, emphasized falls back to standard.** "The standard set is also a fallback for platforms that don't support emphasized easing, like iOS and web." The CSS row for emphasized reads "N/A (Use standard as a fallback)". This matches the material-web finding that `md.sys.motion.easing.emphasized` resolves to cubic-bezier(0.2, 0, 0, 1) on the web. The CSS values the page does give are as follows; all six match MOT-132:

   | Easing | CSS value |
   |---|---|
   | Emphasized decelerate | cubic-bezier(0.05, 0.7, 0.1, 1.0) |
   | Emphasized accelerate | cubic-bezier(0.3, 0.0, 0.8, 0.15) |
   | Standard | cubic-bezier(0.2, 0.0, 0, 1.0) |
   | Standard decelerate | cubic-bezier(0, 0, 0, 1) |
   | Standard accelerate | cubic-bezier(0.3, 0, 1, 1) |

3. **Sensible defaults.** The page's starting table:

   | Easing | Duration | Transition type |
   |---|---|---|
   | Emphasized | 500ms | Begins and ends on screen |
   | Emphasized decelerate | 400ms | Enters the screen |
   | Emphasized accelerate | 200ms | Exits the screen |
   | Standard | 300ms | Begins and ends on screen |
   | Standard decelerate | 250ms | Enters the screen |
   | Standard accelerate | 200ms | Exits the screen |

   An exit the user can bring back ("Exit the screen temporarily") uses emphasized, not emphasized accelerate.
4. **The easing and duration system is legacy.** A banner on the page says it "is still used for transitions and can be used by teams that haven't yet updated to M3 Expressive, but is no longer maintained". The motion physics page says the physics system "is replacing the previous system based on easing". This bears on MOT-131 and MOT-132, which present the tokens as the current M3 system.
5. **Motion physics system (M3 Expressive, May 2025).**
   - Schemes: there are two. The expressive scheme "overshoots the final values to add bounce", while standard "feels more functional with minimal bounce, and should be used for utilitarian products".
   - Spring types: spatial springs move things (position, rotation, size, corners) and bounce into place ("This spring overshoots the final value and bounces into place"). Effects springs animate colour and opacity, "where there shouldn't be any overshoot".
   - Speeds: each type comes in fast, default and slow. "Most motion should use the default speed". Fast suits small components such as switches and buttons, default suits partial-screen surfaces such as bottom sheets, and slow suits full-screen animations.
   - Device scaling: token values differ by device (wearable, phone, tablet).
6. **Web conversion table.** "Use springs when possible, otherwise use curves that mimic the springs for animations without interruptions or gestures." The page's curves and durations:

   | Spring | Expressive | Standard |
   |---|---|---|
   | Fast spatial | cubic-bezier(0.42, 1.67, 0.21, 0.90), 350ms | cubic-bezier(0.27, 1.06, 0.18, 1.00), 350ms |
   | Default spatial | cubic-bezier(0.38, 1.21, 0.22, 1.00), 500ms | cubic-bezier(0.27, 1.06, 0.18, 1.00), 500ms |
   | Slow spatial | cubic-bezier(0.39, 1.29, 0.35, 0.98), 650ms | cubic-bezier(0.27, 1.06, 0.18, 1.00), 750ms |
   | Fast effects | cubic-bezier(0.31, 0.94, 0.34, 1.00), 150ms | same as expressive |
   | Default effects | cubic-bezier(0.34, 0.80, 0.34, 1.00), 200ms | same as expressive |
   | Slow effects | cubic-bezier(0.34, 0.88, 0.34, 1.00), 300ms | same as expressive |

7. **Not in the content files: damping and stiffness per scheme.** The specs tab renders its token table from another source that was not fetched. The damping and stiffness values in `notes/wp5-hig-m3.md` (material-web: spatial damping 0.9, stiffness 1400, 700 and 300) do not say which scheme they belong to. Since standard is the scheme with minimal bounce, treat them as unconfirmed for the expressive scheme.

## Effect on the canon

- **MOT-132.** The role mapping is now confirmed first-hand: emphasized for most transitions, standard for small utility transitions and as the web fallback. Its "on screen" wording should follow that mapping. Proposal P242 is updated to match.
- **MOT-131 and MOT-132.** Both should say that the duration and easing tokens are Material's legacy system. It is still used for transitions, while M3 Expressive components move with springs.
- **P243 (M3 spring tokens).** On the web, it should use the conversion table above (curve plus duration per scheme, speed and type) instead of damping values whose scheme is unknown.
- **P244 (MOT-50).** The exception is confirmed. The expressive scheme overshoots by design and the standard scheme bounces minimally. MOT-50's zero-bounce default yields inside M3 Expressive products.
