#!/usr/bin/env python3
"""Check that the skill and its docs agree with each other.

Usage: python3 scripts/check.py

Checks stated counts, rule IDs, the copies in floor.md, the front matter and
relative links. Standard library only. Exits 1 and lists every problem.
"""
import collections
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "plumb"
RULE = re.compile(r"- \*\*([A-Z][A-Z0-9]{2}-\d+)\*\* `(must|should|consider)` `(std|research|consensus|practice|opinion)` (.+)")
FIELD = re.compile(r"  (values|why|check|unless): (.+)")
problems = []


def read(path):
    return path.read_text(encoding="utf-8")


def problem(path, text):
    problems.append(f"{path.relative_to(ROOT)}: {text}")


def parse(path):
    """Return the rules in one file, and report lines that fit no pattern."""
    rules = []
    for number, line in enumerate(read(path).splitlines(), 1):
        rule, field = RULE.fullmatch(line), FIELD.fullmatch(line)
        if rule:
            rules.append(dict(id=rule[1], level=rule[2], basis=rule[3], text=rule[4]))
        elif field and rules:
            rules[-1][field[1]] = field[2]
        elif line.strip() and (rules or line.startswith("- ")):
            problem(path, f"line {number} is not a rule or a field: {line[:60]}")
    return rules


def stated(path, pattern, *expected):
    """Every match of pattern in path must state the expected numbers."""
    found = re.findall(pattern, read(path))
    if not found:
        problem(path, f"expected a count matching {pattern!r}")
    for match in found:
        numbers = tuple(int(n.replace(",", "")) for n in ([match] if isinstance(match, str) else match))
        if numbers != expected:
            problem(path, f"states {numbers}, counted {expected}")


# Rules and IDs
sections, rules = {}, {}
for path in sorted(SKILL.glob("rules/*/*.md")):
    sections[path] = parse(path)
    for rule in sections[path]:
        if rule["id"] in rules:
            problem(path, f"{rule['id']} is used twice")
        rules[rule["id"]] = rule
        for field in ("why", "check"):
            if field not in rule:
                problem(path, f"{rule['id']} has no {field}")
        if rule["level"] == "must" and rule["basis"] in ("practice", "opinion"):
            problem(path, f"{rule['id']} is a must on {rule['basis']}")

prefixes = "|".join(sorted({i.split("-")[0] for i in rules}))
documents = [ROOT / "README.md", *sorted((ROOT / "docs").rglob("*.md")), *sorted(SKILL.rglob("*.md"))]
for path in documents:
    for name in sorted(set(re.findall(rf"\b(?:{prefixes})-\d+\b", read(path))) - set(rules)):
        problem(path, f"mentions {name}, which does not exist")

# Stated counts
total, topics = len(rules), sorted(SKILL.glob("rules/*.md"))
basis = collections.Counter(rule["basis"] for rule in rules.values())
number = r"(\d[\d,]*)"
stated(ROOT / "README.md", rf"{number} rules in {number} topics", total, len(topics))
stated(SKILL / "SKILL.md", rf"{number} rules from", total)
stated(SKILL / "SKILL.md", rf"{number} interface rules in {number} topics", total, len(topics))
for index in topics:
    mine = {path: found for path, found in sections.items() if path.parent == index.with_suffix("")}
    stated(SKILL / "SKILL.md", rf"\| `rules/{index.name}` \| [^|]+ \| {number} \|", sum(map(len, mine.values())))
    for path, found in mine.items():
        row = rf"\| `{re.escape(path.relative_to(SKILL).as_posix())}` \| .+ \| {number} \| {number} \|"
        stated(index, row, len(found), sum(rule["level"] == "must" for rule in found))

how, evidence = ROOT / "docs/how-it-works.md", ROOT / "docs/evidence.md"
for name in ("std", "research", "consensus", "practice", "opinion"):
    stated(how, rf"\| `{name}` \| [^|]+ \| {number} \|", basis[name])
