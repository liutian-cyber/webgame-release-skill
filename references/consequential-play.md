# Consequential play and pacing evidence | 玩法因果与节奏验收

Use before accepting a new or substantially changed core loop. A polished screen, an automatic trip, a tutorial modal and a counter increasing are not evidence of meaningful play. This is a manual acceptance method, not a requirement that every casual game be an action game.

## Design the first playable minute | 设计首个可玩分钟

- Write the player verb, objective, visible constraint, and at least one meaningful alternative (where the genre supports choice). Explain what each choice trades away. Teach by one short contextual cue, then let the player act without opening more instructions. Record time to first intentional input and time to first consequential action, not just load time.
- Map input → legal state transition → consequence → visible feedback → next decision. For each meaningful action log before/after state and time; examples include actual resource spend and a completed building, a movement command and real arrival, or a collected temporary ability and later restoration of normal behavior. If the UI promises an action but only the label changes, FAIL.
- Identify reasonable periods of recovery, observation or anticipation; don't require constant taps. Distinguish voluntary waiting from progress that runs itself without further decisions. Record the longest interval without a useful action or choice and the reason it fits the genre. Compare an intentionally passive path, a sensible active path and an alternative branch using the same initial conditions where possible. A winning passive path may be legitimate for an idle game, not for an advertised tactical game.
- Plan original tension and recovery intervals. Each new obstacle should make the player apply a known skill or notice a clearly introduced new one. Measure actual game-clock intervals, arrival/speed/density and opportunities to recover; don't infer the curve from a configured wave table, or raise all difficulties simultaneously. Early pressure should be readable, later pressure demanding but fair. Targets must be genre-specific.
- Preserve local/host pause, reconnect, save and terminal-state integrity. Test a fresh first win, genuine loss/timeout where applicable, retry, next challenge and at least one adverse path independently. Keep unexercised paths NOT TESTED; never substitute a fixture for full play.

中文：先写清玩家动词、目标、约束、适合该类型的真实选择和取舍；短提示后让玩家实操。记录首次有意操作及首次改变游戏状态的时间。逐项核对“输入→合法状态变化→具体后果→可辨反馈→下一次选择”，不能只变文字或跳出对话框。对比相同起点的主动与被动策略、替代路线；记最长无有效决策区段及其合理性，休息或观察不是缺陷，冒充策略的自动通关才需要修。设计张弛节奏，用真实游戏时钟、敌人出现与移动、密度及恢复机会验证。首胜、失败、重试、续关均独立实测，暂停/刷新/终态保真，未测不能冒充通过。

## Two genre branches | 两种类型的针对性验收

**Timed arcade pickup (only if chosen by the design).** Present the item in the arena with a readable shape, location and safe approach. Collision/intentional collection alone grants the effect, not spawning, a timer or a forced upgrade dialog. Compare before/after behavior and appearance; show remaining duration; use one game clock consistent with pause and terminal state. Test replacement/stacking as specified, no collision → no reward, actual pickup → exactly one effect, expiry → intended baseline, and missed item → continue with no blocking modal or forced ad. Record actual spawn, pickup and expiry timestamps, attack pattern/ability, health, wave number, enemy arrivals per interval, movement speed, recovery gaps and screen feedback. Track separately from boss timeout/replay. Do not require timed effects in genres with permanent upgrades.

**Short-session strategy.** A visible worker allocation should change real yield; construction should cost resources, take time and change capability when finished; training should cost resources and create or upgrade an actual unit. A route or command should change speed, risk, cost, or positioning—not merely copy text. Show a first decision before a long trip, then offer a useful mid-trip choice. Verify real damage and the corresponding action animation, stable map references, and at least two feasible routes or strategies; record actual cargo/objective/health results. A legitimate escort or automation feature supports strategy; it does not by itself prove it.

中文：如设计采用街机限时道具，地图内实际拾取才获得能力、外形/行为可见变化、倒计时清晰、到期还原；没碰到不发奖、不弹强制面板、不强迫看广告，按设计测替换/叠加与暂停。实测道具出现、拾取、过期、敌人各时间窗数量/移动速度、恢复区段，Boss超时和重开单测。短策略游戏验证工人改变真实产量、建造扣资源计时并完工、训练扣资源后单位真的改变；指令真实移动、路线有成本/风险/速度取舍，途中仍有有效决策。攻防动作须对应真实伤害，镜头稳定；两种可行路线独立验证，不以自动护送代替策略验收。

## Evidence boundary and scoped lessons | 证据边界与实际经验

Two original internal prototypes were tested after direct owner feedback in December 2026. These are sanitized observations, not downloadable game assets or proof of player appeal.

- Arcade: actual automated touchscreen input at 390×844 completed a run in 101.733 game seconds with 8 pickups, 8 expiries, 89 enemies spawned/defeated and 4 shields remaining. A separate 360-width path avoided collection, received no upgrade and saw no upgrade modal. This supports the scoped interaction loop; no new full timeout or human retention result is asserted.
- Strategy: actual automated touchscreen at 360×640 completed two safe delivery objectives in 161.46 game seconds. Separate 390-width real inputs verified worker allocation, real construction costs/completion, training cost/completion with a unit level increase, and actual strike damage with stable map geometry. A separate guard-route short path was exercised, not a complete win. Long-run active engagement, new full timeout, commercial art approval and player retention remain unproven.

中文：2026年12月两款原创内部候选因用户反馈修订。街机390×844自动触控实跑101.733游戏秒，真实拾取8/到期8、敌人出现并击败89、剩4盾；另360分支主动不拾取，无奖励弹窗。策略360×640自动触控161.46游戏秒真实完成2次安全交付；另390实际操作验证工人分配、建造扣费完工、训练扣费及等级提升、真实伤害与地图稳定，守卫路线短测非完整获胜。没有本版全程超时实证、真人留存、真机或商业美术批准，不能对外宣称完整商业验收。

An observed browser run (including an automated one) can identify state regressions; it cannot establish enjoyment. Before public release run applicable P0 checks and independent rendered review. Observe uncoached humans separately: did they discover the action, understand cause and effect, recover from mistakes and willingly continue? Record actual counts, observation window and voluntary repeat; no guaranteed fun or income. / 自动浏览器证据只证明所测路径，不证明好玩。正式发行仍需全部适用P0和独立美术；另测无指导真人是否理解因果、能恢复、愿意复玩，按实际人数和窗口记录，不保证收入。

## Primary source pointers | 原始参考（仅机制）

Checked 2026-12-28: [Age of Empires II getting started](https://www.ageofempires.com/learn-to-play/getting-started-aoe2/) and [expanding your empire](https://www.ageofempires.com/learn-to-play/expanding-your-empire-aoe2/) describe workers, economic expansion, buildings and unit production. [HAMSTER Arcade Archives RAIDEN](https://www.arcadearchives.com/en/title/aca-163/) identifies stage variety and power-ups. [GameDev Skills level-design pacing reference](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/level-design/references/pacing-and-flow.md) is a public open-source learning pointer (repository Apache-2.0; check current revision/license before any reuse). The specific timed pickup, route choices and measurement method above are original local design decisions; no proprietary code, visuals, maps, music, names or enemy sequences are licensed by these links. Not independent playtests of the referenced commercial games.

中文：官方资料用于理解经济建设、单位生产、关卡变化、道具等通用机制；开源参考用于张弛节奏与教学顺序。限时拾取及路线取舍是本项目独立设计，不是照搬商业游戏规则。没有导入第三方源码/素材、没有授权使用竞品品牌/地图/音乐/敌人序列，不把资料阅读说成独立试玩。
