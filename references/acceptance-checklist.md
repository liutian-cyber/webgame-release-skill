# 发行前验收清单 v1.0

P0 = 不通过就不发布；前置视觉P0及持久化P0不通过还阻止下一阶段、扩关和用户验收链接；P1 = 优化或记录已知限制；M = 真实发布后指标，不得用模拟数据冒充。每一项附候选版本/结果/证据/测试环境。未测就是NOT TESTED。

## P0通用门槛

|门槛|操作验收|
|---|---|
|版权及权属 P0（首位）|原创权属或核实确切允许商用的授权清单：图像、音乐/音效、字体、代码/外部库、角色、名称及必要署名。竞品只借鉴机制，不复制受保护表达、品牌/IP、可辨旋律或素材。权利不明→隔离/替换，未解决不得发布；AI制作如实披露，不许承诺绝对无法律风险。Rights priority precedes aesthetics, gameplay and commercial effectiveness.|
|前置视觉P0|两款同类免费公开游戏实际图/URL/日期及原则；独立评审本候选实际360×640、390×844、桌面场景/控制/升级/胜败，逐项核对主题统一、世界非仪表盘、正式资产、目标CTA、互斥状态及真视听反馈（见[视觉门](mobile-ui-and-first-session.md#0-p0-visual-approval--前置美术门)）。禁止正式emoji/几何占位，允许成熟抽象风格。FAIL/BLOCKED/NOT TESTED不得交用户验收或扩关。|
|原尺寸与动态P0|代表美术实放当前真实背景+实际视口CSS尺寸/DPR、可见主体尺寸与轮廓、过滤/锚点/主体背景层级；两款同类的观察→原创落实→候选证据；首屏目标/场景/角色建筑或核心对象/卡片/进度奖励。动态游戏每个最小手机尺寸至少20秒真实交互录屏及逐帧缺陷检查；无完整录像则时间戳采样图+时序轨迹，不能冒称录像或完整运动验证。静态HUD/背景锚点、移动平滑、实际动作/战斗；真实设备反馈未复现仍待解决，独立美术/动态FAIL不得被技术PASS抵消（见[补充门](mobile-ui-and-first-session.md#p0-addendum-in-context-art-and-motion--原尺寸美术与动态门)）。|
|持久化P0|即时保存原图/音频源、可运行源码、冻结ZIP、实测截图/录像/QA；获准私有Library或版本仓库，保存凭据+读回SHA256/字节+身份对比、持久清单。未验证或丢失即阻止依赖下一阶段，不能把临时目录、生成链接或上传尝试当备份。详见[持久化验收](production-and-technical-reuse.md#6-p0-durable-checkpoint--持久化验收)。|
|首次印象P0|真实同类竞品四项证据：实际卡片封面、前两行简介、真实玩法图、实机欢迎/按钮；同尺寸独立审查本候选四项与真实双语触控进入；任何FAIL/BLOCKED/NOT TESTED阻断交付。见[四项验收门](first-impression-gate.md)。|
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

### Transactional scene-load P0 | 弱网原子切关

Apply to asynchronous essential scene content. Visible media and committed game state are one transaction; a partially loaded candidate is not the active scene.

- Stage the requested candidate off the active display. Fetch and decode all required base images, patches/masks/overlays and metadata; verify dimensions and coordinate mappings before replacing the active scene. HTTP success alone does not prove decoded pixels.
- Assign each intent one request identity/token. Only the latest still-valid request can commit; recheck immediately before commit, after asynchronous steps. Stale success, error or timeout cannot change active images, HUD, save, progress, hint, journal, retry prompt or ready state. Cancel superseded work where practical, but cancellation does not eliminate the identity check.
- Commit the complete image pair, scene ID, overlay data, progress restore/initialization and ready state consistently. Do not clear old images, reset progress or save advancement early. During waiting, failure or timeout, retain the last playable scene and appropriate current input, progress and timer/pause policy. First boot without a valid frame needs an explicit recoverable error and Retry, not a blank endless loader. Retrying must not invent a win or reset a completed journal.
- Independently inject failures in actual target browsers: base resource, patch/decode, slow B followed by C (A stays until the complete valid C is ready; B cannot overtake), Retry in-progress and at boot, first-win automatic next-scene failure, reload and zoom/hint overlay. Record candidate SHA, viewport/device, request IDs, active/pending scene, actual before/during/after pixels, progress, journal/save/hint and timer policy. A deadline simulated or not observed on a real clock remains NOT TESTED for that clock; separate mock, actual browser and official platform evidence. Mark N/A only if the relevant asynchronous loading path does not exist.
- Prefetch only bounded likely-next assets after first interaction is ready, when data/connection/memory conditions permit. Never block startup on all-level preloads. Cap concurrency, prefer current user action, and prevent stale prefetch from committing.

**Verified scoped case / 实测范围：** In an internal 30-scene difference game, 360-width base failure or 390-width patch failure left the old view blank/partial and ready=false. The revised candidate preserved the old pair and 1/5, allowed touch 2/5 and Retry of next scene to 1/6. From A, delayed B (2.8 s) could not overwrite C; old pixels remained until decoding completed. First-boot failure was retried. After winning 5/5, failed auto-next retained win image and journal 5; Retry opened 0/6; 1.7× zoomed hint ring remained aligned. Journal/hint use persisted. Six earlier mock branches were model-only; 20-second fallback NOT TESTED with a real clock. The 30 scene asset bytes and rules/journal core were unchanged. This is limited internal browser evidence, not all scenes, physical phones, human retention or public launch.

中文：关键素材先完整预载解码、核对维度与坐标，再仅当前有效token统一提交。过期回调不能改图、存档或HUD，失败保留旧可玩态及进度、按原策略计时/暂停；首屏无旧图给错误与Retry。实测360基础图/390补丁失败旧版空白或部分显示且ready=false；修复后保留1/5、触控2/5、Retry下一关1/6，B延迟2.8秒不覆盖C；首屏重试、5/5首胜后切关失败保留胜图及图鉴5、重试0/6、1.7倍提示圈对齐。图鉴及提示计数保留，30关素材和规则核心未变。6组mock仅模型，20秒兜底未实钟。不保证真机、全关实玩、留存或公开发行。禁止盲目预载全关。

**Subsequent verification / 后续实证：** The public standalone itch.io update loaded both complete images and preserved prior scene 02/30 progress (1/6), first-scene three stars and 5/9 journal items; previous builds were retained. A separate platform-adapter candidate passed owned local Chromium 360/390 mock-SDK real touch paths: boot failure game_ready=0 and Retry one unique ready; base/patch failures retained 1/5 and permitted continued 2/5; delayed B did not overwrite C; two free hints exhausted, cancel awarded none, duplicate reward callback awarded exactly one and host pause persisted until resume. Recorded tests had no external-network or JS errors. These are local mock-SDK browser paths, NOT official Playgama testing, public Playgama publication, billable impressions or payout evidence. 中文：公开itch.io独立更新实测完整双图且保留原02/30进度1/6、首关3星、图鉴5/9；旧构建保留。另平台适配候选在自有本地Chromium 360/390模拟SDK触控实测启动失败ready=0、重试唯一ready=1，图/补丁失败保留1/5并继续2/5，延迟B不覆盖C，两次免费提示耗尽，取消不发奖、重复回调只发1、宿主暂停持续至resume，记录无外网/JS错误。并非官方Playgama测试、公开上线、计费展示或收益凭据。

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

### Rendered-performance regression | 真实画面性能回归

For a rendering/performance optimization, freeze the baseline and make one bounded, reversible hypothesis. With multiple canvas layers, bind each rendering role by an explicit unique ID or explicit retained element reference, never by a broad first-match selector that can silently select a different layer after insertion. Check the role, actual context, geometry, resolution and visual compositing before collecting timings. Where applicable, pre-render repeated visual elements or separate static and dynamic layers without changing collision rules, movement, timing or source art; do not adopt an unfamiliar engine solely to improve a metric.

- Capture real rendered screenshots/frames before and during equivalent actual interactions; check the expected background, foreground actors, moving objects/projectiles, feedback and HUD. A blank gameplay layer or missing meaningful object is FAIL even if CPU or FPS appears better. Inspect foreground and game-state counters together; a state-only PASS is not a rendered PASS.
- Record viewport CSS size, DPR, browser, exact frozen versions, input sequence, active versus wall time, frame-interval median and tail, frame count/rate and long-frame recovery. Prefer same environment/browser and controlled workload; when different instances or uncontrolled shared load prevent that, explicitly limit the comparison and do not claim causal speedup or stable device performance. Record dropped/partial frames and visible quality, not only means. Never remove safe pause/recovery simply to raise apparent FPS.
- Re-run the complete real player path and physical target-device checks where required by the existing P0. Short browser measurements and source-level models do not replace actual full completion or player metrics. If an environment repeatedly stalls, preserve evidence and stop repeating full runs until a meaningful change or better authorized test environment is available.

Primary implementation references: [MDN Canvas optimization guidance](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Optimizing_canvas) (layered canvases and pre-rendering repeated elements); [Chrome DevTools performance reference](https://developer.chrome.com/docs/devtools/performance/reference) (captured screenshots, frame performance and dropped/partial frames). Read the current sources; use only the transferable approach, not copied implementations or assets.

中文：优化只改一个可回滚假设；多Canvas按唯一ID或已保存的元素引用绑定明确职责，而非首个匹配节点。记录实际画面、动态角色/弹幕与HUD，结合游戏状态验证前景确实显示；空白画面即FAIL，帧率虚高无效。相同输入、视口/DPR/浏览器及候选版本下记录中位及尾部帧时长、帧率、有效/墙钟时间、长帧和恢复。环境差异或共享负载不受控则如实限制解释，不声称因果或稳定；不可为提高数字关闭安全暂停。短测不能代替完整实玩、真机或留存。

### Result semantics P0 | 结算与真实状态一致

For timed missions with deliveries or other in-flight goals, verify that success requires the actual completed objective, timeout produces defeat, and partial/in-transit work is not reclassified as lost unless a genuine loss event occurred. Capture result text, counters, remaining time and actual game state on both win and timeout; confirm replay resets the intended state rather than recycling displayed results.

Scoped strategy-game case: actual fixed-browser touch path at 360×640 reached two safe cargo returns at 161.51 game seconds (shown 2:41 of 4:30), with 2/2 returns, 0 lost, 1:49 remaining on the Chinese win dialog; the first return was only 1/2. Separate 390×844 English path reached 270.0056 game seconds, defeat by timeout with 0/2 safe returns and 0 lost although cargo was still in transit at full health; the dialog explicitly excluded in-transit cargo from losses and offered retry. Replay was checked in both. This is browser-side result semantics evidence, not commercial visual quality, organic players or revenue. 中文：实测360×640两次货队安全往返161.51游戏秒胜利（2:41/4:30、2/2、丢失0、剩1:49）；首返仅1/2。另实测390×844 270.0056游戏秒超时判负，仍在途满血货队不误计损失（0/2、丢失0），明确重试；两条均检查重玩。结算要与真实事件一致而非用文案掩盖，不代表美术或商业达标。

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

## Motion comfort and readable feedback | 动态舒适度与可辨反馈

This is a scoped game design and regression gate, not a claim of WCAG conformance. Treat the loss of a critical cue, unreachable essential control or broken core interaction as a blocker. For other comfort improvements state the scope and unresolved limitations.

| Check | Evidence |
|---|---|
| Reduced motion | Respect system preference via CSS and, for canvas or scripted presentation, the corresponding media-query state. Remove nonessential decorative movement, scale, shaking and unnecessary flashes; preserve essential actor movement, interaction timing, outcomes and state. Compare real rendered normal/reduced paths. |
| Readable events | Critical success, failure, progress and damage information must not depend solely on hue or audio. Use concise text/counts, distinct shapes and appropriate contrast; inspect actual grayscale/color-vision variants where feasible, and record anything not tested. Never claim screen-reader or all-device support based only on visual inspection. |
| Touch targets | Measure actual visible CSS hit targets, spacing, viewport/toolbar overlap and dialog scroll with each language. Internal mobile goal: at least 48 CSS px and good spacing where feasible; if a smaller target is necessary, document why and test its interaction. WCAG 2.2 2.5.8 AA uses 24 CSS px with exceptions; enhanced AAA 2.5.5 uses 44 CSS px with exceptions. Do not conflate internal targets with legal requirements. |
| Honest game state | Decorative presentation changes must not alter core simulation or outcome. Freeze the baseline, inspect source diff, execute comparable touch sequences, and record actual timer/score/progress. For wins, timeout losses, damage and restart, report separately which branches were exercised on the exact version. |

A bounded internal example: an original portrait arcade candidate received a separate presentation-only revision. Two actual Chromium sessions at 360×640 reduced-motion and 390×844 normal motion ran 20.075 active seconds with the same planned touch path and matched 8 clears, 18 hits, 8/8 shield and upgrade choice. The reduced-motion decorative background stayed static while the normal background moved; essential actors and projectiles remained visible. Independent inspection found the text-based clear cue and shield count visible, rendered controls at least 48 CSS px across 10 measured states, and no observed width overflow or toolbar overlap. Source comparison showed only the HTML and game presentation code changed; assets, audio and simulation routines were unchanged. Different viewports/browser instances, cloud pauses, and limited duration mean this is not a controlled performance comparison. Damage cue was not encountered, full win/timeout was verified on the prior version only, and physical phone, natural player comprehension, color-vision variants, contrast audit and screen-reader use remain untested. The game stayed private.

低动态模式：以实际媒体查询控制非必要的景滚、缩放、粒子等，不停止必要玩法和计时。结果/护盾/进度同时提供数字、文字或形态，不能只靠颜色和声音。触控目标内部建议尽量48 CSS像素与适当间距，真实双语小屏量测，不把内部门槛当法定合规。真实案例中两不同视口、模式各20.075有效秒，触控路径对应的8击败、18命中、8/8盾与强化相同，实见低动背景静止但角色/弹等必要动作保留。10状态实际目标≥48且无观察到的溢出/重叠。不同设备模拟与云负载不控，不能称帧率优化、真机、留存或完整无障碍通过。受击提示未实际触发；新版本未重测完整胜败（上版已实测），色觉变体/对比度/读屏未验，保持私有。

Official primary references (read principles; do not copy protected text or code):
- [MDN prefers-reduced-motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion)
- [W3C WCAG 2.2 2.3.3 Animation from Interactions (AAA)](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
- [W3C WCAG 2.2 1.4.1 Use of Color (A)](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- [W3C WCAG 2.2 2.5.8 Target Size (Minimum) (AA)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).


## Terminal gesture and chapter-transition gate | 结算手势与切关验收

For games with sustained drag input, test the moment a modal replaces gameplay. A pointer may still be active when the next control appears. A terminal state must remain visible until an intentional new action; do not use forced waiting or remove native accessible activation to mask a race. Different browsers may supply different event attributes.

- Reproduce with a real browser and a held touch or mouse pointer at the actual play area. Hold through a genuine game win/timeout, then release; assert unchanged outcome, timer, score and modal. Record observed event target, pointer identity/type and the before/after game state. Test an immediate fresh intentional click, drag-out, cancel, mouse, Enter and Space, and real assistive activation only where tested. An isolated same-origin control fixture helps reproduce a difficult race but is not an entire gameplay test. A zero click count alone does not identify input source.
- Make high-impact controls spatially distinct from ordinary drag regions; for pointer gestures require an eligible fresh action against that control and reject significant dragged/cancelled input. Test on target browsers, account for input differences, and preserve native button semantics. A candidate-specific movement tolerance is a design choice, not a universal constant.
- When adding a chapter, preserve the prior rules where intended, enter the next chapter via a real chosen action, verify distinct goal, timer, counters and scene, then independently exercise win/loss/retry and save/reload. Do not infer a true winning save from a seeded unlock fixture. If the instrumentation fails mid-game, note the actual scope; fix the driver rather than declaring a game failure or looping identical tests. Freeze evidence during long tests.

Actual bounded case: an original single-stage browser candidate entered a new run just after an almost-complete encounter, without the terminal result being sampled. A subsequent real control fixture observed a trusted pointer-related click with detail zero on a new result button after a prior captured gesture. An initial fix that only distinguished detail failed; the corrected fixture passed seven cases: carried touch rejected, significant drag returning to button rejected, fresh touch/mouse/Enter/Space each activated once, and native scripted button activation worked (not actual assistive-technology testing). One real 390 CSS-pixel-wide browser playthrough then reached a true result in 103.592 active seconds; its held play pointer was released with both before and after samples staying at the same won state. A separate touch restarted the run. The full exact later two-chapter browser run won the first in 104.158 seconds, intentionally entered a second chapter with a new original scene and collection goal, acquired the first pod at 5.242 seconds, then completed 12/12 pods in 67.433 seconds. English and Chinese terminal screens, the release and fresh replay were observed; 207 real browser touch events, no reported JS errors or long-gap safety pauses. A seeded save fixture then checked actual language write/reload and unlocked chapter entry separately. The exact second-chapter timeout, reload of the actual winning save, physical phone, natural players and real assistive technologies were not verified. Rights review remained pending and the games private. These tests do not establish broad device behavior or actual retention.

中文：真实长按跨终态、释放旧指针、独立新操作、误拖/取消、鼠标键盘分别验证，记录状态与原始事件。七项隔离控件验证不替代整关；有0 detail仍可能是指针事件。真实首关103.592秒胜利时释放不误重开，新触控才重启。后续真双关104.158与67.433秒，真实首救援5.242秒、12/12，结果、主动切关、重玩和双语可见；合成档真实刷新独立标记。未测真实胜利档重载、第二关超时、实体手机和真实辅助技术，不宣称真人留存或已公开。

Primary technical references: [MDN click event](https://developer.mozilla.org/en-US/docs/Web/API/Element/click_event), [MDN pointer events](https://developer.mozilla.org/en-US/docs/Web/API/Pointer_events), [W3C Pointer Events](https://www.w3.org/TR/pointerevents/). Read principles; do not transplant protected source or treat an implementation-specific observation as a specification guarantee.

## Progression assets and terminal choices / 多关卡与升级（适用时 P0）
See [progression differentiation gate](progression-differentiation-gate.md): all advertised stages have actual-size render review and distinct play/constraint identity. Standard progression and optional enhancement visuals/effects match the actual gameplay; clear no-ad path and honest failure, expiry, fresh-tap and settlement reload are verified. A hue/key/number alone, mock ad, or unlocked fixture is not evidence of attractive differentiation, actual ad delivery, or continuous play.

## Named comparator + solution-first regression (P0)
- [ ] Exact identity and actual linked gameplay evidence verified; icon/share card/concept excluded.
- [ ] Same viewport entry, interaction, gameplay, terminal capture and uninterrupted recording; each independent reviewer passes critical dimensions and compares to verified named baseline.
- [ ] If reference unverified or any critical failure: HOLD; problem → concrete measure → measured result → next owner/action; continue independent lawful work. See [benchmark-visual-acceptance.md](benchmark-visual-acceptance.md).
- [ ] 版权先、解决第二；实机身份、同尺寸实录、独立双评审、未通过继续整改，保留旧公开版。
