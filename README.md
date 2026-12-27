# Webgame Release Skill | 网页小游戏研发发行标准

A practical, reusable, mobile-first HTML5 game production and quality-gate skill. It turns real development feedback into repeatable checks for game feel, retention, localization, original commercial-use assets, honest advertising, real browser testing, and multi-platform releases.

**版本 1.0.0（2026-12-27）**：先以市场调研、首关爽感和视觉方案立项，再通过真实实测、平台验收、发布，最后把反馈转化为下一版标准。兼顾品质、时间和预算。

## Use / 使用方法

- Start with [SKILL.md](SKILL.md); an AI development assistant can use this file as task guidance.
- Read the relevant [market research](references/market-and-open-source.md), [acceptance checklist](references/acceptance-checklist.md), [game profiles](references/game-profiles.md), [platform release](references/marketplace-release.md), and [feedback loop](references/feedback-loop.md).
- Run the optional dependency-free static packaging gate: `python scripts/validate_release_zip.py path/to/game.zip`. This does **not** certify gameplay or platform approval.
- Record failure evidence and revise only the relevant checklist or profile. Do not confuse simulations, release drafts, qualification, submissions, public release, or earnings.

本仓库为原创建议、流程和原创检测脚本，不含私有账户、密钥、游戏源码或游戏资产。参考第三方开源项目均在文档中标明链接及许可证；无复制其代码的宣称。公开可阅读和下载，不含付费结账环节。
