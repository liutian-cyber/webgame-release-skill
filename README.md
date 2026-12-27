# Webgame Release Skill | 网页小游戏研发发行标准

**Version 1.1.4 · 2026-12-27** — free public, evidence-first game direction selection, original commercial-use cover/thumbnail art, mobile UI and first-session quality, lean MVP production, reproducible testing, platform release and feedback. Retains visual, durable and ad-recovery P0; adds current platform monetization checks, proactive gameplay differentiation and human learnability.

**中文版：** 免费公开的网页小游戏全周期方法。先用真实竞品证据选择方向，再制作原创有许可封面与手机UI、完成首局试玩、独立美术P0和持久化验收、分层质检、按各平台实际要求发行，依据真实反馈迭代。本版新增广告恢复、镜头与真实动作验收，并将再玩动力作为独立商业体验门，实际用于一款内部游戏候选的验收和阻止未达标发行；不代表游戏已通过商业美术验收。

**v1.1.2 release note / 更新日志:** A real mobile-browser first-field test used continuous captures longer than 20 seconds, measured stationary world/HUD anchors, real movement and combat, and checked visual legibility at target CSS sizes. The revised candidate had substantially less structural DOM churn, stable measured map geometry, and a genuine completed playthrough. Physical-phone jitter was not independently reproduced, and a later independent comparison against actual commercial-game screenshots still rejected the art quality. The game was withheld rather than treating technical pass as market readiness. This is a verified example of the gate in use, not evidence of player retention, revenue, physical-device perfection, or a commercially finished game.

实际经验：手机浏览器连续录屏超过20秒，测量静止场景/HUD锚点并实操移动战斗，核对目标CSS原尺寸。候选结构更新明显减少、实测地图几何稳定且真实通关。真机抖动反馈未独立复现；随后独立对标实际商业游戏画面仍判美术不合格，未发布。技术稳定和可辨识不能替代商业美术门；这不是留存、收益、真机已修复或游戏商用达标的证明。

**v1.1.3 release note / 更新日志:** A player on a real phone reported a blank/broken advertisement creative inside a host-controlled ad overlay with a close countdown. That observation does not establish whether the host creative, network, SDK integration, or another cause failed, or that any revenue accrued. The new ad P0 requires separate test evidence, terminal-state behavior, mobile placement and a real-incident triage record. The physical-phone incident remains unresolved; no fix or paid impression is claimed. Official nonbillable ad checks and scoped adapter mocks provide evidence only for the tested branches. An integrated RTS browser candidate passed camera and real strike/pause checks yet remained private after independent visual rejection; replay variation must be demonstrated separately from retention. 中文：实际手机反馈广告容器内素材灰白/破图及关闭倒计时，原因与收益均未确认。本版新增广告故障分层验收及恢复规则，真机破图仍未解决；官方非计费测试与隔离模拟只证明对应分支。实际策略游戏合并版浏览器镜头、真实攻击和暂停验收通过，但独立美术评审仍仅允许私测。再玩动力需单独验证，不能冒充自然玩家留存。

**v1.1.4 / 更新日志：** Adds dated platform monetization/payout, proactive competitive gameplay differentiation, separate uncoached human comprehension, and per-scene spot-the-difference quality/replay gates. Actual internal examples: confusion despite technical pass, legal Mahjong scoring separate from target completion, actual cargo loss and recovery across two RTS routes, and a tiny platform reporting sample. These do not prove market retention, payable earnings or commercial art readiness. 中文：新增平台准入/收益/提现、主动竞品差异化、真实用户上手及找茬逐关美术/复玩规范。内部测试与小样本报表不能当作真实市场留存、可提现或美术达标。

Start with [SKILL.md](SKILL.md); read only relevant references:
- [Market and open-source research](references/market-and-open-source.md) / 市场调研、选题评分与开源
- [Cover and assets](references/cover-and-assets.md) / 封面与商用权利
- [Mobile UI and first session](references/mobile-ui-and-first-session.md) / 手机UI与首局
- [Production and technical reuse](references/production-and-technical-reuse.md) / 最小可玩与研发复用
- [Acceptance checklist](references/acceptance-checklist.md) / 验收
- [Game profiles](references/game-profiles.md) / 专项
- [Marketplace release](references/marketplace-release.md) / 平台
- [Feedback loop](references/feedback-loop.md) / 复盘
- [Competitive gameplay and human learnability](references/competitive-gameplay.md) / 竞品玩法差异化、真人上手与找茬逐关
- [Platform monetization and payouts](references/platform-monetization.md) / 平台变现与提现

Optional dependency-free static gate: python scripts/validate_release_zip.py path/to/game.zip. It checks archive integrity and directly referenced local HTML assets, not dynamic scripts, gameplay, asset rights, actual platform readiness or market performance.

This free core includes original workflow advice and a static validator, not private accounts, secrets, actual game code/assets or private commercial data. Third-party research pointers retain attribution; no copied source claimed. 研究示例为公开历史数据与内部假设，不是投资建议或收益承诺。
