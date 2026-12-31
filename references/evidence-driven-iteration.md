# Evidence-driven iteration / 证据驱动的解决闭环

We use original, narrowly scoped game-development practices informed by [Lauren Tan's MIT-licensed pstack v0.15.51](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack). This guide does not include upstream code or Skill text, install providers, automatically merge, override permissions, use paid services, or give a tool external access.

## Repeat the right loop
1. State the actual player experience and commercial comparator in observable terms. Distinguish the product target from an implementation shortcut.
2. Reproduce the real defect in the intended version, input mode and environment. If the test method fails, fix the observation path; never synthesize a successful observation.
3. Identify the first incorrect decision/state or missing prerequisite. Record at least one alternative with a falsifiable expected result. If a route fails, use a distinct resource, method or environment where authorized; do not keep retrying identical failure.
4. Assign independent comparison, technical experiments, and review only to actually available capabilities. Each helper returns real input, result, evidence and limits. Reviewers can veto; the coordinator chooses a bounded experiment using actual results.
5. Make the smallest reversible test that can disprove the hypothesis, run it before a fix when practical, then verify the exact same test after the fix. Run actual ordinary-input UI tests and protect prior artifacts. Review output independently. A structural test does not replace actual play.
6. Record a single decision line with time, problem, hypothesis, test, actual observation, artifact identity, verdict, and next action. Unknown means not observed, not zero or passed. Different hypotheses and evidence scopes get separate rows. Not every failed test is a product defect.
7. If a mistake recurs, add an executable gate or explicit invariant, not only prose. Freeze a new verified version and rerun all existing hard gates. Neither screenshots, diagnostics nor technical partials are acceptance links.

## Applied patterns from internal experiments
- Real car detailing: a photo with a painted dirt layer can respond to swipes yet fail a requested true-3D simulator. Use a persistent per-surface state on a real geometric mesh, check actual raycast hit and visibility, correct-tool effect and resource consequence. A controlled miss and an occluded/wrong-tool attempt must not clean the hidden surface. Move the camera away and return; verify the same local cleaned area remains. If UV islands overlap or mirror unrelated surfaces, separate the cleaning state from the original material UVs. Preserve the original PBR material. A geometric test or cleaned patch is not a complete game; verify a real full service loop with independent review.
- Civilian flight game: an automatically advancing aircraft can make the first task unclear. A first-use state should have a visible goal and a controllable, actual initial state. Show the next action based on the real simulation state (not a scripted timer); use actual action, movement, consequence and outcome evidence. A protective pause must not be silently disabled in order to record success. Correct HUD cues separately from actual full takeoff/route/landing, real-device performance and commercial visual fidelity.

## P0
The specified peer game's visual and gameplay quality are both minimum standards. Fail either, fail the candidate. Copyright/rights, actual first-use, simulation truth, true benchmark and genuine operation remain independent vetoes. No level expansion, public submission or unsolicited acceptance link while HOLD. The owner may request an explicitly labeled progress view; this is never approval.

For a failing behavior, lock the exact baseline build and environment, expected/observed facts, primary evidence, and the decision affected. A candidate cause stays a hypothesis until a discriminating observation excludes competing explanations; record discarded alternatives and why. Scope the change, preserve rollback, rerun the original failing user-visible operation plus a relevant negative/regression case on the corrected frozen build. Compare actual outcome/readback, not a return code, timestamp, self-report, generated report, or stale version. Use UNKNOWN/HOLD for missing real evidence and record one concrete next independent action; never retry a state-changing external operation with unknown outcome. For performance define the threshold before measurement, document environment, sample window/count/variation and visibly missing frames, and do not claim an improvement inside noise. Use the private blank [decision table](../resources/iteration-decision-template.tsv); it does not itself pass anything.

The queue and lease helpers now reject terminal/ready records with an unresolved prior operation or lease, and direct claim/finish paths cannot bypass the same invariant. Synthetic adversarial cases verify the contradiction and are not actual provider reconciliation.

## pstack interoperability / 土豆姐方法的完整衔接

Upstream: Lauren Tan (@poteto), pstack v0.15.51, [fixed source and full Skill index](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills), [MIT license](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/LICENSE). Copyright (c) 2026 Lauren Tan. This package contains our original game-specific adaptation, not the upstream implementation or a claim of authorship of pstack. Upstream is independently available for free; purchasing our Pro does not buy exclusive rights to it.

### Seven core methods adapted to games
| Upstream Skill identifier | Our operational equivalent (not copied instructions) | Evidence that it happened |
|---|---|---|
| in-your-own-words | Convert the owner's reference into observable player goals, art benchmarks and acceptance criteria | Benchmark record before coding |
| principle-experience-first | Reject an unclear opening, poor UI or unconvincing motion before adding levels | Independent first-use review and same-device comparison |
| principle-fix-root-causes | Trace a bad player outcome through actual input and state transition; change the responsible decision | Reproduced defect and discriminating experiment |
| principle-prove-it-works | Test frozen build through ordinary controls; inspect actual resulting state and screen | Version-specific evidence plus negative control |
| principle-outcome-oriented-execution | Choose the next small experiment by the final player outcome; don't substitute progress reports for results | Milestone verdict and next independent action |
| principle-encode-lessons-in-structure | Translate repeated delivery faults into checkable invariants and tests | Failing counterexample and repaired gate |
| tdd | When feasible, reproduce defect in a small behavior test, fix, then rerun full regressions | Actual RED → GREEN outputs |

### Reference the remaining upstream capabilities rather than pretending to port Cursor
Use the full pinned Skill index above for architecture, boundary discipline, statecharts, benchmarks, swarm coordination, parallelism, automation, review and documentation. Select only capabilities needed by the actual task. Use existing native approval, tool and access boundaries. Upstream commands, agents, automatic hooks, runtime integrations and provider-specific permissions are **not** installed by this product and are not required to use it. Review the relevant upstream file and license separately before a new integration; do not execute downloaded code just because it appears in a Skill. For a future redistribution of upstream material, include its full original copyright and MIT permission notice and separately audit dependencies/assets. Never represent the upstream material as our original code.

For maintainers: compare the pstack subtree against the pinned revision periodically. A changed manifest alone does not demonstrate a useful technique. Inspect the change and licensing, select a game-specific use case, verify both positive and negative cases independently, and update the attribution and frozen version only after the change works. Never silently pull new dependencies into a released archive. The owner’s monitoring schedule is separate from this distributed Skill.
