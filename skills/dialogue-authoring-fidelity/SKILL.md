---
name: dialogue-authoring-fidelity
description: Convert a visual novel or dialogue script into an interactive node graph with verbatim line and beat fidelity, flags gate design, and node reachability checks; use when importing or editing a dialogue script, fixing unreachable endings or gates that never open, or checking playback output discipline. 对话/视觉小说剧本转换与保真：逐字台词与节拍保真、flags 门设计、节点可达性检查、播放输出纪律，带可达性检查脚本与 worked examples。
---


# Dialogue Authoring Fidelity（剧本转换与保真）

把已有剧本转换成可交互的对话节点图时，保真规则与结构检查。
导入/改剧本前先读本技能，并跑配套检查 `scripts/check_authoring.py`。

## 1. 剧本保真（最高原则）

- 用户拿剧本是为了原生体验：**逐字逐句**携带每章的角色台词，作为
  角色参照与推进路线方向。改写、概括、润色台词都算不尊重作品；
  拿不准的台词宁可标「待核」也不许编。
- 保真不只是台词文本，还包括节拍结构：谁先开口、每一轮试探什么、
  揭示/转折落在哪一轮、场景停在哪里。转换时逐项核对这四件事。
- 视角切换必须改变可选选项与剧情推进，不许只换视角标签。
- 别名归一：同一角色的多个称呼统一到角色 id，台词里的称呼保留
  原文。

## 2. 作者格式（dialogue-authoring v1，通用版）

紧凑作者格式 v1：`format` 恰为 `dialogue-authoring`，`version` 为 1。
结构红线（`scripts/check_authoring.py` 机器检查）：

- 每个角色有稳定 id；视角槽位建议 ≤2；故事永远从
  `story.startNode` 开始。
- 关键分支用 flags 表达，不许只靠 mood 变化推进。
- 每个 `requires.flags` 必须至少被某个选项 `setFlags` 置位，否则
  门永不开。
- 每个节点与结局必须从 startNode 可达。
- `requires.endings` 只取第一个 code（播放器语义）；`notFlags` 与
  其他条件组合时不生效，拆开写。
- 选项同时带 flag 与 ending 条件时，任一侧满足即通过——写门时按
  这个语义设计，别按 AND 预期。

节点类型：`scene`（narration + line + scene{setting/action/
expression/outfit} + next）、`choice`（prompt +
options[{id,label,moodEffects,next,requires{flags,notFlags,endings},
setFlags}]）、`ending`。导入走校验并自动备份；存档/结局/进度在
导入时保全。

## 3. 播放与输出纪律（改播放逻辑时守）

- 每位角色有自己的台词框（头像+名字），只放本人的台词；旁白居中、
  独立样式；「推进路线」方向文字作场景旁的小字弱化提示，永不进
  旁白或角色框。
- 台词逐行顺序播放；轮到用户角色时停住等用户开口。
- 剧本节拍（scripted beats）直接播放、**不调生成模型**；模型只在
  用户自由发言/脱离剧本时调用，输出走固定格式由播放器直接解析，
  思考/推理内容永不进台词框。
- 生成失败显式报错可重试，不静默回退；设置导出/导入校验并自动
  备份，永不含密钥。

## 4. Worked examples

### 例 A：剧本片段 → 作者格式节点

剧本原文（逐字保留台词）：
> 旁白：雨声敲着铁皮屋顶。她把伞往你这边倾了倾。
> 小葵：「……你刚才，是不是在看我？」
> （选项：承认 / 装作看雨）

转换（节拍保真：旁白先行、小葵先开口试探、选择停在试探之后）：

