# Game Dev Intent Skill · 0.2.0

A provider-neutral advisory skill for translating everyday feedback into game development and 3D production options. It uses conversation history and evidence from the active project. The host supplies access to those sources and controls any execution.

## Quick start

```sh
git clone https://github.com/itsZapp/game-dev-intent-skill.git game-dev-intent
cd game-dev-intent
```

Install the **game-dev-intent** directory with your host's skill installer. For other models supply [SKILL.md](SKILL.md) as instructions and make the relative references retrievable. No model API, engine plugin or Python dependency is needed for advice.

> “Make it feel heavier. Keep the jump arc exactly the same.”

Preserve the trajectory. Check the landing frame against the footstep sound and recovery pose. If contact sounds identical on wood and stone, try **Surface-Based Footsteps** (20, audio) to select impact sounds from the contacted material. This adds asset work. Replay the same jump on both surfaces and verify that the sound changes while airtime stays fixed. If the concern is the takeoff pose, inspect **Anticipation** (33, animation) instead.

## What changed since 0.1.0

- [Scope and speech](references/context-resolution.md) handles corrections, temporary overrides, rejections and the difference between suggestions and requirements.
- [Human outcomes](references/outcomes.md) contrasts 40 pairs of situations. [General](references/intent-registry.md) and [specialist](references/specialist.md) cues link all 817 terms across 36 categories, including 12 new categories from game feel to procedural design. Coverage measures links, not interpretation accuracy.
- [Compatibility and ranking](references/context-and-compatibility.md) separates project constraints, evidence, technical readiness and trade-offs.
- **Breaking structured-output change.** Replace the old global intent, resolution, assumptions, clarification and recommendations with ordered `intents[]` entries. Map unsupported methods to pending compatibility or a documented incompatibility on the option. Use `context[]` for scoped facts and keep `execution_allowed` false. Read the [schema](references/output-schema.json) and [example](examples/early-jump.json) before upgrading integrations. Some glossary terms moved to their owning categories. Resolve category by canonical term.

## Verify the repository

Use Python 3.10+ in an isolated environment. The development dependency checks Draft 2020-12 schemas.

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python scripts/test_skill.py
python scripts/evaluate.py --export prompts.jsonl
```

Validation checks glossary integrity, links, schema and case definitions. Unit tests use synthetic fixtures to check acceptance and rejection. The original [12 examples](evaluations.jsonl) remain manual regression notes.

## Measure model behavior

The export contains 320 controlled cases (40 pairs × two contexts × four variants) and 12 separately authored [holdouts](evaluations/holdout.jsonl). The controlled cases deliberately mirror the outcome guide to check retrieval, paraphrasing, project switches and multi-goal handling. Holdouts are public. Use private examples for independent estimates of generalization.

1. For each case start a fresh session. Feed only the ordered turns to the model, keeping the ID outside the prompt. Exclude evaluation files, fixtures and expected answers from retrieval. Ask for the 0.2.0 contract in request order, with a human available to answer. Use two-digit category IDs and canonical names. Keep the same schema and glossary vocabulary available in both runs.
2. Collect one JSON object per line with fields `id` and `response`, where response is the parsed handoff object. Compare the same model, tools and settings with and without skill instructions and intent references. Record model version and settings alongside captures.
3. Run `python scripts/evaluate.py skilled.jsonl --baseline baseline.jsonl`. Missing answers fail, duplicate or unknown IDs are errors. Exit status is nonzero for any failed skilled case. Omit the baseline for a single capture.
4. Review the reasons manually. The scorer checks schema, goal count, canonical category, required alternatives, forbidden active options, clarification and selected constraints or method roles. Constraint checks use literal fragments. It cannot judge prose quality, establish causality or prove engine compatibility. Inspect false positives, missed constraints, unnecessary questions, ranking and acceptance tests. Report controlled and holdout results separately.

The repository does not send prompts to providers. Running the tests alone produces no model benchmark.

## Contributing

Keep each glossary row to term, purpose and description under its category. Add a human cue, contrasting evidence and regression cases. Check technical claims against the actual target and retain approved constraints. Distributed under the [MIT license](LICENSE).
