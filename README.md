# Webgame Release Skill | 网页小游戏研发发行标准

**Version 1.1.1 · 2026-12-27** — free public, evidence-first game direction selection, original commercial-use cover/thumbnail art, mobile UI and first-session quality, lean MVP production, reproducible testing, platform release and feedback. Adds independent visual P0 and verified durable checkpoints before expansion, owner acceptance or upload.

**中文版：** 免费公开的网页小游戏全周期方法。先用真实竞品证据选择方向，再制作原创有许可封面与手机UI、完成首局试玩、独立美术P0和持久化验收、分层质检、按各平台实际要求发行，依据真实反馈迭代。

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
