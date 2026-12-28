# Premium mobile UI and first-session playability | 手机高质量UI与首局体验

Use when starting an MVP, improving first impressions or fixing game feel. A game must feel intentional, not a desktop form squeezed onto a phone.

For a measurable before/after UI revision, fill the optional [visual contract](visual-contract.md) privately. Its checker reports only the consistency of submitted values; visual and actual touch review remain mandatory.

## 0. P0 visual approval | 前置美术门

This is distinct from technical QA. **No owner acceptance link, bulk levels, final-looking promotion, or release until every applicable visual row passes**; FAIL/BLOCKED/NOT TESTED blocks the next phase. Internal rough prototypes remain internal. Do not average away an aesthetic failure with passing rules/layout tests.

1. **Two relevant free public game references:** open each real game view or official actual gameplay screenshot, record title, URL, date, screenshot/scene and specific observed principles (mood, material, scene legibility, controls/feedback). A marketing render/search title is not evidence. Learn general principles, never copy recognizable art/assets, layouts or branded identity. If two cannot be inspected, record BLOCKED. Example independently observed on 2026-12-27:
   - [Empire: City Builder developer release](https://itch.io/t/7307637/empire-city-builder-free-medieval-city-building-strategy-playable-in-your-browser), [actual developer screenshot](https://img.itch.zone/aW1nLzMxNzc0MDI0LnBuZw%3D%3D/original/ugWMgX.png): world-led arrangement; distinct rooftops/buildings, trees and river banks; narrow status bar and compact construction group.
   - [Cradlecrown official devlog](https://huseyineneserturk.itch.io/cradlecrown/devlog/1740249/cradlecrown-v27v30-civilization-rules-performance-fixes-and-a-rewritten-tutorial), [v2.7 actual running-game capture](https://www.huseyineneserturk.com/_astro/v27-hud-en.DlFqrFJ2_Zgkjqs.webp): consistent bronze/paper theme, narrow status cluster and fixed contextual selection controls, protected playfield. Both are genre-relevant visual references, not verified mobile usability or performance, and must not be copied. Choose different comparators for different genres.
2. **Art brief before expansion:** genre fantasy, camera/viewpoint, player actions, coherent palette/materials/light, silhouettes and scale of main entities/props, typography, purposeful icons, responsive layout and motion/audio cues. Build one representative *playable* first screen with near-final original art. Preserve original masters and frozen runtime bytes.
3. **Independent reviewer (not the maker):** open native-size current-candidate 360×640, 390×844 and actual target desktop (e.g.1280×720) screenshots of first screen, normal action, selected/disabled and paused states, changed model/attributes after upgrade/progress, victory and failure when applicable. Use real touch/click and actual audio listening evidence; screenshots alone do not verify motion or sound. Compare EN/中文 fit. Record candidate SHA, reviewer/date, exact viewports, concrete evidence and result/reason for each row. A browser viewport is not a physical device. Save verified artifacts immediately; see durable P0.

|Mandatory criterion / 必过项|PASS evidence / 实际可见证据|
|---|---|
|Theme unity / 主题统一|World, characters/objects, frames, typography, materials, colors, light, icons and motion feel like one intentionally designed product.|
|World first / 场景优先|Normal playfield is the focus; one compact persistent HUD, secondary contextual controls. Avoid equal-weight box walls, browser/SaaS dashboard chrome, tiny portrait letterboxed into desktop without reason, and obscured enemies, goals or actions. Respect world aspect, perspective, and touch-coordinate mapping.|
|Finished assets / 正式资产|Objects/characters/buildings show distinct readable silhouettes and roles; coherent detail, material, perspective, lighting, contact and composition at actual size; no emoji as official system icons, generic placeholders or crude geometry masquerading as finished assets. Purposeful high-quality vector/abstract/pixel styles may pass; respect each product’s explicit aesthetic direction. If the owner rejects a style, change that game's full world treatment consistently, not merely paste polished sprites on an unsuitable background.|
|Hierarchy and primary action / 层级CTA|Obvious primary action and goal, secondary resources and tools, clear labels and button state, adequate contrast/spacing, all targets visible at each required size.|
|Exclusive states / 互斥状态|Normal, selected, blocked, paused, win and loss visually match true mutually exclusive game states; input cannot leak through modal. Don't rely on color alone.|
|Actual action/upgrade/win feedback / 真视听反馈|Real interaction is timely and visible/audible; progression changes real object appearance and attributes, success/failure explains cause and next/retry. Verify ear-listening separately, not simply audio file exists or media plays. No excessive flashes, fake celebrations or loud interference.|
|Originality and consistency / 原创与同版|Actual near-final world matches cover/brief; source/rights recorded; images are current actual candidate and checked independently, not generated mockups. For no-character/no-building genres, apply to actual core objects/state and record why.|
 
### P0 addendum: in-context art and motion | 原尺寸美术与动态门

- **Reference → implementation:** from each of the two actual peer-game views above, record one specific observed design choice, why it helps the target player, what original change was implemented, and the candidate screenshot/timecode proving it. Require a real first-screen comparison, not just two links or a copied art/style identity. Judge the first level as a product: world and important objects, character/building silhouettes, themed HUD and action cards, clear objective, visible progress and legitimate reward/next choice. No need to invent characters/buildings for other genres.
- **Approve assets in the world, not on an isolated sheet.** Before generating an entire set, compose representative art against the actual gameplay background with the intended camera, crop, layer, ground anchor, occlusion and UI at target CSS size and device-pixel ratio. Record source dimensions, visible painted body bounds (not just transparent container), displayed dimensions, aspect/filter policy and minimum readable size found by actual-size inspection; validate on the smallest supported play view and with sprites overlapping or moving. The action-bearing subject must read before background detail or labels. Compare original and rendered asset at 100% display; do not enlarge screenshots to pass. If too small/blurred, separate silhouettes, reduce competing background detail/contrast locally, improve scale/framing/materials, and rerender before extending the family. High native resolution alone does not guarantee small-screen readability. Favor a coherent art-directed composition rather than a blanket filter.
- **Motion evidence, not a static screenshot:** on each minimum mobile viewport collect at least 20 seconds of actual continuous interactive play for moving/action-driven games; include idle, real player inputs, movement/attack or genre-equivalent action, state transitions and representative live combat/interaction, with win/loss separately if longer. Record a continuous screen video when available and inspect at normal speed and frame-by-frame around defects; if not available, keep time-stamped consecutive sampled frames plus geometry/frame-timing trace, mark it as sampled (not video), and do not claim full motion or device validation. Confirm fixed world/HUD anchors remain fixed except intentional camera/viewport changes, mobile touch targets stay put, movements are smooth at intended cadence, and feedback never obscures the goal. For nonmoving games, test actual transitions/animations instead. Use per-frame position/anchor and timing measurements when possible; isolate static terrain/structures from dynamic units/effects, update persistent UI only when state changes, avoid reconstructing unchanged layers, and decouple presentation interpolation from simulation ticks when appropriate. Do not confuse browser rAF frequency or capture overhead with measured game animation/device FPS.
- **Independent review controls the decision:** record evidence type (physical device, mobile emulation, desktop, still, sampled trace, video), device/browser/viewport/DPR, candidate ID, observed issue, and whether reproduced or unresolved. A real-device complaint that is not reproduced in emulation remains open; do not dismiss it with stable anchor geometry, no JS errors, or passing game rules. A visual FAIL/NOT TESTED or unresolved device-specific issue holds delivery and expansion until appropriately retested. Screenshot success alone does not clear motion. When a genuine video or required physical-device check cannot be performed, record the missing evidence and hold the relevant claim; use the least expensive targeted retest, not a full unrelated test suite.

中文：两款真实同类截图各记录“观察→价值→原创落实→候选实图/时间点”。代表美术先放真实背景、按目标CSS尺寸和DPR、正常镜头/锚点/遮挡/UI合成，检查实际可见轮廓，不看透明画布大小或放大原图。主体、首关目标、建筑角色、卡片、进度奖励优先于背景细节。动态游戏至少20秒实际操作，录屏正常速度及问题逐帧复查；无完整录像则记录时间戳连续采样图+几何/帧时序，明确不是录像。核对HUD及场景固定锚点、平滑移动、真正战斗/反馈、真实设备与模拟之区别。真实手机反馈未复现仍是开放缺陷，功能PASS不能抵消审美或运动FAIL；先精准修复和复测再扩大制作。

Each row PASS or HOLD. Current art gates cannot be waived by no clipping, tests, or marketing assets. Keep standard rights, gameplay, ad and marketplace P0 intact. Save artifacts and readback verification before further work.

中文：先看两个同类免费公开游戏实画面并记URL/日期/观察，借鉴原则不复制资产。先原创美术与可操作首屏，独立于作者的人打开实际360/390/桌面截图，实操动作、升级、胜负和试听，逐项核对主题统一、游戏世界非仪表盘、角色建筑核心物件正式质量、主CTA、目标视野、互斥状态、真视听反馈。拒绝正式emoji和几何占位；高质量有意抽象/矢量仍允许，但尊重具体游戏明确风格要求。FAIL、BLOCKED、NOT TESTED均禁止用户验收链接、扩关及公开；功能PASS不能抵消。证据与精确候选必须持久化。

Additional references for the addendum: [create-game-assets](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) (representative asset, runtime constraints), [game-visuals](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/game-visuals/SKILL.md) (visual focus and separate render/filter/clarity checks), and [game-ui-ux](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/game-ui-ux/SKILL.md) (scaling, safe zones, state-driven HUD). These support our original evidence and stage-stop recommendations; no external code or artwork included.

Principles informed by [OpenAI game UI frontend](https://github.com/openai/plugins/blob/main/plugins/game-studio/skills/game-ui-frontend/SKILL.md) on themed HUD and protecting play, and the [MIT Game UI Skill](https://github.com/maitrithanh/game-ui-skill) on design briefs, tactile states and visual inspection (third-party fonts have separate licenses). No code or assets from either are included; our independent reviews, preservation requirement and stage-stop are our own process.

For a menu/CTA revision, read the [first-impression gate](first-impression-gate.md): compare real peer interfaces and review cover, description, actual gameplay screenshots and welcome as a single player journey. An owner visual rejection reopens the gate; actual-size evidence and a specific art-direction change are required, not a color swap.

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
