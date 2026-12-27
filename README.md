# Webgame Release Skill | 网页小游戏研发发行标准

**Version 1.1.9 · 2026-12-28** — free public, evidence-first game direction selection, original commercial-use cover/thumbnail art, mobile UI and first-session quality, lean MVP production, reproducible testing, platform release and feedback. Retains visual, durable and ad-recovery P0 and current platform monetization, proactive gameplay differentiation and human learnability; adds evidence-gated open-source learning, raster-visibility regression and scene-level difference-quality checks. Version 1.1.7 adds an independent asset-evidence consistency gate and insists that performance measurements be backed by visible, correctly rendered gameplay. Version 1.1.8 adds a scoped motion-comfort and readable-feedback regression method. Version 1.1.9 adds a terminal-gesture regression and meaningful chapter transitions.

**中文版：** 免费公开的网页小游戏全周期方法。先用真实竞品证据选择方向，再制作原创有许可封面与手机UI、完成首局试玩、独立美术P0和持久化验收、分层质检、按各平台实际要求发行，依据真实反馈迭代。本版新增广告恢复、镜头与真实动作验收，并将再玩动力作为独立商业体验门，实际用于一款内部游戏候选的验收和阻止未达标发行；不代表游戏已通过商业美术验收。

**v1.1.2 release note / 更新日志:** A real mobile-browser first-field test used continuous captures longer than 20 seconds, measured stationary world/HUD anchors, real movement and combat, and checked visual legibility at target CSS sizes. The revised candidate had substantially less structural DOM churn, stable measured map geometry, and a genuine completed playthrough. Physical-phone jitter was not independently reproduced, and a later independent comparison against actual commercial-game screenshots still rejected the art quality. The game was withheld rather than treating technical pass as market readiness. This is a verified example of the gate in use, not evidence of player retention, revenue, physical-device perfection, or a commercially finished game.

实际经验：手机浏览器连续录屏超过20秒，测量静止场景/HUD锚点并实操移动战斗，核对目标CSS原尺寸。候选结构更新明显减少、实测地图几何稳定且真实通关。真机抖动反馈未独立复现；随后独立对标实际商业游戏画面仍判美术不合格，未发布。技术稳定和可辨识不能替代商业美术门；这不是留存、收益、真机已修复或游戏商用达标的证明。

**v1.1.3 release note / 更新日志:** A player on a real phone reported a blank/broken advertisement creative inside a host-controlled ad overlay with a close countdown. That observation does not establish whether the host creative, network, SDK integration, or another cause failed, or that any revenue accrued. The new ad P0 requires separate test evidence, terminal-state behavior, mobile placement and a real-incident triage record. The physical-phone incident remains unresolved; no fix or paid impression is claimed. Official nonbillable ad checks and scoped adapter mocks provide evidence only for the tested branches. An integrated RTS browser candidate passed camera and real strike/pause checks yet remained private after independent visual rejection; replay variation must be demonstrated separately from retention. 中文：实际手机反馈广告容器内素材灰白/破图及关闭倒计时，原因与收益均未确认。本版新增广告故障分层验收及恢复规则，真机破图仍未解决；官方非计费测试与隔离模拟只证明对应分支。实际策略游戏合并版浏览器镜头、真实攻击和暂停验收通过，但独立美术评审仍仅允许私测。再玩动力需单独验证，不能冒充自然玩家留存。

**v1.1.4 / 更新日志：** Adds dated platform monetization/payout, proactive competitive gameplay differentiation, separate uncoached human comprehension, and per-scene spot-the-difference quality/replay gates. Actual internal examples: confusion despite technical pass, legal Mahjong scoring separate from target completion, actual cargo loss and recovery across two RTS routes, and a tiny platform reporting sample. These do not prove market retention, payable earnings or commercial art readiness. 中文：新增平台准入/收益/提现、主动竞品差异化、真实用户上手及找茬逐关美术/复玩规范。内部测试与小样本报表不能当作真实市场留存、可提现或美术达标。

