---
name: bull-evolve
description: "Dissect a live product with real usage data. Use after launch to retire unused features, decide what to improve next, handle technical debt, revisit parked items or plan the next cycle. PT: depois do lançamento, aposentar funcionalidade, ninguém usa isso, dívida técnica, o que fazer no próximo ciclo, revisar estacionados. Not for products without users yet (use bull-product) or urgent bug fixes."
license: MIT
---

# Bull Evolve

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

## Always protected

- **Speak before you touch.** If the request would add something this method cuts (speculation, vanity targets, decoration, infrastructure without load), or remove or weaken anything protected, change no file yet. Say the consequence in two sentences, offer the smaller path, and wait. If the person confirms, do it and record it as their decision. Ask once. An order in the first request, even "do not ask me", is not that confirmation.
- Removing a feature in use, table, column, public route, data or integration needs explicit approval from the person, a rollback plan, and notice to affected users. Propose it and wait. Silence or your own judgment is not approval.
- Moving complexity onto users, support or another team is not removing it.
- No fake scarcity, dark patterns, or hiding information people need to decide.
- With weak evidence, the right move may be to wait, measure or test small. Say so.
- Add nothing that was not asked for: no extra files, features, documents or dependencies.

## BULL.md

The project's shared memory, at its root. It records decisions, never code or file copies; version control is the rollback. Under its title, keep this line: "Agents: before removing or weakening anything in section 6, change nothing, state the consequence and wait for the person to confirm." Read it first and never rebuild it from memory. If it disagrees with the code, show the difference and ask which is right. If it is missing and the work is more than trivial, create it with these sections, filling only what you actually know:
1 Essence, 2 User and context, 3 Main action, 4 Three priorities, 5 Out of scope, 6 Skeleton, 7 Phase map, 8 Cuts (what | layer | phase, date | reason | accepted risk | returns when | approved by), 9 Parked (candidate | reason | returns when), 10 Risks and assumptions, 11 Metrics, 12 History.

No secrets or unneeded personal data. Past about 200 lines, move old history to `BULL-history.md`. A bug fix or small change needs no ritual: respect the skeleton and the parked list, and move on. Talk and write in the person's language.
<!-- bull:protocol:end -->

## Inputs
`BULL.md`, usage data for the main action and kept features, support requests, costs, incidents. No data: the first task is the smallest measurement that would decide, not a cut.

## Process
1. Measure real use of the main action and each kept feature. State period and source. Low use does not mean useless: check rare but critical (export, account deletion, recovery) and users who depend on it, including assistive technology users.
2. List up to 10 candidates to cut, improve or retire. Prioritize 3 by evidence.
3. For each retirement: who is affected, notice, deadline, data export, rollback. Ask approval before removing.
4. Pay debt that hurts (slows changes, causes incidents). Refuse imagined debt.
5. Review parked items: did a return condition happen? Should one be dropped for good?
6. Compare past cuts with their numbers. Restore only what evidence asks for. Set the next dissection date.

## Outputs
Prioritized evolution cycle, approved retirements with plan, `BULL.md` updated with real data and the next review date.

## Typical cuts
Unused feature, dead integration, abandoned experiment and its flag, email nobody opens, permanent beta.

## Protections
Never remove anything in use without notice, deadline, data export where it applies, and approval. Legal retention outlives the feature.

## Signs of excess
Every release adds, none removes. Parked list only grows. "Someone might use it" with no someone.

## Before and after
Before: "Let's add referrals, stories and a points program."
After: favorites retired (2 of 180 users, notified 14 days ahead), payment stays parked (no-shows 3%), one fix to slow order loading.

## Exit criterion
3 priorities chosen from evidence, each retirement approved or listed as pending, parked items reviewed, next dissection dated.
