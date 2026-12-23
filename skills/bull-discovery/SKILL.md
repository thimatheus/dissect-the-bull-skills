---
name: bull-discovery
description: "Cut the problem, audience and hypotheses before any code exists. Use for a new idea, unclear user or problem, choosing what to validate first, planning user interviews or a smallest test. PT: tenho uma ideia de app, validar ideia, quem é o usuário, qual problema resolve, quais hipóteses testar primeiro. Not for choosing features of an already validated product (use bull-product)."
license: MIT
---

# Bull Discovery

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
The idea, who the person thinks has the problem, any evidence (conversations, data, their own experience). With no evidence, say so plainly and treat everything as hypothesis. Do not invent interviews, numbers or market facts.

## Process
1. Separate the problem from the solution in disguise. "People need an app for X" is a solution; "people lose Y when doing X" is a problem.
2. Name one specific user and context. "Everyone" is not a user.
3. Write what they do today instead, and what it costs them.
4. List up to 10 hypotheses (problem, frequency, willingness to change or pay, channel). Keep the 3 that would kill the product if false and have the weakest evidence.
5. For each of the 3, define the smallest test: what to do, who with, how many, and the result that sustains or drops it, decided before running.
6. Write the essence in one sentence and run the bull test.

## Outputs
In `BULL.md`: essence, user and context, main action, 3 hypotheses with tests (sections 4 and 10), parked hypotheses and audiences.

## Typical cuts
Generic audience, rare use case, second persona "for later", market sizing that changes no decision, interview questions whose answer changes nothing, a prototype where a conversation would answer.

## Protections
Do not drop a user group because it is inconvenient if exclusion is about accessibility or legal duty. Do not collect personal data from research subjects beyond need, or without consent. Weak evidence means test, not build and not kill.

## Signs of excess
Three personas before one conversation. Hypotheses that no result could disprove. A feature list inside a discovery document.

## Before and after
Before: "A food app for food lovers with recipes, reservations, delivery and reviews."
After: "Regulars of one bakery miss out on bread that sells out early. Test: a paper reservation list for one week; sustained if 15 regulars use it twice."

## Exit criterion
One-sentence essence, one specific user, 3 hypotheses each with a test and a pass or fail line, and the others parked. Without this, do not call discovery done. If the person chooses to build anyway, record it as their decision with the risk.
