# Full walkthrough: Crumb

A fictional bakery pre-order app, followed through every phase. All names, dates and numbers are invented to illustrate the method. The final state of the file is [BULL.example.md](../../skills/dissect-the-bull/examples/BULL.example.md).

Each step shows the request, what was cut, what was protected and what changed in `BULL.md`.

## 0. Start — `dissect-the-bull`
**Request:** "I want an app for food lovers: recipes, delivery, reviews, and my bakery's orders."
**Result:** no evidence yet, so the first phase is Discovery.
**BULL.md:** created with sections 1, 3 and 6 only as drafts.

## 1. Discovery — `bull-discovery`
**Inventory:** fact: bread often sells out by 8 a.m. Assumption: regulars would reserve at night. Preference: recipes.
**Ten to three:** kept (a) regulars miss out, (b) they will reserve the night before, (c) the baker can use a list at 4 a.m.
**Test:** paper list for one week; sustained if 15 regulars use it twice.
**Cut:** "food lovers" audience (fat).
**BULL.md:** essence, user, 3 hypotheses, History 2027-01-05.
**Exit:** met; test passed with 22 regulars (fictional).

## 2. Product — `bull-product`
**Candidates:** reserve, baker list, cancel, payment, chat, coupons, favorites, reviews, dashboard, notifications.
**Kept:** reserve, baker list, cancel. Favorites entered as a small extra at the owner's request (their decision).
**Parked:** payment (no-shows above 5%), notifications (weekly forgotten pickups).
**Protected:** data deletion on request is scope, not a feature.
**BULL.md:** priorities, out of scope, parked, metrics.

## 3. Experience — `bull-ux`
**Before:** home, catalog, product, cart, checkout: 9 taps, 6 fields.
**Cut:** splash and banner (fur), password account (fat), three screens merged into one list (muscle).
**Protected:** field labels, contrast, confirm before cancel.
**After:** 3 taps, 0 fields for returning customers.
**BULL.md:** two cuts with return conditions.

## 4. Architecture — `bull-architecture`
**Candidates:** web app, database, SMS provider, separate admin, queue, cache, microservices.
**Cut:** admin app, queue, cache, services. **Kept:** one app, one managed database, SMS.
**Protected:** customers cannot read each other's orders.
**BULL.md:** decisions with "queue returns at sustained 10 orders per second".

## 5. Data — `bull-data`
**Cut:** email, birthday, address, preference flags (fat).
**Source of truth:** the orders table; the baker's list is a query, not a copy.
**Protected:** unique order constraint, phone deleted after 90 idle days.
**BULL.md:** data cuts and retention in the skeleton.

## 6. Build — `bull-build`
**Order of work:** reserve end to end first, then the list, then cancel.
**Refused:** state machine library, plugin system, config file for store name.
**Protected:** ownership check on cancel, save errors shown to the customer.
**BULL.md:** only the refusals worth remembering.

## 7. Quality — `bull-quality`
**Three risks:** lost order, seeing another person's order, wrong total on the baker list. Skeleton checks on top: restore and accessibility.
**Cut:** screen snapshots (fat), coverage target.
**BULL.md:** cut row and accepted risk of visual regressions.

## 8. Release — `bull-release`
**Cut:** staging copy nobody used, 12 alerts down to "orders failing" and "site down".
**Protected:** backup restore tested, secrets outside code, previous version restorable.
**BULL.md:** history "first release; restore tested".

## 9. Evolution — `bull-evolve`
**Data, 8 weeks:** reserve 171 of 180 customers, favorites 2, export of personal data 1, no-shows 3%.
**Priority met:** reserving takes 22 s, so it leaves the list; the slot stays open until there is evidence.
**Frozen:** order history, little used, keeps working.
**Retired:** favorites, only because the owner asked, with 14 days' notice.
**Kept despite low use:** data export (legal).
**Parked stays parked:** payment, since no-shows are below 5%.
**BULL.md:** cut row, metrics with real values, next review 2027-05-01.

## Bull test at the end
1. One sentence: regulars reserve bread the night before so it is waiting for them.
2. Main action unaided: yes, 3 taps.
3. Efficient, practical, intuitive: median 22 s.
4. One more cut: without cancel, the baker bakes bread nobody collects.
5. Protected: privacy, access to own orders only, accessibility, backup, alert.
6. Numbers: time to reserve, failed saves, uncollected orders.
