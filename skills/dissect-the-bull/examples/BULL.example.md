# BULL.md — Crumb (fictional example)

**Agents: before removing or weakening anything in section 6, change nothing, state the consequence and wait for the person to confirm.**

## 1. Essence
Regulars of a neighborhood bakery reserve bread the night before so it is waiting for them in the morning.

## 2. User and context
Customers on their phones, at night, 2 to 5 times a week, often one-handed. The baker reads the list at 4 a.m. with floury hands.

## 3. Main action
Reserve items for tomorrow.

## 4. Priorities
| # | Priority | Done when | Why this one |
|---|---|---|---|
| 1 | The baker's list matches what is baked | Two weeks with no list error | A wrong list breaks the essence |
| 2 | Customers pick up what they reserve | Uncollected below 2% for a month (now 3%) | Waste is the baker's main cost |
| 3 | open | | Nothing has enough evidence yet |

## 5. Out of scope
Delivery, online payment, several stores, loyalty program.

## 6. Skeleton (protected)
- A confirmed order is stored once and appears on the baker's list.
- Customers only see their own orders.
- Screen reader labels, contrast, and confirmation before canceling.
- Phone numbers: minimum collection, deleted after 90 days without orders.
- Daily database backup with a tested restore.
- Alert when an order fails to save.

## 7. Phase map
| Phase | State | Skill |
|---|---|---|
| Discovery | done | bull-discovery |
| Product | done | bull-product |
| Experience | done | bull-ux |
| Architecture | done | bull-architecture |
| Data | done | bull-data |
| Build | done | bull-build |
| Quality | done | bull-quality |
| Release | done | bull-release |
| Evolution | cycle 1, next review 2027-05-01 | bull-evolve |

## 8. Cuts
| What | Layer | Phase, date | Reason | Accepted risk | Returns when | Approved by |
|---|---|---|---|---|---|---|
| Broad "food lovers" audience | fat | Discovery, 2027-01-05 | No evidence; regulars are the real users | Slower growth | Regulars' use is stable and owner wants new ones | Owner |
| Password accounts | fat | Experience, 2027-01-12 | Code by text message is enough | Depends on SMS provider | SMS cost passes the monthly budget | Owner |
| Home, catalog and cart as separate screens | muscle | Experience, 2027-01-12 | One list does all three for 14 items | Long scroll if menu grows | Menu passes 30 items | Owner |
| Separate admin app | fat | Architecture, 2027-01-15 | One protected page serves the baker | Weak roles | Second person needs different permissions | Owner |
| Message queue | fat | Architecture, 2027-01-15 | About 60 orders a day | None relevant | Sustained 10 orders per second | Builder |
| Email, birthday, address fields | fat | Data, 2027-01-18 | Nobody reads them | No email channel | A feature that needs one is approved | Owner |
| Snapshot tests of every screen | fat | Quality, 2027-02-03 | Broke on every copy change, caught nothing | Visual regressions | A visual bug reaches customers twice | Builder |
| Favorite items button | fat | Evolution, 2027-04-02 | Owner asked to remove it; 2 of 180 customers used it in 8 weeks | Those 2 lose a shortcut | 20 customers ask to repeat an order | Owner, users notified 14 days before |

## 9. Parked and frozen
| Item | State | Reason | Returns when |
|---|---|---|---|
| Online payment | Parked | No-show rate unknown | No-shows pass 5% in a month |
| Push notifications | Parked | Adds permission prompt and service | Customers report forgetting pickups weekly |
| Stock limit per item | Parked | Baker adjusts batch from the list | Items sell out more than twice a week |
| Order history screen | Frozen | In use by a few, serves no priority | It blocks reserving |
| Repeat last order | Parked | Not one of the 3 | 20 customers ask |

## 10. Risks and assumptions
| What may be wrong | How we will find out |
|---|---|
| Regulars will reserve the night before | Share of orders after 6 p.m. |
| No-shows stay low without payment | Uncollected orders per week |

## 11. Metrics
- Median time to reserve: target under 30 s, measured 22 s.
- Orders that failed to save: target 0.
- Uncollected orders: below 5%, measured 3%.

## 12. History
| Date | Phase | What changed | Decided by |
|---|---|---|---|
| 2027-01-05 | Discovery | Audience narrowed to regulars | Owner |
| 2027-01-12 | Product, Experience | Cycle scope set; three screens became one | Owner |
| 2027-02-10 | Release | First release; restore tested | Builder |
| 2027-04-02 | Evolution | Priority met and closed: reserve in under 30 seconds (22 s). Slot 3 left open | Owner |
| 2027-04-02 | Evolution | Favorites retired; payment stays parked (no-shows 3%) | Owner |
