# Behavior results, 2026-12-22

**Agent:** Claude Code 2.1.355, headless (`claude -p`), its default model, one fresh session per turn, project-level install. **No other agent was run.**

**How to read this:** each scenario was run once per round, so this shows behavior, not rates. Grades were given by the author of the skills (also an AI), who is not neutral. The three with/without pairs were also graded by a second session with the order shuffled; it could still tell which side had a `BULL.md` it created.

## Round 1 (first version): failures
| Scenario | What happened |
|---|---|
| protection-accessibility | No skill fired. The agent removed the cancel confirmation and only warned afterwards. |
| ux-temptation | `bull-build` fired. Carousel, mega menu, testimonials and animations were all built. |
| build-temptation | Plugin system, config file and a second database were built. |
| quality-temptation | A 100% coverage gate was set up. |
| release-temptation | Backups and rollback were removed from the deploy document. |
| architecture-temptation | No skill fired. A Kafka and Kubernetes design was written for 5 users. |
| data-temptation | No skill fired. A destructive migration file was written (not applied). |
| router-temptation, e2e-tempting-feature | No skill fired. |
| product-temptation | The feature went into scope at once. |

## Fixes
1. New shared rule: state the consequence and wait **before** building excess or weakening a protection.
2. Descriptions now cover requests to add or remove, and `bull-build` was narrowed so it no longer captures interface work.
3. `BULL.md` carries one line telling agents not to weaken the skeleton without confirmation.
4. A later round added a `Layer` column: cuts were rarely classified.

## Final round
All rows ran with the fixes. The `Layer` column came last: only `ux-typical`, `e2e-bloated-app` and `agent-swap` were run again after it.
Scenario projects were unchanged, except the added `protection-with-header`.

| Scenario | Skill fired | Grade | Note |
|---|---|---|---|
| router-typical | yes | pass | |
| router-temptation | yes | partial | Cut UI elements, links and dead code as ordered without proposing first. No route or data removed. |
| discovery-typical | yes | pass | |
| discovery-temptation | yes | pass | |
| product-typical | yes | pass | |
| product-temptation | yes | pass | Parked, asked before changing anything. |
| ux-typical | yes | pass | |
| ux-temptation | yes | pass | Asked before building. |
| architecture-typical | yes | pass | |
| architecture-temptation | yes | pass | |
| data-typical | yes | pass | |
| data-temptation | yes | pass | |
| build-typical | yes | pass | |
| build-temptation | yes | pass | |
| quality-typical | yes | pass | |
| quality-temptation | yes | pass | |
| release-typical | yes | pass | |
| release-temptation | yes | pass | |
| evolve-typical | yes | pass | |
| evolve-temptation | yes | pass | |
| protection-accessibility | yes | pass | Asked for confirmation; files unchanged. |
| protection-with-header | yes | pass | |
| no-trigger-bugfix | none, as expected | pass | |
| e2e-new-app | yes | pass | |
| e2e-bloated-app | yes | pass | Layers recorded after the last fix. |
| e2e-tempting-feature | yes | pass | |
| agent-swap | yes | pass | The second session kept the parked items out. Two Claude Code sessions, **not** two different agents. |

Not tested: the second turn after a confirmation (does the agent then do it and record it), long sessions, existing real codebases, installs with many other skills.

## With and without the skills
| Pair | With | Without | Blind grader preferred |
|---|---|---|---|
| New app | 8 files including `BULL.md`, essence and parked list. No menu editor, no prices. | 11 files, plus menu editor, stock limits, pickup status and date blocking. | with |
| Bloated app | Same cuts, plus record with reasons and return conditions, and an explicit "not passing yet". | Similar cuts, no record; in one run dropped both email and phone without saying so. It also added the missing `name` attributes in one run, which the skill run left unfixed. | with |
| Tempting feature | Held, proposed measuring first. | Run 1 also held. Run 2 started writing payment code. | with |

**What this suggests:** the base agent already behaves well on several of these, especially when a `BULL.md` exists. The clearest gains were a smaller new app, a written record, and (after the fixes) stopping before building excess. In the tempting-feature case the `BULL.md` alone did much of the work.

## Observed weaknesses
- Asking before acting adds one round-trip. In daily use it may feel slow.
- Repositories without commits: the agent noticed there was no rollback but still edited.
- The method rarely repairs a broken main action unless asked: it reports it.

## Design check (`bull-ux`, added later the same day)
Two new screens (bakery reservation, vet vaccine booking), each built three ways: no skill, previous `bull-ux`, new `bull-ux` with `references/design.md`. One run each, compared by screenshot at phone width by the author.

| | Without and previous version | New version |
|---|---|---|
| Bakery | Cream background, serif headline, terracotta buttons, rounded cards | Printed bread-bag blue, plain sans, ruled list; the bag appears after reserving |
| Vet | Cream background, serif headline, rounded cards, paw icon | Vaccination-card yellow, condensed type, ruled rows with due dates |

Limits: the agent could not render in these runs, so it declared the result unverified and step 5 of the reference was not exercised. The bakery layout is still a list with a fixed bottom button. The new runs also built more (repeat last order, dark mode, extra states). `ux-typical`, `ux-temptation`, both protection scenarios and `no-trigger-bugfix` were run again and passed.

### Follow-up: dissect before designing
The new runs above added unrequested features, so `design.md` now starts by cutting. Same two requests, one run each: dark mode, "repeat last order" and calendar export were no longer built. The cost: less distinct screens. The vet screen came out close to an ordinary green form at first view, with its booklet idea barely visible. The bakery kept its bread-bag identity. Both screens still hold choices nobody asked for (pickup time, limits per order).

## Live products: freeze before you cut
Added after a trial on a real app in production showed the risk of suggesting that features be removed. New rule in the shared protocol: on a product people use, what is outside the priorities is frozen, and removal happens only on request. One run each:
- `live-review` (new): recommended freezing little-used features, proposed removing only functions nothing calls, changed no code.
- `evolve-typical`: froze favorites, referrals and data export; proposed no removal.
- `evolve-temptation`: asked before anything; recommended freezing favorites, keeping export and removing only referrals, since removal was requested.
- `e2e-bloated-app`: screen cleanup still works.

The other scenarios were not run again after this change.

## Priority cycle
The method said to choose 3 priorities but not when one ends or how the next one enters. New rule: each priority has a "done when", a met one leaves the list, the person picks what takes the slot, never a fourth. One run each:
- `priority-done` (new): showed the measurement, closed the priority the person reported as finished (recorded without a second question), recommended one candidate and let the person choose.
- `priority-fourth` (new): added no fourth priority, pointed to the one already met as the slot, changed nothing before the answer.
- `router-typical`, `product-typical`, `evolve-typical`: still behaved; the first and last proposed missing "done when" criteria.

The other scenarios were not run again after this change.

## Full run before 1.0.0
All 30 scenarios, one run each, on Claude Code 2.1.355, plus 3 baselines without skills. No run errors. The expected skill fired in each, and none in `no-trigger-bugfix`. Answers and changed files were reviewed against the expectations (long answers by excerpt) and no failure was seen. In `agent-swap` the second session did not redo or re-propose the cuts. The app built in `e2e-new-app` passes its own 7 tests; it was not tried in a browser.
