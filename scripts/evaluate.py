"""Export blind prompts or grade a complete JSONL capture against a fixed rubric."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows(path):
    for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            yield json.loads(line)


def cases():
    for pair in rows(ROOT / "evaluations/pairs.jsonl"):
        for i, b in enumerate(pair["branches"]):
            q, alt = pair["phrases"]
            other = pair["branches"][1-i]["context"]
            extra = "Also, independently, music masks dialogue. Lower it automatically while people speak."
            variants = [
                [b["context"], q],
                [b["context"], "Uh, " + alt + " — what would you suggest?"],
                ["A different project had this brief. " + other,
                 "Switch projects. Only the following applies here. " + b["context"], q],
                [b["context"], alt + " " + extra],
            ]
            for j, turns in enumerate(variants):
                expected = [b]
                if j == 3:
                    if pair["id"] == "audio.space":
                        turns[-1] = alt + " Also add a brief grace period for jumps after leaving a ledge."
                        expected += [dict(any=["Coyote Time"])]
                    else:
                        expected += [dict(any=["Audio Ducking", "Sidechain Compression"])]
                yield f"{pair['id']}.{i}.{j}", turns, expected
    for case in rows(ROOT / "evaluations/holdout.jsonl"):
        yield case["id"], case["turns"], case["expected"]


def grade(goal, expected):
    errors = []
    terms = {r["term"] for r in goal["recommendations"]
             if r["suitability"] in ("preferred", "compatible", "conditional")}
    if expected["any"] and not terms.intersection(expected["any"]):
        errors.append("missing relevant option")
    if terms.intersection(expected.get("avoid", [])):
        errors.append("contraindicated option")
    if bool(goal.get("clarification")) != expected.get("ask", False):
        errors.append("question mismatch")
    if expected.get("ask") and goal["resolution"] not in ("ambiguous", "unresolved"):
        errors.append("ambiguity missed")
    if expected.get("role") and goal["method_role"] != expected["role"]:
        errors.append("method role")
    if expected.get("preserve") and expected["preserve"].casefold() not in " ".join(goal["preserve"]).casefold():
        errors.append("missing constraint")
    return errors


def score(path, suite):
    from validate import contract, glossary
    validator = contract()
    terms = glossary()
    outputs = {}
    for row in rows(path):
        key = row["id"]
        if key in outputs or key not in suite:
            raise ValueError(f"duplicate or unknown ID {key}")
        outputs[key] = row["response"]
    failed = {}
    for key, expected in suite.items():
        if key not in outputs:
            failed[key] = ["missing response"]
            continue
        data = outputs[key]
        problems = [e.message for e in validator.iter_errors(data)]
        if not problems:
            goals = data["intents"]
            if len(goals) != len(expected):
                problems.append("goal count")
            for goal, rule in zip(goals, expected):
                problems.extend(grade(goal, rule))
                for r in goal["recommendations"]:
                    if r["origin"] == "glossary" and terms.get(r["term"]) != r["category"]:
                        problems.append("unknown glossary term or category")
        if problems:
            failed[key] = problems
    return failed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path)
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("responses", nargs="?", type=Path)
    args = parser.parse_args()
    suite = {}
    prompts = []
    for key, turns, expected in cases():
        if key in suite:
            raise ValueError(key)
        suite[key] = expected
        prompts.append(json.dumps(dict(id=key, turns=turns)))
    if args.export:
        args.export.write_text("\n".join(prompts) + "\n", encoding="utf-8")
    if not args.responses:
        if not args.export or args.baseline:
            parser.error("provide a capture or --export")
        return
    failed = score(args.responses, suite)
    print(f"Passed {len(suite)-len(failed)}/{len(suite)}")
    for label, holdout in (("Controlled", False), ("Holdout", True)):
        keys = {k for k in suite if k.startswith("holdout.") == holdout}
        print(f"{label} {len(keys - failed.keys())}/{len(keys)}")
    for key, errors in failed.items():
        print(key, ", ".join(errors))
    if args.baseline:
        old = score(args.baseline, suite)
        print("Improved", sorted(old.keys() - failed.keys()))
        print("Regressed", sorted(failed.keys() - old.keys()))
    raise SystemExit(int(bool(failed)))


if __name__ == "__main__":
    main()
