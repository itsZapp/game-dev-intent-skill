"""Regression tests for the handoff contract and offline scoring."""
import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from evaluate import cases, grade, score
from validate import ROOT, contract, glossary


class SkillTests(unittest.TestCase):
    def setUp(self):
        self.validator = contract()
        self.data = json.loads((ROOT / "examples/early-jump.json").read_text(encoding="utf-8"))
        self.goal = self.data["intents"][0]
        self.option = self.goal["recommendations"][0]

    def test_example_and_authorization(self):
        self.validator.validate(self.data)
        self.data["execution_allowed"] = True
        self.assertFalse(self.validator.is_valid(self.data))

    def test_blank_and_missing_evidence(self):
        for change in (dict(outcome="  "), dict(evidence=[]), dict(diagnostics=[]),
                       dict(method_role="mandatory"), dict(resolution="strongly_inferred")):
            with self.subTest(change=change):
                self.assertFalse(self.validator.is_valid(dict(self.data, intents=[dict(self.goal, **change)])))

    def test_external(self):
        self.option.update(origin="external_verified", source=" ")
        self.assertFalse(self.validator.is_valid(self.data))
        self.option.update(origin="external_unverified", source="User proposal", compatibility="pending")
        self.assertFalse(self.validator.is_valid(self.data))
        self.option.update(suitability="conditional")
        self.validator.validate(self.data)

    def test_mixed_goals(self):
        second = dict(self.goal, outcome="Resolve VSM", resolution="unresolved",
                      recommendations=[], clarification=" ")
        self.data["intents"].append(second)
        self.assertFalse(self.validator.is_valid(self.data))
        second["clarification"] = "Do you mean shadow pages or filtering depth moments?"
        self.validator.validate(self.data)
        del second["clarification"]
        self.assertFalse(self.validator.is_valid(self.data))
        second["conditional_paths"] = ["For pages consider virtual maps.", "For moments consider variance mapping."]
        self.validator.validate(self.data)
        second["recommendations"] = [self.option]
        self.assertFalse(self.validator.is_valid(self.data))

    def test_wrong_branch(self):
        self.assertFalse(grade(self.goal, dict(any=["Input Buffering"])))
        self.assertTrue(grade(self.goal, dict(any=["Coyote Time"])))
        bad = deepcopy(self.goal)
        bad["recommendations"].append(dict(self.option, term="Gravity"))
        self.assertTrue(grade(bad, dict(any=["Input Buffering"], avoid=["Gravity"])))

    def test_complete_capture(self):
        # Synthetic fixtures test scoring mechanics only, never model quality.
        lookup = glossary()
        suite, lines = {}, []
        for key, _, rules in cases():
            suite[key] = rules
            goals = []
            for rule in rules:
                goal = deepcopy(self.goal)
                if rule.get("ask"):
                    goal.update(resolution="ambiguous", clarification="Which target?", recommendations=[])
                else:
                    term = rule["any"][0]
                    goal["recommendations"][0].update(term=term, category=lookup[term])
                if rule.get("role"):
                    goal.update(method_role=rule["role"], method="User suggestion")
                if rule.get("preserve"):
                    goal["preserve"] = [rule["preserve"]]
                goals.append(goal)
            lines.append(json.dumps(dict(id=key, response=dict(self.data, intents=goals))))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "capture.jsonl"
            path.write_text("\n".join(lines), encoding="utf-8")
            self.assertEqual(score(path, suite), {})
            path.write_text(lines[0], encoding="utf-8")
            self.assertEqual(len(score(path, suite)), len(suite)-1)
            path.write_text(lines[0] + "\n" + lines[0], encoding="utf-8")
            with self.assertRaises(ValueError):
                score(path, suite)


if __name__ == "__main__":
    unittest.main()
