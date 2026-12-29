# Simulator authenticity and native media gate | 模拟品类与真实媒体验收

This guide records reusable, anonymized lessons observed on 2026-12-29. It is a verification workflow, not proof that any prototype, platform draft, or official ad integration is complete.

## 1. Named benchmark and authentic activity | 指定参照与真实活动

Apply rights and originality P0 first, then the [named comparator gate](benchmark-visual-acceptance.md). When the owner designates the actual gameplay/UI of a particular comparator as the minimum, do not substitute a same-name icon, attractive isolated illustration or an unrelated game. Confirm identity from legitimate sources, record what was actually observed, and compare matched scenes at actual target display sizes. No lower baseline without the owner's agreement. Unknown comparator or any rejected essential surface remains HOLD; improve observed defects independently without calling it a pass.

For a simulator, a thematic level-based game or animation is not itself simulation. Before expansion, map the complete intended activity (player decision → input → state consequence → visible feedback → next decision → terminal outcome → reason to repeat). Verify controls, error recovery, failure/timeout and repeat in the actual build. Test equivalent cold-start active, passive and incorrect-input paths; if advertised player-controlled activity completes automatically with no meaningful player input, reject the authenticity claim, except where an explicitly designed idle/assist mode is honestly identified. Do not require incessant tapping; waiting with a real decision and consequence can be intentional.

For example, a fictional civilian aviation game can abstract ground steering, departure, cruising/heading, guided approach, touchdown and rollout into accessible player-controlled game states; a fixed automatic climb and unconditional waypoint-triggered landing do not prove a piloting loop. Do not claim real-world training or copy reference assets, airline branding or distinctive routes. Record actual player inputs and state transitions rather than relying on configured action labels or fixture-loaded end states. Validate a complete genuine loop before scaling. Local automation verifies exercised behavior, not uncoached human understanding or enjoyment.

Actual composed graphics must meet the original art brief: proportion, correct camera framing, natural materials/light/contact grounding, readable distance layers and silhouettes, motion, mobile HUD, safe-area, buttons and decisive action feedback. A high-quality standalone asset can be illegible against its background. Software-rendered frame pacing, screen/device interaction latency and video-container FPS are separate measurements. For a rejected candidate freeze the baseline, correct the product brief and implement the smallest coherent new loop; compare actual rendered frames and independently re-test before requesting owner acceptance. A prettier static shot is not corrective proof.

## 2. First-review native media | 首审真实媒体门

Check each current platform's actual fields and official rules. [Y8 Media Guidelines](https://docs.y8.com/studio/media/) (checked 2026-12-29) require at least one image in each of five slots:
- Standard actual screenshot 760 × 570, max 2 MB; widescreen actual screenshot 1280 × 720, max 5 MB.
- Landscape promo 1920 × 1080, max 5 MB; portrait promo 1080 × 1920, max 5 MB; card promo 760 × 570, max 2 MB. JPG/PNG; exact dimensions.
- One continuous genuine gameplay video, 16:9, at least 1280 × 720, at least 15 seconds, MP4/MOV, max 50 MB. Previews use up to the first 20 seconds; start with actual gameplay, not menus. An optional 960 × 720 4:3 clip is not a substitute.

For portrait gameplay, crop the real active area natively and if necessary downsample while preserving proportions; never stretch, pad, interpolate, upscale inadequate capture to fake source resolution, montage screenshots, or use promo art as gameplay. No published alternate external-video/portrait-only route was established at this evidence date; check the live portal, not a workaround. Retain original uncropped evidence privately and exact candidate hash. Use natural input; disclose automation and capture device. Do not modify timing, gameplay state, safety pause or ad behavior to manufacture footage.

