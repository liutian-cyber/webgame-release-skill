---
name: game-ai-orchestration
description: Use when coordinating multiple AI assistants or human collaborators to research, design, build, test, and publish a game, or when work stalls across providers, branches, or approval gates.
---

# GPT-led Game AI Orchestration | GPT 主导多 AI 游戏研发协作

Use the strongest **actually available** assistant as the coordinator. The goal is a finished, rights-safe playable game, not a desk full of AI conversations. A standalone ChatGPT chat, browser tool, native coding agent, provider API, and a manually supplied response are different capabilities. Never claim that a prompt sent was executed.

## Parallel work (required) | 并行硬规则

**Add, never replace.** Give each new request its own ID. Continue all open work across projects; start independent, authorized steps immediately in parallel within available capacity. “Urgent” changes priority, not scope. For dependencies, shared writes or capacity limits, queue only the affected step, record its release condition and resume when safe. Never bypass authorization or quality gates. Stop only the scope the user explicitly stops. Keep it stopped until an explicit restart.

**加急只改优先级。** 新任务另编号追加，不挤掉任何项目的旧任务。能力范围内，已授权、互不依赖的步骤立即并行。有前置依赖、同一目标写入冲突或资源不足时，只排队受影响的步骤，记下恢复条件，条件满足即接续。不得绕过授权或验收。用户明确叫停哪一项就只停哪一项，未经用户明确重启不恢复。

Per task at handoff or switch / 每次交接或切换逐项记录：**ID → receipt by both sides / 双向回执 → status + verification evidence (or unverified) / 状态与验证证据（或未验证） → next step or hold condition / 下一步或暂停条件**. Mark missing receipts pending. A queue is not proof of background execution. / 缺回执标待确认，排队不等于后台运行。

## Start here / 从这里开始

1. Agree on target player, platform/device, actual reference game, an original differentiated core loop, a quality threshold and the authority to publish. Record the reference as a quality benchmark rather than permission to copy. Rights and playable quality are hard gates.
2. Inventory actual capabilities: use native child agents if enabled; use other providers only through available authorized connectors, official user-approved UI, or manual handoff. See [provider and handoff guide](references/provider-workflow.md). Confirm acceptance of each assignment. No API key or paid upgrade is implicitly required.
3. Delegate independent research: product/market and player reviews, gameplay, art and audio rights, rendering/technical feasibility, platform requirements. Ask for evidence and alternatives rather than agreement. Coordinator compares and decides one build plan. Then assign distinct code/asset branches, not the same writable file or browser simultaneously.
4. Write the task card: explicit `task_kind` (`LOCAL`, `READ_ONLY`, or `PUBLISHER_WRITE`; never infer permission from a prose label), task ID, baseline/version and allowed files, goal, deliverable, acceptance criteria, evidence, owner, lane, dependencies, next check, deadline, stop and recovery rules. Use the fixture as a starting point in a separate private copy. Never put private project data in public examples.
5. Ask for a real artifact, not progress prose alone. Independently inspect the candidate, test actual mobile touch and complete player loop (welcome → play → settlement → replay/save), rights provenance and platform official test/preview where applicable. Keep fixtures distinct from real device tests, real players and revenue.
6. If a task stalls, inspect the current artifact/official status, reproduce the symptom, identify which boundary is failing and run one targeted changed-condition test. Continue independent lanes. Before reassigning, confirm the former worker stopped/released the lane or use a truly isolated branch. Require fresh evidence before merging; never overwrite a newer build with a late old result.
7. If external submission/upload/send/purchase has an unknown result, lock that operation and check provider readback first. A ten-minute check is **not** permission to repeat the mutation. Only retry an authorized operation when confirmed no prior effect and the provider permits it; otherwise reconcile existing result or follow official correction.
8. For every actual publisher write, set `task_kind:"PUBLISHER_WRITE"`, mark `release_identity` and use the mandatory [platform quality freeze](../../references/platform-quality-freeze.md) / `platform_quality_gate.claim_release` wrapper. The generic lease refuses release tasks and untyped or unknown task categories. Use the dedicated current official ≤5-minute readback prewrite/heartbeat/completion wrapper, not an old task lease alone. No warning, rejection, restriction or unknown effect can be bypassed by renaming, account changes, another provider or urgency. Once every gate passes, package the exact version, retain the rollback baseline, publish only within explicit permission, read official status and verify the actual version/visibility. Record real data, not simulated traffic. Update the coordination ledger before any pause or context change; pending checks are time-bounded, not proof of continuous background work.

中文：GPT负责最终选题与验收；其他AI按可用能力分工并行。先确认收到任务，再交版本、实测及证据。版权、画面、交互、玩法、实际手机操作与发行权限不合格不公开。问题要复现、找根因、换可行方案及重新验证，不要只报告卡点。外部操作超时先读回结果，不重复投稿或扣费。权限不足或额度耗尽时保留交接和已有成果，继续独立可做的工作；不借账号绕过限制。

## Offline verification / 本地调度核验

`python3 scripts/check_queue.py fixtures/example-ledger.json --as-of 2027-01-04T09:00:00+08:00`

Example uses synthetic placeholders only. The checker reports valid/invalid structure, ready tasks, due checks, evidence-gated completion, lane conflicts, dependency cycles and failed-route repetition. It does not dispatch, enforce the task-card baseline/file permissions or authenticate real evidence; the coordinator manually checks these plus acceptance timestamps and authorized scope. Do not act on an invalid ledger. `scripts/lease_gate.py` provides optional pure single-writer claim, heartbeat, expiration, stale-result fencing, unknown-effect recovery, existing-effect reconciliation and acceptance transitions. An unresolved expired lease or unknown external effect retains its lane; only confirmed worker stop and verified provider state release it. These are building blocks, not a cross-provider service or distributed lock.

Run `python3 -m unittest discover -s tests -q` from this directory. Use the [worked examples](references/game-production-cases.md) for concrete acceptance and recovery decisions. Keep actual tokens, logs, prices, identifiers, game code and source assets in an authorized private workspace only.

## Related research

Original implementation and independently authored workflows. Concepts of separate work lanes, leases, explicit evidence, and root-cause debugging were informed by public discussions in [Superpowers](https://github.com/obra/superpowers), [ReadyQ](https://github.com/mtomcal/readyq), [Agent Task Board](https://github.com/GuoHaoyu1688/agent-task-board), [TaskCarry](https://github.com/bryan123466/taskcarry), [agent-coordinator](https://github.com/mkalkere/agent-coordinator) and [durable-spool](https://github.com/mansoor-mamnoon/durable-spool). No upstream code, account or automation service is included; neither affiliation nor guaranteed provider capability is implied. Verify current licenses before reusing third-party implementation.

For a repeated stall or rejected artifact, use the original [evidence-driven iteration guide](../../references/evidence-driven-iteration.md) and private decision table. Record the failed real action, discriminate root causes, test a distinct alternative and recheck the frozen build plus a negative control. UNKNOWN is not DONE. Reuse the existing queue/fencing and all owner/publisher hard gates; no new automatic integration or authority is implied.
