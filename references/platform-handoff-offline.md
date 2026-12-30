# One-platform, offline handoff | 单平台离线交接 v1.1.16

## Why this exists / 为什么做

Research into public multi-platform publisher approaches exposed an important difference: an archive prepared on disk, a browser submission page, a command exit code, a platform's accepted upload, review, and publicly playable release are not the same event. Automatically installing or launching vendor software, scanning all projects, pushing source code, sending credentials, or submitting all platforms can exceed the owner's intent. This original tool prepares exactly one explicitly chosen local H5 runtime at a time; the operator remains responsible for real platform verification and authorization.

本工具仅实现**原创的本地打包／证据报告／人工交接**，不实现13个平台的实际自动上传API。一个平台一次；不自动补装CLI、不自动登录、不开浏览器、不发请求、不跨平台一键执行、不提交/改账户/公开源码。打开后台、进程退出码0或7、创建草稿均不等于正式上线。

Research pointer: [ai-minigame-publisher](https://github.com/paipiange2/ai-minigame-publisher/tree/b2f913fa25388fd65caedbbd1d4c5501049c35fd), contributor project (MIT license at fixed commit). We studied its public platform list and workflow idea; **no upstream source, shell code, SDK, schema, documentation text or assets have been incorporated**. Registry fact labels/portal references are research leads, not certified current capabilities. Our Python standard-library implementation, format, evidence states and checks are independently authored. See [source note](platform-handoff-sources.md).

## Choose one platform | 选一个平台

Read the registry via `list`; each platform has a portal-reference link, unverified size ceiling and explicit review gate. Names and portals may change. Before a real external operation, visit current official documentation through authorized means, verify individual/company eligibility, product type, identity/region, SDK requirements, rights, charges, settlement, data exposure and destination, and obtain the owner's authorization for the exact artifact/action. Never perform paid hosting, credential generation, submission or publishing automatically. Do not assume a generic H5 ZIP works in a native editor.

- **Candidate:** TapTap Maker/Play, Bilibili Toy, 抖音小站, 小红书小工具, YouTube Playables. Local H5 artifact only; official requirements not yet proven. For Douyin Small Station, read the dated [mobile versus PC target evidence](marketplace-release.md#douyin-small-station-mobile-versus-pc-scope--抖音小站移动端与pc独立适配); the generic reported size is not the official split-package or PC limit.
- **Special project:** 抖音兴趣卡, Roblox Build. No generic H5 packing; plan only, confirm required native/card format.
- **Handoff-only:** 腾讯游点灵, 网易星匣, Google Playground, Unity Spark, Meta Horizon. Plan only. Confirm actual product availability and access; do not equate hosting/cloud demo with marketplace. Source/Git access requires separate owner authorization, and may not be safe to share.

```bash
python3 scripts/platform_handoff.py list
python3 scripts/platform_handoff.py plan --platform taptap-play
python3 scripts/platform_handoff.py pack --platform taptap-play --source ./exported-runtime --inventory ./reviewed-files.json --out ./local-handoff-taptap
```

No default platform, all/preset, run, setup, install, upload or open command exists. Do not run tools against a home directory or source repository.

## Runtime inventory and package | 明示运行时文件

Keep one clean exported-runtime directory with only the exact expected **built** files (root index.html). Inspect every file, license and visibility before hashing. Do not reuse a repository root, original game source workspace, developer configuration, secrets, private notes, unreleased artwork, private links, logs, database, source map or paid asset evidence as a release input. The inventory is deliberately separate, private and reviewed. Format:

```json
{"version":1,"files":[{"path":"index.html","sha256":"<replace with actual 64-character lowercase SHA-256>"}]}
```

Obtain SHA-256 using a local trusted tool and list every expected relative runtime path. This JSON snippet shows the format, not a valid release. Use [manifest schema](../resources/handoff-manifest-schema.json). Python 3.9+ with standard library is required. The helper refuses unlisted/changed/missing files, hidden/development/credential-like names, symlinks, unsupported file types, malformed/non-portable paths, root escape, duplicate names and existing output. It refuses detectable external runtime URLs and known unsupported embedding/navigation elements, static missing paths, potential credential patterns and a referenced unverified size ceiling. This conservative packer is **not** the correct way to add an authorized official remote SDK: build a separate platform-specific candidate and test real callbacks under official conditions; do not disable the gate to force packaging.

The tool creates new local `runtime.zip` and `handoff-report.json`; verifies root entry, file hashes and ZIP CRC/content; normalized timestamps support reproducibility. It does not contact any platform, open a URL, install anything, read account data, change config, upload, or publish. Output is a private artifact; report lists relative runtime paths and hashes, not credentials. Review it before sending to a recipient. Static analysis is heuristic: dynamic imports, network-generated URLs, obfuscated code, binary/document content, rights and actual runtime behavior require independent human and browser review. The generic tool is not designed for concurrent untrusted mutation of the source folder. It does not certify compliance, ad rewards, legal clearance, or income.

## Status evidence | 状态与证据

| State | Required proof |
|---|---|
| REFERENCE_ONLY / NEEDS_OFFICIAL_VERIFICATION | Research list or plan, no platform verification |
| LOCAL_PACKAGE_READY | Local CRC and reviewed hash manifest only |
| UPLOAD_RECEIVED | Actual official response or dashboard containing matching project/version, upload time, artifact/receipt; not process exit code |
| DRAFT | Actual official relevant draft record |
| IN_REVIEW | Actual official submission receipt/status; distinguishes upload from submit |
| QUALIFICATION | Specific platform test/eligibility stage, not public catalog |
| PUBLIC_PLAYABLE | Independent read-back of correct public version URL and real availability; review alone insufficient |
| BLOCKED / UNKNOWN | Explain reason, verified changes, safe next action; never repeat uncertain mutation |

The offline helper can only emit the first two categories (or BLOCKED). Later states are recorded manually after an authorized official check; never infer them from a browser launch, an app ID or a successful local script. Review, acceptance, revenue, players and paid ads require separate evidence. If official response is ambiguous, stop and verify before retrying. Do not generate artificial plays or production ad requests.

For a real release, use [marketplace-release](marketplace-release.md), [platform monetization](platform-monetization.md), [rights gate](asset-provenance-gate.md), [release checklist](acceptance-checklist.md) and independent actual browser QA.
