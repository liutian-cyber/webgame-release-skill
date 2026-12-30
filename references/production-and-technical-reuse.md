# MVP production, engine selection and shared components | MVP研发与技术复用

Use after direction approval or reproduction of a specific existing failure. A complete small game beats a giant non-fun build. Prefer proven source plus narrowly scoped fixes.

## 1. Pick an engine from the game | 技术选择

|Game need 游戏需求|Candidate path 候选|Verify 先验证|
|---|---|---|
|Puzzle/card/turn-based|HTML/CSS/JS + SVG; canvas if needed; modular core|Input, visual layout, asset loads, save, independently testable rules.|
|Many moving sprites/physics|Canvas or established licensed browser engine|Collision, performance on mobile, package size.|
|Existing rich animation/engine|Preserve established engine unless measured blocker|Platform HTML5 export, memory, SDK, render sizes, notices and maintainability.|
|Open-source candidate|Audited exact version and license, targeted module reuse|Dependency maintenance, distribution rights and tool availability; no blind script execution.|
|Cloud/third-party AI|Verified legal authorized or free service|Actual connection, quality, cost/rights. Don't repeat proven base tests.|

Use smallest reliable architecture capable of visual target. No guaranteed 10× speed or 50% less code before measurable baseline, same functionality, comparable workload and report.

### Minimal 3D toolchain / 3D最小工具链

