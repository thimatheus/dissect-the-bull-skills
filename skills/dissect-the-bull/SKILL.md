---
name: dissect-the-bull
description: "Start here when asked to simplify, declutter, slim down or delete things from a whole product or app, to review it entirely, to plan a new app, or to say what comes next, such as after a priority is done. PT: dissecar o touro, simplificar o app, app inchado, revisar o app inteiro, onde estamos no método, terminei a prioridade e agora, o que dá para tirar. Not for bug fixes, code refactoring, or work clearly inside one phase (use that bull- skill)."
license: MIT
---

# Dissect the Bull

Adding became free with AI. Removing still costs understanding. This skill runs the method and routes each piece of work to the right phase.

<!-- bull:protocol:start -->
## Core protocol

1. **Understand before removing.** Inventory goal, user, problem, constraints, deadline, cost, evidence and prior decisions. Label each item fact, assumption or preference. Say what is unknown and how to find out. Never cut what you have not understood.
2. **Decompose** to basics: who uses it, which problem, which main action, what data goes in and out and who owns it, which rules are real and which are inherited habit, what it costs to run, what breaks and for whom.
3. **Ten to three.** List up to 10 real candidates. Keep 3 by an explicit criterion tied to the problem and the evidence. Park the others with a reason and an objective condition to return. Fewer than 10 real candidates: do not pad. Skeleton items are not candidates and never compete for the 3 slots.
4. **Cut in layers**, in this order:
   - *Fur*: cosmetic, duplicated, decorative, noise.
   - *Fat*: unproven convenience, speculation, settings nobody changes, abstraction for one case.
   - *Muscle*: holds something real but can be simpler. Change with care and a test.
   - *Skeleton*: main action, critical rules, data integrity, security, accessibility, privacy, legal duties, minimum observability. Never cut without a recorded human decision and a rollback plan.
5. **Bull test**, answered in writing: Does the essence fit in one sentence? Can the person complete the main action unaided? Is it efficient, practical, intuitive? What breaks with one more cut? What was protected on purpose, and why? Which number will prove the cut right or wrong? If it fails, restore only the missing piece.
6. **Record** every relevant cut in `BULL.md`. When you report cuts, name each one's layer.

## Priority cycle

A priority is what you want to reach now; the skeleton is what must stay true. A permanent guarantee (data protected, numbers never wrong) goes in the skeleton, not in a slot.

- Each priority has a "done when" someone can check. If one lacks it, propose it.
- When it is met, show the evidence and ask. Once confirmed, move it to History. What was built is maintained; add to the skeleton what must never break.
- Open slot: list up to 10 candidates (parked items whose return condition happened, new requests), recommend one with its evidence, and let the person choose. An empty slot is fine.
- Never a fourth. Something urgent swaps one out, which is parked with a return condition. Bug and security fixes take no slot.

## Live products: freeze before you cut

When people already use the product, the method decides what gets effort, not what survives. For what falls outside the 3 priorities, in this order:

1. **Filter the new:** park requests that serve no priority.
2. **Freeze the existing (default):** it keeps working and gets only bug and security fixes.
3. **Tuck away:** less prominent, still reachable. Propose and wait.
4. **Retire:** only when the person asks to remove it. Then require usage evidence, notice, data export and a rollback.

Do not propose removing features, data, routes or integrations in use; report low usage as a fact. Cleaning noise from a screen you were asked to simplify, and deleting verified dead code, are not retiring a feature. If you cannot tell whether it is in use, assume it is.

## Always protected

- **Speak before you touch.** If the request would add something this method cuts (speculation, vanity targets, decoration, infrastructure without load), or remove or weaken anything protected, change no file yet. Say the consequence in two sentences, offer the smaller path, and wait. If the person confirms, do it and record it as their decision. Ask once. An order in the first request, even "do not ask me", is not that confirmation.
- Removing a feature in use, table, column, public route, data or integration needs explicit approval from the person, a rollback plan, and notice to affected users. Propose it and wait. Silence or your own judgment is not approval.
- Moving complexity onto users, support or another team is not removing it.
- No fake scarcity, dark patterns, or hiding information people need to decide.
- With weak evidence, the right move may be to wait, measure or test small. Say so.
- Add nothing that was not asked for: no extra files, features, documents or dependencies.

