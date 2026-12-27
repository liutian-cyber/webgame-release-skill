# 多平台发行、广告及权限

实际新建项目或上传前查当日官方开发者指南、个人/公司资格、地区、内容政策、收费/付费套餐、数据合规、SDK和审核期限。这里不固定可能变化的抽成或审批规则。

1. 建立每个游戏的发行矩阵：平台、已有项目ID、当前公开版本、候选版本SHA、SDK、截图/录像、商店语言、资格/审核状态、真实数据、下一步。项目ID等私有业务信息留在私有台账，不进入公开Skill或源仓库。
2. 使用免费/已授权工具；平台明确付费、费用、协议、独家发行、账户及税务问题需要所有者核对。不使用虚假账号、隐蔽的付费API或绕过验证码；登录不可用时保留候选并给最小可行的官方步骤。密码只走安全登录。
3. 基础游戏单独打包，无外部平台广告代码。独立为各平台接其官方SDK、正确初始化时序、真实ready/paused/resumed/广告回调、有效存档及首关广告禁扰策略。避免直接访问跨源父页面对象；如果确需消息通信，用明确的来源、目标、会话校验及安全的协议，不关闭浏览器安全机制。
4. 真正平台预览首次加载、操作首关，测试SDK无填充/广告重试/完整奖励/取消及切后台。某一版旧认证结果不能覆盖当前版实际失败。重复错误时定位原因，修复再测试；不刷新无穷次，不重复上传搪塞。
5. 真实发布材料：英文为首的双语标题和简明吸引人的介绍、准确标签、原始封面、实际截图。真实连续试玩录像按平台最新规格。曾验证有效的Y8要求示例：760×570及1280×720实机截图、三种宣传图（1920×1080、1080×1920、760×570），连续不剪辑1280×720以上16:9 MP4/MOV、至少15秒、≤50MB；每次再查实际要求。宣传画不得冒充截图；测试视频不得由静态拼图冒充。
6. 已获产品所有者授权后，同一平台更新原游戏记录并留存旧包；成功提交、官方队列状态、公开 URL 实际运行分别记录，不将送审、资格流量或内容检查称正式上线。免费发布状态和额外收费选项实际核对。
7. 游戏公开后依据合法真实数据调整。社区营销遵守各站自荐与AI规则，公开项目作者身份，不伪造评论/点赞，不把内部/机器人试玩记作自然玩家。更新社媒营销等外部沟通需要适当授权。

## 状态词典

- **本地候选**：只有文件及相应本地测试。
- **私人试玩**：只有获准用户能打开。
- **平台草稿**：已保存未交审；不等于发布。
- **已提交审核 / In review**：正式收到平台回执，等待人工或自动检查。
- **资格测试 / Qualification**：平台正在收集特定测试数据；不是完整商业目录。
- **公开发布 / Published**：平台显示正式可公开访问且新版真实运行。
- **Blocked**：明确具体阻碍、已做修复/验证、可行下一步；不能说“全部上架”。
- **真实收益**：看实际平台结算或数据口径，不推算或虚构。

## 1.1 Platform preflight and verification | 实际发行门

Before creating/updating a listing, check the current official developer site for platform-specific acceptance, technical requirements, current media fields, SDK version, age/content rating, privacy and AI-disclosure requirements, commercial-use terms, promotional/data measurement policies and fees. Document the official source/date, facts confirmed, unknowns, and whether user approval is required. Do not hard-code rules that may change.

|Platform 平台|Packaging and evidence 包及证据|
|---|---|
|itch.io|Self-contained HTML5 runtime, current embed settings/mobile and frame size; cover and actual screenshots; honest listing/optional donation or approved price; confirm public URL loads updated game. Official: https://itch.io/docs/creators/html5 |
|Playgama|Independent current official Bridge adapter, root HTML, required configuration, one official initialization and ready, actual pause/resume/mute/save rules, natural explicit transitions/rewards and no-fill. Verify current build in official sandbox and read its precise review/qualification status. Official: https://wiki.playgama.com/playgama/bridge-sdk/api |
|Y8|Official current SDK initialization, correct app/game association maintained privately, actual reward completion and lifecycle; check current listing dimensions/video requirements. Draft review is not a commercial launch. Official: https://docs.y8.com/sdk/intro/ and https://docs.y8.com/sdk/ad-placement-guidelines/ |
|Other platforms|Use current authoritative documentation, verify independently: permitted regions/account, package/media constraints, current review queue, terms, costs, payout/eligibility and release visibility.|

Archive one clean standalone ZIP plus independent platform ZIPs and SHA256, source/test package separate. No unrelated ad vendor, test mock, credential, developer secret, private player data or build history in runtime. Static validator does not prove dynamic scripts or licensing. Use actual same-candidate platform preview and verify meaningful startup: fresh load, real play action, pause/resume, reward success only via completed official callback, cancellation/no-fill/unsupported path, save/reload, locale. If official platform cannot load, do not repeatedly upload or publish; preserve stable public build and diagnose failure (e.g., cross-origin embedding). Third-party messages/data need proper source/session verification.

**Listing package checklist / 上架资料:** short English title/one-line description with Chinese translation, actual mechanic/rules/controls, honest gameplay screenshots of current version, original cover/master/crops at each current official required size, true continuous gameplay footage, appropriate genre/tags, asset attribution/AI declaration and privacy. Do not use generated cover as gameplay screenshot, fabricated rankings, hidden external redirects or misleading promotional promises. For no-fee/donation/paid choice, verify actual setting and authorization rather than guessing.

**Status ledger / 状态台账:** date, platform, internal project ref (do not expose public docs), old/new SHA, package/assets verified, root/SDK test result, submission receipt, explicit official status, public URL and actual version loaded, revenue/metrics as reported by platform with window/definitions. Distinguish upload succeeded, content review, qualification, official directory and payment. Example from actual experience: itch.io public playable versions existed; Playgama qualification/update status was verified but did not establish paid distribution; Y8 review was not a confirmed commercial launch. Don't claim same release state on all platforms or derive income from public links.

**Ad compliance / 广告合规:** default ad-free standalone; official SDK only in platform editions. Explicit optional reward with one grant only from provider's verified completion callback; keep play possible without ads. Lock duplicate requests, reject late/duplicate completion, grant no reward on cancelled/no-fill/error, preserve progress, respect actual pause/mute and release. Interstitial only when current policy permits at player-triggered natural break; no fake ads or click stimulation. First-session experience takes precedence over ad count. Test ad mocks and official platform ads separately. Do not count house/test ads as income.

**V1.1.1 pre-upload safeguard:** With owner authorization only, freeze and independently read back the exact current candidate, original release media, and QA report from approved durable Library or remote repository. Record identical SHA-256/size and recovery identity in the durable project manifest. No verified backup/readback means HOLD before external upload or submission; a lost ZIP cannot be reconstructed from filename or platform status. See [durable checkpoint](production-and-technical-reuse.md#6-p0-durable-checkpoint--持久化验收). 中文：外部上传前须确认精确候选和实机媒体/QA证据持久备份并读回一致；未验证则暂缓，无需重新付费或创建新项目。
