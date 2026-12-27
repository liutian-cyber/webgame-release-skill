# 市场调研与 GitHub 开源复用

## 从实际经验学到的四件事

1. 游戏不是功能清单：优先画出玩家开始、行动、反馈、成长、胜利、再玩的循环，做小范围能玩的版本，反复通过实玩完善。
2. 真实事件驱动体验：碰撞、攻击、命中、升级、胡牌、找对差异、胜负应由真实逻辑触发声音、粒子、动画和状态，不能靠固定演出显示虚假成功。「武器升级没变化」「怪物在视野外」「胡了没提示」就是视觉和玩法逻辑未对齐的例子。
3. 手机不是缩小桌面：实际测小视口、横屏iframe、触控目标与安全区域。截图只验证视觉，必须真实操作；保留录像、错误日志和失败种子。
4. 真实测试与平台验证分离：代码可以通过数千次模拟但实际SDK握手仍可能失败。发布前必须运行平台真正版本，确认加载和可点击，避免父子iframe跨源错误。只在合法独立本地测试环境使用测试浏览器；不得绕过其他网站的访问控制。

## 已核实的学习资源（2026-12-27）

- [awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)（Apache-2.0）：阅读设计、游戏手感、视觉和界面UX，提取适用于当前引擎的设计方法。项目约18.4k星是调研时快照，不是质量证明。优先浏览对应文档、审查许可证及NOTICE后使用，不盲目执行安装脚本。
  - [Game Feel](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/game-feel/SKILL.md)：把真实动作反馈、节奏、音效和庆祝变成可验证的手感要求。
  - [Game Visuals](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/game-visuals/SKILL.md)：坚持清晰的场景和功能层级、可辨认轮廓、视觉一致性。以上为本项目实践归纳，不是照抄原文。
- [Microsoft Playwright](https://github.com/microsoft/playwright)（Apache-2.0，调研时约103.5k星）：[设备模拟](https://playwright.dev/docs/emulation)、[浏览器上下文](https://playwright.dev/docs/browser-contexts)、[录像](https://playwright.dev/docs/videos)。实际按移动设备、桌面和平台规格进行浏览器验收。用测试专用隔离环境，不拿测试结果冒充真实玩家。
- [Sparticuz Chromium](https://github.com/Sparticuz/chromium)（MIT）：只在正常允许的本地QA/录像环境中，按官方包许可、校验和及版本选用；不得用来规避目标网站权限、验证码、地区或反机器人限制。官方浏览器工具不可用时诚实报告，不伪造实机录像。
- 免费资产可调研 [Kenney](https://kenney.nl/assets)、[OpenGameArt](https://opengameart.org/)。逐个核对下载包或作者页明确许可证、商用许可、署名、修改和传播条件；没有许可记录的素材不能发布。不要因为网站自称免费就默认全部可商用。

## 调研卡（每个新游戏及重大迭代）

|字段|要求|
|---|---|
|样本|3个相近产品（如果样本不足，注明）+ 近期排行榜|
|日期/来源|可打开的原链接、观察时间、地区平台；不编造安装量/评论|
|喜欢的点|按实际评论与玩法体验归纳，注明是事实还是推断|
|抱怨|优先收集新手门槛、卡顿、难度、广告、语言、存档、重复内容|
|我们的改变|至少3项可验证改进，每项关联一个具体抱怨或需求|
|商业判断|平台是否接受品类/AI素材、个人开发者、费用和抽成、广告规则、实际资格|
|继续/停止|快速可玩证据、用户反馈与真实数据；不满足核心体验则缩小范围或换题|

## 协作与额度

市场、竞品、文案可优先交给具备相关访问能力的研究模型；编码用适合现有代码的模型；美术可用已授权商业使用素材或原创生成；独立测试多模型互查；主协调者负责整合、源版本、权限、最终签收。没有真实连接或免费额度就如实标记；不要求用户来回复制，不为额度无限轮询，不伪造外部模型回执。可复用的组件、代码、许可清单和失败经验归档，减少重复实现。
