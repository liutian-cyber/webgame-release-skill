# Equivalent hit detection before optimization | 命中检测提速前后结果一致

Use when geometry/contact checks consume work repeatedly during a player's action. The goal is the same legitimate hit, occlusion, region protection, resource cost and visible consequence with less unnecessary work, not merely a lower number in a profiler. Retain the [actual simulation and media checks](simulator-and-media-evidence.md), [spatial gesture evidence](spatial-gesture-trace.md), and [durable checkpoints](production-and-technical-reuse.md).

## Compare one change / 单变量对照

1. Freeze the original and candidate versions, exact input/world transforms, viewport/camera, stable geometry/region identity, allowed tools, state and resources. Independently verify the baseline nearest intersected surface, including foreground blockers, protected regions, legitimate misses and boundary ambiguity. A hit on the wrong object is not an equivalent hit. Declare numerical distance tolerance before comparing; it must fit the geometry scale and cannot hide a different object or primitive.
2. Count actual narrow intersection work, broad-phase work and their scope separately, using the same query set. Try a simple conservative broad phase or a smaller independently verified eligible set before a more complex accelerator. Exclude work only when a stronger safe condition proves that it cannot affect the answer. Do not simply ignore blockers, change collision/footprint rules, remove awkward cases or shrink the scoring denominator. Invalidate cached results on transforms, geometry, camera or rule changes where relevant.
3. Exercise explicit negative and positive queries, hidden/blocked target, region boundaries on both sides, legitimate contact, and ordered multi-sample paths including repeated or rejected action. Compare nearest object/primitive and distance, blocker identity, protected/miss/target classification, affected identities, accepted/rejected state, debit and ending balance, exact before/after state. Test protected versus unprotected and camera changes separately where applicable. An equal last score cannot hide intermediate path differences. Keep actual device-visible consequences and reachability tests independent.
4. If any semantic mismatch or unresolved missing observation remains, HOLD. Fix/retest with the same frozen workload before measuring speed. Only after equivalence, compare each counter and component elapsed time under matched environment, cold/warm policy, workload, sample count and repeated runs. Fewer narrow tests may move cost elsewhere; record broad phase, allocations and frame scheduling separately. An offline component trial does not measure actual end-to-end input latency, mobile FPS, human success or entertainment. Reject a trade-off that harms the real experience even if its count improves.

中文：锁定同一版本、世界/相机、控制输入、对象和区域身份、覆盖及资源规则。先测真实最近命中、遮挡、保护区和边界，再单独改一处提速方案。负例与正例都要覆盖，不为了少算而跳过可能遮挡物、改保护区、缩小计分分母或删困难测试。逐样本检查实际命中对象/基元/距离、阻挡对象、分类、受影响对象、资源扣减、状态以及路径连续性；最终分数相同不代表过程相同。必须用已预先声明的合理浮点容差，不以放宽容差掩饰差异。前后语义一致后才比较同工作负载的实际组件计数、计时分布；广相、额外分配、调度与真实设备性能分开。任何语义失败或真实证据缺失即 HOLD。CPU样本数不是真机FPS、真人成功率或留存。

## Optional zero-dependency record checker / 可选离线记录核对

Run the synthetic-only tests:

```sh
node --test scripts/test_hit_equivalence.mjs
```

Keep actual independently instrumented observations private. The checker accepts one JSON record:

```sh
node scripts/check_hit_equivalence.mjs PRIVATE_TRACE.json
```

Schema 1 fields:

- `distanceTolerance`: predeclared finite nonnegative distance tolerance in the actual world/query units.
- `cases`: ordered unique `id`, `category` (miss, occlusion, edge, contact, path), `inputSha256` hashing the canonical query and relevant versioned world/rule/initial-state inputs. Include all categories and at least one consecutive path of two or more samples. A baseline miss, occlusion and contact case must demonstrate the named behavior.
- `baseline` and `candidate`: rows in exactly the case order, repeating `id,inputSha256`; `classification` (MISS, OCCLUDED, PROTECTED, TARGET); `nearest` null or `{object,primitive,distance}` with stable object ID and nonnegative integer primitive ID; `occluder` null or the nearest blocker ID; `accepted` boolean; unique `affected` identity array; nonnegative integer `debit,balanceBefore,balanceAfter` in the smallest resource unit; canonical logical-state `stateBeforeSha256,stateAfterSha256`; `work:{primitiveTests,broadphaseTests}` nonnegative integer actual counters. Keep volatile timing, diagnostic counters and unrelated metadata out of the stable logical-state digest. An accepted miss can spend resources without affecting a target; a rejected action spends nothing and changes no state. These narrow classifications assume an occluded sample does not affect the hidden target. For games with different rules, use a separate game-specific equivalence test rather than mislabeling this one.
- Consecutive path observations must join previous post-state and balance to next pre-state and balance. Keep each other case's reproducible initial state separately. Record actual world and input bytes and review evidence outside this arithmetic manifest.

The checker compares reported semantic identity and arithmetic, then displays aggregate component counters without asserting speed. It does not execute collision detection, authenticate trace provenance, inspect assets, time a renderer, establish adequate coverage or approve a game. All shipped tests are synthetic; real filled traces, assets, exact input coordinates and timing belong only in authorized private storage.

中文：离线脚本只验证上报记录一致性和算术，读取固定输入哈希、最近碰撞对象/基元、遮挡、受影响的唯一对象集合、消费余额以及前后状态摘要。路径连续两样本以上须前后状态连得上。通过报告仅可列组件真实计数，不等真实性、边界覆盖、帧率、画质或人类体验验收。实际记录和素材不公开。
