# TapTap H5 rewarded-video adapter / TapTap H5 激励视频适配器

An original, dependency-free ES module for an optional in-game reward. No game source, SDK download, credentials, real advertising calls or account configuration are bundled. **Local synthetic tests are not platform acceptance or ad-revenue evidence.**

原创、零依赖 ES 模块，用于可选的游戏内奖励。没有任何游戏源码、外部 SDK、账号凭据、真实广告调用或后台配置。本地模拟测试不代表平台认证、广告开通或者真实收益。

## Quick start / 接入

The H5 host injects `window.tap`. Use only rewarded video. The adapter passes `orientation` and does not pass `adUnitId`; the developer must separately obtain platform approval. Configure one adapter per page and invoke it from the player's **real button click**, after clearly stating the exact optional reward. A native keyboard activation of a button generates a click too. Do not call this from automatic timers, navigation, page start or synthetic events.

H5 宿主注入 `window.tap`；只接激励视频，不接 Banner/插屏，H5 不传 `adUnitId`。开发者仍需独立开通、认证、验收。每个页面只创建一个适配器，在玩家清楚了解自愿奖励内容后，由真实按钮点击直接触发；不得自动触发、启动触发或伪造点击。

```js
import { createTapTapReward } from './taptap-reward.mjs';
const rewards = createTapTapReward({
  orientation: 'portrait', // or 'landscape'
  pause: id => gamePauseLocks.acquire('optional-ad:' + id),
  resume: lock => gamePauseLocks.release(lock),
  commitReward: id => persistRewardAndReceiptAtomically(id),
});
// The two game functions above are integration placeholders, not bundled code.
button.disabled = !rewards.supported();
button.addEventListener('click', async event => {
  button.disabled = true;
  const id = makePersistentUniqueClaimId();
  const response = await rewards.requestFromClick(event, id);
  showOutcomeInGame(response.status);
  // Strict mode spends this page's attempt. Never auto-reload or reopen an ad.
  button.disabled = rewards.getState().state !== 'idle';
});
```

Game-provided `pause` and `resume` must be **synchronous**, use an independent pause-lock token, and preserve other pause causes (host visibility or a manual pause). Release is attempted exactly once for each attempted acquire, including a throwing acquire; if acquire throws after locking, release must handle the original claim ID. A release error is reported as `resumeError`; the game must recover its own lock. Do not attempt to hide a native video. The SDK controls its own overlay.

`commitReward(id)` must be synchronous and transactional: store the reward mutation and a unique durable claim receipt in one atomic persistence operation, return literal `true` only when reward/receipt have committed or were previously atomically committed for the same claim. Return `false` on any failure. Never grant on `show()`, load, timer, error, string/number truthiness or UI status alone. Do not return a Promise; do not perform untracked side effects. Claim IDs must be persistently unique across page reloads. This module cannot make a custom game's storage atomic by itself.

游戏自行提供同步 `pause` / `resume`，使用独立暂停锁，不能解除其他原因（手动暂停、宿主失焦）的暂停状态。每次尝试加锁都对应一次释放尝试；加锁失败后仍须支持按原 claim ID 清理。释放异常有 `resumeError` 标记，游戏负责修复自身状态。不要尝试强制隐藏平台原生广告。

`commitReward(id)` 必须同步且原子：一次持久保存中同时写入奖励和唯一收据，只有真正成功或同一 ID 已原子成功才返回字面量 `true`；失败返回 `false`。不要用加载、打开、定时器或模糊真值发奖；不要把 Promise 当成已到账。跨页面 claim ID 需要持久唯一，模块不替游戏实现原子存档。

## Terminal outcomes / 终态

- `rewarded`: `show()` fulfilled, `onClose({isEnded:true})` confirmed, and durable game transaction returned `true`.
- `cancelled`: normal host close without literal boolean `true`; no reward.
- `error`, `early-close`, `timeout`, `disposed`, `invalid-load`, `invalid-show`, `unsupported-ad`, `commit-failed`: fail closed, no reward reported. Late and duplicate events are ignored. `errorCode` normalizes the host's number/string field; it is not a reward signal.
- `gesture-required`, `invalid-claim`, `unsupported`: rejected before a native attempt, no pause or reward. `busy` means another request is pending; `session-spent` prevents another attempt against an ambiguous singleton.

