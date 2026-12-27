# Premium mobile UI and first-session playability | 手机高质量UI与首局体验

Use when starting an MVP, improving first impressions or fixing game feel. A game must feel intentional, not a desktop form squeezed onto a phone.

## 1. Design matrix | 视觉与交互矩阵

|Area 要素|Baseline and actual measurement 实测标准|
|---|---|
|First screen 首屏|One promise and one primary start action; no nonessential sign-in or long setup. Aim core action within 10s and understanding within 15s, measure rather than claim.|
|Portrait/landscape 方向|Start 9:16 portrait when appropriate, but respect mechanic/platform. Test 360×640 and 390×844, compact 320 width, platform landscape e.g. 760×570/1280×720; actual embed takes precedence.|
|Visual hierarchy 层级|Goal and game space first, then controls/feedback, then optional stats; clear focus, coherent color/material/icon style, not default browser tables.|
|Typography/contrast 可读|Short natural labels, legible type on variable backgrounds; avoid color-only critical signals.|
|Touch targets 触控|Aim 48×48 CSS px frequently used targets with clear spacing; for dense boards use precise taps/appropriate zoom and actual touch tests.|
|Safe area 安全区|Respect device safe insets/dynamic viewport/bottom bars; keep controls/time/board visible; no horizontal overflow or obscured controls.|
|Motion/audio 反馈|Actual state-linked feedback, controlled effects, reduced motion where possible, independent sound toggles; no uncontrolled loud animation.|
|State 交互|Every visible button responds: pressed/selected/disabled/loading/error. State cues follow game logic.|
|Language 双语|English default overseas, Chinese switch immediate and saved; correct game terms, all buttons/help/results/accessibility labels, no clipped long text.|
|Recovery 恢复|Pause/resume/retry/next visible; explicit restart for progress loss, reload/background saves/restores as intended.|

## 2. First-session design card | 前30秒与首胜

- 0–5s: show one clear goal and primary action. If assets are still loading, truthful status; don't hide gameplay behind a fake ready state.
- 5–15s: meaningful core action, one short instructional cue with a valid target. Reward correct action immediately using actual visual/audio feedback; mistakes understandable and recoverable.
- 15–30s: visible progress and cause/effect; player remains in control. Avoid unrelated popups.
- First win: true condition, achievable first session, target time by genre (e.g. tower-defense 1–3 min), understandable victory/failure, meaningful reward, optional celebration and next/retry/inspect. No impossible first challenges or luck-only traps.
- First replay: visible new reason (new scene/setup/goal), clear progression, authentic practice and difficulty curve. Early ads must not interfere with learning; rewards are optional, not necessary to win.
- Validate one small polished loop with independent tester feedback before bulk content. If user dislikes it, redesign or stop.

## 3. State and action map | 交互状态表

Record current state, visible elements, valid action, immediate response, state mutation, animation/audio event, pause/background behavior, next state. Include ready/loading, playing, paused, won/lost, inspection, ad showing/cancel/no-fill, resume/reload. When a touch triggers a modal, block underlying controls and prevent same physical touch's compatibility click from acting on the modal; later genuine touch/keyboard must work. Last hit should trigger one real victory, not scripted animation.

## 4. Actual phone interaction | 手机实测

Capture actual 360px first screen; start, complete one level, inspect board/result, pause/resume/reload. Test compact size and actual platform landscape iframe; no clipped edges/overlap, correct two-language labels. Walk one genuine failure/retry path; test fast taps, keyboard where supported, visibility, sound off, interrupted load. A screenshot or DOM assertion is not a playtest. Ask independent player what they thought the goal was, what they'd do next, why they won and whether they'd replay. Record actual answers and sample limits.

**Experience / 真实经验：** a spot-the-difference final touch once triggered a compatibility click that inadvertently closed the victory dialog. Real touch exposed it; require a P0 regression. Mahjong win recognition must use actual tile combinations, not prewritten animation. A pretty screenshot does not prove playable UX.