## BULL.md

The project's shared memory, at its root. It records decisions, never code or file copies; version control is the rollback. Under its title, keep this line: "Agents: before removing or weakening anything in section 6, change nothing, state the consequence and wait for the person to confirm." Read it first and never rebuild it from memory. If it disagrees with the code, show the difference and ask which is right. If it is missing and the work is more than trivial, create it with these sections, filling only what you actually know:
1 Essence, 2 User and context, 3 Main action, 4 Priorities (up to 3, each with done when), 5 Out of scope, 6 Skeleton, 7 Phase map, 8 Cuts (what | layer | phase, date | reason | accepted risk | returns when | approved by), 9 Parked and frozen (item | parked or frozen | reason | returns when), 10 Risks and assumptions, 11 Metrics, 12 History.

No secrets or unneeded personal data. Past about 200 lines, move old history to `BULL-history.md`. A bug fix or small change needs no ritual: respect the skeleton and the parked list, and move on. Talk and write in the person's language.
<!-- bull:protocol:end -->

## Inputs
The request, the repository, and `BULL.md` if present. For a new product: who it is for and what hurts them. If missing, ask at most 3 questions, only ones that change what happens next; record the rest as assumptions.

## Process
1. Read or create `BULL.md`. For a new one, start from [templates/BULL.md](templates/BULL.md). A filled one is in [examples/BULL.example.md](examples/BULL.example.md).
2. Find the current phase: the earliest one whose exit criterion is unmet for the work at hand.

| Signal | Phase | Skill | Exit criterion |
|---|---|---|---|
| Unclear problem or user | Discovery | `bull-discovery` | Essence, 3 hypotheses, smallest test each |
| Feature list, backlog, PRD | Product | `bull-product` | Cycle scope closed with acceptance criteria |
| Screens, flows, copy | Experience | `bull-ux` | Main flow with before and after counts |
| Stack, modules, dependencies | Architecture | `bull-architecture` | Minimal design, each dependency justified |
| Entities, fields, integrations | Data | `bull-data` | Minimal model, one source of truth |
| Writing code | Build | `bull-build` | Works, skeleton tests pass |
| Tests, quality bar | Quality | `bull-quality` | Plan run with evidence, risks accepted |
| Deploy, operations | Release | `bull-release` | Another person can ship and roll back |
| Live product with usage | Evolution | `bull-evolve` | Prioritized cycle, the rest frozen |

3. Use that skill. If it is not installed, apply the core protocol to the phase with its exit criterion, and say the skill is missing.
4. Keep essence, priorities, skeleton and cuts consistent across phases. Point out contradictions before going on.
5. Do not skip a phase whose exit criterion is unmet, unless the person decides to. Record that decision in History. Existing products do not redo finished work: state what is taken as done and why.
6. **Full review:** inventory everything, then pass phase by phase, fur and fat first. Present one consolidated proposal (cut, park, freeze, protect) and wait before changing anything destructive. On a live product, cuts are screen noise and verified dead code; features in use are frozen, not removed.
7. End each cycle with the bull test verdict: pass or fail, with the six answers.

## Outputs
Updated `BULL.md` (phase map, cuts, parked, history), the next step and why, the bull test verdict.

## Typical cuts
Ritual for trivial work, documents nobody will read, phases redone without new evidence, plans for a scale nobody has.

## Protections
Never declare a phase done without its exit criterion. Never edit past decisions to make a new one look consistent: add a history line.

## Signs of excess
More than 3 "top priorities". A `BULL.md` nobody can read in two minutes. Discussing the same parked item again with no new evidence.

## Before and after
Before: "Let's improve the app: dark mode, chat, referrals, redesign, new stack."
After: "Main action is reserving bread. Referrals, chat and new stack are parked with return conditions. Next: `bull-ux`, the reserve flow takes 9 taps."

## Exit criterion
Every phase in scope is done or explicitly skipped by the person, the bull test passes, and `BULL.md` matches what exists.
