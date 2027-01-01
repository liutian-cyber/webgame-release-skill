# Continuous drag checks / 连续拖动验收
A trail can break even when the final pointer position is correct. The bilingual guide and offline checker cover delayed pointer events, coalesced samples, real turns in a path, cancellations and resource debits. Run the 12 synthetic checks with `node --test scripts/test_spatial_gesture_trace.mjs`.

Scope: single-pointer distance-only traces with fixed integer cost and no refill. The checker does not authenticate observations, test the device or prove geometry, performance or gameplay quality.

新增双语指南和离线检查器，用 12 个合成用例核对延迟移动、合并事件、转角、取消和重复扣减。仅适用于单指、按距离触发、固定整数扣减且不补充资源的记录。检查通过不等于真机、命中、画质或玩法验收。没有用户轨迹或游戏素材。
