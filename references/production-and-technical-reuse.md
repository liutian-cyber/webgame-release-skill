# MVP production, engine selection and shared components | MVP研发与技术复用

Use after direction approval or reproduction of a specific existing failure. A complete small game beats a giant non-fun build. Prefer proven source plus narrowly scoped fixes.

## 1. Pick an engine from the game | 技术选择

|Game need 游戏需求|Candidate path 候选|Verify 先验证|
|---|---|---|
|Puzzle/card/turn-based|HTML/CSS/JS + SVG; canvas if needed; modular core|Input, visual layout, asset loads, save, independently testable rules.|
|Many moving sprites/physics|Canvas or established licensed browser engine|Collision, performance on mobile, package size.|
|Existing rich animation/engine|Preserve established engine unless measured blocker|Platform HTML5 export, memory, SDK, render sizes, notices and maintainability.|
|Open-source candidate|Audited exact version and license, targeted module reuse|Dependency maintenance, distribution rights and tool availability; no blind script execution.|
|Cloud/third-party AI|Verified legal authorized or free service|Actual connection, quality, cost/rights. Don't repeat proven base tests.|

Use smallest reliable architecture capable of visual target. No guaranteed 10× speed or 50% less code before measurable baseline, same functionality, comparable workload and report.

## 2. Milestones | 研发计划

- M0 direction evidence/budget/stop gate.
- M1 one genuine core loop: actual failure/success, next/retry. Placeholder assets acceptable only in private prototype.
- M2 one polished representative level: actual first win, touch, visual identity, rights, audio, save and language. Have independent person try; if poor, redesign. Don't build 50 levels first.
- M3 expand proven loop with genuinely new goals/state/layout/scene/detail, measured difficulty and independent reviews. Test representative first/middle/last; disclose exact coverage.
- M4 freeze source, independent QA, platform-specific SDK builds, original assets and official media.
- M5 approved release, actual data/feedback, reversible fixes.

Every milestone records deliverables/pass/remaining budget/stop trigger. Never inflate content/tools to look busy.

## 3. Component boundaries and reuse | 共享组件

|Layer 分层|Responsibility 职责|
|---|---|
|Rules/core|Pure state transitions, genuine win/loss/scoring, deterministic seeds and invariants.|
|UI/input|Render actual state, dialogs, touch/keyboard, localization, zoom/focus, duplicate-action guards.|
|Content/assets|Manifest, coordinates/dimensions, metadata, rights ledger and notices.|
|Persistence|Versioned schema/migration, reload, safe fallback; don't overwrite known-good save after read failure.|
|Audio|Actual events, browser gestures, preferences, mute/visibility/pause, bounded effects.|
|Platform adapter|Official ready/storage/reward and pause lifecycle; standalone works without platform; no fake ads.|
|Release|Exact source/build hash, authorized scope, older public version and rollback, evidence and data ledger.|

Reuse proven components only where appropriate; one owner per changed artifact, coordinator merges, reviewer verifies same candidate. Narrow diffs, common source for platform editions, never rewrite all game logic for a UI polish or SDK bug. Document what is byte-identical, what changed, why and rollback. Do not copy private or proprietary assets across projects.

## 4. Practical failure patterns | 真实技术教训

- Mahjong: tile count/wall invariants, valid melds/replacement draws, genuine legal win and score. Two game modes and English-first language must retain shared state; verify model fixtures and button → real action → victory separately.
- Spot-the-difference: current round survives hint, zoom, reload; completed ad only grants a single hint, no stacking/fake award; optional sequential reward stops at no unresolved clues. Test difference region pixels, real hit targets and final modal.
- Tower defense: true kill/defense objective before victory, not timer alone; enemy and controls visible on phone, genuine resource/upgrade/action-to-feedback, pause.
- Actual platform preview once exposed cross-origin parent frame access failure despite local model. Keep one SDK initialization; safe authenticated dedicated messaging or single document. Authenticate source/origin/session, restrict commands/data and reject stale callbacks. Never disable browser security or fake results. Retest official platform.

## 5. Evidence handoff | 研发交接

Capture baseline, exact input/output versions and hash, tests/commands/results, compatible features, failure causes, performance/sizing environment, unknowns and next action. If account/service unavailable, save useful artifact, report specific blocker and safe fallback. Do not transfer private code/credentials to third parties without authorization; no endless retries or unnecessary quota. Simulation success is not official certification or revenue.
