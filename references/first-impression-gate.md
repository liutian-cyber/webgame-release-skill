# First-impression evidence gate | 首次印象验收门

Apply to a new game and to any revision of its cover, store description, screenshots, menu, or start buttons. Treat them as one player journey: shelf → product page → actual menu → meaningful play. A button that works but looks like an unrelated web form or template can still fail. Rights, originality, and honest representation remain prior P0 requirements.

## 1. Observe the shelf and the real interface | 观察真实竞品

- On the intended platform, choose at least two close genre peers from its current official most-played/category list. If the category order is not a documented rank, label it a category listing; if using another store, label the dated verified rating/download evidence, not an invented chart position.
- For each peer, inspect the actual thumbnail/crop, first two lines of the store description, authentic screenshots, and the playable menu or a verified recording/screenshot of that menu. Marketing concept art is not menu evidence. Record the page URL, capture date, source type, observed viewport/crop, and unavailable surfaces as NOT TESTED.
- Record a concrete observation for each surface (focus and scale; promise and specificity; gameplay state shown; CTA geometry, label, material, contrast, location, relationship to secondary controls). Give a reason related to the player's task. Do not copy protected artwork, icon shapes, typography treatment, trade dress, text, names, screens, code or music. References are evidence, not a resource pack.
- Use current platform specifications, including mobile and embed requirements. E.g. [CrazyGames quality](https://docs.crazygames.com/requirements/quality/), [CrazyGames gameplay](https://docs.crazygames.com/requirements/gameplay/), [GamePix submission](https://partners.gamepix.com/guidelines/submission). Recheck dated volatile requirements. Do not imply the whole game is successful because its peers are popular.

中文：先选同平台、相近玩法的真实热榜/分类竞品，记录官方热度证据、时间、链接；分类不等于排名。分别实看封面小图、介绍前两行、真实游戏截图、实际开始界面（未见标未测），写出有证据的可迁移原则，禁止直接借用图、字、独特造型和素材。

## 2. Design the four surfaces together | 四项共同设计

| Surface | Test at actual size |
|---|---|
| Cover 封面 | At 160px card scale and target crop, one original focal object and specific genre are recognizable. Distinct title, readable contrast, no clipped subject, no invented rewards or features. Avoid an identical composition across different games. |
| Copy 简介 | First sentence says what the player actually does and why the next moment is satisfying. State a real differentiator, not adjectives or unsupported popularity. Match the current build and store limits, localize naturally (English default and Simplified Chinese where requested). |
| Screenshots 截图 | At least two distinct current gameplay states, not just the menu or a polished concept: an understandable core action and its visible payoff/progression. Match actual screen aspect, crisp at listing size. Capture real interaction; label concept art separately. |
| Welcome/UI 欢迎页 | The artwork and menu belong to the same game world. One unambiguous primary action; subordinate choices/settings visually smaller, or equally prominent legitimate modes when choosing a mode is essential. Use a themed material/silhouette and readable font rather than default form controls or copy-pasted gold/gradient pills. Make labels short and action-specific; show normal, pressed, selected and disabled/loading truthfully where applicable. No invisible or decorative-only click targets. |

The CTA must be visible without scrolling on supported smallest views, not cover the action-bearing art, visually distinct from decorative labels, and easy to touch (aim 48×48 CSS px; document any necessary exception). Preserve platform safe-area constraints, accessibility focus, contrast, keyboard/touch, language and save behavior. Launch quickly; reasonable optional modes should not force extra setup. Respect factual game state and existing effective interaction, not merely the screenshot.

中文：封面一眼识别具体玩法与视觉焦点；介绍开头说明做什么、爽点、真实差异；至少两张实机图分别显示核心动作和真实进度/反馈；欢迎界面主次明确、材质与世界观统一、主操作无需滚动、触控清晰。不是颜色替换，不是复制成功游戏的整体外观。

## 3. Independent evidence and decision | 独立验收

Freeze candidate and compare before/after at the same actual size. A reviewer other than the maker should open the shelf crop and welcome screenshot without the design brief, then identify (a) genre/action and why they would click; (b) what changes or reward the screenshot promises; (c) which control begins play and what it starts. Record specific observations, ambiguity, and a PASS/FAIL/BLOCKED/NOT TESTED for each surface. Give a concrete visual reason for quality, not merely a score, checklist tick, or working click. This is a review heuristic, not evidence of conversion or real player preference.

Then run actual 360×640 and 390×844 touch on English and Chinese, plus the relevant embed sizes; observe entry and at least one meaningful gameplay action and consequence. Test normal/pressed/selected/disabled/return when applicable, entry without clipping or accidental tap, and save/reload. Record source of screenshot (actual renderer vs marketing art), candidate version, browser/viewport, limitations and original asset provenance. Reject a 'PASS' based on source inspection or cropped/zoomed screenshots alone. An owner or player visual rejection reopens the design P0 even if functional tests pass; do not submit successive cosmetic variants without returning to relevant peer evidence and changing the actual composition. No forced research games' paid ads or false traffic.

If any required surface fails or is not tested, keep it internal, fix it, and recheck the whole first impression chain before owner delivery, expansion or public release. Do not claim improvement in CTR/retention/revenue before real measurements after publishing. Save separate private evidence; public skill artifacts include only general tools, instructions, blank templates, and explicit fictional examples. Never ship a project's actual source/art/audio/save data, private links or account identifiers in the public skill.

中文：独立评审不先看设计解释，先识别游戏、目标、爽点和开局入口，记录实际缺陷与状态；比较同尺寸前后实图、双语手机真实触控及目标嵌入尺寸，进入游戏并真实行动。功能通过不能抵消审美不通过；收到明确视觉否决应回到竞品证据及产品构图，不连续换皮。待全部链路验收后再交付，不虚报转化或留存。

**Observed lesson | 已观察经验：** a real internal portfolio had functioning mobile bilingual launch controls, but the owner rejected the menu buttons as visually unconvincing. The defect was wider than a color or border: the cover, promise, screenshot and entry should be designed and compared together. Functional browser checks stayed valid for their scope but did not establish aesthetic acceptance. This method addresses that observed failure; it does not establish that a subsequent revision is commercially successful.
