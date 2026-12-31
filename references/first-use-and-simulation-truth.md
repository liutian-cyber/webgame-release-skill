# P0: first-use, commercial reference and simulation truth / 首局、商业对标、模拟真实性硬门

This addendum is mandatory alongside the seven existing owner-delivery gates. It applies before even a private acceptance link, expansion or external submission. Every critical check is non-compensating.

- A non-maker, first-time independent reviewer enters the actual frozen candidate fresh without external explanation, prepared answers, restored state, auto-completion or injection. Record four observable moments: goal and first action understood from actual UI within 10 seconds; ordinary input creates a visible consequence; next meaningful action understood. Built-in visual/audio guidance is legitimate. Record an uninterrupted ordinary-input trace, not a scripted success.
- A real owner's rejection of gameplay comprehension, art or simulation fidelity is a veto, even when all automated tests pass. Reconcile the actual feedback history with the exact candidate revision/hash before delivery. Same artifact cannot clear rejection through renaming, explanations, AI votes or acceptance of unrelated dimensions. Freeze a revised candidate after the latest rejection, link every rejection to corrections and fresh independent tests. Unknown history is HOLD.
- Actually play the legitimately accessible designated competitor through a real outcome. Preserve observed release/build/date evidence; an external video is supporting research, not hands-on completion. Compare actual entry, gameplay, camera, material, HUD, action feedback and result against frozen candidate with matching context. A single critical failure is HOLD.
- Required true 3D simulation means real spatial geometry, real 3D camera, and causal simulation operations; photos, static backgrounds, 2.5D masking, decorative HUDs, effects or click-through routes cannot stand in for a real world. A truthful hybrid real-3D world may use appropriately scoped photo assets; a genuine 2D game is not penalized for being 2D. Identify the required genre and target before building.
- Do not expand or submit a weak prototype. If a reviewer cannot understand the game or rejects its commercial fidelity, repair interaction and visual production first. Never make the owner repeatedly perform routine debugging. Keep failed candidates privately for evidence and rollback.
- The supplemental checker verifies declarations only. It cannot authenticate feedback, evidence bytes, rights, identity, human learning or actual playing. Review actual artifacts, feedback and evidence separately; no score overrides the existing hard gates.

**中文执行原则：** 与用户指定的真实商业游戏同等品质为最低门槛。先真实试玩对标，再在同一设备尺度核对材质、真实空间、镜头、界面、输入反馈和结算。首次进入10秒内明白目标与第一步，实际操作后知道结果及下一步。玩家说看不懂、用户否决画质/模拟体验，即判失败，不得用功能测试或自动通关抵消。真实3D模拟不得拿照片擦拭、假路线、静态背景、2.5D演示等代替真实模拟。未达到标准：不扩关、不发布、不交验收，优先重做美术与产品逻辑。只有修正的不同版本、真实新证据和独立复验才能重新进入审核。

Use the empty `resources/first-use-veto-record-template.json` with your private evidence, not synthetic values. Run:

```sh
python scripts/check_first_use_veto_gate.py PRIVATE_NEW_RECORD.json --owner-record PRIVATE_EXISTING_RECORD.json
```

`RECORD_CONSISTENT_ONLY` is not release approval. The earlier gate, verification of actual evidence bytes and independent human/AI-labeled ordinary-input reviews are still required. The unchanged commercial target must be confirmed by the actual owner requirement, not re-labelled to make a candidate pass.