正常看完且存档原子提交才发奖；正常中途关闭、异常、超时、销毁、迟回、重复回调均不再次发奖。`show()` 只表示展示成功，不等于完整观看。无宿主则继续原玩法，不出现假广告、假奖励。失败/取消时保持玩家原有进度；是否继续游戏由业务逻辑决定。

## Repeated ads: documented, but not yet certified by this adapter / 不限次奖励的边界

The official rewarded-video tutorial says the singleton reloads new material after a completed/closed ad, so **the platform can support normal repeated opt-in advertising**. The published callback payload is only `isEnded`; it does not expose a per-request identifier. This implementation deliberately accepts only one attempted reward per `tap` object in a page (including a second adapter made from the same imported module). A normal completion or cancellation closes that attempt. An error/timeout is uncertain, so it also spends the attempt; a delayed close can never be credited to a second request. A later naturally reopened page can start a new attempt. **Do not force reload to create more advertising opportunities.** This is a conservative reusable starting point, not a claim that TapTap disallows repeating ads and not a drop-in unlimited-ad solution.

官方文档明确广告结束/关闭后自动刷新素材，正常连续自愿广告并非平台不支持。但公开关闭回调仅含 `isEnded`，没有每次请求的关联 ID，因此本工具严格模式每个页面同一 `tap` 实例只接受一次正式尝试；正常关闭可确定此尝试结束，超时/异常则是不确定状态，均不再复用，防止旧回调误发到新请求。自然重新进入页面之后可以再次观看，但不得强制刷新制造广告机会。此版本不能直接满足游戏中无限次提示奖励。

Future repeat-mode acceptance plan (not implemented):
1. With real, officially non-billable TapTap test-host access, verify whether a supported per-instance/event correlation mechanism exists on Android, iOS and PC H5. The official create API mentions `multiton` with version requirements, but H5 callback isolation is **not established here**. Do not change the adapter to enable it on this evidence alone.
2. Test consecutive normal completion/normal cancellation, no-fill/error, timeout, host suspend/resume, scene transitions, and deliberately delayed duplicate callbacks across the next request. Each valid completed ad must map to its own opaque request/instance and durable game receipt; ambiguous cases must remain locked. Confirm all release hooks and save invariants. Never exercise paid/real ad inventory for QA.
3. Enable an optional repeat implementation only after those tests establish isolation on the specific supported host engines; keep strict mode default/fallback. Do not claim unlimited rewards until verified end-to-end.

后续只在明确官方非计费测试宿主上核实实例/请求关联机制、横竖屏与各平台；测试连续完成或取消、错误/无填充、超时、暂停恢复、场景切换、下一请求中的旧重复回调。每个有效广告必须对应自己的实例或关联 ID 及唯一持久收据；无法分辨则继续锁定。验证完成前不开发生产重复模式，不声称已实现无限提示。

## Test / 本地验收

Run `node test.mjs`. All tests are synthetic in-process host doubles; no network, browser login, production SDK or live advertisements. Real official host testing and platform policy/eligibility remain separate release gates. The source is original; only the official public API signatures are referenced.

```sh
node test.mjs
```

Official documentation / 官方来源（2026-12-28 核对）:
- [H5 engine adaptation](https://developer.taptap.cn/minigameapidoc/dev/engine/h5-adaptation/)
- [Advertising capability guide](https://developer.taptap.cn/minigameapidoc/dev/tutorial/open-capabilities/ad/ad/)
- [Rewarded video tutorial](https://developer.taptap.cn/minigameapidoc/dev/tutorial/open-capabilities/ad/rewarded-video-ad/)
- [Create reward API](https://developer.taptap.cn/minigameapidoc/dev/api/ad/tap.createRewardedVideoAd/)
- [Close callback](https://developer.taptap.cn/minigameapidoc/dev/api/ad/RewardedVideoAd.onClose/)
- [Show Promise](https://developer.taptap.cn/minigameapidoc/dev/api/ad/RewardedVideoAd.show/)