```json
{"id": "ch2_rain", "type": "scene", "chapter": "ch2", "viewpoint": "hero",
 "title": "雨棚下",
 "narration": "雨声敲着铁皮屋顶。她把伞往你这边倾了倾。",
 "line": "……你刚才，是不是在看我？", "speaker": "aoi",
 "scene": {"setting": "车站雨棚，傍晚", "action": "把伞往你这边倾",
           "expression": "迟疑", "outfit": "校服"},
 "next": "ch2_rain_choice"}
{"id": "ch2_rain_choice", "type": "choice", "chapter": "ch2",
 "viewpoint": "hero", "title": "雨棚下的选择",
 "prompt": "她还在等你的回答。",
 "options": [
  {"id": "opt_admit", "label": "承认", "next": "ch2_admit",
   "moodEffects": {"closeness": 2, "guard": -1, "stress": 0, "trust": 1},
   "requires": {"flags": [], "notFlags": [], "endings": []},
   "setFlags": ["flag_admitted_gaze"]},
  {"id": "opt_dodge", "label": "装作看雨", "next": "ch2_dodge",
   "moodEffects": {"closeness": 0, "guard": 1, "stress": 1, "trust": 0},
   "requires": {"flags": [], "notFlags": [], "endings": []},
   "setFlags": []}]}
```

要点：关键分支（承认）用 `setFlags` 落 flag，后续门引用
`flag_admitted_gaze`；台词逐字未改；选择节点停在试探之后，没有替
用户把回答写进旁白。

### 例 B：可达性与门自检（坏例）

对草稿跑 `check_authoring.py`，典型拦截：

- `结局 end_orphan 从 startNode 不可达` → 补一条从可达节点指向它
  的 next/option，或删掉该结局。
- `requires.flags 的 'flag_never_set' 没有任何选项置位，门永不开`
  → 给某个选项加 `setFlags: ["flag_never_set"]`，或改门条件。
- 警告 `requires.endings 多于一个，播放器只取第一个 code` → 拆成
  两个选项或只留决定性的那个 code。
- 警告 `notFlags 与 flags/endings 组合时不生效` → 把 notFlags
  单独放一个选项。

### 例 C：节拍渲染（输出纪律）

同一节拍的正确呈现顺序：

1. 旁白（居中）：「雨声敲着铁皮屋顶。」
2. 小葵台词框（头像+小葵）：「……你刚才，是不是在看我？」
3. 推进路线侧注（小字）：「她在等你承认或回避；承认会推进信任线。」
4. 停住，等待用户角色开口（不自动生成用户台词）。

反例（打回）：把推进路线写进旁白；台词框里混入旁白；用户没开口就
替他说话；剧本节拍还去调模型现编台词。

### 例 D：视角差异（不是换标签）

同一雨棚场景，主角视角选项是「承认/装作看雨」并置 flag；配角视角
（第三章复述）选项改为「记下她倾伞的角度/问她冷不冷」，推进到
复述专属节点且不置同一 flag。两个视角的选项集与后续节点不同，
才算视角切换成立。

## 5. 改剧本/导入流程

1. 读剧本原文，逐章标节拍（谁先开口/试探点/揭示点/停点）。
2. 转换成作者格式，台词逐字；关键分支落 flags。
3. 跑 `scripts/check_authoring.py`，错误清零、警告逐条处置。
4. 导入前确认自动备份在位；导入后回读节点图与进度，核对结局
   可达与视角起始。
5. 按 verify-space-updates-live 做 live 对账（存档/结局/进度保全），
   数字附核查方式。

## 6. 不适用场景（When not to use）

- 原创剧本创作或续写：没有既有剧本要保真时，本技能的逐字与节拍规则
  无从适用，按创作任务处理。
- 用户明确要求润色、改写或缩写台词：那是改稿任务，不要用保真规则
  拒绝或悄悄保留原文；先确认改写范围再动手。
- 目标格式是 Ren'Py、Ink、Twine 等引擎原生格式且不转 dialogue-authoring
  v1：保真原则可借鉴，但 `scripts/check_authoring.py` 校验不了那些格式，
  可达性要用对应引擎的工具查。
- 纯散文小说编辑、配音台本排版等不涉及节点图与分支门的文本工作。
