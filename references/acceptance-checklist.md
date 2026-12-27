# 发行前验收清单 v1.0

P0 = 不通过就不发布；前置视觉P0及持久化P0不通过还阻止下一阶段、扩关和用户验收链接；P1 = 优化或记录已知限制；M = 真实发布后指标，不得用模拟数据冒充。每一项附候选版本/结果/证据/测试环境。未测就是NOT TESTED。

## P0通用门槛

|门槛|操作验收|
|---|---|
|原始版权|有原创/明确允许商用的资产清单；每份音乐、音效、图像、字体、外部库注明来源/许可/必要署名。资产中无别人的Logo、保护角色、未授权音乐；AI制作需向平台如实披露。|
|前置视觉P0|两款同类免费公开游戏实际图/URL/日期及原则；独立评审本候选实际360×640、390×844、桌面场景/控制/升级/胜败，逐项核对主题统一、世界非仪表盘、正式资产、目标CTA、互斥状态及真视听反馈（见[视觉门](mobile-ui-and-first-session.md#0-p0-visual-approval--前置美术门)）。禁止正式emoji/几何占位，允许成熟抽象风格。FAIL/BLOCKED/NOT TESTED不得交用户验收或扩关。|
|原尺寸与动态P0|代表美术实放当前真实背景+实际视口CSS尺寸/DPR、可见主体尺寸与轮廓、过滤/锚点/主体背景层级；两款同类的观察→原创落实→候选证据；首屏目标/场景/角色建筑或核心对象/卡片/进度奖励。动态游戏每个最小手机尺寸至少20秒真实交互录屏及逐帧缺陷检查；无完整录像则时间戳采样图+时序轨迹，不能冒称录像或完整运动验证。静态HUD/背景锚点、移动平滑、实际动作/战斗；真实设备反馈未复现仍待解决，独立美术/动态FAIL不得被技术PASS抵消（见[补充门](mobile-ui-and-first-session.md#p0-addendum-in-context-art-and-motion--原尺寸美术与动态门)）。|
|持久化P0|即时保存原图/音频源、可运行源码、冻结ZIP、实测截图/录像/QA；获准私有Library或版本仓库，保存凭据+读回SHA256/字节+身份对比、持久清单。未验证或丢失即阻止依赖下一阶段，不能把临时目录、生成链接或上传尝试当备份。详见[持久化验收](production-and-technical-reuse.md#6-p0-durable-checkpoint--持久化验收)。|
|商店介绍|首句说明玩家体验和爽点，首张封面真实反映玩法，界面截图不误导。所有英文内容同时有自然中文版本，默认英文。|
|启动|实际从首屏开始，不需要无关登录，核心玩法在约10秒内可开始。第一关规则短而明确，操作期间无需读长说明。|
|基础操作|菜单/返回/开始/拖拽/点击/提示/确认/重来真正生效；手机触控核心按钮建议至少48×48 CSS px；地图、关键敌人、手牌、时钟、必要按钮无遮挡。|
|多尺寸|独立实测至少360×640和390×844；320宽可作为紧凑检查；按平台覆盖真实嵌入横屏尺寸（如760×570、1280×720）。无水平溢出、裁切、交互重叠。|
|语言|英文默认，中文即时切换并保存偏好；全流程含工具提示/按钮/敌我名称/结算；不出现机器翻译荒谬术语。|
|首关难度|实际完成首关；先让普通玩家学会并取得爽感，不能依赖反复刷、随机运气或强制看广告。塔防首关建议1–3分钟；其他品类根据核心循环定义。|
|真实反馈|攻击实际命中→相应音效/血量变化；升级实际属性和可见外观变强；胡牌/找对/过关真实事件→明显标记、声音、庆祝和奖励。禁止虚构胜利、只报数字、结果不清楚。|
|状态|胜利与失败互斥；最后一次真实touch必须保留庆祝弹窗，不得由同一触摸后继click误关闭、跳关或重玩；之后新手势/键盘正常操作，自动过关在声明时间内才发生且可取消。暂停冻结时间和玩法动画/音效；后台冻结、恢复稳定；重载保存进度/设置，重开仅由玩家明确操作；下关入口永远可找到，自动推进可取消。|
|音频|原创或允许商用音乐与音效，各自可明确控制；浏览器首次手势解锁；背景音不盖过动作反馈，不持续嘈杂；暂停/后台/平台广告时停音。至少一次真人实际听感核对或明确未验。|
|广告|主动选择的激励广告，完整官方奖励回调后才兑现；不强制、不假装广告或假发奖励、不叠加/重复；中断/无填充保持可玩；广告期间暂停和禁输入，结束后恢复。插屏仅在平台允许的自然间隔，前两次结果优先不打扰；准确跟踪真实SDK状态。|
|稳定性|启动/主循环/胜负/重开无阻塞报错、无无限循环、无持续增长的粒子/监听器；正确处理缺失素材、断网和SDK不可用。60fps是目标，必须说明测试设备/采样，不能只因模型跑通就宣称中档手机60fps。|
|打包/平台|根index.html和必要资源齐全、ZIP CRC有效、无秘密/私有历史/测试桩、无不相关SDK。新版平台实际加载且点击成功，官方检查如需须完成。未经授权不要收费/改变协议。|

## 验收记录模板

- 游戏/版本/commit 或压缩包 SHA：
- 变更与不变项：
- 测试矩阵（真实设备/模拟设备/平台、分辨率、语言、模式）：
- 实际操作：起局→玩法→首胜或明确失败→继续/重玩→暂停→重载→语言/音量。
- 规则模拟：测试名称、样本规模、失败与复测；明确“MODEL ONLY”。
- SDK：mock状态和官方测试状态分别列出，记录回调和状态恢复。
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
