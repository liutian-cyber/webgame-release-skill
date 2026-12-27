# Webgame Release Skill | 网页小游戏研发发行标准

**Version 1.1.2 · 2026-12-27** — free public, evidence-first game direction selection, original commercial-use cover/thumbnail art, mobile UI and first-session quality, lean MVP production, reproducible testing, platform release and feedback. Retains visual and durable P0, adds an in-context art and dynamic-motion evidence gate. 

**中文版：** 免费公开的网页小游戏全周期方法。先用真实竞品证据选择方向，再制作原创有许可封面与手机UI、完成首局试玩、独立美术P0和持久化验收、分层质检、按各平台实际要求发行，依据真实反馈迭代。本版新增原尺寸实景美术与动态验证门，实际用于一款内部游戏候选的验收和阻止未达标发行；不代表游戏已通过商业美术验收。

**v1.1.2 release note / 更新日志:** A real mobile-browser first-field test used continuous captures longer than 20 seconds, measured stationary world/HUD anchors, real movement and combat, and checked visual legibility at target CSS sizes. The revised candidate had substantially less structural DOM churn, stable measured map geometry, and a genuine completed playthrough. Physical-phone jitter was not independently reproduced, and a later independent comparison against actual commercial-game screenshots still rejected the art quality. The game was withheld rather than treating technical pass as market readiness. This is a verified example of the gate in use, not evidence of player retention, revenue, physical-device perfection, or a commercially finished game.

实际经验：手机浏览器连续录屏超过20秒，测量静止场景/HUD锚点并实操移动战斗，核对目标CSS原尺寸。候选结构更新明显减少、实测地图几何稳定且真实通关。真机抖动反馈未独立复现；随后独立对标实际商业游戏画面仍判美术不合格，未发布。技术稳定和可辨识不能替代商业美术门；这不是留存、收益、真机已修复或游戏商用达标的证明。

Start with [SKILL.md](SKILL.md); read only relevant references:
- [Market and open-source research](references/market-and-open-source.md) / 市场调研、选题评分与开源
- [Cover and assets](references/cover-and-assets.md) / 封面与商用权利
- [Mobile UI and first session](references/mobile-ui-and-first-session.md) / 手机UI与首局
- [Production and technical reuse](references/production-and-technical-reuse.md) / 最小可玩与研发复用
- [Acceptance checklist](references/acceptance-checklist.md) / 验收
- [Game profiles](references/game-profiles.md) / 专项
- [Marketplace release](references/marketplace-release.md) / 平台
- [Feedback loop](references/feedback-loop.md) / 复盘

Optional dependency-free static gate: python scripts/validate_release_zip.py path/to/game.zip. It checks archive integrity and directly referenced local HTML assets, not dynamic scripts, gameplay, asset rights, actual platform readiness or market performance.

This free core includes original workflow advice and a static validator, not private accounts, secrets, actual game code/assets or private commercial data. Third-party research pointers retain attribution; no copied source claimed. 研究示例为公开历史数据与内部假设，不是投资建议或收益承诺。
