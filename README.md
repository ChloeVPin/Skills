<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
  <img src="assets/banner-light.png" alt="Interface skills with the evidence. 1,455 rules in 13 topics." width="480">
</picture>

# Skills

Interface rules for coding agents, and for the people who want to read them. 1,455 rules from vetted designers, checked against WCAG, platform guidelines and usability research. Every rule states its reason, its exact value, how to check it, and what evidence it rests on.

## Install

```sh
npx skills add ChloeVPin/Skills
```

It installs one skill, `plumb`. The skill is Markdown only: no scripts, no hooks, no network calls.

## Use

An agent with the skill loaded applies it to UI work on its own. You can also ask directly:

```text
plumb review src/components
```

A review changes no files and reports findings in this form:

```text
src/styles.css:467  A11-38  high  light rich-colour text is 3.07-4.36:1 at 13px -> darken status text to 4.5:1
```

`plumb fix` then applies only the findings already reported.

## Documentation

[How it works](docs/how-it-works.md) · [Sources](docs/sources.md) · [Evidence](docs/evidence.md) · [Disagreements](docs/disagreements.md) · [Skill](skills/plumb/SKILL.md)

## Credits

Distilled from the public work of the designers listed in [Sources](docs/sources.md), rewritten in our own words. Not affiliated with any of them.

## License

MIT
