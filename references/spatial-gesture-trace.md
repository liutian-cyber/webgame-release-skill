# Distance-driven gesture evidence | 按距离连续操作验收

Use this narrow addendum when a sustained gesture repeatedly changes a resource or world surface based on movement distance. It is not a replacement for the [terminal gesture gate](acceptance-checklist.md), actual [contact and state verification](evidence-driven-iteration.md), or the [durable checkpoint](production-and-technical-reuse.md).

## A. Separate the clocks and consequences / 分离时间与后果

- Freeze the candidate, actual interactive coordinate transform and declared sampling rule. Record native pointer timestamps and separate dispatch/renderer times. A display-frame callback is not a pointer vertex and cannot overwrite the last real pointer timestamp. Keep the original geometry, visibility and permitted area; derive each new sample from cumulative arc length along the reported vertices, not the chord from the last effect to the latest point.
- On a browser that provides native coalesced events, use the actual vertices in order and consume the outer event once if its final vertex was not already included. Without that API, use the reported move only. Ignore a stale vertex behind the latest native timestamp; do not fabricate intervening bends. Define a conservative discontinuity policy for long missing intervals and large unobserved jumps. Cancel when leaving the active area, changing view/tool, losing the pointer or hiding the page. A release only terminates the gesture.
- In this distance-only trial, frame callbacks, blocked rendering and elapsed time do not create spatial samples or debit resources. For a separately declared intentional stationary hold, test its own bounded cadence, no overdue backfill, and fresh input after interruption; do not mix its samples into this trial. If rendering prevents fresh input, pause further time-based effects rather than charge for the application's busy interval.
- Every sample must reach the real permitted hit/contact operation before any visible effect or scoring. A separately declared accepted miss may consume a resource without scoring; a rejected sample must consume nothing and have no effect. Keep stable world-surface identities and real area weights where relevant, include the original full eligible area in the denominator, and test a true reachable path from the supported view(s); never shrink the denominator to pass a threshold. A visible tip or particle is not proof of a surface hit. Test nearest foreground occlusion, relevant protected regions, movement while camera changes, taken-away tools, cancellation, and natural completion independently.
- Run equal-path sparse/dense event variants, at least one real corner, delayed dispatch with an intervening frame, a native coalesced batch including its outer endpoint, a blocked sample, a cancelled gesture and an intentional new press. Compare positions (in the actual interactive coordinate system), accepted/rejected results, resource debit and visible consequence. Different reported paths need not produce the same result. A smooth decorative effect cannot substitute for observed sample coverage.

中文：先冻结实际坐标映射和间隔规则。真实触点的时间、事件分发、帧调度是三件事：RAF 不改变最后真实 move 的顺序；按真实折线路程累计，不跨弯抄直线。浏览器提供批量原生触点时顺序处理，末项和外层重复事件只算一次；没有则只用原 move。长缺失间隔且大跳不猜路线，出界/换视角工具/取消/后台立即停止，抬起不新增样本。慢渲染不追补扣费；静止按住如有独立时间规则须另测。实际几何接触、遮挡、保护区、完整可达面积和资源结算要独立复核，不能用缩小分母或特效充当真实完成。

## B. Optional trace arithmetic / 可选本地核对

Run the original synthetic-only tests:

```sh
node --test scripts/test_spatial_gesture_trace.mjs
```

For one private, single-pointer, distance-only trace with a constant integer debit and no refill, independently instrument the actual entry and resource commits. Save the trace privately and run:

```sh
node scripts/check_spatial_gesture_trace.mjs PRIVATE_TRACE.json
```

The JSON record has `schema: 1`, `policy` (`spacing`, `gapLimitMs`, positive integer `unitCost`, nonnegative integer `startBalance`), `events`, and chronological `samples`. Use a consistent native coordinate system and clock origin; use the smallest integer resource unit. The gap policy conservatively resets the anchor without a sample where both the native time gap exceeds `gapLimitMs` and the segment exceeds `spacing`. Each event has `kind`, `dispatchMs`; down and move additionally carry `point: {x,y,nativeMs,inside}`; move carries `coalesced: []` or an array of browser-provided points in native order. Other supported kinds: frame, up, cancel, view-change, hidden. A sample has zero-based `event` (the triggering event index), `x,y`, boolean `accepted,effect`, integer `debit,balanceAfter`. A failed command terminates the tested stroke, a new eligible press is required. A valid accepted miss may have `effect:false`.

This deliberately narrow checker catches missing/extra spatial slots, incorrect arc positions, stray debits, inconsistent balances and stale/cancelled gesture consequences under the recorded policy. It is **not** a general input engine, does not authenticate trace provenance, actual coordinates, geometry, physical-device scheduling, resource semantics or gameplay quality, and never proves that every intended surface is reachable. Validate the same actual device/browser, normal and slow-frame conditions, visible world effect, cancellation and natural outcome in the existing acceptance workflow. Keep real filled traces and assets in authorized private storage; distribute only the synthetic tests and empty field descriptions. A failure is HOLD for this scope; a consistent report only nominates independent review.

中文：仅适用于单指、固定扣减整数、纯距离、无补充资源的一段轨迹；空档与大跳同时发生时重置锚点。程序输出只能发现上报轨迹的间隔、扣减、余额或状态结构不一致，不能证明实际触控、几何命中、设备性能与玩家体验，真实记录和素材不公开。静止按住、不同扣减、补充资源、多指须用独立实际测试。
