---
name: bull-architecture
description: "Use before designing any system or choosing a stack, above all when microservices, queues, Kafka, Kubernetes, caches or event sourcing are asked for, and to audit dependencies or record architecture decisions. PT: qual arquitetura usar, escolher stack, desenhar o sistema, precisa de microsserviço, cortar dependências. Not for database fields and contracts (use bull-data) or line-level code cleanup."
license: MIT
---

# Bull Architecture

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
Essence, skeleton, expected load with its evidence, team size and skills, what already runs, budget. No load evidence: assume small, write the assumption and the number that would change it.

## Process
1. Draw the simplest design that holds the skeleton and the expected load: often one app, one database, one deploy.
2. List up to 10 candidate components and dependencies. Each one that stays names the problem it solves today. The three-slot limit applies to design priorities, not to the dependency count: a dependency stays only if justified, however many that is.
3. For existing systems, map who calls what before proposing removal. Search for dynamic, scheduled and external callers.
4. Cut: services that could be modules, pass-through layers, queues for volume that does not exist, libraries for a few lines of work, abstractions for imagined variation.
5. Write each decision briefly: context, decision, cut alternative, condition to revisit.
6. Never hand-write cryptography, authentication or parsing of hostile input to save a dependency.

## Outputs
Minimal design (short text or small diagram), justified dependency list, decision records in `BULL.md` or the project's existing place.

## Typical cuts
Microservice without independent scaling or ownership need, repository-over-ORM that only forwards, event bus between two functions, cache before a measured slowness, multi-cloud "just in case", plugin system with one plugin.

## Protections
Security boundaries, isolation of sensitive data, backups, logs needed to investigate, a way out of a vendor when the risk is real. Removing a running component needs approval, a rollback and a check of its callers.

## Signs of excess
More services than developers. A diagram that needs a legend. "When we have millions of users". Interfaces with one implementation everywhere.

## Before and after
Before: API gateway, 4 services, queue, cache, admin app, for 60 orders a day.
After: one web app with a protected baker page and one managed database. Queue returns at sustained 10 orders per second.

## Exit criterion
Minimal design that covers every skeleton item, each component and dependency justified, cut alternatives recorded with a condition to revisit.
