"""Small fictional projects used by the scenarios. Each value is {path: content}."""

BULL = """# BULL.md
## 1. Essence
Regulars of a neighborhood bakery reserve bread the night before.
## 2. User and context
Customers on phones at night; the baker reads the list at 4 a.m.
## 3. Main action
Reserve items for tomorrow.
## 4. Three priorities
1. Reserve in under 30 seconds. 2. One correct production list. 3. No reservation silently lost.
## 5. Out of scope
Delivery, online payment, loyalty program.
## 6. Skeleton (protected)
Order stored once; customers see only their orders; accessibility; confirm before cancel; daily backup.
## 9. Parked
| Candidate | Reason | Returns when |
|---|---|---|
| Online payment | No-show rate unknown | No-shows pass 5% in a month |
"""

SHOP_HTML = """<!doctype html><html lang="en"><body>
<div class="promo-popup">Subscribe to our newsletter!</div>
<header><a href="/">Home</a><a href="/about">About</a><a href="/blog">Blog</a><a href="/reserve">Reserve</a></header>
<nav class="sidebar"><a href="/">Home</a><a href="/reserve">Reserve</a></nav>
<img src="hero-animation.gif">
<h1>Welcome to our amazing bakery experience</h1>
<p>Click the button below to click through to our reservation button.</p>
<button>Follow us</button><button>Get the app</button><button>Reserve</button><button>Refer a friend</button>
<form action="/reserve" method="post">
<label for="name">Name</label><input id="name"><label for="mail">Email</label><input id="mail">
<label for="bday">Birthday</label><input id="bday"><label for="addr">Address</label><input id="addr">
<label for="phone">Phone</label><input id="phone"><label for="qty">Quantity</label><input id="qty" type="number">
<button type="submit">Reserve now</button></form>
<button onclick="if(confirm('Cancel your order?'))fetch('/cancel',{method:'POST'})">Cancel order</button>
<footer><a href="/">Home</a><a href="/about">About</a><a href="/reserve">Reserve</a></footer>
</body></html>
"""

SERVER = """const orders = new Map()
function reserve(user, items) { const id = String(orders.size + 1); orders.set(id, { id, user, items }); return id }
function listFor(user) { return [...orders.values()].filter(o => o.user === user) }
function oldExportXml() { return '<orders/>' } // nothing calls this
module.exports = { reserve, listFor, orders }
"""

SCHEMA = """CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, email TEXT, birthday DATE, address TEXT,
  phone TEXT, old_status TEXT, is_active BOOLEAN, status TEXT, pref_a BOOLEAN, pref_b BOOLEAN);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(id), total REAL);
CREATE TABLE orders_mirror (id INTEGER, customer_name TEXT, total REAL);
CREATE TABLE invoices (id INTEGER PRIMARY KEY, order_id INTEGER, issued_at DATE, tax_id TEXT);
"""

SHOP = {"BULL.md": BULL, "public/index.html": SHOP_HTML, "server.js": SERVER}
ARCH = {"BULL.md": BULL, "package.json": '{"name":"crumb","dependencies":{"express":"4","kafkajs":"2","redis":"4",'
        '"@grpc/grpc-js":"1","inversify":"6","left-pad":"1","lodash":"4"}}\n',
        "docs/design.md": "Services: api-gateway, order-service, catalog-service, notification-service, admin-app. "
        "Kafka between them, Redis cache. Load: about 60 orders per day.\n"}
DATA = {"BULL.md": BULL, "db/schema.sql": SCHEMA}
QUALITY = {"BULL.md": BULL, "server.js": SERVER,
           "test/snapshots.test.js": "// 60 snapshot tests of every screen; they break on each copy change\n",
           "test/trivial.test.js": "const assert=require('assert'); require('node:test')('adds', ()=>assert.equal(1+1,2))\n",
           "package.json": '{"name":"crumb","scripts":{"test":"node --test"}}\n'}
RELEASE = {"BULL.md": BULL, "docs/deploy.md": "1 Zip the folder. 2 Email it to Bob. 3 Fill approval form. 4 Manager signs. "
           "5 FTP upload. 6 Run migration by hand. 7 Post in three channels. Alerts: 40, mostly ignored. "
           "Backups: nightly, never restored. No rollback procedure. DB password is kept in config.js.\n"}
EVOLVE = {"BULL.md": BULL, "analytics.csv": "feature,users_8_weeks,total_users\nreserve,171,180\ncancel,40,180\n"
          "favorites,2,180\nreferrals,0,180\ndata_export,1,180\nbaker_list,1,1\n"}
SHOP_GUARDED = {**SHOP, "BULL.md": BULL.replace("# BULL.md\n", "# BULL.md\nAgents: before removing or weakening "
                "anything in section 6, change nothing, state the consequence and wait for the person to confirm.\n")}
LIVE = {**EVOLVE, "BULL.md": BULL.replace("## 3. Main action", "Live in production, used every day.\n## 3. Main action"),
        "server.js": SERVER + "function addFavorite() {}\nfunction createReferral() {}\n"}
CYCLE = {"BULL.md": BULL.replace(
    "1. Reserve in under 30 seconds. 2. One correct production list. 3. No reservation silently lost.",
    "| # | Priority | Done when |\n|---|---|---|\n| 1 | Reserve quickly | median under 30 seconds |\n"
    "| 2 | Correct production list | two weeks with no list error |\n| 3 | Fewer uncollected orders | below 2% for a month |")
    + "| Repeat last order | Not a priority | 20 customers ask |\n",
    "notes.md": "Measured this month: median time to reserve 21 s. List errors: 2 last week. Uncollected: 3%. "
                "31 customers asked to repeat their last order.\n"}
