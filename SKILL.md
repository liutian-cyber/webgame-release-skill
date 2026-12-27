---
name: webgame-release-skill
description: Research, select, design, build, test, and release mobile-first HTML5 casual games. Use for new games or updates involving market evidence, visual direction and cover art, first-session playability, commercial asset rights, reproducible QA, ethical ads, marketplace packaging, and evidence-based iteration. Do not use for unrelated websites or equate a smoke test with market demand.
metadata:
  version: "1.1.0"
  language: "en, zh-CN"
  updated: "2026-12-27"
---

# Webgame Release Skill | 网页小游戏研发发行标准

**Outcome:** a playable game someone wants to open and continue, backed by reproducible quality checks and independently verified release status. Reuse proven work; spend no new money or publish externally without the owner's authorization. No promised income, guaranteed demand, or invented evidence.

**目标：** 做玩家愿意点击、愿意继续玩、可合法商业发行且有证据支撑的游戏。复用可靠成果、控制成本；付费或发布须取得所有者授权，不承诺收入，不编造数据。

## 1. Start with intent and evidence | 立项与证据

- New game: define the audience, platform, budget and time. Research real comparable products and reviews, decide whether to build a small playable prototype or stop. Read [market-and-open-source.md](references/market-and-open-source.md).
- Update: freeze the actual released version, reproduce the user/player problem, record the candidate and explicit non-goals. Do not reset gameplay, saved progress, or original assets without justification.
- Deliver a decision card: target player, comparable evidence and links, complaint → testable improvement, one distinct core loop, first win, budget ceiling, evidence needed to proceed.

新游戏先核实榜单、同类游戏与真实评论；明确成本、首局玩法、差异和放弃标准；不要因技术上能做就开始大量开发。旧游戏冻结可回滚版本，先复现问题，只改本轮必要内容。

## 2. Design the experience before expanding | 设计门

- Read [cover-and-assets.md](references/cover-and-assets.md) for covers, visual references, AI art, attribution and commercial-use verification.
- Read [mobile-ui-and-first-session.md](references/mobile-ui-and-first-session.md) for first-screen hierarchy, portrait/landscape, touch sizes, localization, first-level feedback and rewards.
- Deliver a visual direction, actual playable first screen and one complete core loop before scaling levels. Default to English for an overseas audience; provide accurate Chinese switching and translation of published English text where requested. All menus, actions, help, rules and results must use the selected language.
- Let a player understand, act, succeed or fail honestly, recover, and choose whether to continue. No fake victory, copied art, mandatory ads or endless setup.

先做可触控的首屏与一局，用原创或许可明确的资产构建统一的配色、材质、按钮、图标、反馈与结算页；广告不能是通关必需项。海外市场默认英文，中文即切即用，按实际视口证据验收。

## 3. Build only what the gate needs | 研发门

Read [production-and-technical-reuse.md](references/production-and-technical-reuse.md) to select the engine, reuse components and define MVP scope. For existing genres, read the matching section in [game-profiles.md](references/game-profiles.md). Split game rules, UI/state, assets, save/migration, audio and platform adapters. One owner per code or art edit; independent review. Preserve proven quality and avoid duplicate tests. Tools must be legal, authorized and within budget.

优先低成本且已验证的技术路线：先一关后多关、先规则后美化、按真实交互和试玩反馈扩展。不同模型/协作者按实际可用能力分工，禁止假装已经调用或无依据宣称提速。

## 4. Prove quality at three separate layers | 测试门

Read [acceptance-checklist.md](references/acceptance-checklist.md): P0 gate, P1 improvements, M post-release metrics. Keep independent evidence for:

1. **Rules/model:** deterministic fixtures, invariants, legal wins, save migration, reward state, failing seeds and regressions.
2. **Real browser/player path:** fresh startup and first completion on actual mobile viewport, touch, status, audio, pause, resume, reload, language, recovery, next level. Mark device/browser, screenshot/recording and limitations.
3. **Platform:** current candidate in official sandbox/preview; root entry, SDK init/ready, ads/no-fill/cancel/recovery, save/reload and version. Never call a mock real platform certification.

Run python scripts/validate_release_zip.py candidate.zip for structure and static HTML references. Dynamic resources, rights, gameplay, retention and SDK status require separate checks. Mark each check PASS / FAIL / BLOCKED / NOT TESTED; unresolved P0 stops public release.

严格分开规则模拟、真实浏览器试玩、官方平台测试。当前版本必须实测；旧版100%、模型模拟、测试广告均非新版真实市场证据。未测就是未测，不能以截图、上包或宣传文案替代实操。

## 5. Package and release conditionally | 发行门

Read [marketplace-release.md](references/marketplace-release.md) before platform work. Produce a clean standalone artifact plus independent SDK editions, each with ZIP/SHA and rollback. Confirm current official media specs, mobile and landscape layout, rights, pricing/eligibility, privacy/AI disclosure, authentic screenshots and gameplay video, and authorization to upload/submit/publish. Reuse existing project records. Record exact status; a qualification link or review queue is not public commercial release. Preserve old public version if the new candidate is blocked.

按当天官方要求分别制作各平台包；不把送审、资格流量、正式发布、实际赚到钱混为一谈。平台广告只能使用其官方SDK，不能假广告，不得绕过访问控制或强行点击遮罩。

## 6. Close the feedback loop | 复盘门

Read [feedback-loop.md](references/feedback-loop.md). After release distinguish impressions, clicks, successful loads, real sessions, first wins, repeat plays, retention, and actual reported earnings. Use real player comments or a reproduced failure to choose the next change. Fix the smallest correct scope, rerun relevant gates, preserve rollback, and update the shared skill only when the lesson generalizes. No unsupported conversion, retention, or revenue claims.

复盘必须区分真实平台口径、内部试玩和模拟。没有有效样本就写尚未证明；先修影响进入/首胜/继续的具体问题，而非盲目加关数。把跨项目可验证的经验沉淀到通用标准。
