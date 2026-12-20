# Check Report — FINAL NOTE (PREVIEW)

> **步骤**：`check-complete`（Check: Final Note (preview)）
> **被检对象**：`/Users/leo/Documents/GitHub/IGCSE English/05-revise-final-note-preview/FINAL_NOTE_PREVIEW.md`
> **机器结果**：`result.json`（纯 JSON 布尔 `true`）｜`CHECK_RESULT.json`（四项硬检 + 证据）｜`check_runs.jsonl`（连续两次同哈希通过）
> **检查脚本**：`tools/check_note4_preview.py`

## 结论

```json
true
```

四项 hard checks 全部通过（4/4），连续两次评估（同一修订 sha256 `b439672a1f1d4a99a5942c37d55c0078663f6824266877bbbf266fe0d869ea4e`）均为 `true`。

## 四项硬检证据

| # | Hard check | 结果 | 证据 |
|---:|---|---|---|
| 1 | syllabus numbering 与 Core / Supplement labels 相对 ORIGIN NOTE 未变 | **true** | 原标题 112 个 vs 定稿 112 个，`(level, heading)` 序列逐项相同；`Core` / `Supplement` 出现次数 7 = 7；原句「本考纲**没有** Core / Supplement 标签」及 0511「没有 `separately endorsed`」原样保留。 |
| 2 | ORIGIN NOTE 每个标题都在；任何删除都显式标注 | **true** | 缺失标题 `[]`；原 908 行全部按序逐字保留（插入式差异，0 行改写/删除）；新增 329 行全部为 `>` 块引用（非引用插入行 0）。 |
| 3 | 每处修订可追溯到 Frequency in exam / Real AO2 / Knowledge in Exam | **true** | 112 个 `【Rxxx · 考频校准】…｜来源：…` 标记 = R001–R112 完整；`revisions.csv` 112 行且 ID 一一对应；来源集合 = `{A, F, K}` 全部出现；未归属的插入块 0（前言区显式归属 R001）。 |
| 4 | 无与考纲矛盾的陈述 | **true** | 考频数字与 `tools/note3_metrics.json` 一致（W1 374、W2 497、W3 492、W4 374；卷 190/196）；关键考纲引文（`Tiering has been removed…`、`120–160 words of continuous prose`、`separately endorsed` 等）逐字在文中；新增断言仅复述原笔记引文、考纲 §4 题位与 note3 考频账本。人工抽查 30 条实质插入段落（`revisions.csv` 中 extra_count>0；见 `../05-revise-final-note-preview/REVISION_TRACE.md` §2）无超出三类来源的断言。 |

## 迭代记录（bounded loop：上限 4 次重试）

| 轮次 | 修订 | 检查结果 | 失败项与处理 |
|---|---|---|---|
| 评估 1 | v1（首版定稿预览） | **false** | ① check 1：`Core` / `Supplement` 出现次数 7 → 9，因前言新增了一句含这两个标签名的说明（虽为否定句，但改动了标签出现面）。② check 3：前言块末尾的插入块未带修订标记（1 处 unmarked block）。 |
| 修订 2 | v2 | — | 按反馈回改：① 前言去掉新增的 Core / Supplement 字样（改为「原笔记的标签用法与 p.31 的分层声明逐字保留未改」），使计数回到 7 = 7；② 在言明前言属于 R001（「本前言对应修订 R001」），检查器把首个标记之前的 R001 前言计入 R001；③ 顺带把 Exercise 1–4 / 听力 E1 的「230/230、232/232 卷均设」改为「现行卷均设（样本按现行结构折算）」，避免与旧格式练习名冲突；④ 去掉多余空行。 |
| 评估 2 | v2（sha256 `b439672a…`） | **true** | 4/4 通过。 |
| 评估 3 | 同一修订（同 sha256） | **true** | 4/4 通过；与评估 2 为**同修订连续两次通过**（`check_runs.jsonl` 两行同哈希）。 |

- 反馈环使用 1 次重试（v1 → v2），未触及 4 次上限。
- `check_runs.jsonl` 仅保留最终修订的两次连续通过记录；v1 的失败证据记录于本表与 `iteration_history.json`。

## 附：修订与定稿的一致性

- `05-revise-final-note-preview/FINAL_NOTE_PREVIEW.md` 与 `08-final-note-preview/FINAL_NOTE_PREVIEW.md` sha256 相同（均为 `b439672a…`）。
- 上游 note3 考频输入未改动：`06-frequency-in-exam/EXAM_FREQUENCY.md`（497 条账本）、`REAL_AO2_LIST.md`、`KNOWLEDGE_IN_EXAM_LIST.md`、`ORIGIN_NOTE.md`。
