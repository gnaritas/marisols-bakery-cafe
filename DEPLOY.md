# DEPLOY — Marisol's Bakery & Café (Temple PA) — t_3469abda

Built + deployed 2026-11-26. T2 multi-page demo (9 pages), template v2 spec.

- Repo: github.com/gnaritas/marisols-bakery-cafe (public, main @ privacy-LD fix commit)
- Railway: CO-HOSTED as service `marisols-bakery-cafe` inside dead-shell project
  `honeyspell-cafe` (account project cap 11-23; teardown = serviceDelete only, NEVER project delete)
  - project 5be9a2cb-4597-48ed-9368-e8fb587aa71b / service 468df6e1-bd90-4349-b8ed-1cc0845657d6
  - environment f96cf84f-dc58-422f-af76-fa6d5e9e79e1 (BREVO_API_KEY set from xkeysib onward, label-prefix trap avoided)
  - domain id ec823fd3-9a80-463b-be3f-685cca9a4843 → https://marisols-bakery-cafe-demo.up.railway.app (noindex demo)
  - deploys: 8f349b28… (initial), bf60fe2d… (privacy JSON-LD fix) — both SUCCESS
- Gates: _verify PASS live (post privacy-fix redeploy) · 15-path curl walk 200 + titles + 404 page ·
  Brevo relay drill MAILSENT + lane-mailbox read-back (msgid 202611262119.22066929144@smtp-relay.mailin.fr) ·
  sibling re-probe 28/28 hosts 200 (32 services in shell; 27 lane-booked + this) ·
  render-sweep 9 pages × {1280,390} PASS (overflow 0, headers visible, 18 PNGs in shots/) ·
  vision battery 19 shots + targeted crop adjudication: only real finding (map-cell void) disproven by
  Playwright boxes — .mapcell 602×609 vs iframe 600×607, panel/iframe exact, gutters even.
- Sibling hosts re-probed after domain create per brick-basil-apex lesson (all 200).

Facts discipline: copy/menu/hours only from card-verified sources (FB Page intro, order.online store
page, GBP, LancasterOnline PA-DA inspection writeup). Hours NOT invented — "open online 8:30 AM–4:45
PM; breakfast till noon" attributed to the order page. Prices are actual order.online Nov 2026 values,
attributed on-page.

Pitch: SENT 2026-11-26 13:54 PST (16:52 EST, recipient-window pass) — v7 arm (pilot coin odd),
to Info.marisolsbakerycafe@gmail.com (FB-intro self-published, fresh Gmail inbox), msg_id
<179572995892.17763.3206070894208698567@onsmalltalk.com>, uid-7823 read-back proof, registry row 1
(lane total 96), pilot row v7/brand_new/14d, t2 seat 2026-12-04.

Delivery path (if paid): strip noindex + X-Robots-Tag at delivery; owner domain marisolsbakerycafe.com
currently serves the owner's Beacons link-list — connect there at go-live (their DNS, in their name).
