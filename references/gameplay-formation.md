# Gameplay formation: choose, challenge, design, prove | 游戏玩法形成全流程

Use this **before coding a new game or major new mode**; resolve the design with the owner first. An outline is not a release, a market claim, or permission to implement. Keep all actual comparator evidence, proprietary assets, draft designs and internal decision records private. This guide supplements, never weakens, the existing [actual competitor playthrough](competitor-hands-on.md), [competitive gameplay](competitive-gameplay.md), [commercial visual benchmark](benchmark-visual-acceptance.md), [all-stage progression](progression-differentiation-gate.md) and [seven hard gates](owner-delivery-hard-gate.md).

## 1. Choose the opportunity / 立项与前景

- Establish the intended audience and language, recurring player desire, target platform/device, expected session, available budget/time and a stop condition. Research dated ranked comparable products, reviews, repeat-play drivers and platform fit. Separate official data/actual player observations from hypotheses; no fabricated demand or earnings. Record two feasible directions and why each could fail.
- Rights and originality are P0. Cite exact comparable identity and version; verify permissions for reference, code, assets, fonts, names, and sound with the [asset provenance gate](asset-provenance-gate.md). Learn general mechanics, not distinctive levels, copied layouts, code, characters or protected material.

中文：确定玩家、语言、平台、游戏欲望、预算、目标时长、止损条件；核实同类榜单和评价，观察与推测分离，不承诺收益。至少两个可行立项方向；权利与原创P0，只借鉴机制不搬运表达。

## 2. Actually play before proposing / 真实竞品试玩

- Verify the intended game's identity and legitimate ordinary play entrance. An independent tester uses actual visible controls through cold entry, one complete natural loop with an observed consequence and natural result, then deliberately replays and records where differences matter. Cover controls, objective, resource/risk tradeoffs, pacing, art/UI, progression, retries, optional rewards and observed limits, using timestamps or actual input/result evidence. Record build/environment, scope and whether AI or human performed it. Never count screenshots, videos, reviews, mocks or auto-wins as hands-on. Never simulate human retention or invent platform data.
- If inaccessible, explicitly label UNAVAILABLE or REVIEW_ONLY and document reason/limits, lawful alternatives and the exact unanswered questions. Research a legitimate substitute only as a **separate** comparable; do not impersonate the designated benchmark. A research outline may continue with clearly stated unknowns; missing actual reference or unapproved art remains HOLD before implementation/acceptance. No bypasses or repeated unauthorized attempts.

中文：真实输入、因果、结算、主动重玩，记录实际身份、时间、设备、玩法和画面观察。不能访问就写未知/未试玩；替代竞品是独立参考，不冒称原作。未验参考门不开发，不交低品质。

## 3. Independent discussion and original decision / 全员研判与裁决

- Assign genuinely available independent reviewers to product/interaction, visual direction, technology/performance and distribution; each submits observations, proposed direction, tradeoffs, objections and evidence before shared discussion. Record participant role, date, source/limits and any viewpoint that changed. Do not fabricate participation, or claim access to a provider that did not reply. See the [coordination Skill](../skills/game-ai-orchestration/SKILL.md).
- Compare at least two materially distinct gameplay loops. Resolve disagreements with a falsifiable first-slice question (e.g. does a player choose again after the first result?). Record chosen direction, rejected alternatives, original difference from peers, evidence versus assumptions, rationale and unresolved dissent. The owner approves the concept and actual art direction before implementation. A team consensus, internal numerical score or clean script cannot override an independent visual/rights veto.

中文：真实可用人员/AI独立意见→讨论分歧→主负责人取舍与理由→用户确认；没有实际回件不冒称参与。至少两种不同玩法循环，保留反对意见、验证假设与否决门。用户未确认方向或商业美术，不开开发。

## 4. Outline the loop and every level / 总循环与逐关填充

Describe one sentence of player intent, one core sequence from opening to input, visible feedback, honest win/loss, recovery, settlement, voluntary continuation, progression and replay. Separate the base game from optional meta progression and advertising. Work from the final level back to the first so no chapter is an empty promise. Keep a unique ordered ID for **every planned level**, even the final boss or championship, and fill these fields for each:

| Required field / 逐关字段 | Question / 必答 |
|---|---|
| Level ID, scenario/location | What distinct situation and visible scene introduces this level? / 场景客户和关口特色 |
| Objective and success | What real state must the player achieve, not a timer/progress label alone? / 真实目标与胜利事件 |
| New mechanic and player actions | What specific new action, strategy, skill or rule makes this meaningful? / 新操作、新规则 |
| Resource choices and difficulty | What fair tradeoff changes the outcome; why is challenge appropriate after prior learning? / 资源取舍与难度递进 |
| Failure and retry | Which action/condition fails honestly, and how does the player recover without losing earned progress? / 失败、局部补救或免费重试 |
| Reward and next step | What actual ability/resource/visible change does the player earn and where can they use it? / 奖励及后续效果 |
| UI cue and reuse rationale | What on-screen cue makes the next action intuitive; if a mechanic is repeated, why is it meaningful deliberate practice? / 直觉提示、合理复用 |

