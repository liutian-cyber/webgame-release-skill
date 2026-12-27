# 反馈闭环和 Skill 升级记录

每次真实反馈应该让下一款游戏更少犯同样的错。只把普遍适用问题升级通用流程；不同品类专门规则进对应专项。禁止为了标准增加文件而增加文件。

## 记录单

|字段|内容|
|---|---|
|版本与平台|游戏、候选版本、公版版本、日期|
|观察来源|用户实玩/真实玩家评论/实际平台验收/模型模拟|
|原问题|具体界面、操作、复现步骤、语言和尺寸|
|严重性|P0会阻止发布，P1待优化，M市场观察|
|根因|证据；未知则标为未知|
|最小改动|只改必须的代码/资产，保留旧版与源版本|
|回归测试|此bug应如何自动/真实浏览器/平台再次触发|
|验收结果|逐项PASS/FAIL/BLOCKED/NOT TESTED，真实证据链接|
|推广到标准|通用验收门/专项场景/只记录不升级|
|流程版本|v1.0.0→v1.0.1（小明确修正）或v1.1（新增验收门），记录变更理由与日期|

## 已形成的典型回归门

- 地图右侧裁切、怪物不在可视范围 → 真实手机与平台横屏视口检查 + 战场状态可见。
- 第一关太难、怪物没消灭却庆祝 → 首关真实通关、数值边界、真实击杀/超时互斥。
- 道具升级没有明显变化 → 对比真实升级前后地图物件和属性。
- 按提示后重开、过关不跳下关 → 提示不修改当前进度；永久可达的Next和自主控制。
- 麻将胡了但不提示、没杠或番型 → 合法牌型和真实吃碰杠胡状态回归，含副露与补摸。
- 背景音乐不好听或只有图像无声音 → 原创可商用音效与实际事件对应、静音/暂停，并实际听感复核。
- 上传成功但平台预览找不到、加载遮罩挡住 → 上传后实际打开新版、实际点一次，并检查版本和平台SDK错误；不能用“已保存”冒充发布。
- 平台要真实视频 → 真实连续浏览器录像并验证元数据，不拿旧版片段或静态图片冒充。

每次变更后重新运行对应P0及受影响规则，保留失败报告；发布后收集新数据。若无真实数据，标明尚待验证，不宣布“产品已证明商业成功”。

## 1.0.1（2026-12-27）实际增量

新8关真实360px触屏验收发现最后一次点差异的兼容点击落入胜利弹窗，导致误关或同关重玩。加入明确P0防穿透回归；修后64次真实触控、8次胜利弹窗、手动/自动推进均确认。静态ZIP检查新增HTML相对本地资源存在性，坏ZIP结构化报错；动态加载仍需真实浏览器验收。

## 1.1.0 | Evidence-first full cycle / 全流程修订

- Product feedback rejected two technically complete but uninteresting prototypes. New market and first-session gates explicitly require comparable evidence, player-value hypothesis and real first-session checks before scaling.
- Premium cover and UI complaints became distinct small-card/phone/readability, asset-provenance and genuine gameplay screenshot checks. Cover quality and real gameplay are separate evidence.
- Playgama sandbox once isolated a nested game frame despite URL similarity; direct parent access caused SecurityError. A source/origin/session-validated private message channel preserved one SDK startup, storage and navigation, subsequently verified in actual official QA. This is a fix to a specific architectural error, not a general promise of platform compatibility.
- Platform stages represent different evidence: public itch.io playable link, Playgama Qualification / Updating after official test, Y8 review rather than confirmed commercial launch. Keep exact status, current candidate hash and old public rollback; no unsupported revenue.
- Added reusable research, cover, mobile UI, MVP production references and an example scoring rubric from dated public comparable votes. Internal scores and proposed beginner-playtest thresholds are hypotheses, not proven market results. Existing static validator unchanged.