Actual bitmap dimensions, CSS viewport, device pixel ratio, render cadence, capture cadence and encoded video FPS are independent. Inspect decoded original width/height and per-frame timestamps; an encoder target or a high-DPR still does not make a low-resolution screencast native. Inspect the continuous video for active input, movement, uninterrupted play, no pause overlay, actual time, readable scene and no empty borders. A technically valid MP4 is insufficient if the content misrepresents play. High-resolution sequential screenshots can overload rendering: preserve a failed recording as HOLD, use a genuine lower-overhead native method, never remove frame-gap or background safety. A native Canvas stream is a candidate only when its existing actual backing-buffer resolution and included gameplay layers meet the requirement without modifying the game; otherwise reject it. [Canvas captureStream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/captureStream), [Chrome display capture](https://developer.chrome.com/docs/extensions/how-to/web-platform/screen-capture) (capture requires appropriate user consent). Never disable browser sandbox or bypass permissions to record.

Observed example (anonymous): all five image slots were accepted as Draft, based on two genuine gameplay frames and three original promo crops. A high-resolution recording triggered the game's protective pause, while a separate smooth recording returned only CSS-resolution frames. Both videos were HOLD, no review submission was claimed. An isolated native-display recording attempt failed to start; it did not establish a usable capture method. The correct next action is an independently proven native recorder or authorized official support, not repeated unbounded attempts, false media or duplicate drafts. [Y8 portal](https://developer.y8.com/) identifies its feedback/support routes; [requirements](https://docs.y8.com/studio/game-requirements/) lists technical support.

## 3. Ads and release evidence | 广告与发行状态证据

Local mocked SDK readiness/pause/reward completion/cancel/no-fill/idempotence can pass without any billing, but does not prove official host integration. For a GameMonetize activation or verification step requiring an advertisement, use only the provider's explicitly designated nonbillable test mode. If none has been confirmed, mark OFFICIAL TEST BLOCKED/NOT TESTED and request official technical assistance with authorization. Do not click a production creative, repeatedly load/request paid ads, generate play traffic or falsely declare activation. [Official SDK](https://gamemonetize.com/sdk). Give exact version, actual author-preview result and missing gate; retain the existing record. A working author preview is progress, not release or revenue.

Storefront Published (with public playable read-back), discoverability/indexing, distribution Qualification, review and income are separate facts. The same candidate can be public on itch.io and only in Playgama Qualification. The latter must not be described as its formal catalog approval or attributed as natural acquisition or paid revenue. Read actual status, timestamp, candidate version and observed distribution layer per platform separately. [itch.io HTML5](https://itch.io/docs/creators/html5), [Playgama submission](https://wiki.playgama.com/playgama/submitting-a-game). 

## 4. Blank private QA record | 私有验收字段（空模板）

Keep actual source, media, signatures, private identifiers and exact receipts in an authorized private record; public toolkit contains only this schema.

| Field | Private value |
|---|---|
| Candidate digest/version, evidence receipt/date | |
| Comparator identity, actual observed states, unobserved states, reviewer scores | |
| Active/passive/incorrect path, actual inputs and consequential transitions | |
| Natural full loop, failure/retry/save/next, visual gate, limitations | |
| Actual CSS viewport/DPR, native bitmap dimensions (uncropped & cropped) | |
| Render-frame sample/pacing, recording timestamps/cadence, encoded dimensions/FPS/duration | |
| Media type, source identity, crop/downsample, absence of pause/padding/distortion | |
| Official platform/source/date, slot-by-slot acceptance and video processing | |
| Mock/OFFICIAL TEST/NATURAL LIVE status, exact permitted test evidence | |
| Draft/review/qualification/published/indexed, public build read-back | |
| PASS/FAIL/BLOCKED/NOT TESTED (per gate), corrective action & next check | |

中文执行：版权后先核指定竞品真实实机身份/阶段/实际尺寸，定为最低参照，不用同名或图标冒充。模拟品类真实操作必须导致游戏状态与反馈变化；主动、被动、错误输入三条路径验证，计划内等待合理，但宣传手动驾驶/策略却全自动通关须否决。真实合成画面、动作、比例、手机HUD独立验收，完整一局、失败恢复未测不扩关。Y8首次送审五图+真实连续16:9≥1280×720、≥15秒、MP4/MOV≤50MB；原始像素等比裁剪降采样，禁止低清放大、拉伸、填边、拼帧或关掉安全暂停。CSS、DPR、原始位图、游戏帧节奏、录制输出帧率分别记录。官方仅允许明确非计费测试的广告验证；未证实则暂停该环节，走正式支持，不刷生产广告。itch.io正式公开可玩与Playgama资格可玩、目录审批、真实收益不可混称；图片草稿非已提审。公开工具包仅通用文档、空字段与虚构样例，不含真实游戏源和私密资料。
