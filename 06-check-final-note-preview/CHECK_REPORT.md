# Check Report — FINAL NOTE (PREVIEW)

> **步骤**：`check-complete`（Check: Final Note (preview)）
> **被检对象**：`/Users/leo/Documents/GitHub/IGCSE English/05-revise-final-note-preview/FINAL_NOTE_PREVIEW.md`
> **机器结果**：`result.json`（纯 JSON 布尔 `true`）｜`CHECK_RESULT.json`（四项硬检 + 证据）｜`evidence_map.csv`（112 条修订 → 引用 token → 解析结果）｜`check_runs.jsonl`（同一确定性脚本的两次重跑记录）
> **检查脚本**：`tools/check_note4_preview.py`（2026-12-20 审计加固版）

## 结论

```json
true
```

四项 hard checks 全部通过（4/4），对象 sha256 `0f05c76129e462f1a880ab4a6af93a30f404f7ab671e27706a8733f0b5b01928`。
**说明**：`check_runs.jsonl` 中的两次 `true` 是**同一确定性脚本对同一输入的两次重跑**（`run_kind: deterministic script re-run`），用于确认结果可复现，不构成独立第二审阅者的稳定性评审。

## 四项硬检证据

| # | Hard check | 结果 | 证据 |
|---:|---|---|---|
| 1 | syllabus numbering 与 Core / Supplement labels 相对 ORIGIN NOTE 未变 | **true** | 原标题 112 个 vs 定稿 112 个，`(level, heading)` 序列逐项相同；`Core` / `Supplement` 出现次数 7 = 7；原句「本考纲**没有** Core / Supplement 标签」及 0511「没有 `separately endorsed`」原样保留。 |
| 2 | ORIGIN NOTE 每个标题都在；任何删除都显式标注 | **true** | `difflib.SequenceMatcher(autojunk=False)`：**112 insert / 0 replace / 0 delete**；原 908 行逐字保留；新增 329 行全部为 `>` 块引用（非引用插入行 0）。 |
| 3 | 每处修订可追溯到 F / A / K | **true** | 112 个标记 = R001–R112；`revisions.csv` 112 行 ID 一一对应；来源集合 `{A,F,K}`；未归属插入块 0（前言显式归属 R001）。新增 `evidence_map.csv`：30 条实质块的引用 token（场次 + 卷号）**29 个全部在账本或档案中存在**（unresolved 0），其余 11 条实质块及 82 条定位块为汇总数字/结构说明（标 `aggregate-metric` / `structural/syllabus`）。 |
| 4 | 无与考纲矛盾 / 无算术错误的陈述 | **true** | 考频数字与 `tools/note3_metrics.json` 一致（W1 374、W2 497、W3 492、W4 374；卷 190/196）；**所有 `a/b = p%` 已脚本复算**：196/196=100%、24/40=60%、**374/497=75.3%**、696/1160=60%，全部通过；合计恒等式 497=374+118+5、492=374+118 成立；旧错误 `84.8%` **已不存在**；口语断言带「档案 57/58 场有材料」限定；覆盖率带「非 230 份全档」限定。关键考纲引文（`Tiering has been removed…`、`120–160 words…`、`separately endorsed`）逐字在文中。 |

## 迭代记录（bounded loop：上限 4 次重试）

| 轮次 | 修订 | 检查结果 | 失败项与处理 |
|---|---|---|---|
| 评估 1 | v1（首版定稿预览） | **false** | ① check 1：`Core` / `Supplement` 出现次数 7 → 9，前言新增了含这两个标签名的说明；② check 3：前言块末尾插入块未带修订标记。 |
| 修订 2 | v2 | — | 去掉前言新增的 Core / Supplement 字样（计数回到 7 = 7）；前言显式归属 R001；收紧旧格式措辞、去多余空行。 |
| 评估 2 | v2（sha256 `b439672a…`） | **true** | 原检查器 4/4 通过。 |
| 评估 3 | v2（同 sha256，脚本重跑） | **true** | 原检查器 4/4 通过（确定性重跑，非独立评审）。 |
| **审计修订** | **v3（2026-12-20 按 AUDIT_REPORT 整改）** | 待检 → **true** | 见下。 |

### 审计整改（v3，sha256 `0f05c761…`）

依据 `AUDIT_REPORT.md` 对交付物与检查器的整改：

1. **数字**：`374/497 = 84.8%` → **75.3%**（R040/R041/R044 及 trace、csv、08 交付副本全链同步）。
2. **口语口径**：全部改为「考纲 58/58 场必考；档案核对 57/58 场有口试材料（2003-june 缺）」。
3. **覆盖率限定**：所有「100%」限定为被点名样本（196 点名卷 / 190 含完整写作题卷），并写明非 230 份全档。
4. **样本核对**：`06 §1.1` 新增 230 = 184 对齐 + 37 未点名 + 3 提取失败 + 6 旧命名；补列 2003-nov `0510/01`；说明 2008–2009 旧命名记法。
5. **variant**：账本 CSV 与附录增加 `variant` 列，2007-june/2007-nov `0510/01` 的 variant A/B 不再同键。
6. **主题编号**：`§3-R/W/L/S n` 更名为 `§3-Read/Write/Listen/Speak-n`，不再与 AO 代码撞名。
7. **跨主题口径**：L3 只计 informal email（111 条），L4 拆分「现行四体裁 181/185」与「旧格式 82/79」，并给现行 vs 全历史对照表。
8. **检查器加固**：check 2 改 difflib opcode（仅 insert）；check 3 增 `evidence_map.csv`；check 4 复算比例与合计、断言 `84.8%` 不存在、口语/覆盖率限定存在；check_runs 标注为确定性重跑。
9. 修订后重跑：**4/4 true**（旧检查器本会漏掉 84.8% 错误，新检查器会使其失败）。

- 反馈环使用 1 次重试（v1 → v2），未触上限；v3 为审计驱动的修订，不计入原反馈环重试次数。
- `check_runs.jsonl` 仅保留 v3 的两次确定性重跑记录；v1/v2 记录见上表与 `iteration_history.json`。

## 附：修订与定稿的一致性

- `05-revise-final-note-preview/FINAL_NOTE_PREVIEW.md` 与 `08-final-note-preview/FINAL_NOTE_PREVIEW.md` sha256 相同（`0f05c76129e462f1a880ab4a6af93a30f404f7ab671e27706a8733f0b5b01928`）。
- 上游 note3 输入：`06-frequency-in-exam/EXAM_FREQUENCY.md` + `exam_frequency_citations.csv`（已加 variant 列并重建；497 条总数不变）、`REAL_AO2_LIST.md`、`KNOWLEDGE_IN_EXAM_LIST.md`、`ORIGIN_NOTE.md`（原文未改）。
