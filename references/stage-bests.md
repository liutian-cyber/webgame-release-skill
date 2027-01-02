# Stage bests on this device / 本机分关成绩榜

**“Beat stage 1 again. Why did my total double?”** Keep three labels separate: **this clear**, **stage best**, **sum of stage bests**. A second clear for 7 after 13 shows 7, 13 and 13, not 20. A first clear of stage 2 for 6 raises the sum to 19. Synthetic example, not player data.

**“重打第一关，总分怎么翻倍了？”** 分开显示**本次得分、该关最佳、各关最佳合计**。合成示例：首关先得 13，重打只得 7，三处分别显示 7、13、13，而非 20。第二关首次得 6，合计才变为 19。

## Contract before code / 先定规则

1. Only a confirmed clear earns a score. Mint one stable attempt ID at start. Resolve the objective once, not when drawing a screen. No entry for practice, failure or abandonment. A repeated callback must not add another clear. Reject conflicting results for the same ID.  
   只计目标确实完成的正式通关。开局固定局号，在目标完成时结算一次，不能靠打开界面结算。练习、失败、放弃不上榜；回调重放不加次数，同号不同结果先停查。
2. Freeze the ruleset and mode. This example uses integer milliseconds of active play, excluding explicit pauses. At the limit a clear still counts; later it does not. Time points = floor((limitMs − ms) / 1000). Add base + bonus + time. Show decimals separately: 2.999 s left earns 2, never round the displayed clock back into points. On equal points, shorter raw elapsed time wins; exact ties keep the first.  
   按版本和模式分榜。示例只用有效游戏时长的整数毫秒，暂停不计；恰好到时可通关，超时不计。得分＝基础＋奖励＋剩余整秒；还剩 2.999 秒只加 2 分，不拿界面四舍五入后的值算分。同分取原始耗时短者，分数和耗时都相同留先到者。
3. Store the best per stage and deduplication record together. Recompute the sum from those bests. Preserve old unlocks without inventing scores: “—” differs from a real zero. Say “This device”, never “world rank”; no simulated rivals. Scope it to this browser profile and origin. On denied storage show “Session only”. Keep the last verified save intact; test reload separately.  
   分关最佳和去重记录一起写，合计从最佳记录重算。旧档只继承已有进度，没成绩显示“—”，真实零分显示 0。标明“本机成绩”，仅限当前浏览器配置和站点，不冒充联网排行，不编对手。存储被拒时标明“仅本次有效”，保护上次成功存档，另测刷新。

## Verify from the player’s entry / 从玩家入口验

Open via the real start screen. Finish normally, then open the board twice, reload and restart. Replay worse, equal and better runs; change mode and switch back. Try a failure, practice, an unscored old save and blocked storage. At each step compare the visible board with an independent saved-record read, including the clear count. On the shortest supported screen, tap the last row if interactive, back, replay and next without overlaps; verify safe areas, scrolling, large digits and both languages. Keep same-build captures privately. A screenshot cannot establish persistence.

从真实首页开局，正常通关后连开两次榜单、刷新、重开，分别打出更低、相同和更高成绩，切模式再切回。另测失败、练习、无分旧档和禁存储。逐步核对画面与独立读取的存档，含有效通关次数。最矮支持屏幕上实际点末行（如可互动）、返回、重玩、下一关；检查安全区、滚动、大数字和中英文是否遮挡。私下留同版本证据，单张截图不能证明存档成功。

## Offline check / 离线验算

From the free root or Pro’s core directory, save the synthetic example as trace.json. Use Node.js 20+; no packages or network. / 从免费版根目录或专业版 core 目录执行。把下方合成例存成 trace.json，使用 Node.js 20+，无需安装依赖或联网。

```json
{
  "storage":"local","limitMs":5000,
  "steps":[{
    "mode":"solo",
    "event":{"kind":"finish","id":"a","stage":1,"outcome":"clear","ms":2001,"base":8,"bonus":2,"time":2,"points":12},
    "ui":{"rows":[{"stage":1,"id":"a","points":12,"ms":2001}],"total":12,"clears":1},
    "read":{"rows":[{"stage":1,"id":"a","points":12,"ms":2001}],"total":12,"clears":1}
  }]
}
```

```sh
node scripts/check_stage_bests.mjs trace.json
node --test scripts/test_stage_bests.mjs
```

Change only the read total to 13: expect HOLD at step 1. Exit 0 = consistent supplied steps; exit 1 = stop and inspect. / 仅把 read.total 改为 13，应在第 1 步报错。退出码 0 只表示输入一致，1 表示需核对。

- Start empty. Append steps with fresh, independently captured ui and read snapshots of the selected mode. Normalize visible rows into stage order; use anonymous codes, not user identifiers. Count unique valid clears, including lower replays. A mode code must distinguish incompatible rules.  
  空榜起步。每步用当前模式独立采集的画面和读档，按关号升序整理，用匿名代号不用用户标识。次数含低分重打的有效通关，每局只计一次。规则不同须换模式代号。
- Non-scoring finish events use only kind, id, stage and outcome (fail or practice). Other events have only kind: legacy (first step only, no scores), open, restart or reload. For storage=session use read:null throughout; reload clears every in-memory mode.  
  失败和练习只填 kind、id、stage、outcome（fail 或 practice）。其他事件仅填 kind：legacy（仅第一步，无分旧档）、open、restart 或 reload。禁存储时用 session，全程 read 为 null，刷新清空所有内存榜。
- See [synthetic tests](../scripts/test_stage_bests.mjs) for full transitions. Adapt [the model](../scripts/check_stage_bests.mjs) and tests together if the actual formula differs. It checks supplied records only, not coverage, gameplay, storage atomicity, mid-session storage changes, UI reachability or authenticity.  
  完整转换见合成测试。实际公式不同须同步修改模型和测试。工具只核输入，不能证明覆盖完整、真实通关、存储原子性、中途存储状态切换、界面可点或证据真实。
