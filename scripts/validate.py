from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
refs = root / "references"
terms = set()
categories = set()
count = 0
for path in sorted(refs.glob("glossary*.md")):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            categories.add(line.split()[1])
        if line.startswith("| ") and not line.startswith("| Term |"):
            cells = [x.strip() for x in line.strip("|").split("|")]
            assert len(cells) == 3 and all(cells), (path, line)
            terms.add(cells[0])
            count += 1
assert categories == {f"{i:02}" for i in range(1, 25)}, categories
missing = []
for line in (refs / "intent-registry.md").read_text(encoding="utf-8").splitlines():
    if " → " in line:
        for term in line.split(" → ", 1)[1].split(";")[0].split(", "):
            if term.strip() not in terms:
                missing.append(term.strip())
assert not missing, sorted(set(missing))
json.loads((refs / "output-schema.json").read_text(encoding="utf-8"))
tests = [json.loads(x) for x in (root / "evaluations.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
assert all({"prompt", "context", "expect"} <= t.keys() for t in tests)
print(f"Validated {len(categories)} categories, {count} glossary rows, {len(tests)} evaluation cases and all intent references.")
