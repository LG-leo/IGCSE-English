# FLOW RUN — DSF-IG/AP Note 4 · 定稿预览

- **Flow ID**：`flow-ea3eb092-8608-4729-83b5-1122e2e0f63c`（version 1，language zh）
- **执行日期**：2026-12-20
- **工作区**：`/Users/leo/Documents/GitHub/IGCSE English`
- **结果**：**通过** —— Check 返回 JSON `true`（4/4 硬检），Complete? 走 `true` 分支交付 FINAL NOTE (PREVIEW)。
- **版本**：v3（2026-12-20 审计整改后重生成、重检查；见 `AUDIT_REPORT.md` / `AUDIT_FIX_RECORD.md`）。
- **闭环**：revise → check → gate；反馈环上限 4 次，实际重试 1 次（v1 false → v2 true）；v3 为审计整改后复检，4/4 true（sha256 `0f05c76129e462f1a880ab4a6af93a30f404f7ab671e27706a8733f0b5b01928`）。`check_runs.jsonl` 两次 true 是**同一确定性脚本重跑**，不是独立第二评审。

## 1. 状态总表

| # | 节点 | 类型 | 状态 | 产出 / 结果 |
|---:|---|---|---|---|
| 1 | `in-origin` Origin Note | input | done | `01-origin-note/STEP.md`；源 `ORIGIN_NOTE.md`（908 行 / 112 标题） |
| 2 | `in-freq` Frequency in exam | input | done | `02-frequency-in-exam/STEP.md`；源 `06-frequency-in-exam/EXAM_FREQUENCY.md`（497 条 / 196 卷） |
| 3 | `in-real-ao2` Real AO2 | input | done | `03-real-ao2/STEP.md`；源 `REAL_AO2_LIST.md` |
| 4 | `in-exam-knowledge` Knowledge in Exam | input | done | `04-knowledge-in-exam/STEP.md`；源 `KNOWLEDGE_IN_EXAM_LIST.md` |
| 5 | `revise-note` Revise: Final Note (preview) | agent | done（v3） | `05-revise-final-note-preview/FINAL_NOTE_PREVIEW.md`、`REVISION_TRACE.md`、`revisions.csv` |
| 6 | `check-complete` Check: Final Note (preview) | agent | done | `result.json` = `true`；`CHECK_RESULT.json`；`CHECK_REPORT.md`；`evidence_map.csv`；`iteration_history.json` |
| 7 | `gate-complete` Complete? | condition | done → true | `07-complete/STEP.md` |
| 8 | `out-final` Final Note (preview) | output | done | `08-final-note-preview/FINAL_NOTE_PREVIEW.md` + `REVISION_TRACE.md` + `revisions.csv` |

## 2. 定稿预览做了什么

- **基准**：在 `ORIGIN_NOTE.md` 原文上做**插入式**考频修订——原 908 行、112 个标题、编号与标签**逐字保留、零删除**。
- **修订层**：每个标题下插入 `【Rxxx · 考频校准】优先级｜来源：F/A/K`（R001–R112，共 112 处），其中 30 个高影响条目另加「真题实际措辞 / 考例」段落；前言置顶考频顺序表。
- **考频置顶**：
  - AO2：**W2 497 > W3 492 > W1 374 = W4 374**（**被点名样本内**覆盖率 100%：196 点名卷 / 190 含完整写作题卷；非 230 份全档）；
  - 写作体裁现行 2024–2026（34 条/17 卷）：email 17、article 6、report 4、review 4、essay 3；全样本 article 132、summary 118、email 111、letter 75、report 26、review 20、short paragraph 5、essay 3、其余历史 7；
  - 阅读：R1=R2=R3 920（30/60）> **R4 460（仅 E2/E4，15/60，18 主题最低 50%）**；听力：L1–L3 1160（40/40）> **L4 696（仅 E2/E4/E5，24/40，60%）**（均为现行结构等效值，非逐卷实测）；
  - 口语：考纲 58/58 场必考（档案 57/58 场有口试材料，2003-june 缺），0510 separately endorsed、0511 计 25%；
  - 跨主题链：summary（§3-Read-4→§3-Write-3+§3-Write-4，118 条）→ short paragraph（5）→ informal email → 正式扩展写作（263 条/190 卷）。
- **标注「不考 / 已退出」**：§1/§2 说明性内容、§4 口试考务流程、§5 全部行政条目等 = 非考核（X 共 33 处，另有「说明·非考核」3 处）；旧格式体裁 letter/speech/account/nomination/short article 与 summary/short paragraph 标为历史（现行 2024–2026 不考）；口语计分但不计入 0510 总评。

## 3. 四次评估 / 迭代

| 评估 | 修订 | 结果 | 说明 |
|---|---|---|---|
| 1 | v1 | **false** | check 1：前言新增了含 `Core / Supplement` 字样的说明，标签出现次数 7→9；check 3：前言末尾插入块未归属修订标记。 |
| 2 | v2 | **true** | 去掉新增标签字样（计数回到 7=7）、前言明示对应 R001、收紧历史格式措辞并去多余空行。 |
| 3 | v2（同 sha256） | **true** | 4/4 通过；与评估 2 为同一脚本的连续两次确定性重跑。 |
| 4 | v3（审计整改，sha256 `0f05c761…`） | **true** | 修 84.8%→75.3%、口语口径、覆盖率限定、主题编号更名；检查器加固后 4/4。 |

（`06-check-final-note-preview/check_runs.jsonl` 保留 v3 的两次确定性重跑；`iteration_history.json` 记录 v1 失败项、回改点、审计整改点与上限使用 1/4。）

## 4. 交付物（绝对路径）

1. `/Users/leo/Documents/GitHub/IGCSE English/08-final-note-preview/FINAL_NOTE_PREVIEW.md`
2. `/Users/leo/Documents/GitHub/IGCSE English/08-final-note-preview/REVISION_TRACE.md`
3. `/Users/leo/Documents/GitHub/IGCSE English/08-final-note-preview/revisions.csv`
4. 工作稿：`05-revise-final-note-preview/`（同上三件）；检查：`06-check-final-note-preview/{result.json, CHECK_RESULT.json, CHECK_REPORT.md, iteration_history.json, check_runs.jsonl}`
5. 脚本：`tools/build_note4_final_preview.py`、`tools/check_note4_preview.py`

## 5. 口径与局限

- 本环境无 `flow_*` 工具，未调用 `flow_evaluate` / `flow_rsi`；以 `STEP.md` + 本文件记录节点状态与门槛证据，检查器按节点 prompt 的四项硬检执行。
- 修订全部为**插入式**（不改写原文）；因此「按考频重排」通过前言「考频置顶顺序」+ 每标题优先级标记实现，章节编号与顺序不动。
- 考频数字沿用 Note 3 账本口径与已知缺口（2017–2019 summary 未逐条列，W2/W3 为已记录下界；覆盖率仅相对被点名样本 196/190 份，档案共 230 份，其中 46 份未与账本卷号对齐）；阅读/听力主题次数为现行结构等效值。
- 「outright FINAL NOTE」需在首轮 learning feedback 之后另产，不在本流程范围内。

## 6. 检查器说明（v3 加固）

- check 2 改为 `difflib.SequenceMatcher` opcode 断言（112 insert / 0 replace / 0 delete）；check 3 生成 `evidence_map.csv`；check 4 复算全部 `a/b = p%` 与合计恒等式，并断言 `84.8%` 不存在、口语与覆盖率限定存在。
- 不确定性披露：check 仍为确定性规则脚本，未引入独立审阅者；「稳定性」仅为同输入两次重跑一致。
