---
name: bull-evolve
description: "Decide where effort goes on a live product, using real usage. Use after launch to choose what to improve, what to freeze, handle technical debt, revisit parked items, plan the next cycle, or retire a feature the person wants gone. PT: depois do lançamento, o que priorizar no próximo ciclo, ninguém usa isso, congelar funcionalidade, aposentar funcionalidade, dívida técnica, revisar estacionados. Not for products without users yet (use bull-product) or urgent bug fixes."
license: MIT
---

# Bull Evolve

On a live product the default is to freeze, not to remove.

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
`BULL.md`, usage data for the main action and kept features, support requests, costs, incidents. No data: priorities and freezing need none; anything beyond that starts with the smallest measurement.

## Process
1. Measure real use of the main action and each kept feature. State period and source. Low use does not mean useless: check rare but critical (export, account deletion, recovery) and users who depend on it, including assistive technology users.
2. Check which priorities are met and run the Priority cycle. List up to 10 candidates for the open slots and recommend by evidence. Everything else in use is frozen, and recorded as such when it is worth naming.
3. Retire only what the person asks to remove. Then: who is affected, notice, deadline, data export, rollback, and approval before removing. If usage is low and they did not ask, report the number and recommend freezing.
4. Pay debt that hurts (slows changes, causes incidents). Refuse imagined debt.
5. Review parked and frozen items: did a return condition happen? Does a frozen item now serve a priority?
6. Compare past cuts with their numbers. Restore only what evidence asks for. Set the next dissection date.

## Outputs
Prioritized evolution cycle, frozen list, plan for any retirement the person asked for, `BULL.md` updated with real data and the next review date.

## Typical cuts
Mostly cuts of effort: new variants of a little-used feature, imagined debt, a redesign of a frozen screen. Removal only on request or for verified dead code and finished experiment flags.

## Protections
Never remove anything in use without notice, deadline, data export where it applies, and approval. Legal retention outlives the feature.

## Signs of excess
Effort spread over everything in use. New features while priorities are unmet. Improving something because it exists, not because it serves a priority.

## Before and after

Before: "Let's add referrals, stories and a points program, and polish every screen."
After: one fix to slow order loading gets the effort, referrals stays parked, favorites is frozen (2 of 180 users) and keeps working.

## Exit criterion

Met priorities closed, up to 3 open ones each with a done when, the rest frozen or parked, nothing in use removed unless the person asked and approved, next dissection dated.
