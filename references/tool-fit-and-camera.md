# Pick the smallest useful tool / 选工具先证明它解决了什么

**Trigger:** before installing a game library, changing the renderer or replacing camera/input code. The result is a decision about **one capability**, not permission to publish. / 读到工具清单，先说清玩家卡在哪里。一次只验证一个能力，不整套照搬。

## 1. Compare before adopting / 先对照，再决定

1. **A / 当前版** — freeze the playable build, save, camera, device, resolution and input sequence. Define one player-visible failure and the threshold before the trial. Include a fast phone and the smallest supported screen where possible. Record unknowns as unknown, never as zero. / 固定同一场景、存档、机位与手势；写清要解决的现象、通过线和不能退步的地方。
2. **B / 直接接入** — verify the upstream maintainer, release, integrity, engine range and license. Check code, shaders, dependencies, models, fonts, sample assets, data and audio separately. Check distribution and attribution for each target. Unclear rights or paid-only access without approval: stop that route. Use an isolated copy. No foreign game code, art or example levels. / 锁定上游、版本和许可，样例素材另查；只在副本实验。不能因为仓库公开就商用。
3. **C / 只取有效部分** — compare the same capability with the existing camera, input and art rules preserved. Also try the smallest in-engine alternative before making a library permanent. Measure compressed build delta, loading, frame-time tails during motion, readability, accidental inputs and release compatibility on the same device. / 保留原有取景、操作和美术约束，只借解决问题的部分；再和引擎自带方案比。记录包体、冷启动、移动时最差卡顿、误触及宿主兼容性。
4. **Decision / 结论** — keep, adapt, reject or hold with one concrete reason and a rollback build. A dependency must beat the current path on the named goal without violating a hard gate. No evidence is a hold. If a simpler native path ties, prefer it. A mock or model-only result can nominate a test, not prove phone performance. / 采用、局部借用、拒绝、待证四选一。缺证据不并入；效果相同优先少一个依赖。填写 [tool-fit.tsv](../resources/tool-fit.tsv)，每行一个方案。

## 2. Start from the symptom / 按症状找工具