stated(how, rf"{number} of the {number} also give exact values", sum("values" in rule for rule in rules.values()), total)
stated(how, rf"{number} topic indexes", len(topics))
stated(how, rf"{number} section files", len(sections))
rows = re.findall(r"(?m)^- \*\*([A-Z0-9]+-\d+)\*\* \((\w+)\)", read(evidence))
stated(evidence, rf"{number} of the {number} rules", len(rows), total)
for name, label in rows:
    if name in rules and rules[name]["basis"] != label.replace("standard", "std"):
        problem(evidence, f"{name} is labelled {label}, the rule says {rules[name]['basis']}")
for name in sorted({i for i, rule in rules.items() if rule["basis"] in ("std", "research")} - {name for name, _ in rows}):
    problem(evidence, f"{name} has no reference")
tiers = [len(re.findall(r"(?m)^\| .+\]\(https://github\.com/", part)) - part.count("Named in disagreements only")
         for part in re.split(r"(?m)^## ", read(ROOT / "docs/sources.md")) if part.startswith("Tier ")]
stated(how, rf"Of the {number}, {number} are tier A, {number} tier B and {number} tier C", sum(tiers), *tiers)

hosts = collections.Counter(re.sub(r"^www\.", "", host) for host in re.findall(r"\]\(https?://([^/)]+)", read(evidence)))
for host, count in re.findall(r"(?m)^- ([\w.-]+): (\d+) references$", read(ROOT / "docs/sources.md")):
    if int(count) != hosts[host]:
        problem(ROOT / "docs/sources.md", f"states {count} references to {host}, counted {hosts[host]}")

# Copies in floor.md
floor = parse(SKILL / "floor.md")
for rule in floor:
    if rule != rules.get(rule["id"]):
        problem(SKILL / "floor.md", f"{rule['id']} differs from its topic file")
    if rule["level"] != "must":
        problem(SKILL / "floor.md", f"{rule['id']} is not a must")
for name, count in collections.Counter(rule["id"].split("-")[0] for rule in floor).items():
    if count != 2:
        problem(SKILL / "floor.md", f"has {count} {name} rules, not 2")
if len(floor) != 2 * len(topics):
    problem(SKILL / "floor.md", f"has {len(floor)} rules, not two for each topic")

# Front matter
for path in sorted(ROOT.glob("skills/*/SKILL.md")):
    block = re.match(r"---\n(.*?)\n---\n", read(path), re.S)
    pairs = dict(line.split(": ", 1) for line in block[1].splitlines() if ": " in line) if block else {}
    if pairs.get("name") != path.parent.name:
        problem(path, "front matter needs a name that matches the folder")
    description = pairs.get("description", "")
    if not 0 < len(description) <= 1024:
        problem(path, "front matter needs a description of up to 1,024 characters")
    if description[:1] not in "\"'" and (": " in description or " #" in description):
        problem(path, "the description needs quotes, or YAML cannot read it")

# Relative links, and paths written as code in the skill
for path in documents:
    text = re.sub(r"```.*?```|`[^`\n]*`", "", read(path), flags=re.S)
    links = re.findall(r"\]\(([^)\s]+)\)", text)
    if SKILL not in path.parents:  # HTML inside a rule is an example, not a link
        links += re.findall(r"(?:src|srcset|href)=\"([^\"]+)\"", text)
    for link in links:
        target, _, anchor = link.partition("#")
        if re.match(r"\w+:", target):
            continue
        file = path.parent / urllib.parse.unquote(target) if target else path
        if not file.exists():
            problem(path, f"broken link {target}")
        elif anchor and file.suffix == ".md":
            heads = [re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in re.findall(r"(?m)^#+ (.+)$", read(file))]
            if anchor not in heads:
                problem(path, f"broken anchor {target}#{anchor}")
    if SKILL in path.parents:
        for name in re.findall(r"`((?:rules/)?[\w/-]+\.md)`", read(path)):
            if not (SKILL / name).exists():
                problem(path, f"names {name}, which does not exist")

for line in problems:
    print(line)
print(f"{total} rules, {len(topics)} topics, {len(sections)} section files, {len(floor)} in the floor: "
      + (f"{len(problems)} problems" if problems else "all checks pass"))
sys.exit(bool(problems))