Preserve a working renderer such as [Three.js](https://github.com/mrdoob/three.js) (MIT). Use an original asset authoring tool such as [Blender](https://www.blender.org/) separately to inspect actual model bounds, origin, contact/material, and multiple camera angles before rendering in the game at target display size. A beautiful static model render is not game QA. Add a physics dependency such as [Rapier](https://github.com/dimforge/rapier) (Apache-2.0; current JS bindings in the main project) only to answer a reproduced contact/collision need; it is not a substitute for genre rules or a full simulation. Do not replace a functioning engine or adopt multiple overlapping renderers just because a tool list is popular. Use actual browser tests for final movement, touch, size and frame timing.

Inspect exact-version licenses and service conditions before any installation or redistribution. [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) documents a change from MIT through 2.3.4 to GPLv3-or-later from 2.4.0, as well as separate optional network/paid services. Independent local authoring avoids unneeded runtime or service dependencies. [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/blob/main/LICENSE) has geographic limits that also address outputs; do not assume a free model permits worldwide commercial distribution. An internal local model inspection established multi-angle visibility and contact observations only; no new AI model, paid cloud renderer or new physics engine was used. 中文：渲染、物理、建模、实际测试分开选最小所需工具；已有引擎先保留。自有模型本地多角度验接地、锚点、遮挡和材质，最终仍验实际游戏；精确版本与生成输出地域许可都必须核查。


### Split-license offline character authoring | 本地参数化人体与分层许可

For a human character whose current art route is blocked by a hosted generator's available export capacity, use a bounded, separate CPU-local authoring trial when the tool permits it. One checked route is [MPFB 2.0.18](https://static.makehumancommunity.org/mpfb/releases/release_2018.html), an extension for Blender 4.2+ available from the [official version history](https://extensions.blender.org/add-ons/mpfb/versions/). Verify the downloaded exact version, package identity, installed manifest and [version-specific split license](https://github.com/makehumancommunity/mpfb2/blob/v2.0.18/LICENSE.md) before use. This route is optional, not a dependency bundled by this toolkit. The extension program logic is GPL-3.0-or-later; its listed core graphical assets are CC0 1.0. The maintainers state that their graphical output does not incorporate the application logic, and make no claim on such output; see the [closed-source game FAQ](https://static.makehumancommunity.org/mpfb/faq/use_in_closed_source.html) and [asset license](https://github.com/makehumancommunity/mpfb2/blob/v2.0.18/LICENSE.ASSETS.md). This does not automatically dedicate your creative contributions to CC0 or establish ownership, trademark, likeness or other rights. Third-party/downloaded clothes, textures, hair, poses and other ingredients have separate actual licenses and attribution requirements. Do not copy extension code into a proprietary runtime, assume that GPL covers all images or that CC0 covers all program logic, or redistribute the extension with a different license. Any intended code redistribution needs its own license-compliance review; keep the tool installed locally and export graphical data only on this route.

Record the exact tool/package/license evidence, private editable authored master and component-level rights manifest (including any original geometry/material and third-party asset/credit). Separate graphical source, creative contributions, exported runtime bytes and code; do not treat a generated claim as legal clearance. For a fictional adult character, parameterize identity and body proportions, use independently authored non-infringing clothing/materials, choose an intended pose and contact geometry, export a staged original graphical file such as GLB and independently load it in the actual renderer. A static pose export is not a rigged or animated character. Unsupported host exports, service quotas or paid alternatives are not permission to bypass restrictions; local authoring is a distinct lawful production experiment. Apply the existing [high-to-low workflow](simulator-and-media-evidence.md#high-to-low-runtime-asset-production-and-actual-loader-evidence--高模转运行时资产) and its protected character-region addendum before expansion. No personal portrait, tool package, external model, project artwork, source or licensed third-party file is distributed in this guide.

中文：免费CPU本地参数化人体是不同的合法生产路线，不规避云服务额度。核官方MPFB 2.0.18、Blender最低4.2、包与清单、对应版本许可。工具程序GPLv3或以后，内置图形资产CC0；官方不主张纯图形输出的权利，不自动把自主创作或第三方都定为CC0、零风险。第三方衣饰/皮肤/头发/姿势独立核许可和署名；程序代码不随闭源游戏分发，另行作合规审查。保存独立私有原始工程与逐项权源，静态GLB并非动画。仅通用流程，不分发工具、实际素材、个人肖像或源工程。

## 2. Milestones | 研发计划

- M0 direction evidence/budget/stop gate.
- M1 internal core-loop prototype plus art brief / two observed comparable free public games; actual failure/success and next/retry. Placeholder assets acceptable only in internal development, not owner acceptance preview.
- M2 polished representative level: actual first win, touch, visual identity, rights, audio, save and language. Independent visual P0 review at actual 360/390/desktop and state-linked feedback; if poor, redesign. Do not request owner acceptance or build more levels before P0 clears.
- M3 only after visual **and durable** P0 PASS, expand proven loop with genuinely new goals/state/layout/scene/detail, measured difficulty and independent reviews. Test representative first/middle/last; disclose exact coverage.
- M4 freeze source, independent QA, platform-specific SDK builds, original assets and official media.
- M5 approved release, actual data/feedback, reversible fixes.

Every milestone records deliverables/pass/remaining budget/stop trigger and verified durable artifact manifest (see section 6). Never inflate content/tools to look busy.

## 3. Component boundaries and reuse | 共享组件

|Layer 分层|Responsibility 职责|
|---|---|
|Rules/core|Pure state transitions, genuine win/loss/scoring, deterministic seeds and invariants.|
|UI/input|Render actual state, dialogs, touch/keyboard, localization, zoom/focus, duplicate-action guards.|
|Content/assets|Manifest, coordinates/dimensions, metadata, rights ledger and notices.|
|Persistence|Versioned schema/migration, reload, safe fallback; don't overwrite known-good save after read failure.|
|Audio|Actual events, browser gestures, preferences, mute/visibility/pause, bounded effects.|
|Platform adapter|Official ready/storage/reward and pause lifecycle; standalone works without platform; no fake ads.|
|Release|Exact source/build hash, authorized scope, older public version and rollback, evidence and data ledger.|

Reuse proven components only where appropriate; one owner per changed artifact, coordinator merges, reviewer verifies same candidate. Narrow diffs, common source for platform editions, never rewrite all game logic for a UI polish or SDK bug. Document what is byte-identical, what changed, why and rollback. Do not copy private or proprietary assets across projects.

## 4. Practical failure patterns | 真实技术教训

- Mahjong: tile count/wall invariants, valid melds/replacement draws, genuine legal win and score. Two game modes and English-first language must retain shared state; verify model fixtures and button → real action → victory separately.
- Spot-the-difference: current round survives hint, zoom, reload; completed ad only grants a single hint, no stacking/fake award; optional sequential reward stops at no unresolved clues. Test difference region pixels, real hit targets and final modal.
- Tower defense: true kill/defense objective before victory, not timer alone; enemy and controls visible on phone, genuine resource/upgrade/action-to-feedback, pause.
- Actual platform preview once exposed cross-origin parent frame access failure despite local model. Keep one SDK initialization; safe authenticated dedicated messaging or single document. Authenticate source/origin/session, restrict commands/data and reject stale callbacks. Never disable browser security or fake results. Retest official platform.

### Essential media staging and bounded prefetch | 关键素材分阶段加载及限量预取

Use [the transactional scene-load gate](acceptance-checklist.md#transactional-scene-load-p0--弱网原子切关) for an asynchronously replaced playable view. Separate active state, pending request ID and staged decoded resources. Check identity at the final commit and change view plus accompanying state together; retain known-good content during failure or supersession. Test model races for coverage, then actual browser resource fault injection and visible progress. Bounded likely-next prefetch is optional after the current view is playable; avoid eagerly loading the whole library.

Primary learning sources: [PhotoSwipe](https://github.com/dimsemenov/PhotoSwipe) (MIT) for image lifecycle and surrounding content and [Quicklink](https://github.com/GoogleChromeLabs/quicklink) (Apache-2.0) for constrained speculative loading. Reference principles only: no imported dependencies or copied implementation. Independently verify a narrow original adaptation.

中文：活跃态、候选token和已解码素材分开；仅最新有效请求完整后统一提交，失败保留旧可玩态。首屏可操作后视条件限量加载下一关，不盲目整库预载。开源借鉴加载及预取思路，不复制代码、不强行引入依赖，以实测故障及同条件前后对照验收。

## 5. Evidence handoff | 研发交接

Capture baseline, exact input/output versions and hash, tests/commands/results, compatible features, failure causes, performance/sizing environment, unknowns and next action. If account/service unavailable, save useful artifact, report specific blocker and safe fallback. Do not transfer private code/credentials to third parties without authorization; no endless retries or unnecessary quota. Simulation success is not official certification or revenue.

## 6. P0 durable checkpoint | 持久化验收

Treat workspace scratch, downloads, local caches, temporary preview service, agent replies and remote browser sessions as **recreatable or temporary**, not backup. An online/reconnected computer can present the same path with no files. Every irreversible or expensive output gets a durable authorized copy before dependent work proceeds.

|Checkpoint immediately after / 生成后立即保存|Required exact durable artifacts / 保存内容|
|---|---|
|Original visual/audio generation|Original image master, layers/transparent asset or audio original, not only scaled export; source provenance/license, needed edit information and resulting hashes. Preserve expensive outputs individually or as a verified package as soon as generated; don't wait for every level.|
|Runnable milestone / source changes|A reproducible runnable source snapshot or versioned commit with necessary assets, dependency lock/config, build instructions, and tested entry point. Save prior release and rollback reference separately. A commit is durable only once the authorized remote revision/path is verified and required assets are included/recoverable.|
|Frozen candidate before independent QA or external upload|Exact release ZIP or immutable verified commit/artifact, SHA256, bytes, build identity, source match and version. Save the exact runtime material received by reviewer/publishing agent; no mislabeled latest or different platform edition.|
|Each real QA output|Original actual gameplay screenshot/continuous recording, test log/report and fixture/source SHA; save promptly while bytes still exist, before closing the browser/session or beginning more tests. Preserve genuine failure evidence too. No personal/account/payment screenshots in shared/public deliverables.|
|Release/approval status|Official permitted receipt or status evidence, actual candidate digest and prior rollback location. No secret/session data, credentials or unauthorized private content in artifacts.|

### Atomic replacement of shared assets | 共享素材原子替换

To conserve temporary disk without weakening durable checkpoints, an authorized immutable baseline and a new working candidate may share unchanged local regular files through read-only-by-policy hard links on the same filesystem. A hard link is **not** a backup or independent copy: linked names refer to the same inode. Build, codec and editor jobs must never truncate, open for write, overwrite in-place, chmod, or mutate shared files. No global hard-linking of unknown code/assets; verify exact intended paths, device/inode/link count and baseline SHA before work. To change one file, write a distinct new regular temporary file in the destination directory, verify all required decoded output bytes/metadata and its SHA, then atomically replace the candidate directory entry (`os.replace` on the same filesystem); do not reuse the existing inode. Verify the baseline is still the same immutable bytes/inode, candidate now has its own inode/new content and unrelated linked material remains untouched. A failure before final replace keeps the prior version intact; remove only your own temporary output according to authorization. Do not claim a local hard link is a durable independent readback; final frozen distributable and original irreplaceable source/evidence still require the approved checkpoint procedure below. Keep cache/masters/sidecars/working assets distinct; remove only individually verified reproducible public cache under the user's instructions, not irreplaceable art or QA.

中文：同盘只读共享硬链接仅省暂存，不是独立备份。改文件先独立临时新inode生成、证据校验后同盘原子替换候选文件名，禁止就地截断/覆盖/改chmod伤及共享inode；替换后基线SHA/inode不变，新件独立，其他共享件不受损。冻结包及原始作品/QA仍按持久化门授权保存与fresh readback。仅可按授权清理可重获公共缓存，不删原创。

### Save and independently verify the bytes / 保存与读回

1. Calculate source SHA-256 and byte count before leaving its location. Keep source and its real identity. For a multi-file project create a clean immutable ZIP or a manifest listing essential relative paths and each digest; do not rely on modification date, filename, Git commit alone, or a locally calculated checksum as persistence evidence.
2. Place the exact bytes in an **authorized** durable destination: the owner's private Library, or suitable remote Git versioned artifact/commit under the permitted repository and access scope. Do not upload unlicensed assets, secrets, customer data or private code/assets to a public repo. If work is on an existing synced Git project, use its approved remote revision and artifacts instead of needless duplicates. Follow the runtime's official Library or repository workflow and retain successful receipt/remote revision. No cost or new account enrollment without authorization.
3. Read the saved revision **back into a separate fresh folder** via the authorized official interface, verify actual bytes against original SHA-256, size and identity; for ZIP test CRC/manifest/root/required files. For remote source verify commit/path and retrieve the identified bytes, not just a successful push. Keep both original and readback digest, date/time and exact reference/revision. If bytes differ or cannot be read, record BLOCKED; do not claim backup.
4. Save a small recovery manifest, also to a durable authorized destination; verify its readback. Include:
   - project, candidate version/edition, original relative filename(s), type (master/runnable source/candidate/QA), source SHA-256, bytes;
   - Library ID/backing file ID/version or approved remote repository/commit/path/release asset; no signed URLs or secret tokens;
   - receipt success, readback SHA-256/bytes, result, checked date and reviewer; QA source version and evidence limits;
   - current stage, previous verified baseline, recovery instruction/link that authorized coordinator can use.
   If a manifest cannot be read back, record its own BLOCKED state in the prior durable ledger.
5. Share durable artifact identity and digest with the coordinating project record before handing off; verify receiving agent can recover the same version. Separate artifact identities for different platform SDKs. Do not base a downstream upload on a path-only handoff.
6. **Proceed only when every required artifact has verified durable bytes.** Failed/uncertain backup is P0: pause dependent work, preserve surviving inputs, recover last verified revision, and communicate exact blocker. After reconnection or reset, check durable manifest and existing bytes before testing or publishing. If a candidate no longer exists, it is not releaseable. Rebuild as a new version only from legitimate surviving source/assets and re-run impacted gates; never relabel rebuilt bytes as the lost hash, invent lost screenshot/QA, or treat another version as proof.

For the narrow case where an authorized existing deployed revision survives a lost local candidate, follow [recovered deployment to existing storefront](marketplace-release.md#recovered-deployment-to-existing-storefront-and-native-play--已部署版本恢复原条目更新与宿主验真); recover exact deployment commit, verify projected runtime content, then actual stored archive readback and host behavior. 中文：只在既有授权精确部署仍可恢复时执行此流程，不能用最新源码、临时副本或不同平台旧版冒充。

中文：临时目录、预览链接、下载缓存和口头进度都不是备份。原图/原音频、可运行源码、冻结候选及每份真实QA证据须**一生成/一产生立即持久保存**。计算原件SHA256、字节数；在授权私有Library或版本仓库保存，取得可恢复身份；从新目录读回同一版本比对哈希/字节/必要文件，保存并读回恢复清单。未成功/未读回/不一致/丢失即 P0 BLOCKED，禁止合并、继续制作依赖内容、独立QA交接或外部提交该候选。重连后先核对真文件，若仅剩旧版就标明旧SHA；重建需新版本和重新实测。禁止将秘密或私有素材写入公开仓库，不为备份新增费用。

## Classic-script same-realm startup and attribution / 经典脚本同域启动与归因

Trigger only when an embedded classic script may share a JavaScript realm with host/SDK code, runs more than once, or has concurrent/reentrant entry paths. Module scope or separate iframe/worker realm is a different execution model; check the actual platform contract and exact loader before selecting the fix.

1. **Establish attribution, not a plausible story.** Preserve the exact existing candidate/official stored archive and deployed build identity. Record actual host version, browser/runtime, classic vs module, same realm vs isolated, entry/evaluation ordering, same-attempt error type/message/stack/source URL and line (redact credentials), freeze network and page state evidence. Match the observed failing script's exact bytes and location to the package. Unknown production source/version remains HOLD/UNKNOWN even if a fictional host reproduces an identical error. No public write to test a theory.
2. **Smallest mechanism test.** In a separately authorized local fixture, run ordinary candidate alone; then a fictional host classic script declaring the conflicting lexical name in the very same realm; then evaluate the candidate twice; exercise both entry paths while initialization is pending and synchronous reentry from a dependency. Top-level let/const/class may cause a parse/evaluation-time redeclaration error; merely renaming one short variable or wrapping only later expressions does not remove other lexical collisions. Do not change SDK/host globals.
3. **Safe adaptation pattern.** Encapsulate an owned classic script in a function/IIFE (or supported module, after official integration review), including its declarations. Use a stable owned, product-scoped key and explicit build identity for a single attempt in that realm. Publish starting state and a shared completion promise synchronously before invoking any boot dependency, installing side effects/listeners, awaiting or scheduling work. Duplicate evaluation or secondary entry shares the attempt; an unknown/different owner/build is a conflict, not a takeover. Namespacing is not authentication or a cross-realm/process lock. Explicitly preserve errors, do not report ready before visible actionable state, and do not automatically replay partial initialization after failure: define a safe reviewed teardown/retry or new realm. Do not hide exceptions, fake callbacks or replace the official SDK; document listeners, timers, audio, globals and cleanup.
4. **Real acceptance remains separate.** Repeat exact frozen old/new in the authorized actual host and record source/line and build identity, including duplicate/concurrent entry if officially possible; prove one startup and one listener/loop/audio lifecycle with actual input→state consequence, pause/resume and save/reload, no unintended network/ad/telemetry. A synthetic Node VM is a real JavaScript realm but not a physical phone or actual platform SDK; a local browser fixture is not official host. A single run's elapsed time is not performance proof. Unknown official error attribution or missing visual/device checks remain HOLD; no release claims. If actual host cannot reproduce, record the limit and seek official logs/assistance instead of asserting source.

Runnable original fictional template: `node --test scripts/test_classic_startup.mjs` using [classic_startup_example.js](../scripts/classic_startup_example.js). Eight local cases cover ordinary startup, same-realm lexical collision, repeated evaluation, concurrent/reentrant starts, failed boot, owner collision, and an input consequence gated by readiness. The example has toy callbacks only; do not copy blindly into a game, and adapt cleanup, actual SDK and visible readiness separately. No actual host, source, player, gameplay or publication evidence is included.

中文：先把实际宿主错误源文件/行号/包哈希/同次启动时序绑起来；同名虚构host能复现只证明机制，生产来源不明仍HOLD。经典脚本声明全包闭包，独有产品键、同步先占一次尝试与共享promise，重复执行及并发/重入共用；不同版本/未知占键不能覆盖；启动失败不吞错、不自动重复副作用、不假报首屏。真宿主真实触控后果、暂停、音频生命周期及存档另测，不把单次耗时当性能。