**v1.1.5 release note / 更新日志：** Open-source methods are adopted only in small independently checked changes. Real internal browser A/B tests found two missing enemy sprites at a fixed 360-width test and enemy sprites disappearing under a fixed 390-width changed-background stress test (the background itself remained visible in both versions); substituting direct transparent PNG rendering for a complex SVG symbol reference in three places kept the same underlying art, world anchors and mechanics while restoring those specific visual elements. Separate work audited a 30-scene game with 270 authored differences, replaced six first-round selections and improved four local difference regions without regenerating artwork; actual small-screen interaction checked first play, replay discovery counts, next scene, synchronized zoom/hint/reload and immediate valid input after a mistake. This is scoped browser and authored-content evidence, not a general browser compatibility guarantee, universal player testing, retention, or commercial art approval. 中文：本版把开源学习变成可复现小变更与独立复核。正常360测试缺两敌兵，390背景变更压力下敌兵消失（前后两版背景本身均可见）；直接透明PNG替代三处复杂SVG引用恢复指定缺失敌兵；找茬30关270处真实素材审查后调整6项首轮选择、4处局部亮度，不再生成整图，并实测小屏首关、复玩图鉴、下关、提示同步缩放/刷新恢复及误点后正确点击。只证明限定环境和分支，不代表所有设备、真实玩家、留存或商业美术达标。

**v1.1.6 release note / 更新日志：** Adds transactional scene-load P0: decode a complete candidate, commit only the latest valid request with its state, and preserve the last playable view and progress when resources fail. Real fixed 360/390 browser fault injection found that base or patch failures blanked or partly replaced the old scene. The revised path preserved 1/5, permitted continued touch play to 2/5 and Retry of the next scene to 1/6. A delayed B (2.8 s) did not overwrite a newer C, first-boot Retry worked, and after first win an auto-next failure preserved the win image and journal. Zoomed hint alignment and saved journal/hint counts remained. Six earlier mocks are model-only; the 20-second fallback was not tested with a real clock. Original 30-scene assets and rules/journal core were unchanged. This is bounded internal browser evidence, not physical-phone, all-scenes, human retention or public-release proof. 中文：新增弱网原子切关P0，完整解码、仅当前有效请求提交；失败保留最后可玩画面和进度，可重试。实测360基础图/390补丁失败旧版空白或不完整，新版保留1/5、继续2/5，Retry下一关1/6；延迟B 2.8秒不覆盖C，首屏重试、首胜自动切关失败保留胜图与图鉴、缩放提示对齐。6组mock仅模型，20秒兜底未实钟。30关原素材、规则和图鉴核心不变；不证明真机、完整全关实玩、留存或公开发行。

