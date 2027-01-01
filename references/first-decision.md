# Independent first decision vs eventual task closure | 首次独立判断与试错结案
Use when a game claims that a learner understood a clue, rule, instruction or combination because they eventually completed a task. Eventual success and independent first judgment answer different questions.

## Matched contrast | 同题对照

1. Freeze the playable build, actual interaction entry, rules, case set and ordered decision slots before testing. Generate varied cases that change the correct combination without relying on fixed positions or order. Include ordinary mistakes, recoverable wrong routes and unclosed cases. / 冻结同版入口、规则、题组及有序决策槽；变换正确组合，覆盖错路、恢复、未完成。
2. Run a declared no-clue/fixed-choice policy and a clue-following policy on the **same case identities** using the same interaction path. Choose both policies and case coverage before seeing results; do not drop failed cases. Include a counterfactual pair where the unchanged layout admits different correct actions when the clue changes. / 事先确定不看线索的固定策略与按线索策略，以相同题目、真实交互路径对照；改变线索、保持布局作反事实核验，失败也计入。
3. Record the earliest deliberate binding submission of the **whole joint choice**, not a hover, incidental drag contact, candidate inspection, non-revealing replay/readback, subtitles, or putting an object back in place. If choices commit independently in the real UI, define the joint assessment boundary before testing and retain per-slot first commits in a **separate assessment model**; this checker only accepts atomic whole-vector commits and cannot evaluate slot-by-slot or withdrawn commitments. Do not combine later corrected choices into a fabricated first decision. / 只记首次明确提交的完整组合；擦过、探索、原位放回、重听、字幕不算提交。独立分槽提交先定义联合边界并保留各槽首次原值，另用分槽模型；本检查器只接受完整原子提交，不支持独立分槽或撤销提交，不能以后来正确值冒充首答。
4. Track answer-revealing help separately: ordinary clue playback may be the skill being tested; showing a correct option, route or solution before the decision is assisted. Translations can be allowed for meaning-based tasks but may reveal the target in language-only tests: decide before running and classify accordingly. / 普通线索复听可以是任务本身；直接给答案/正确路线属于开卷提示。字幕、翻译是否泄题须按目标事先判定。
5. Keep all wrong attempts and real completion evidence; a wrong first decision followed by a repaired state is successful recovery, not first independent accuracy. Never replace the actual consequence with a quiz pass. / 保留实际错误、恢复与结案证据；错后成功是纠错不是首答独立正确，不把判题通过冒充真实操作结果。

## Required evidence | 必填证据

For each policy report: case count; cases with a first submission; first jointly correct; first jointly correct without revealing help; cases with revealing help before first submission or without any submission; correctly closed; recovered after a wrong first submission; unclosed and incorrectly closed. Use all scheduled cases as the denominator and report unknowns separately. Include exact cases, actions and visible state or permitted instrumentation tied to the exact build. If a trace is incomplete, label unavailable and obtain new evidence; do not replace it with guesses.

每策略报告：题数、首次已提交数、首次联合正确数、无泄题首次联合正确数、首答前泄题数（含尚未提交已泄题）、正确结案数、首错后恢复数、未结案及错误结案数。分母为事先规定全题组，未知另报。关联准确版本、实际入口及可见结果；缺失证据写未知并补测。

An equality of closure rates is not proof of equal comprehension. A fixed-choice policy can finish by trial and error. Even a large contrast between scripted policies is a **mechanical discrimination check**, not evidence of a child's comprehension, learning gain, retention or real-player results. Human first-use tests and device checks are separate; do not write automatic teaching-effect conclusions.

结案率相同不等理解相同；固定策略也可能试到正确。脚本对照只证明机制能否区分策略，不证明真人学习效果、留存、设备表现或教学有效性，真人首玩需另外验收。

## Offline checker | 离线核对

Run `node --test scripts/test_first_decision.mjs` for synthetic positive/negative fixtures. Run `node scripts/check_first_decision.mjs your-trace.json` with a private trace. JSON contract:
- `cases`: nonempty array of unique string `id`, each `expected` array is the full ordered vector of correct semantic IDs.
- `runs`: at least two unique string `id`, each `trials` includes every case exactly once, with `caseId` and ordered `events` (empty is allowed for an unstarted case).
- Event `kind`: `commit` includes a complete ordered `choice` vector, all nonempty strings; `finish` is an observed terminal outcome after at least one commit, not permission to fabricate a finish. `reveal` marks any answer-revealing intervention. Noncommitting `hover`, `listen`, `relisten`, `subtitle`, `inspect` carry no direct award or commitment. `return` means only putting an unsubmitted object back before the first commit; after a commit it is rejected to avoid mislabeling withdrawal. Actual withdrawal of a committed choice is outside this trace contract; do not relabel it as passive or claim closure from a withdrawn decision. Separately log and assess the real state. Replaying a solution is logged as `reveal`, not only as passive replay. Unknown types, incomplete commitments, mismatched case coverage, duplicate IDs and post-finish events fail.
- A valid terminal trace without a correct final choice is reported as incorrectly closed. Correct choice without finish remains unclosed. A missing first submission is never counted correct. `revealedBeforeFirst` counts any revealed case before its first commit, including revealed cases that never submit at all; the aggregate equals the number of case-level true flags.

`return`仅指首次提交前未提交物品的原位放回；提交后撤销不得伪装成被动动作，也不能由已撤销决定宣称结案。

脚本按声明的事件序列与预先冻结的答案比较；不是游戏执行器，不认证题目答案、不检测漏录/伪造、不能证明完成画面、统计显著性、真人学习、版权、游戏质量或发行资格。输入/日志保持私有。只用自行构造的抽象符号测试，不带真实游戏数据。脚本退出0表示结构可计算而非验收通过；非零表示输入不完整或非法。
