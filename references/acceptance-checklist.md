# 发行前验收清单 v1.0

P0 = 不通过就不发布；前置视觉P0及持久化P0不通过还阻止下一阶段、扩关和用户验收链接；P1 = 优化或记录已知限制；M = 真实发布后指标，不得用模拟数据冒充。每一项附候选版本/结果/证据/测试环境。未测就是NOT TESTED。

## P0通用门槛

|门槛|操作验收|
|---|---|
|原始版权|有原创/明确允许商用的资产清单；每份音乐、音效、图像、字体、外部库注明来源/许可/必要署名。资产中无别人的Logo、保护角色、未授权音乐；AI制作需向平台如实披露。|
|前置视觉P0|两款同类免费公开游戏实际图/URL/日期及原则；独立评审本候选实际360×640、390×844、桌面场景/控制/升级/胜败，逐项核对主题统一、世界非仪表盘、正式资产、目标CTA、互斥状态及真视听反馈（见[视觉门](mobile-ui-and-first-session.md#0-p0-visual-approval--前置美术门)）。禁止正式emoji/几何占位，允许成熟抽象风格。FAIL/BLOCKED/NOT TESTED不得交用户验收或扩关。|
|原尺寸与动态P0|代表美术实放当前真实背景+实际视口CSS尺寸/DPR、可见主体尺寸与轮廓、过滤/锚点/主体背景层级；两款同类的观察→原创落实→候选证据；首屏目标/场景/角色建筑或核心对象/卡片/进度奖励。动态游戏每个最小手机尺寸至少20秒真实交互录屏及逐帧缺陷检查；无完整录像则时间戳采样图+时序轨迹，不能冒称录像或完整运动验证。静态HUD/背景锚点、移动平滑、实际动作/战斗；真实设备反馈未复现仍待解决，独立美术/动态FAIL不得被技术PASS抵消（见[补充门](mobile-ui-and-first-session.md#p0-addendum-in-context-art-and-motion--原尺寸美术与动态门)）。|
|持久化P0|即时保存原图/音频源、可运行源码、冻结ZIP、实测截图/录像/QA；获准私有Library或版本仓库，保存凭据+读回SHA256/字节+身份对比、持久清单。未验证或丢失即阻止依赖下一阶段，不能把临时目录、生成链接或上传尝试当备份。详见[持久化验收](production-and-technical-reuse.md#6-p0-durable-checkpoint--持久化验收)。|
|商店介绍|首句说明玩家体验和爽点，首张封面真实反映玩法，界面截图不误导。所有英文内容同时有自然中文版本，默认英文。|
|启动|实际从首屏开始，不需要无关登录，核心玩法在约10秒内可开始。第一关规则短而明确，操作期间无需读长说明。|
|基础操作|菜单/返回/开始/拖拽/点击/提示/确认/重来真正生效；手机触控核心按钮建议至少48×48 CSS px；地图、关键敌人、手牌、时钟、必要按钮无遮挡。|
|多尺寸|独立实测至少360×640和390×844；320宽可作为紧凑检查；按平台覆盖真实嵌入横屏尺寸（如760×570、1280×720）。无水平溢出、裁切、交互重叠。|
|语言|英文默认，中文即时切换并保存偏好；全流程含工具提示/按钮/敌我名称/结算；不出现机器翻译荒谬术语。|
|首关难度|实际完成首关；先让普通玩家学会并取得爽感，不能依赖反复刷、随机运气或强制看广告。塔防首关建议1–3分钟；其他品类根据核心循环定义。|
|真实反馈|攻击实际命中→相应音效/血量变化；升级实际属性和可见外观变强；胡牌/找对/过关真实事件→明显标记、声音、庆祝和奖励。禁止虚构胜利、只报数字、结果不清楚。|
|状态|胜利与失败互斥；最后一次真实touch必须保留庆祝弹窗，不得由同一触摸后继click误关闭、跳关或重玩；之后新手势/键盘正常操作，自动过关在声明时间内才发生且可取消。暂停冻结时间和玩法动画/音效；后台冻结、恢复稳定；重载保存进度/设置，重开仅由玩家明确操作；下关入口永远可找到，自动推进可取消。|
|音频|原创或允许商用音乐与音效，各自可明确控制；浏览器首次手势解锁；背景音不盖过动作反馈，不持续嘈杂；暂停/后台/平台广告时停音。至少一次真人实际听感核对或明确未验。|
|广告|按[广告P0分层](marketplace-release.md#ad-p0-evidence-and-recovery--广告故障分层验收)验证单请求/去重、真实官方奖励完成、正常无库存/频控、失败/超时/取消、后台/重载、暂停原因/音量/存档恢复、实际移动端广告覆盖与关闭。Mock/官方非计费测试/自然上线证据分开；广告破图及未复现用户反馈保持-open，不可假测计费或收益。广告免费版验证无SDK/请求后才标N/A。|
|稳定性|启动/主循环/胜负/重开无阻塞报错、无无限循环、无持续增长的粒子/监听器；正确处理缺失素材、断网和SDK不可用。60fps是目标，必须说明测试设备/采样，不能只因模型跑通就宣称中档手机60fps。|
|打包/平台|根index.html和必要资源齐全、ZIP CRC有效、无秘密/私有历史/测试桩、无不相关SDK。新版平台实际加载且点击成功，官方检查如需须完成。未经授权不要收费/改变协议。|

### Camera, scale and event-driven motion P0 | 真实游戏镜头、比例及动作门

For dynamic world games, expand the in-context visual gate with these four measurable checks (apply relevant equivalents to other genres):

1. **Stable camera and controls / 稳定镜头与控制。** Record real input against world/map and HUD anchors through combat, build, pause, and viewport-height/inset changes. Without intentional camera input or a clearly signaled designed transition, the world must not jump, zoom, reset or unexpectedly change composition. Test the minimum supported viewports; preserve essential controls, inspect geometry over time and check whether world/entity nodes are unnecessarily replaced. Distinguish browser emulation from actual physical-device verification.
2. **Shared world scale and anchors / 世界比例与脚点统一。** Use a consistent world-unit scale, projection, lighting, and believable entity footprints; anchor sprite frames at their feet/base, preserve anchor across different animation frames and facing, and sort occlusion by actual ground contact. At real CSS size/DPR, the target, action silhouette and routing must remain legible; asset-sheet quality alone does not prove integration quality.
3. **Real movement and attack / 真实移动与攻击。** Use distinct, readable poses/state transitions for idle, locomotion, windup, strike and recovery as the mechanic needs. Verify actual input and animation timing against hit, target and HP/state changes, including pause/resume and interruption. Static sprites merely sliding or HP decreasing without a real attack pose do not satisfy the motion gate. A limited number of directions/frames may be acceptable only if the actual target-size result is clear; record the real count, not the intended artwork specification.
4. **Cohesive live UI / 整体视觉协调。** Judge the final integrated screen and real interaction, not an isolated render or engine demo: camera scale, terrain, entities, HUD and controls must feel like one coherent playable world. Compare the actual target viewport against the previously researched comparable works for composition and readability without copying assets. An independent aesthetic rejection or unresolved user-reported defect remains HOLD; camera, animation, error-free execution or simulated victory cannot by themselves establish commercial visual readiness.

Implementation references, not mandatory engine changes or licensed asset sources: [Phaser official isometric depth-sorting example](https://phaser.io/oss/examples/v4.1.0/depth%20sorting/view/isometric-map) (ground-related depth), [PixiJS animated-sprite guidance](https://github.com/pixijs/pixijs-skills/blob/main/skills/pixijs-scene-sprite/references/animated-sprite.md) (frame sequences). Use compatible original/licensed assets and existing architecture; do not copy third-party code or artwork without checking license.

**Observed case / 真实案例（未发布）:** An earlier RTS candidate was rejected by its owner after physical-phone play: unexpected screen changes, poor proportions, attack sprites without visible attack poses and an incoherent interface. An isolated camera revision corrected three identified jump-screen sources. Browser emulation at 360×640 and 390×844 each captured at least 23.7 seconds and 22 measurement samples with fixed viewBox, unchanged terrain/guard nodes, simulated viewport height reduction (660 to 605 and back), Attack/Build/pause actions, visible controls and no observed errors. Separately, a new original four-character sheet was processed into 20 RGBA fixed-foot-anchor pose frames (idle, two walk poses, windup, strike; two horizontal facings, not eight). Two touch-driven browser combat wins took about 58 and 57 seconds, with 17 and 13 actual hit events respectively (30 total: cavalry 11, guard 7, archer 2, enemy 10), actual attack poses aligned with HP events, pause freeze, no observed errors or external network requests, and a real 22-second recording. These are browser-side camera and animation findings only, not a guarantee of a physical-phone fix. The overall art was still below the required commercial standard, and the final integrated UI needed renewed visual and dynamic verification. 中文：旧RTS版真机被否，存在跳屏、比例失衡、无攻击姿态与界面割裂。分离镜头候选定位三处跳屏原因；小屏浏览器模拟两轮各≥23.7秒、22次采样，viewBox/地形与卫兵节点稳定，模拟高度660→605→恢复，真实攻击/建造/暂停操作可见、0报错。原创四角色20固定脚锚RGBA姿态帧（待机、两步行、蓄势、出击），仅2水平朝向；两场真实触控浏览器胜利约58/57秒、17+13真实命中（骑兵11/卫兵7/弓兵2/敌10），姿态与HP事件同步、暂停冻结、0报错及外网请求，留22秒实际录像。仅验证浏览器中的局部镜头/动画机制；不保证物理手机问题解决，更未通过整体商业美术及最终合并界面复验，不应发布。

**Merged-candidate follow-up / 合并版复验：** The integrated private revision subsequently passed both 360 and 390 CSS-width camera checks and a real touch-driven 390-width browser victory in 58.76 game seconds, with 16 actual strike events and a frozen pause state. The separate independent quality review still allowed private evaluation only, not commercial readiness. Real-device feedback and aesthetic review remain separate from browser metrics.

### Raster visibility regression | 栅格可见性回归

For an actual missing/unstable artwork report, first freeze the exact failing runtime and actual target-size capture. If the game already has correct raster assets, isolate rendering path rather than regenerating assets or replacing engines. The following small A/B is applicable to any renderer, not a blanket ban on SVG:

- Record exact baseline/candidate digest, actual browser/build, CSS viewport and DPR, scene seed, state, camera/viewBox and pressure condition. Save the same real authored asset hashes, intrinsic dimensions, alpha bounds, foot/terrain anchors and intended layers; define the expected visible ROIs/entity count before capture. Do not force a painted sprite with a new dummy or hide the failing state.
- Keep gameplay/map/state and source image bytes unchanged. Try one minimal rendering-path change (e.g., direct raster image/texture where a nested symbol/reference fails). Compare the same scene at both target small sizes, initial/settled/active captures, and pressure/reload where relevant. Inspect actual screenshots, not only successful network responses or DOM node count: all expected entities and essential background must be visible, no unintended shifts, clipping, opacity loss or layering errors. Compare stable regions and anchor geometry, allow only intentional dynamic pixels; mask/time-align animation, not a generous threshold that hides missing sprites.
- Verify a real input event, movement or interaction, actual state/animation poses, save/refresh as applicable, and errors/network conditions. Independent reviewer checks baseline failing screenshot, candidate screenshot and scoped source diff. Revert if either target size fails or logic/assets change outside scope. Record exact dimensions/test conditions and remaining physical-device/host/visual-quality gaps. A screenshot diff pass is not user comprehension or commercial aesthetics.
- Reference methods only: [gamedev-skills asset pipeline](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/create-game-assets/SKILL.md) ([Apache-2.0 license](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/LICENSE)); [Phaser](https://github.com/phaserjs/phaser) ([MIT](https://github.com/phaserjs/phaser/blob/master/LICENSE.md)); [PixiJS](https://github.com/pixijs/pixijs) ([MIT](https://github.com/pixijs/pixijs/blob/dev/LICENSE)); [pixelmatch](https://github.com/mapbox/pixelmatch) ([ISC](https://github.com/mapbox/pixelmatch/blob/main/LICENSE)). Learn asset normalization/anchors, direct texture rendering and pixel comparison concepts; no third-party implementation was copied, imported, or tested as a dependency in the example below. Do not add a library merely to reproduce this original check.

**Verified scoped case / 实测范围：** In an internal strategy-game candidate, three complex SVG-use rendering sites were changed to direct image references to the existing transparent PNGs. The original 360-width normal capture omitted two enemy sprites; enemy sprites disappeared in the original 390-width changed-background stress test. The background itself remained visible in both versions. The candidate restored the missing enemies in both fixed tests, retaining source image dimensions/foot anchors, map and gameplay logic. Actual dispatch and idle/walk1/walk2 states passed. This A/B verified the specific rendering defects in these browser test conditions, not the whole physical-device population, commercial art quality, or a released game. 中文：冻结前后版本、视口/DPR、场景状态与压力条件；以实际截图核对元素、背景、脚锚及层级，不只看DOM或载入成功。内部策略候选三处复杂SVG use替换原透明PNG直接引用，正常360原缺两敌兵、390背景变更压力下原敌兵消失（前后背景本身均可见）；定向实测恢复敌兵、原图尺寸/脚锚、玩法/地图不变，真实派遣与idle/walk1/walk2通过。只证明固定环境已测缺陷，不保证全手机或商业品质。

### Replay motivation and commercial UX | 再玩动力与商业体验门

- In addition to a genuine first win, design and actually play several consecutive runs: keep basic controls fair and understandable, but let meaningful choices, goals, challenges, discoveries, rewards or other system interactions change the next run. Avoid counting a cosmetic reskin, renamed stage, random unfairness, or another hand-pattern label alone as meaningful variation.
- During a first-session or repeated-run playtest, observe whether a player can understand why another run is worth starting, choose it voluntarily, and discover a visibly different consequence. Record which options appeared, what action changed which state, time-to-first satisfying event, abandonment point, and voluntary replay; distinguish actual observations from the intended design. Do not imply a retention percentage from one tester or a simulated victory.
- Commercial UX is a separate decision: evaluate first-glance appeal, clear tradeoffs/progression, satisfying real feedback, desire to replay, and overall visual cohesion at the actual device size. Internal successful runs justify technical readiness only; if independent quality review still rejects the game, keep it private. Actual cohorts and platform-defined retention/earnings are measured only after legitimate exposure. 中文：先验证首次胜利，再实玩连续几局，检验真实选择、目标、挑战、发现或奖励是否产生下一局的新鲜结果，不只换皮、换关名、换胡牌名。记录玩家是否自愿再开及原因、实际状态和放弃点，不能把模拟或单个测试者当留存。商业体验与技术通过独立判断；未达标仍限私测，只有实际平台自然数据才可证明留存及收益。

## 验收记录模板

- 游戏/版本/commit 或压缩包 SHA：
- 变更与不变项：
- 测试矩阵（真实设备/模拟设备/平台、分辨率、语言、模式）：
- 实际操作：起局→玩法→首胜或明确失败→继续/重玩→暂停→重载→语言/音量。
- 规则模拟：测试名称、样本规模、失败与复测；明确“MODEL ONLY”。
- SDK广告P0：候选SHA和SDK版本，mock/官方非计费测试/自然真实观测分列，实际请求→状态序列→终态及原因，音量/计时/输入、存档及奖励差值，设备/视口、广告容器截图/视频、未解决真机反馈；绝不制造生产计费请求或收益。
- 真实试听/录像/截图/错误日志位置：
- 独立视觉P0：两参照→原创落实证据，实际原尺寸合成、有效主体尺寸、评审者及逐项结果；动态片段起止/实际输入/问题时间点、固定锚点和运动检查、证据类型及真实设备/模拟区别、未复现反馈的处理状态；不得将技术通过当美术通过。
- 持久化P0：原始字节/候选/证据备份身份、SHA256、大小、读回结果、恢复路径；未验阻止下一阶段。
- P0失败或NOT TESTED：逐项；优先修复或如实留下阻碍。
- P1：可在不损害质量的前提下迭代。
- 负责人/独立复核/产品所有者验收：
- 发布结论：私有试玩、候选、草稿、提交审核、资格测试、公开发布中的**准确阶段**。

## M真实数据与迭代

每平台分别观察曝光、点击、成功加载、真实玩家/会话、完成首关、实际时长、退出位置、再开率、D1/D7留存（如平台量测具备）、广告请求/成功展示/完整观看/真实净收入。标注采集窗口和平台口径；曝光≠玩家，启动≠有效试玩，资格测试≠变现。可先用3–5分钟有效玩法留存、首关吸引率等作为内部目标，不把未获得的用户数据编成结论。优先修复玩家最常见退出或投诉点；规模够再比较版本。

## v1.1 additional decision gates | 新增验收门

|Gate|Evidence / 验收|
|---|---|
|Direction / 市场方向|Comparable research card with actual links/date and metrics definitions, observed needs/complaints, subjective direction score clearly labelled, concrete core loop and cost/stop trigger. Reject substituting votes or simulated tests for users/revenue.|
|Cover / 封面|Actual mobile thumbnail-size screenshot, honest genre/action signal, distinct crop verification, accurate typography, original/compatible rights record; current actual gameplay screenshot and promo cover distinguished.|
|Design / UI|Compare actual first screen, clear one main action, core target visible and reachable, interaction and feedback tied to true state. Small view/portrait/landscape/safe insets, bilingual fit, no repeated-touch dialog leak.|
|MVP first session / 首局|A genuine first win and intentional fail/retry live path. Sample beginner tryouts only when actually recruited and performed; record raw observations. Proposed gates are hypotheses, no claim until tested.|
|Root and SDK / 平台|Check current version's ZIP hash and actual preview root. Real SDK startup and official test callback evidence separate from local mock. Verify required actual assets/media; retain prior public version if candidate blocked.|
|Data / 复盘|Actual platform data, acquisition window, metric definitions, real sessions/players distinct and actual reported income; no invented growth.|

Use [market selection](market-and-open-source.md), [cover and asset provenance](cover-and-assets.md), [mobile UI](mobile-ui-and-first-session.md), and [MVP production](production-and-technical-reuse.md) only where relevant. Default test screen sizes are starting checks; actual target platform/user requirements take precedence.

**Separate human comprehension gate:** record uncoached first action, explanation, voluntary next run and alternatives; distinguish automation, owner feedback, recruited humans and natural cohort. See [competitive gameplay](competitive-gameplay.md). P0 functional touch PASS is not a learnability or aesthetic PASS. For spot-the-difference, audit every actual pair, contrast, precise regions/false differences, hints and complete transitions at actual mobile scale before expanding.
