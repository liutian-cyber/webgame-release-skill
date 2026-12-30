---
name: webgame-release-skill
description: Research, select, design, build, test, and release mobile-first HTML5 casual games. Use for new games or updates involving market evidence, visual direction and cover art, first-session playability, commercial asset rights, reproducible QA, ethical ads, marketplace packaging, post-launch organic discovery, and evidence-based iteration. Do not use for unrelated websites or equate a smoke test with market demand.
metadata:
  version: "1.1.30"
  language: "en, zh-CN"
  updated: "2026-12-30"
---

# Webgame Release Skill | 网页小游戏研发发行标准

For multi-AI projects, stalled tasks, or GPT-led coordination, first use the bundled [Game AI Orchestration Skill](skills/game-ai-orchestration/SKILL.md). It includes a provider capability inventory, independent assignments, an offline queue and fencing helper, actual-result verification and realistic sanitized development lessons. Coordinate multiple assistants only if actually available; no cross-provider automation, credentials, paid service, or private game source is included. 中文：多人/多AI游戏研发先用内置GPT调度Skill，明确分工、交接、根因排查、独立验收及待办恢复；工具不自称能调用所有AI。

**Outcome:** a playable game someone wants to open and continue, backed by reproducible quality checks and independently verified release status. Reuse proven work; spend no new money or publish externally without the owner's authorization. No promised income, guaranteed demand, or invented evidence.

**目标：** 做玩家愿意点击、愿意继续玩、可合法商业发行且有证据支撑的游戏。复用可靠成果、控制成本；付费或发布须取得所有者授权，不承诺收入，不编造数据。

**First non-negotiable P0: rights and originality, before visual quality, gameplay appeal or commercialization.** Verify original authorship or the exact commercial-use license/client authorization and provenance for each image, audio, font, code dependency, character and name. Learn from mechanics, not protected expression, brands/IP, recognizable melodies or competitor assets. Isolate or replace any uncertain rights before external release; do not promise absolute legal safety or silently change licensing. 中文：版权及权属P0优先于美术、玩法和商业效果。逐项核实原创归属或明确商用许可（图、音频、字体、代码、角色、名称）；只借鉴机制，不复制受保护表达、品牌/IP、可辨旋律及竞品素材。权利不明隔离/替换且不发布；不承诺绝对无法律风险、不擅改许可。

Before approval, use the independent [asset provenance evidence gate](references/asset-provenance-gate.md) on the frozen runtime ZIP and a private manifest; structural PASS never substitutes for human rights/title checks. 中文：权源材料一致性另验，未人工清权即阻止发布。

**Second operating principle: actively solve blockers and report verified measures/results/next steps instead of only reporting problems.** Use the [named comparator visual acceptance gate](references/benchmark-visual-acceptance.md) when a specific benchmark is designated; no icon, mockup or same-name match substitutes for verified actual gameplay. 中文：版权后第二前提主动解决；指定竞品实机UI为最低参照，未核实继续合法整改且不标通过。

## 1. Start with intent and evidence | 立项与证据

- **Hands-on comparator before design:** use [the actual competitor playthrough and original differentiation workflow](references/competitor-hands-on.md). Use lawful ordinary UI to play a scoped natural loop through actual result and deliberate replay; log identity, evidence and limits. Do not equate promo/video with personal play, AI with human retention, naturally displayed ad with ad testing, or copied expression with an original game. Optional offline check only reports consistency and private byte readback, never commercial or release approval. 中文：先真实试玩拆解五维及原创实验，无法访问如实标未试玩，不绕权限/广告/版权。
- New game: define the audience, platform, budget and time. Research real comparable products and reviews, decide whether to build a small playable prototype or stop. Read [market-and-open-source.md](references/market-and-open-source.md).
- Update: freeze the actual released version, reproduce the user/player problem, record the candidate and explicit non-goals. Do not reset gameplay, saved progress, or original assets without justification.
- Deliver a decision card: target player, comparable evidence and links, complaint → testable improvement, one distinct core loop, first win, budget ceiling, evidence needed to proceed. Read [competitive-gameplay.md](references/competitive-gameplay.md) to translate comparable mechanics and player reviews into original choices, variation and uncoached learnability/replay tests before expanding.

