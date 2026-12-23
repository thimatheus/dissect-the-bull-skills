# Dissect the Bull Skills

**With AI, adding became free. Removing is still expensive.**

Ten agent skills that make your coding agent understand before it cuts, keep 3 priorities out of 10, remove in layers, protect what is essential, and write every cut down.

[Português (Brasil)](README.pt-BR.md)

## The problem

Ask an agent for a page and you get 30 buttons, 3 menus and an animation. Each addition looks cheap today and costs maintenance, confusion and slow changes later. Removing safely takes understanding, and that is what these skills ask of the agent first.

## Install

Clone the repository, then run one command. Read the skills before installing them, as you should with any third-party skill.

```bash
git clone https://github.com/thimatheus/dissect-the-bull-skills
```

macOS and Linux, inside your project:

```bash
sh dissect-the-bull-skills/install/install.sh --scope project --dir .
```

Windows (PowerShell), inside your project:

```powershell
powershell -ExecutionPolicy Bypass -File dissect-the-bull-skills\install\install.ps1 -Scope project -Dir .
```

- For all your projects: `--scope user` (`-Scope user`).
- Only Claude Code: `--agent claude`. Only the others: `--agent agents`. Default is both.
- One skill: `--skill bull-ux` (`-Skill bull-ux`). Each one works alone.
- Update: `git pull` and run the same command. It replaces the installed skills, including local edits to them, and never touches your `BULL.md`.
- Uninstall: add `--uninstall` (`-Uninstall`). Only folders this installer created are removed.

**By hand:** copy the folders inside `skills/` to `.claude/skills/` (Claude Code) or `.agents/skills/` (Codex, Gemini CLI, Copilot, Cursor), in the project or in your home folder.

## First use

```text
Dissect the bull: where are we and what is the next step?
```
```text
This app is bloated. Simplify it, but propose before deleting anything in use.
```
```text
Dissecar o touro: onde estamos no método e o que dá para tirar daqui?
```
```text
Tenho uma ideia de app. Me ajude a validar antes de codar.
```

To force a skill: `/dissect-the-bull` in Claude Code, `$dissect-the-bull` in Codex (not verified), or name it in your request.

## The ten skills

| Skill | Phase | Call it when |
|---|---|---|
| `dissect-the-bull` | All | You want the next step or a whole-product review |
| `bull-discovery` | Discovery | The problem or user is not proven yet |
| `bull-product` | Product | Scope, backlog or a new feature request |
| `bull-ux` | Experience | Too many screens, taps, fields or words; design that looks generated |
| `bull-architecture` | Architecture | Stack, services, dependencies, abstraction |
| `bull-data` | Data | Tables, fields, contracts, integrations |
| `bull-build` | Build | Implement without excess |
| `bull-quality` | Quality | What to test and what to stop testing |
| `bull-release` | Release | Shipping, rollback, alerts, runbook |
| `bull-evolve` | Evolution | A live product with real usage |

## The protocol in short

1. Understand before removing.
2. Decompose to the basic elements.
3. List up to 10, keep 3, park the rest with a condition to return.
4. Cut in layers: fur, fat, muscle. The skeleton stays.
5. Bull test: is it still the bull?
6. Record the cut.

Priorities turn over. Each has a **done when**. Once met it leaves the list, and you choose what takes the slot. Never a fourth.

On a product people already use, the default is **freeze, not cut**: what is outside the priorities keeps working and gets only fixes. Removal happens only when you ask for it.

Security, accessibility, privacy, legal duties, data integrity and minimum observability are never "fat". Destructive cuts need your approval. These are instructions to an agent, not an enforcement mechanism: review what it changes.

## BULL.md

One file at your project root holds the essence, the 3 priorities, the protected skeleton, every cut with its reason and return condition, and what is parked. It is versioned with your code, so the next session or the next agent does not argue the same things again. See the [template](skills/dissect-the-bull/templates/BULL.md), a [filled example](skills/dissect-the-bull/examples/BULL.example.md) and the [full walkthrough](examples/full-walkthrough/README.md). Existing project? Read the [adoption guide](docs/adopting.md).

## Before and after

Before: home, catalog, product, cart and checkout, 9 taps and 6 fields to reserve bread.
After: one list and a confirm bar, 3 taps. Payment parked until no-shows pass 5%. Labels and cancel confirmation kept.

(Fictional example, not a measured result.)

## Compatibility

Folder discovery checked on 2026-12-22 by running each CLI with probe skills:

| Agent | `.claude/skills` | `.agents/skills` | Behavior tested with these skills |
|---|---|---|---|
| Claude Code 2.1.355 | yes | no | yes, see [results](evals/results/README.md) |
| Codex CLI 0.179.0 | no | yes | no |
| Gemini CLI 0.74.1 | no | yes | no |
| GitHub Copilot CLI 1.0.129 | yes (project) | yes | no |
| Cursor | documented | documented | no, and discovery not run |

Known limits:
- Skills trigger by description. It can miss or over-trigger; name the skill when it matters.
- In our offline check, Codex CLI 0.179.0 listed every skill, built-in ones included, by name and path only, without descriptions. In Codex, name the skill you want.
- Installing to both folders may show duplicates in agents that read both. Use `--agent` to pick one.
- Codex, Gemini and Claude Code limit how much skill description text they load. With many other skills installed, some may be shortened or dropped.
- Gemini CLI asks for consent when it activates a skill.
- `install.ps1` passes in CI on Windows, with PowerShell 7 and Windows PowerShell 5.1.
- `install.sh` passes in CI on Linux and macOS.

Other installers (`npx skills add`, `gh skill install`) can read this layout, but their behavior with this repository is not verified from GitHub.

## Inspiration and credit

The idea came from [a video by Flavia Tozzi](https://www.instagram.com/reel/DhOqI4jxFX8/) about simplification by subtraction, built around Picasso's bull studies. This project is independent: it is not affiliated with or endorsed by the author or her company.

## Related work

Subtraction is not new. Worth reading: [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) (distinctive visual design), [uno-reverse](https://github.com/danicat/skills/blob/main/workflows/uno-reverse/SKILL.md) (contrarian review of designs), [subtract-before-you-add](https://github.com/backnotprop/pstack/blob/main/skills/principle-subtract-before-you-add/SKILL.md) (a sequencing principle), [skills-for-humanity design simplicity](https://github.com/human-avatar/skills-for-humanity/blob/main/docs/design/simplicity.md) (element removal test), [simplicity-lens](https://github.com/xxuejie/simplicity-driven-design-skills) (design review that records decisions) and [Unhobble](https://gist.github.com/dolphin278/20efff99431833e8a3762b4252925c1d) (slimming agent instructions). This project's focus is different: the whole product lifecycle, one shared memory of cuts, and protections that are not negotiable.

## Contributing, license, security

A proposal must say what it removes. A new skill probably means merging or retiring another. See [CONTRIBUTING](CONTRIBUTING.md), [code of conduct](CODE_OF_CONDUCT.md), [security](SECURITY.md), [changelog](CHANGELOG.md). [MIT](LICENSE).
