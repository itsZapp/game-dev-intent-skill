"""Check repository integrity. Run evaluate.py separately to grade model output."""
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def contract():
    schema = json.loads((REF / "output-schema.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def glossary():
    terms, categories = {}, set()
    for path in sorted(REF.glob("glossary*.md")):
        category = None
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                category = line.split()[1]
                check(category not in categories, category)
                categories.add(category)
            elif line.startswith("| ") and not line.startswith("| Term |"):
                cells = [x.strip() for x in line.strip("|").split("|")]
                check(category and len(cells) == 3 and all(cells), (path, line))
                check(cells[0] not in terms, cells[0])
                terms[cells[0]] = category
    check(categories == set(terms.values()) == {f"{i:02}" for i in range(1, 37)}, categories)
    return terms


def main():
    from evaluate import cases, rows
    terms, linked = glossary(), set()
    for name in ("intent-registry.md", "specialist.md", "outcomes.md"):
        for line in (REF / name).read_text(encoding="utf-8").splitlines():
            for cell in line.split("|"):
                if " → " in cell:
                    cue, choices = cell.split(" → ", 1)
                    check(cue.strip(), line)
                    if choices.startswith("Ask "):
                        continue
                    linked.update(choices.split(";")[0].strip().split(", "))
    check(linked == set(terms), (linked - terms.keys(), terms.keys() - linked))
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    check("Version 0.2.0" in skill, "version")
    for path in re.findall(r"\]\((references/[^)]+)\)", skill):
        check((ROOT / path).is_file(), path)
    contract()
    legacy = list(rows(ROOT / "evaluations.jsonl"))
    check(legacy and all({"prompt", "context", "expect"} <= t.keys() for t in legacy), "legacy cases")
    ids = set()
    for key, turns, expected in cases():
        check(key not in ids and turns and all(turns) and expected, key)
        ids.add(key)
        for rule in expected:
            wanted, banned = set(rule["any"]), set(rule.get("avoid", []))
            check(wanted or rule.get("ask"), key)
            check(not wanted & banned and (wanted | banned) <= terms.keys(),
                  (key, (wanted | banned) - terms.keys()))
    print(f"36 categories, {len(terms)} unique terms, {len(linked)} linked, "
          f"{len(ids)} runnable cases, {len(legacy)} legacy examples")


if __name__ == "__main__":
    main()
