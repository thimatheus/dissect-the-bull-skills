---
name: bull-ux
description: "Use before changing or creating screens, flows or copy: simplify a UI, reduce clicks and fields, design a page that does not look AI-generated, or when asked to add menus, carousels, popups or animations, look premium, or remove labels or confirmations. PT: simplificar a tela, reduzir cliques, criar o design, não parecer feito por IA, adicionar carrossel ou animação, deixar mais premium, tirar rótulos, remover confirmação. Not for deciding which product features exist (use bull-product) or styling bugs."
license: MIT
---

# Bull UX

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
`BULL.md` main action and user context, the current screens (code, screenshots or description), usage data if any. Without data, say the counts come from reading the interface, not from users.

## Process
1. Trace the main action from entry to done. Count screens, clicks or taps, fields and decisions. This is the "before".
2. Inventory each screen's elements. List up to 10 removal candidates per screen or flow, worst first, and keep only what serves the action, orients the person or protects them.
3. Cut fur first (duplicates, decoration, self-evident text), then fat (menus, modals, options), then shorten muscle (steps, fields, defaults).
4. Merge pages when it helps the person find what matters. Keep separate what the content truly separates. Do not force one page. Preserve or redirect public URLs.
5. Walk the new flow as the person, including empty, loading, error and success states. Count again: the "after".
6. When you create or restyle anything visible, follow [references/design.md](references/design.md): write the design direction before code, reject generic defaults, render and check.
7. Test keyboard and screen reader access to whatever changed, or state that it was not tested.

## Outputs
Main flow in text or prototype, before and after counts, design direction when anything visible changed, screenshots or a note that it was not rendered, cuts in `BULL.md`.

## Typical cuts
Duplicated menu, button competing with the main action, unneeded modal, text explaining the obvious, decorative empty state, animation with no function, fields that can be defaulted or asked later, carousels, popups, badges.

## Protections
Accessibility (labels, contrast, focus order, target size, text alternatives), clear error messages with a way out, confirmation or undo for destructive actions, a way back, price and terms before commitment, consent. Refuse to remove these for looks; if the person insists, require a recorded decision naming the risk and who is excluded or exposed.

## Signs of excess
Two primary buttons on one screen. A tour needed to explain the interface. The same link in header, sidebar and footer. A confirmation for a harmless action. A screen that would serve any other business with the name swapped.

## Before and after
Before: home, catalog, product, cart, checkout: 9 taps, 6 fields.
After: one list with quantity steppers and a confirm bar: 3 taps, 0 fields for a returning customer.

## Exit criterion
The main action completes with a counted before and after, all states handled, protections intact, cuts recorded. For visible changes, also: direction written, every remaining default justified, and the screen checked rendered or declared unverified.
