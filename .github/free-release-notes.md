# First independent decision / 首次独立判断

Separate first explicit joint choice, revealing help (including no submission), actual closure and error recovery on the same frozen cases. Compare fixed-choice and clue-following policies without dropping unfinished cases; ordinary exploration and non-revealing replay do not count as commits. Atomic full-choice traces only; actual withdrawals and independently committed slots need a separate model. The bilingual guide and zero-dependency offline checker include 13 synthetic positive and negative tests. Run `node --test scripts/test_first_decision.mjs`.

The checker compares declared traces only: no authentication of source events, actual game outcomes, human comprehension, learning gains, device performance or release.

新增双语流程、零依赖检查器与13个合成测试：同题同口径分开首次明确联合提交、泄题帮助（含未提交）、最终结案和错后恢复，保留未结案；擦过或普通重听不算提交。仅支持完整原子提交，撤销或分槽需要独立模型。脚本不能证明真人学习效果、真机或发布。不含真实游戏资料。
