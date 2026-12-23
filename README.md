<img src="assets/plumb.svg" alt="A plumb line" height="64">

# Skills

Interface design rules for coding agents, with the sources behind them. It is one skill, called plumb: 1,492 rules in 13 topics. Every rule gives its reason, a way to check it and the kind of evidence it rests on, and an exact value where there is one.

## Install

```sh
npx skills add ChloeVPin/Skills
```

The skill is Markdown only: no scripts, no hooks, no network calls.

## Use

An agent with plumb loaded applies it to UI work on its own. You can also ask directly:

```text
plumb review src/components
```

A review changes no files and reports findings in this form:

```text
src/styles.css:467  A11-38  high  light rich-colour text is 3.07-4.36:1 at 13px -> darken status text to 4.5:1
```

`plumb fix` then applies only the findings already reported.

## Documentation

The rules: [Typography](skills/plumb/rules/typography.md) · [Color](skills/plumb/rules/color.md) · [Layout](skills/plumb/rules/layout.md) · [Surfaces](skills/plumb/rules/surfaces.md) · [Motion](skills/plumb/rules/motion.md) · [Interaction](skills/plumb/rules/interaction.md) · [Accessibility](skills/plumb/rules/accessibility.md) · [Performance](skills/plumb/rules/performance.md) · [Writing](skills/plumb/rules/writing.md) · [UX](skills/plumb/rules/ux.md) · [Design systems](skills/plumb/rules/systems.md) · [Visual effects](skills/plumb/rules/visual.md) · [Process](skills/plumb/rules/process.md)

Behind them: [How it works](docs/how-it-works.md) · [Sources](docs/sources.md) · [Evidence](docs/evidence.md) · [Disagreements](docs/disagreements.md)

## Credits

Distilled from the public work of the designers listed in [Sources](docs/sources.md), rewritten in our own words. Not affiliated with any of them.

## License

[MIT](LICENSE)
