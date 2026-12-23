---
name: bull-build
description: "Use when implementing code and the request risks excess: build lean, avoid over-engineering, or add plugins, config, abstraction or multiple backends for the future; also to delete dead code before adding. PT: implementar sem exagero, só o necessário, sistema de plugins, preparar para o futuro, apagar código morto. Not for ordinary bug fixes or small edits, interface decoration (use bull-ux) or choosing scope (use bull-product)."
license: MIT
---

# Bull Build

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
`BULL.md` essence, priorities, skeleton and parked list; the task; the codebase conventions. A task that contradicts them: say so before coding. No `BULL.md` and a small task: just build it small.

## Process
1. Re-read priorities and skeleton. Tie the change to one of them.
2. Look for what already does the job: code in the repo, the standard library, the platform, an installed dependency. Reuse before creating.
3. Remove dead code in the path you touch, after checking it is dead. Keep removal separate and reviewable.
4. Make the smallest change that works end to end. One function, one job. Clear names. Handle errors where the person feels them.
5. Write or run tests for the skeleton paths you touched, and run them.
6. Report what you built, what you deliberately did not build, and what you could not verify.

For a new app, build the main action end to end first, then stop and show it.

## Outputs
Working code, passing skeleton tests, record in `BULL.md` of what was cut or refused (only if relevant).

## Typical cuts
New library without proven need, new layer without real pain, config option without a second use, generic code for one case, feature behind a permanent flag, sample data screens, a README nobody requested.

## Protections
Input validation at trust boundaries, authorization checks, error handling that prevents data loss, accessibility of what you build, logs for failures. "Less code" never justifies removing these.

## Signs of excess
The diff is larger than the request. New folders for one file. Options no caller passes. TODOs for features nobody approved.

## Before and after
Before: asked for "cancel order", got a state machine library, a notification service and an admin log screen.
After: one endpoint, an ownership check, a confirmation step, two tests.

## Exit criterion
The change works (run it; show the output), skeleton tests pass, nothing outside the request was added, and anything untested is named.
