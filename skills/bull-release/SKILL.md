---
name: bull-release
description: "Cut the path to production and operate without theater. Use to set up or slim deployment, CI/CD pipelines, approvals, monitoring, alerts, dashboards, runbooks, backups or rollback. PT: colocar em produção, enxugar o pipeline, deploy, rollback, alertas demais, runbook, monitoramento mínimo. Not for running an already defined deploy command, or for application code."
license: MIT
---

# Bull Release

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
How it ships today, who can ship, incidents, current alerts and dashboards, hosting, backup state. Do not deploy, change production or delete pipelines while analyzing.

## Process
1. Write the path from commit to user, and the path back.
2. List up to 10 delivery and operation items. Keep the 3 that reduce the most real risk; skeleton items (backup, secrets, rollback, failure alert) are required besides them.
3. Cut: manual steps with no reason, approvals nobody reads, dashboards nobody opens, noisy alerts, documents that do not help during an incident.
4. Make delivery repeatable: one command or one button.
5. Test rollback and backup restore. If you cannot, mark them untested; do not claim them.
6. Write the one-page runbook: how to ship, how to roll back, where to look, who to call.

## Outputs
Delivery another person can run, rollback result, one-page runbook, cuts in `BULL.md`.

## Typical cuts
Third staging environment, double approval for a text change, alert that fires daily and is ignored, per-metric dashboards, release notes nobody reads.

## Protections
Tested backup, secrets outside code, reversible migration or contingency plan, notice for user-affecting changes, a signal that warns before users do, legally required approvals and records. Never weaken these to ship faster.

## Signs of excess
Release needs a meeting. Alerts muted. Only one person knows how to deploy. A runbook longer than the incident.

## Before and after
Before: 11 manual steps, 40 alerts, rollback never tried.
After: push to main deploys; previous version restored with one command (tested); 2 alerts: orders failing, site down.

## Exit criterion
Someone else can ship and roll back using the runbook, rollback and restore were actually tested (or the person accepted the risk in writing), and minimum alerting exists.