新游戏先核实榜单、同类游戏与真实评论；明确成本、首局玩法、差异和放弃标准；不要因技术上能做就开始大量开发。旧游戏冻结可回滚版本，先复现问题，只改本轮必要内容。

## 2. Design the experience before expanding | 设计门

- Read [cover-and-assets.md](references/cover-and-assets.md) for covers, visual references, AI art, attribution and commercial-use verification.
- **First-impression P0:** use the [four-surface gate](references/first-impression-gate.md) for actual current ranked/category peers and their cover, opening copy, current gameplay screenshots and playable menu. Design these as one honest, visually coherent player journey; independent reviewer compares actual-size before/after screenshots plus real touch entrance. A rejected or untested surface blocks delivery and publishing even after functional PASS. 中文：热榜竞品实查封面、简介、截图、按钮，四项共同原创设计并按实际尺寸独立评审；功能过不抵消审美失败。
- For repeatable mobile UI revisions, use the optional [visual contract](references/visual-contract.md) to record theme tokens, actual CSS hit sizes and contrast, same-scene before/after and state evidence. A mechanical check never clears the independent visual gate. 中文：视觉契约仅为可复核尺寸与证据，不代替美术P0。
- Read [mobile-ui-and-first-session.md](references/mobile-ui-and-first-session.md) for first-screen hierarchy, portrait/landscape, touch sizes, localization, first-level feedback and rewards.
- **P0 visual and persistence gate before scaling or owner acceptance:** inspect actual rendered game views of two comparable free publicly accessible games (dated links, transferable principles, no copied assets). Make an original art brief and one playable first screen/core loop at intended quality. A reviewer other than its maker must inspect real rendered 360×640, 390×844 and target desktop screens and real action/upgrade/win feedback against [the visual gate](references/mobile-ui-and-first-session.md#0-p0-visual-approval--前置美术门). Any FAIL/BLOCKED/NOT TESTED → no owner acceptance link, expansion, final promotional claim, or public release. Functional PASS cannot override art failure. Approve representative art on the actual background at true display size; inspect at least 20 seconds of applicable live motion and record device/evidence limitations under the visual addendum.
- Deliver a visual direction, actual playable first screen and one complete core loop before scaling levels. Default to English for an overseas audience; provide accurate Chinese switching and translation of published English text where requested. All menus, actions, help, rules and results must use the selected language.
- Let a player understand, act, succeed or fail honestly, recover, and choose whether to continue. No fake victory, copied art, mandatory ads or endless setup.
- **P0 progression differentiation when stages/upgrades are advertised as distinct:** [all-stage progression gate](references/progression-differentiation-gate.md) compares actual views, encounter/difficulty differences, item/elite appearance and measured reward effect, and terminal input/save outcomes for every stage. Merely changing a tint, number or label does not prove new value. 中文：逐关实际画面、玩法、难度与升级外形变化验收，奖励可选且实证；前置存档测试不冒充自然连续通关。
- **Cold start and meaningful optional rewards:** When initial loading or multi-hit progression changes, apply the [cold-start and reward value checks](references/progression-differentiation-gate.md#cold-start-and-reward-value--加载及奖励价值), including real slow-network presentation and completion-versus-exit evidence. Do not reuse an ad-enabled build unchanged on an ad-free host. 中文：冷启动和广告价值按实际加载、失败恢复、普通可通关、合法完成授奖验收。

先观察两个同类免费公开游戏的实画面、定原创美术方向、做高质量可触控首屏与一局；独立审美验收实际360/390/桌面视口及操作反馈。审美P0未通过就不扩关、不交用户验收链接、不公开发布，功能通过不得抵消。用原创或许可明确的资产构建统一的配色、材质、按钮、图标、反馈与结算页；广告不能是通关必需项。海外市场默认英文，中文即切即用，按实际视口证据验收。

## 3. Build only what the gate needs | 研发门

Read [production-and-technical-reuse.md](references/production-and-technical-reuse.md) to select the engine, reuse components and define MVP scope. For existing genres, read the matching section in [game-profiles.md](references/game-profiles.md). Split game rules, UI/state, assets, save/migration, audio and platform adapters. One owner per code or art edit; independent review. Preserve proven quality and avoid duplicate tests. For open-source learning, handle one bounded topic and relevant primary repository/revision/license at a time: report actual source observation → original adaptation hypothesis → independent before/after verification on the same frozen input → minimal applied change with measured result and rollback. Do not import code, change engines or expand scope merely because a repository is popular. Record a verified reusable lesson in the Skill only after the evidence is checked; mark untested proposals separately. See [raster visibility and visual regression](references/acceptance-checklist.md#raster-visibility-regression--栅格可见性回归). 中文：分批学习开源、逐项给出源/许可及拟应用点，独立用同条件前后实测，小改动真实应用并保存证据/回滚，确认后才沉淀Skill；不因星标数盲目迁移引擎。 Tools must be legal, authorized and within budget.

优先低成本且已验证的技术路线：先定艺术与操控首屏、规则和美术同步验证一局后再扩关、按真实交互和试玩反馈扩展。不同模型/协作者按实际可用能力分工，禁止假装已经调用或无依据宣称提速。

## 4. Prove quality at three separate layers | 测试门

Read [acceptance-checklist.md](references/acceptance-checklist.md): P0 gate, P1 improvements, M post-release metrics. Keep the distinct visual P0 review in addition to independent evidence for:

1. **Rules/model:** deterministic fixtures, invariants, legal wins, save migration, reward state, failing seeds and regressions.
2. **Real browser/player path:** fresh startup and first completion on actual mobile viewport, touch, status, audio, pause, resume, reload, language, recovery, next level. Mark device/browser, screenshot/recording and limitations.
   For original spoken prompts or narration, use [local speech and independent ASR/runtime evidence](references/local-voice-evidence.md): exact voice/training/output rights, no microphone/network, actual playback and real hidden event, separate human audition. 中文：具体声音权源、独立离线转录、真实播放/后台和人工试听分开；未知不发行。
3. **Platform:** current candidate in official sandbox/preview; root entry, SDK init/ready, ads/no-fill/cancel/recovery, save/reload and version. Never call a mock real platform certification.

For a rendering or performance change, apply the [rendered-performance regression gate](references/acceptance-checklist.md#rendered-performance-regression--真实画面性能回归). An apparently faster blank or wrong layer is a failed test, not an improvement. 中文：优化先验证真实画面和动作完整；空白或错层产生的虚高帧率无效。

For motion comfort and readable event feedback, use the independent [actual-motion and input gate](references/acceptance-checklist.md). Respect reduced-motion preference for nonessential animation, keep essential game motion and state feedback intact, convey critical information through text or shape as well as color, and measure reachable controls at the actual CSS size. 中文：必要动作保留、非必要景滚/粒子/抖动可减停；重要状态不可只靠颜色，实际测触控目标大小与重叠。

When a result, pause, upgrade or next-chapter overlay replaces a live drag surface, run the [terminal gesture and chapter-transition gate](references/acceptance-checklist.md). The gesture that was already in progress must not trigger a newly visible irreversible action; do not remove native keyboard activation. Distinguish actual outcomes/continuation from scripted fixtures, and separate genuinely different chapter objectives from retention claims. 中文：实时动作面换结算/切关时验旧触点释放不误触、新独立操作有效且键盘可用；实际结果、合成存档和真人留存分开。

For asynchronous essential scene assets, apply the [transactional scene-load P0](references/acceptance-checklist.md#transactional-scene-load-p0--弱网原子切关): decode all needed assets, commit only the current request, preserve the last playable state and Retry on failure. Test real browser failures and out-of-order results separately from model mocks. 中文：异步关键素材完整解码、仅当前请求提交；失败保留旧图及进度、支持重试并实测网络失败和乱序，不用mock代替。

Run python scripts/validate_release_zip.py candidate.zip for structure and static HTML references. Dynamic resources, rights, gameplay, retention and SDK status require separate checks. Mark each check PASS / FAIL / BLOCKED / NOT TESTED; unresolved P0 stops public release; visual P0 also stops owner acceptance links and content expansion.

严格分开规则模拟、真实浏览器试玩、官方平台测试。当前版本必须实测；旧版100%、模型模拟、测试广告均非新版真实市场证据。未测就是未测，不能以截图、上包或宣传文案替代实操。

When the owner designates a named simulator/gameplay benchmark, or a title promises a simulated activity, use [simulator authenticity and native media gate](references/simulator-and-media-evidence.md): verify meaningful actual input and consequence across the complete activity against the reference, with an active/passive contrast; do not approve automatic completion as hands-on simulation. That reference also specifies genuine native rendering evidence and first-review video capture. For a 3D production experiment, apply its time-boxed live-scene route and optional schema 2 visual-contract evidence (fixed foreground, actual reflection cost, geospatial registration where used); a technical pass or isolated runtime cannot clear failed commercial art. 中文：指定参照实机UI为最低门；真实全流程、主动/被动分支、操作结果及错误恢复必须实证，自动通关不得冒充模拟操作；真实像素录制须独立验真。

Before expanding a core loop, read [consequential-play.md](references/consequential-play.md): test real player input → state consequence → feedback → next choice; measure first meaningful action, passive vs active paths, actual pacing and recovery, and genre-specific pickup/expiry or resource/build/training branches. Do not equate automated play with human comprehension or enjoyment. 中文：扩关前真实验证操作→状态后果→反馈→下一次选择；测首个有效行动、主动/被动差异、节奏恢复，以及适用的拾取到期或资源建设训练分支；自动触控不代表真人理解与好玩。

## 4a. P0 durable checkpoints | 持久化门（全过程）

A cloud scratch directory is temporary, even when reconnecting shows the same path. Immediately after creating each irreplaceable original art master/audio source, runnable source checkpoint, frozen candidate ZIP, and real QA screenshot/recording/report, save original bytes into authorized private Library or an authorized versioned repository. **Before** further generation, merging, moving to the next stage, handing off independent QA, or uploading externally, obtain the receipt/revision and **read back into a fresh directory; compare SHA-256, size and exact artifact identity**. Keep a durable manifest (version, path/name, digest, byte count, backing/library IDs or commit/path, verification time/status, nonsecret recovery steps). Never assume upload attempt, same filename, local path, memory, or a remote preview proves backup. Use [the checkpoint procedure](references/production-and-technical-reuse.md#6-p0-durable-checkpoint--持久化验收). If missing, denied, mismatched, or interrupted, stop dependent work with BLOCKED and recover the last verified revision; don't recreate an allegedly identical original or call past QA valid for new bytes.

云电脑临时目录会丢失，即使路径原样恢复。原图/原始音频、每个可运行源码里程碑、冻结候选ZIP、真实截图/录像/QA报告一生成就立即保存到获准的私有Library或版本仓库；在继续创作、合并、交接、切阶段或外部上传前，必须取得保存凭据并从新目录读回，对比SHA256、字节数及身份，记录持久化清单。保存尝试不等于可恢复。未验、丢失、失败、哈希不一致即P0阻塞下一阶段；恢复确切版本，不能用重做成果当原件或沿用旧QA。不要上传密钥、账号或未经授权的私有资料到公开仓库。

## 5. Package and release conditionally | 发行门

**P0 platform-quality enforcement gate before every external write:** run [platform-quality freeze](references/platform-quality-freeze.md) on complete current private platform/account history and exact candidate before upload, submit, update or publish, including delegated workers. Account ban = studio/platform-wide STOP across accounts; permanent rejection = STOP for the known project family, aliases and all versions/build hashes across accounts. A separate claimed new product is HOLD for independent identity/source lineage, actual quality, rights and current official eligibility/authorization review, with no automatic publishing exception. Ordinary warning/rejection or unknown receipt = HOLD until actual remediation/evidence and official permission/readback. No rename/account/workaround, another platform approval, owner pressure or repeat timer overrides this. `scripts/platform_quality_gate.py` is mandatory preflight, not an upload tool; typed `PUBLISHER_WRITE` tasks must use its `claim_release` and immediate official ≤5-minute prewrite/heartbeat/completion wrappers with manual review; generic leases require explicitly LOCAL/READ_ONLY and do not authorize publishing. 中文：真实质量警告/拒审/封禁先冻结发行，逐项根因与同一候选独立实测，官方书面许可后才能评估恢复；账户封禁/永久拒绝硬终止，不换号换名。

**When releasing this workflow toolkit, not a game:** stage only reviewed generic documentation and tools, plus blank templates and explicitly fictional fixtures. Keep real project source, assets, media, ZIPs, private identifiers, URLs, logs, saves, credentials and deployment details outside the public package. Use an explicit file allowlist and hashes, inspect text and file types, reject unknown/nested/binary/symlink/traversal paths, compare FREE/PRO shared core byte for byte, freeze ZIP and retrieve official published bytes for verification. Structural scanning does not replace manual content review. 中文：工具包独立白名单打包、查隐私与真实游戏源、免费付费核心逐字节一致、冻结并正式下载回验；不向Skill发行真实游戏及素材。

Read [marketplace-release.md](references/marketplace-release.md), the [anonymized field record and actual release-status examples](references/marketplace-field-record.md), and dated [platform-monetization.md](references/platform-monetization.md) before platform work, including the marketplace ad P0 evidence and recovery matrix for monetized editions. Produce a clean standalone artifact plus independent SDK editions, each with ZIP/SHA and rollback. Confirm current official media specs, mobile and landscape layout, rights, pricing/eligibility, privacy/AI disclosure, authentic screenshots and gameplay video (see [native media gate](references/simulator-and-media-evidence.md#2-first-review-native-media--首审真实媒体门)), and authorization to upload/submit/publish. Reuse existing project records. Record exact status; a qualification link or review queue is not public commercial release. Preserve old public version if the new candidate is blocked.

按当天官方要求分别制作各平台包；不把送审、资格流量、正式发布、实际赚到钱混为一谈。平台广告只能使用其官方SDK，不能假广告，不得绕过访问控制或强行点击遮罩。

**Optional local handoff adapter:** [13-platform research index and offline package workflow](references/platform-handoff-offline.md) provides a single-platform, manifest-bound H5 packer. This is original offline tooling; it does not implement actual upload/login/installation or verify a platform. Choose one destination, verify official eligibility/rules and exact owner approval before any external operation. A local ZIP, browser launch, draft, review, qualification, and public playable release are distinct states. 中文：新增13个平台研究清单和原创单平台离线交接，非13平台一键直发；逐文件哈希白名单，拒绝私密文件、外部URL、跨平台默认执行；官方资格、SDK及上架状态须单独验真。 Optional [TapTap H5 reward prototype](scripts/taptap-reward/README.md): local synthetic callback guard only, one attempted reward per page host singleton, real official non-billable repeated-callback correlation not established. Keep real ads disabled until verified and authorized. 中文：TapTap原创激励原型仅每页面宿主一次尝试、31项模拟测试，重复关联需官方非计费宿主验真，不能冒称无限奖励或广告上线。

## 6. Close the feedback loop | 复盘门

Read [feedback-loop.md](references/feedback-loop.md). After release distinguish impressions, clicks, successful loads, real sessions, first wins, repeat plays, retention, and actual reported earnings. Separate valid impressions from requests, reported earnings from eligible balance, payout request, processed status and actual received funds. Use real player comments or a reproduced failure to choose the next change. Fix the smallest correct scope, rerun relevant gates, preserve rollback, and update the shared skill only when the lesson generalizes. No unsupported conversion, retention, or revenue claims.

For organic growth, read [post-launch traffic](references/post-launch-traffic.md). Verify player-facing access/indexing, actual free program eligibility and authorization, then measure aligned daily funnels; never trade fake engagement, assume promotion is guaranteed, or promote an uncleared title. Use the optional offline checker with the synthetic fixture; it is not a traffic or publishing API. 中文：发行后先确认可搜索试玩，逐个平台核免费流量入口与真实资格；按同口径自然日漏斗分析，缺失为未知，小样本不归因。示例脚本仅离线校验，不自动引流、刷量或提审。

复盘必须区分真实平台口径、内部试玩和模拟。没有有效样本就写尚未证明；先修影响进入/首胜/继续的具体问题，而非盲目加关数。把跨项目可验证的经验沉淀到通用标准。
