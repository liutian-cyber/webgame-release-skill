# Real development lessons (sanitized) | 匿名实操复盘

These cases describe actual internal observations, not a test of the included tool on a customer's game. Private titles, project identifiers, source code, images, accounts, monetary records and exact links are omitted. Counts describe controlled tests, not players.

## Case 1 — a city travel spot-the-difference project

Problem: attractive standalone photos were not enough. The intended complete six-stop travel arc, guides, responsive image layout, and unique collectible had to all work together. We separated original raster scene generation from actual game integration and reserved a single heavier browser test lane. The coordinator inspected final images within the game, not just the source art. Actual browser-touch runs at two mobile viewports checked both languages, 30 spots in each full journey, guides, reward collection/reload and no duplicate city medal. The test suite reported 288 checks passing. A **private** owner-preview was deployed; public old game remained unchanged. The owner then found the UI/art direction unacceptable, despite functional tests passing. The private candidate was rejected and the presentation redesigned; the original imagery/differences and saved progression were retained. Not a claim of commercial-quality acceptance, Android physical device or player acquisition.

Takeaway: candidate art ≠ integrated art; scene completion ≠ portfolio launch. Make acceptance cover the real whole loop. Keep source, artwork and actual private owner links outside the public Skill.

## Case 2 — an original civil aviation simulation

Problem: static rendering performance was mistaken for complete flight performance; low-poly/flat ground and UI hid major visual gaps. We independently corrected terminal pavement, tested display/flight separately, then ran actual software-browser touch input from embarkation to takeoff, two waypoints and assisted landing. The recorded result was "smooth landing" with score 984. A post-result test harness tried to read a now-hidden control and failed. So real landing was verified, **settlement reload, physical Android smoothness and benchmark commercial look were not**. We saved the actual logs, screenshots and exact source, fixed the harness separately and continued improving the image and interaction; did not publish as a finished product.

Takeaway: a completed flight doesn't prove commercially ready graphics or persistence. Keep the test failure and separate it from game failure. Don't fake a successful run through state injection. Use a single heavy rendering lane, give other workers independent art or source audit lanes.

## Case 3 — external upload and tool availability

A portal was showing published while the consumer-facing creator list was empty; later an official support opportunity accepted an application, not an award. We retained the same work/version instead of blindly submitting again. Another video service received a prompt but had returned no actual media; the draft script was useful but was **not** recorded as a generated video. The coordinator continued independent games and used bounded status checks rather than wasting all workers on browser retries. This is an example of accurate evidence boundaries, not a guarantee of provider or platform support.

## Synthetic scenario tests

The fictional fixture has independent DESIGN and ART lanes plus dependent BUILD and RELEASE. Invented labels, timestamps and evidence are examples; nothing was published. Run the checker, then deliberately cause a duplicate lane, dependency cycle, stale lease, or unknown upload. Reconcile those before proceeding.