Never sell larger numbers, recolored scenes or copied layouts as new mechanics. Explicit deliberate practice is acceptable only with a new objective, constraint or skill context. Design two meaningful strategies where applicable; show consequences, fair failure and retained progress. Avoid irreversible beginner mistakes, unreadable choices, forced ads, mandatory countdown pressure and automatic completion. If a mechanic is not fun, remove it rather than adding decorative complexity. Ads are optional only, attached to an understandable player need (extra hint, temporary clearly described improvement, or optional bonus); normal path remains complete. Verify true current official SDK success, cancel/no-fill/duplicate/late callbacks, pause/resume; keep commercial ads disabled until authorized and verified. Never imply speculative ads are running.

中文：每关完整填写场景、新机制、动作、资源决策、难度、真实胜败、重试、奖励和UI；换色/数值不算新玩法。可重复练习但明确理由及新限制，难度因选择递进，不做强制广告。奖励是有实际用途、有公平普通路线的选择。

## 5. First 3–5 minute playable slice / 先一关完整自然体验

- Before implementation, establish approved original cover/first screen/buttons, representative actual-intended-size art/material/feedback and visual references; rights/benchmark must be reviewed, not based on concept art alone. A bounded private art/interaction spike requires explicit scope and is not product development approval. No expansion when art is HOLD.
- Plan a 180–300 second first session with at least 180 seconds of meaningful player action, choices or cause/effect evaluation; loading, idle, auto-drive, animation-only waiting, external tool delay and passive reward screens do not count. One clear cue then player control, a second meaningful mechanism or consequential decision, natural wrong action/recovery, honest result, voluntary next/replay. Time allocations are **targets**, not measured player engagement.
- Build only this exact slice after decision and art gates; verify actual small-screen rendering and interaction at the reference quality, independently cold-start without instructions and record actual touch/action chronology, visible intermediate changes, meaningful active time, failure/retry, settlement, save/reload and replay. See [owner delivery](owner-delivery-hard-gate.md) for unaided 10-second and 90-second checks plus independent review. Timeouts, diagnostic screens, static render concepts and automatic victories never qualify.
- Only then add further levels in the approved order. Use the all-stage progression and rendered visual gates, real device input, local rules and actual official platform host checks independently. Observe actual review/publication status and compare metrics only once real traffic arrives. Document failures and root-cause changes with rollback; no release until rights, art, gameplay, performance, platform and owner gates pass.

中文：先商用美工、版权、用户方案确认，再做真实可玩一局；首段180–300秒计划，实质参与≥180秒。无指引开局、真实动作/错误恢复/结算/复玩，自动走与等待不算。第一关任何硬门未通，绝不扩关、发低质量验收或公开。真实QA、平台回执与玩家数据独立。

## 6. Private outline preflight / 私有草纲结构检查

Optional offline command: `python scripts/check_gameplay_formation.py PRIVATE_OUTLINE.json`. Follow the fictional structure in `scripts/test_gameplay_formation.py`; populate a private file, never upload real evidence into the Skill distribution. The checker validates only declared field shape, two distinct reviewers, alternative decision, ordered coverage of all planned levels, repeated-mechanic declaration, early active-time budget and optional ads. It reports OUTLINE_STRUCTURE_ONLY or HOLD plus declared blockers; even a fully populated outline cannot authorize implementation or publication. It cannot independently verify comparator play, identity, art, rights, genuine reviewer independence, authenticity, actual engagement or actual platform approval. The user and independent reviewers still inspect the underlying artifacts.

Fictional example (not a real product): a delivery puzzle serves a casual player wishing to route two objects. One untested alternative is stationary object sorting. Stage A teaches a visible path; B adds a time-window order choice; C introduces a shared resource requiring an alternate route. Each level defines actual arrival, incorrect destination or missed window, free local retry, unlock and readable cues; 35 seconds choosing + 90 seconds routing + 65 seconds correcting = 190 planned meaningful seconds. The reference is marked inaccessible, art and rights untested; do not build, call actual play completed or claim a commercial result. Use the test fixture for exact field spelling.

中文检查：文档和机器仅检查结构，不保证玩法、货权、访问、授权和市场。保留私有证据；任意未验门HOLD，机器输出不能自动发版。