| Player symptom / 现象 | Narrow trial / 先试 | Stop condition / 退回 |
|---|---|---|
| Lost during camera changes / 切镜后认不出刚才的泥点 | [camera-controls](https://github.com/yomotsu/camera-controls) on [Three.js](https://github.com/mrdoob/three.js): borrow angular damping, keep subject fitting. / 借转角缓动，保留主体取景。 | Mid-turn clipping, hidden targets, accidental actions, or a slower first controllable frame. / 途中切车、遮挡、误喷或恢复慢。 |
| Ground turns soft only in motion / 飞行中地表变糊 | Compare actual render size and GPU budget before trying [postprocessing](https://github.com/pmndrs/postprocessing). Toggle only one effect. / 先查动态降分辨率；锁定同一高度、天气和航速再比较单一效果。 | Bloom is not restored detail. Reject if it hides runway marks or UI. / 光晕不能补细节，遮跑道或仪表就撤。 |
| Touch feels wrong / 摇杆漂移 | Compare [nipplejs](https://github.com/yoannmoinet/nipplejs) with the current controls: neutral drift, dead zone, release, pointercancel, two-thumb throttle + stick. / 对照松手回中、死区、取消及双指并用。 | Any stuck input or a lost second touch. / 卡杆或吞掉第二指。 |
| Flat spray or vehicle motion / 水花或碰撞失真 | [WebGL Fluid Simulation](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation) is a visual study, not a 3D cleaning mask. Trial [Rapier](https://github.com/dimforge/rapier) for a measured rigid-body problem, not flight aerodynamics. / 水效不计分，刚体不等于民航气动。 | Particles cleaning hidden surfaces, false progress or a new physics cost without a visible win. / 特效代替真实命中或只增负担。 |

[LYGIA license](https://github.com/patriciogonzalezvivo/lygia#license): check the exact version and the commercial terms that apply to the user. Do not put it in a commercial build by default. Links are research leads; no third-party library, model or runtime is bundled. / 商用条件按具体版本另核，未获适用许可不打包。没有自动安装，也不代替权利审查。

## 3. Check the journey, not just the endpoints / 别只看切镜前后

Use every ordered pair of distinct viewpoints: **N × (N − 1)** per viewport. Sample the actual transition, including intermediate frames. A valid front and rear screenshot can still hide a broken turn between them. / 四机位不是四次测试，而是十二条有方向的路径；逐条检查中间帧。横竖屏分别算，遗漏一条就标缺测。

- For a full-object shot, project the current subject geometry, including moving pieces, into the active viewport. Use the smallest signed clearance to all four safe edges. Negative means clipped; zero means no reserve. A point behind the camera, a missing sample or an invalid coordinate fails the measurement. Test UI occlusion separately. Close-ups use explicit must-show landmarks rather than the entire model. / 投影车身和活动部件，取四边最小有符号余量。负值出画，零值贴边；无效投影、漏帧不算通过。按钮遮挡另查，特写只检查约定的关键部位。
- Keep the camera's turn and framing separate. Advance the shortest angular route; recompute distance, lift and lateral fit for the current angle. Use actual elapsed time. A new target starts from the current pose; cancel the old endpoint. Respect prefers-reduced-motion. / 角度走短弧，每帧重算距离、抬高与横移；连续点击从当前姿态接管，减弱动态模式可立即切换。
- During a camera-only move, cancel stale gestures. Do not spray, consume water, change the score or erase the protected drawing. Reproject hints only once the view is stable. Check actual finger targets again after rotation and background/resume. / 切镜本身不喷水、不耗水、不加分、不损坏后窗画。停稳后按实际可点位置重算提示，转屏、切后台和手势中断后复查。

**Measured example, not a benchmark / 实测例，不是通用指标。** With an existing car model, Three.js r180 and camera-controls 3.1.2, we tested four views on 360×540, 390×622 and 844×390 canvases. At a simulated 60 Hz, direct pose interpolation clipped the car on **20/36** paths. Taking the angle progress but recalculating the original framing left **0/36** sampled paths clipped, with 10.24 CSS px minimum clearance in the slower run. Time to within one degree was at most 433 ms in that run. / 同一婚车模型，三种画布，直接过渡有 20 条路径切车。仅借角度进度并保留取景，慢档采样出画为零。此为离线模型投影，不含界面遮挡、真人观感、真机帧率或游戏交付结论。不要照抄参数。

## 4. Packaging can undo the win / 打包后再测

- **Y8:** align the build ID and the unmodified capture source. For portrait gameplay, test the real high-density capture in both 16:9 and center 4:3, not just the export header. Verify ordered capture timestamps against decoded frames, frame gaps, player visibility and the platform's generated previews. Reject paused, stretched, padded, spliced or wrong-build footage. / 先看主角有没有被裁掉，再验真实时序与平台转码。视频可播不等于已送审。[Media](https://docs.y8.com/studio/media/)
- **TapTap H5:** inspect the exact ZIP with the installed official CLI. A web ZIP with index.html at root may need a single enclosing directory; byte-compare the inner files and test the new entrypoint. Distinguish local preflight, upload, parsing, version, self-test and release. A zero file_size may mean unknown. Check the previous artifact and version list before writing again. / 网页包不通投；检查目录、方向、文件一致性和实际入口。先查旧记录，避免重复建版。[CLI](https://developer.taptap.cn/v3/cli/command-reference/)

Discovery credit / 线索致谢：[路遥, game tool survey](https://x.com/JamesDa55049936/status/2138417351460864376). Selection method, measurements and worksheets are independent work; the linked tools are not endorsements. / 选型方法、测试记录与表格为独立整理，未复制原帖、代码或配图。