**v1.1.7 release note / 更新日志：** Adds the separate [asset evidence consistency gate](references/asset-provenance-gate.md), not a legal clearance test. An independent local run covered 28+7 fictional cases; one original internal game archive had 21 matching runtime-file records, but manual rights review was incomplete and the gate correctly returned BLOCKED. Adds a [rendered-performance regression gate](references/acceptance-checklist.md#rendered-performance-regression--真实画面性能回归): in a separate internal arcade-browser candidate, adding a second canvas made the old generic canvas selector bind the background rather than the gameplay foreground. The resulting blank foreground made the initial apparent speedup invalid. Binding the foreground explicitly by unique ID restored visible actors and projectiles. A short 360 CSS-pixel-wide, DPR 2 browser comparison then recorded median frame intervals of 100 vs 33.3 ms, p95 of 266.6 vs 100 ms, and average raw rates of about 7.86 vs 22.8 fps (different Chrome instances, uncontrolled shared cloud load; one safety pause still occurred in the corrected run). These scoped observations do not establish causality, stable performance, physical-device quality, a completed boss run, commercial art approval, or player retention. No public game release is claimed.

中文：新增素材权源证据一致性门，不是法律清权工具。独立虚构28+7项实测；真实内部原创游戏21个运行文件哈希及字段一致，但人工清权未完成，按预期BLOCKED。另一个内部街机浏览器候选新增第二个Canvas后，宽泛选择器错绑背景，前景空白导致初期虚高性能数据无效；改为唯一ID绑定前景后，角色及弹幕真实可见。短时360 CSS宽、DPR 2实测帧间隔中位数100与33.3ms、P95 266.6与100ms、平均约7.86与22.8fps；不同Chrome实例、共享云负载不受控，修正版仍有一次安全暂停。不能由此证明因果、稳定帧率、真机体验、完整Boss通关、商业美术、自然玩家留存或游戏公开发布。

**Subsequent verification / 后续实证：** The public standalone itch.io update loaded both complete images and preserved prior scene 02/30 progress (1/6), first-scene three stars and 5/9 journal items; previous builds were retained. A separate platform-adapter candidate passed owned local Chromium 360/390 mock-SDK real touch paths: boot failure game_ready=0 and Retry one unique ready; base/patch failures retained 1/5 and permitted continued 2/5; delayed B did not overwrite C; two free hints exhausted, cancel awarded none, duplicate reward callback awarded exactly one and host pause persisted until resume. Recorded tests had no external-network or JS errors. These are local mock-SDK browser paths, NOT official Playgama testing, public Playgama publication, billable impressions or payout evidence. 中文：公开itch.io独立更新实测完整双图且保留原02/30进度1/6、首关3星、图鉴5/9；旧构建保留。另平台适配候选在自有本地Chromium 360/390模拟SDK触控实测启动失败ready=0、重试唯一ready=1，图/补丁失败保留1/5并继续2/5，延迟B不覆盖C，两次免费提示耗尽，取消不发奖、重复回调只发1、宿主暂停持续至resume，记录无外网/JS错误。并非官方Playgama测试、公开上线、计费展示或收益凭据。

## Built from real mistakes, not a generic prompt collection / 真实踩坑形成的流程，不是通用提示词

We started a small mobile-first HTML5 game studio with AI-assisted development. Early prototypes clipped rooms on phones, lost visual clarity when assets were placed on the map, confused players with rules that passed simulations, and failed to make the first win rewarding. That is why we built a reproducible workflow.

1. **Start with demand.** Compare public charts, similar games and player complaints. An inviting cover, clear first action, satisfying first success and a reason to return matter more than a running prototype.
2. **Design for real screens.** Midnight Shelter clipped the right-side rooms and moved monsters out of view; a stable full-map layout tested at 360/390 CSS pixels fixed the observed issue in those browser tests. Upgrades must visibly change, with clear combat sound and hit feedback.
3. **Honest goals and rules.** Verify actual monster elimination versus timeout defeat, and Mahjong Night's legitimate Hu versus challenge-target scoring. Check Chow/Pong/Kong, replacement draws, fan breakdown and celebration independently.
4. **Replay.** Hidden Little Town grew to 30 distinct original scenes and 270 local differences; next scene, synchronized zoom, hints, progress and replay collection were tested in scoped browser interactions. Riverhold's missing enemy sprites were restored with direct raster rendering, and actual cargo-return victory and timeout defeat were checked. Riverhold's commercial visuals still need work; it is not a released success story.
5. **Protect time and money.** Separate mock SDK tests from official non-billable tests, grant rewarded ads only on genuine callbacks, test cancel/failure/duplicates, and distinguish drafts, review, qualification, publication and real human results.

This skill records a workflow from research, original art/cover/UI, first-level design and bilingual mobile QA, commercial asset/audio rights, SDK adaptation and store release to feedback-driven iteration. No revenue guarantee.

我们从零做移动端HTML5小游戏，希望成为可商业化的产品。早期手机裁切、地图素材模糊、模拟测试正常但玩家看不懂、通关无爽感，促成这套可复现的验收方法。

1. **先对比排行榜和差评再选题。** 封面简介、第一步、首胜、复玩都要设计。
2. **真实屏幕验收。** 《午夜避难所》曾右侧房间被裁、怪物跑出视线，实测360/390 CSS像素浏览器尺寸修复观察到的布局问题；升级外观和战斗音效应当明显。
3. **规则与目标分开。** 实际击杀与超时判负严格区分。《麻将之夜》把合法胡牌与闯关目标分开，并验证吃碰杠、补牌、番型与庆祝。
4. **复玩质量。** 《寻物小镇》扩充为30个不同原画场景、270处差异，限定浏览器分支检查切关、双图同步缩放、提示、存档和复玩图鉴。Riverhold修复敌兵渲染消失，真实验证货队往返胜利与超时失败，但商业美术仍需提高，并未商业发布。
5. **保护时间和金钱。** 严格区分广告模拟与官方非计费验证，只在真实奖励回调时发奖，测试失败、取消与重复回调；区分草稿、审核、资格、公开与真实收入留存。

将选题、原画封面UI、首关、双语手机浏览器验收、商用图音许可、平台SDK和发布、反馈迭代都固化为可复现流程。不承诺收入。

**v1.1.8 release note / 更新日志:** Adds reduced-motion and readable event-feedback checks based on actual internal browser tests. A presentation-only arcade revision preserved essential moving objects and matched 20.075-second active-session results on two different simulated viewport/motion settings. Decorative movement stopped in the reduced setting; textual clear/shield cues and measured control size were visible. Source comparison and real screenshots supported the scoped result, but damage cue, the new version's full win/timeout, physical device, color-vision variants, contrast and screen reader were not checked; prior version win/timeout evidence is not transferred. No controlled performance comparison, WCAG certification, retention, revenue or commercial approval is claimed. 中文：新的动态舒适及可辨反馈门来自实际浏览器短测，两不同视口/设置均20.075有效秒且状态匹配，低动背景静止、必要活动保留，文字/护盾/按钮实测。伤害提示与新版全关、真机、色觉、对比度及读屏未验证，不以旧证据替代，不宣称无障碍合规、留存/收益或商业达标。

**v1.1.9 release note / 更新日志:** A controlled real mobile-browser test unexpectedly entered a new run just as a terminal dialog appeared. An isolated same-origin reproduction observed a pointer-generated click reaching the newly shown button after the captured play gesture; treating all zero-detail clicks as keyboard activation was insufficient. A revised result action rejected carried touch and significant drags, while a fresh touch, mouse and Enter/Space activated once in seven scoped real-browser cases. A real full flight subsequently finished at 103.6 active seconds; the old pointer release preserved the displayed result, and a separate touch restarted it. A later two-chapter candidate actually completed a 104.2-second clearing challenge and a distinct 67.4-second rescue challenge with 12/12 pods, manual next/replay, English/Chinese results, and 207 observed touch events. A separate seeded-storage fixture verified reload and language persistence; it was not a reload of the actual winning save. No natural player retention, physical-device or real assistive-technology approval, legal clearance, commercial art approval, or earnings are claimed. 中文：实测结算出现瞬间误入新局；隔离浏览器复现旧滑动带来的指针click，单靠detail=0不足。7项控件实测覆盖旧手势穿透、拖动、独立触摸/鼠标/Enter/Space；真整关结束旧触点释放仍显示胜利，独立触摸才重来。后续双关真实完成104.2秒清除挑战与67.4秒救援12/12，主动下一关/重玩、双语结算。合成存档真实刷新与语言验证不是前局真实存档恢复；不代表真人留存、真机、真实辅助技术、商业美术、清权或收益。

**Free download / 免费下载：** This v1.1.9 archive is the updated free core. Prior [release v1.1.8](https://github.com/liutian-cyber/webgame-release-skill/releases/tag/v1.1.8). Prior [release v1.1.7](https://github.com/liutian-cyber/webgame-release-skill/releases/tag/v1.1.7). Prior [release v1.1.6](https://github.com/liutian-cyber/webgame-release-skill/releases/tag/v1.1.6) and [frozen release v1.1.5](https://github.com/liutian-cyber/webgame-release-skill/releases/tag/v1.1.5). Prior release files remain unchanged. 旧发行包保留。

**Optional CLI installation / 可选命令行安装（仅免费核心，不含 Pro）：**

For genuine use in a supported coding agent, review `SKILL.md` and the included files first, then use Vercel’s [Skills CLI documentation](https://www.skills.sh/docs/faq) to install the free core.

```bash
npx skills add liutian-cyber/webgame-release-skill
```

本命令供实际使用者在支持的编码代理中安装免费核心；请先阅读 `SKILL.md` 和所含文件。它不是付费 Pro 版。没有声称已被 skills.sh 收录。

Start with [SKILL.md](SKILL.md); read only relevant references:
- [Market and open-source research](references/market-and-open-source.md) / 市场调研、选题评分与开源
- [Cover and assets](references/cover-and-assets.md) / 封面与商用权利
- [Asset evidence consistency gate](references/asset-provenance-gate.md) / 权源材料独立一致性验收
- [Mobile UI and first session](references/mobile-ui-and-first-session.md) / 手机UI与首局
- [Production and technical reuse](references/production-and-technical-reuse.md) / 最小可玩与研发复用
- [Acceptance checklist](references/acceptance-checklist.md) / 验收
- [Game profiles](references/game-profiles.md) / 专项
- [Marketplace release](references/marketplace-release.md) / 平台
- [Feedback loop](references/feedback-loop.md) / 复盘
- [Competitive gameplay and human learnability](references/competitive-gameplay.md) / 竞品玩法差异化、真人上手与找茬逐关
- [Platform monetization and payouts](references/platform-monetization.md) / 平台变现与提现

Optional dependency-free static gate: python scripts/validate_release_zip.py path/to/game.zip. It checks archive integrity and directly referenced local HTML assets, not dynamic scripts, gameplay, asset rights, actual platform readiness or market performance.

Optional separate evidence consistency gate: `python3 scripts/check_asset_provenance.py release.zip manifest.json`. Keep the manifest private; matching evidence fields do not establish legal clearance.

This free core includes original workflow advice and two scoped validators, not private accounts, secrets, actual game code/assets or private commercial data. Third-party research pointers retain attribution; no copied source claimed. 研究示例为公开历史数据与内部假设，不是投资建议或收益承诺。
