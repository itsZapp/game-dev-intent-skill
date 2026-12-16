# Game Dev Intent Skill

A provider-neutral skill for translating human creative requests into context-aware game development and 3D production recommendations.

**Version 0.1.0 — initial public draft.** It is an advisory skill, not an engine plugin or a trained model.

## Usage

Clone:

```sh
git clone https://github.com/itsZapp/game-dev-intent-skill.git
```

For a host supporting Agent Skills, install the repository folder using that host's documented skill mechanism. For other LLMs, supply SKILL.md as instructions and expose the references as retrievable context. No specific provider or engine is required. Project context must be supplied by the host; the skill cannot independently guarantee persistence.

## Contents

- SKILL.md — interpretation, context preservation, recommendation and failsafe rules.
- references/glossary.md — categories 01–06.
- references/glossary-07-12.md — categories 07–12.
- references/glossary-13-18.md — categories 13–18.
- references/glossary-19-24.md — categories 19–24.
- references/intent-registry.md — nested semantic intent examples.
- references/context-and-compatibility.md — context and compatibility gates.
- references/output-schema.json — structured advisory output contract.
- evaluations.jsonl — behavioral evaluation examples.
- scripts/validate.py — structural checks for glossary and intent references.

## Example

"Make the lighting better and add more shadows" in a static low-poly scene may lead to baked GI, lightmaps and contact shading. In a dynamic high-fidelity desktop scene it may instead lead to dynamic GI and compatible shadow techniques. Neither is automatically appropriate without checking scene, renderer and budget.

## Validation

Run `python scripts/validate.py` from the repository root. Structural validation is not a substitute for actual cross-model evaluation or engine benchmarking.

## Contributing

Use canonical glossary terms, preserve artistic constraints, provide evidence for version-specific compatibility, and add tests for ambiguity, regressions and context changes. Do not add blanket claims that a technique always improves quality or performance.
