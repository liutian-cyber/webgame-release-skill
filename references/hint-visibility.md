# Visible hints, not automatic answers / 明显提示，不代答

A hint reveals where to look. The player still makes the matching tap. / 提示只告诉玩家看哪里，仍由玩家亲自点中。

| From the player's real entry / 从真实入口操作 | Acceptance / 验收 |
|---|---|
| Open a hint on both images / 点击提示 | Mark the same target on top and bottom. Use contrasting light and dark outlines, not an opaque fill. See the target on bright and dark areas. / 上下双图同一目标同时标记；深浅双描边、空心，亮暗背景均明显、不盖住物品。 |
| Watch it settle and enable reduced motion / 看收拢并开减少动态 | Optional short contraction ends in persistent static rings; reduced motion shows static immediately. Neither ring intercepts taps. / 短收拢结束保留静态圈；减少动态直接静态；两圈不拦点击。 |
| Pan/zoom, reopen, repeat, refresh / 拖动缩放、重开、复提示及刷新 | Reproject rings from image coordinates using each panel's actual transform and crop. Same pending target and charge survive reposition/reload; verify independent storage read. / 根据每张图实际变换和裁切重新投影；同目标重定位或刷新不再扣，独立读档核对。 |
| Tap outside, then tap the target / 先点错，再点中 | Miss leaves both rings. Only accepted player hit clears both and adds found count once. No hint-created completion. / 点错保留双圈，规则确认玩家点中才消退并记一次找到；提示不能代答。 |
| Move to next puzzle / 下一题 | Old rings and target gone; no stale animation callback. Keep intended progress. / 清掉旧圈、旧目标及异步动画，保留合法进度。 |

Test actual taps at the shortest supported screen, both orientations when supported, and after independent top/bottom pan and zoom. Inspect contrast and target readability at original size; check that the real hit area, not the ring, accepts the tap. Store screenshots plus before/after charge and found counts privately. A structural pass is not mobile acceptance. / 最矮支持屏幕实点；支持横屏则也测；双图分别拖动缩放。原尺寸检查对比度和目标可辨，点击应命中真实热区而非提示圈。私下保留截图及扣费、找到次数、存档读回；结构检查不等于移动端验收。

## Offline declaration check / 离线声明核对

From Free root or Pro core, save this synthetic example as trace.json. Node.js 20+, no dependencies. / 免费版根目录或专业版 core 下，将合成例保存为 trace.json，无需联网或依赖。

```json
[
  {"action":"hint","used":1,"found":0,"reduced":true,"overlay":{"phase":"still","top":{"target":"a","x":0.2,"y":0.5,"hollow":true,"nonblocking":true,"darkVisible":true,"lightVisible":true},"bottom":{"target":"a","x":0.2,"y":0.5,"hollow":true,"nonblocking":true,"darkVisible":true,"lightVisible":true}}},
  {"action":"hit","used":1,"found":1,"reduced":true,"overlay":null}
]
```

```sh
node scripts/check_hint_visibility.mjs trace.json
node --test scripts/test_hint_visibility.mjs
```

Change the second found count to 0: exit 1. / 把第二步 found 改为 0，应退出 1。
Sample after each short motion has settled (except the initial hint onset). Repeat or reposition may briefly replay contraction when motion is enabled; the final static ring must remain, with no new charge. / 除首次提示启动外，各步骤在短动画结束后取样；未启用减少动态时，重复提示或重定位可短暂再播放收拢，但最终静态圈必须保留，不能再次扣次数。
The checker starts from zero and compares anonymous single-target declarations with cumulative counters. Coordinates are normalized into a common comparison space, not raw screen pixels; panZoom explicitly permits relocation of the paired marker. Other actions: settle, repeat, miss, reload, reduceMotion, next. Adapt for other rules; check all transitions and actual input separately. The booleans are tester declarations, not measured contrast, hit testing, or storage proof. / 从零开始，单目标匿名声明及累计次数；坐标归一到共同对照空间而非屏幕像素，panZoom 允许双圈重定位。其他动作见测试；真实规则不同要适配。布尔值是验收人员声明，不是像素对比度、点击命中或存储证明。不核覆盖完整性。
