# Contributing

**Every proposal says what it removes.** A new skill probably means merging or retiring another.

## Skill standard
- Frontmatter: `name`, `description`, `license` only, the portable subset of the [Agent Skills format](https://agentskills.io/specification).
- Description: at most 600 characters, English triggers plus `PT:` triggers, and `Not for` to avoid collisions.
- Body: the shared protocol block, then the sections the validator requires. Work instructions, not essays.
- The protocol has one source: [protocol.md](skills/dissect-the-bull/references/protocol.md). Edit it there and run `--fix`.
- A reference file exists only if `SKILL.md` cannot hold it.

## Required tests
```bash
python3 scripts/validate-skills.py --fix
```
A change to behavior also needs its scenarios run, before and after. They call a real model and cost money:
```bash
python3 evals/run.py /tmp/bull-runs ux-typical ux-temptation
```
Grade with the [rubric](evals/rubrics/rubric.md) and report failures too. Never claim a test on an agent you did not run.

## Pull requests
State the problem, the evidence, the cut proposed and the test done.
