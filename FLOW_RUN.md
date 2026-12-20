# FLOW RUN — DSF-IG/AP Note 3 · 考纲 AO2 与考频

- **Flow ID**：`flow-354068f4-c87a-4e5a-a2da-cf896995f084`（version 1，language zh）
- **执行日期**：2026-12-20
- **工作区**：`/Users/leo/Documents/GitHub/IGCSE English`
- **执行方式**：按 `execution order` 顺序完成全部 11 个节点；`flow_progress / flow_evaluate / flow_rsi` 工具在本会话不可用，故以各目录 `STEP.md` 记录状态与门槛证据，本文件作总表。

## 1. 状态总表（逐节点）

| # | 节点 | 类型 | 状态 | 产出 / 结果 | 门槛 |
|---:|---|---|---|---|---|
| 1 | `in-syllabus` 考纲 Syllabus | input | done | `637160-2024-2026-syllabus.pdf`（+0511）、`ORIGIN_NOTE.md`、`syllabus_whole.md` | 通过 |
| 2 | `in-real-ao2` Real AO2 | input | done | `REAL_AO2_LIST.md`（441 条，2002–2026） | 通过 |
| 3 | `in-exam-knowledge` Knowledge in Exam | input | done | `KNOWLEDGE_IN_EXAM_LIST.md`（含 2020–2023 概括写作 56 条） | 通过 |
| 4 | `read-ao2` AO2 (read from syllabus) | agent | done | `04-ao2-read-from-syllabus/AO2_SYLLABUS.md` | 通过：W1–W4 逐字引 p.9，编号与 §3 依附齐全，4/4 覆盖 |
| 5 | `ao2-fixed` AO2 fixed by real paper | agent | done | `05-ao2-fixed-by-real-paper/AO2_FIXED_BY_REAL_PAPER.md` | 通过：C1–C7 均带真题引用；未考核 = 无；未列要求 7 条 |
| 6 | `freq-exam` Frequency in exam | agent | done | `06-frequency-in-exam/EXAM_FREQUENCY.md`、`exam_frequency_citations.csv`（1,737 行）、脚本 `tools/build_note3_frequency.py` | 通过：样本/规则写明；W2 497、W3 492、W1 374、W4 374 |
| 7 | `freq-topic` Frequency of topic in exam | agent | done | `07-frequency-of-topic-in-exam/TOPIC_FREQUENCY.md` | 通过：18 主题全排名，段内次数 + 归一化占比，逐项证据 |
| 8 | `cross-topic` Cross topic | agent | done | `08-cross-topic/CROSS_TOPIC_MAP.md` | 通过：主图 L1–L4 均带题例与双主题，按 W2 497→W3 492 排序 |
| 9 | `out-freq-exam` Frequency in exam table | output | done | `09-frequency-in-exam-table/frequency_in_exam_table.md` + `.csv` | 通过 |
| 10 | `out-freq-topic` Topic frequency table | output | done | `10-topic-frequency-table/topic_frequency_table.md` + `.csv` | 通过 |
| 11 | `out-cross-topic` Cross-topic map | output | done | `11-cross-topic-map/cross_topic_map.md` | 通过 |

## 2. 核心结论（速览）

- **AO2 全集**：W1 `communicate information, ideas and opinions`；W2 `organise ideas into coherent text using a range of linking devices`；W3 `use a range of appropriate grammatical structures and vocabulary`；W4 `use appropriate register and style for the given purpose and audience`（p.9）。
- **真实试卷修正**：四条全被考核（无未考核 AO2）；真题额外要求 **summary**（读后概括，118 条 / 120 卷，跨 R3+W2+W3）与 **short paragraph**（5 条），并把 W4 固定拆为 informal email（E5/Q16）与 formal article/report/review/essay（E6/Q17–Q18）两个槽位。
- **AO2 考频**（任务条数，被点名的 196 份读写卷 / 190 份含完整写作题卷）：**W2 497 > W3 492 > W1 374 = W4 374**；在**被点名样本内**覆盖率均 100%（非档案 230 份全档普查，见 06 §1.1）。
- **主题考频**：18 个 §3 主题中，归一化占比最低的是阅读 **§3-Read-3（隐含意义 R4，460/920 = 50%，仅 E2/E4）** 与听力 **§3-Listen-4（696/1160 = 60%，仅 E2/E4/E5）**；写作段最高是 **§3-Write-3 组织衔接（497/497）**。
- **跨主题主图**：summary（§3-Read-4 → §3-Write-3 + §3-Write-4）→ short paragraph（§3-Read-4 → §3-Write-3）→ informal email（§3-Write-5 + §3-Write-1 + §3-Write-3 + §3-Write-4）→ formal 扩展写作（§3-Write-5 + §3-Write-1 + §3-Write-3 + §3-Write-4 + §3-Write-2）。

## 3. 交付物清单（绝对路径）

1. `/Users/leo/Documents/GitHub/IGCSE English/04-ao2-read-from-syllabus/AO2_SYLLABUS.md`
2. `/Users/leo/Documents/GitHub/IGCSE English/05-ao2-fixed-by-real-paper/AO2_FIXED_BY_REAL_PAPER.md`
3. `/Users/leo/Documents/GitHub/IGCSE English/06-frequency-in-exam/EXAM_FREQUENCY.md`（+ `exam_frequency_citations.csv`）
4. `/Users/leo/Documents/GitHub/IGCSE English/07-frequency-of-topic-in-exam/TOPIC_FREQUENCY.md`
5. `/Users/leo/Documents/GitHub/IGCSE English/08-cross-topic/CROSS_TOPIC_MAP.md`
6. `/Users/leo/Documents/GitHub/IGCSE English/09-frequency-in-exam-table/frequency_in_exam_table.md`（+ `.csv`）
7. `/Users/leo/Documents/GitHub/IGCSE English/10-topic-frequency-table/topic_frequency_table.md`（+ `.csv`）
8. `/Users/leo/Documents/GitHub/IGCSE English/11-cross-topic-map/cross_topic_map.md`

## 4. 口径与局限（须随交付一并读）

- 计数单位是**两表已记录的任务条目**，不是对 478 份 PDF 的重新 OCR；样本 = 0510 档案 58 场，196 个读写卷号被点名（档案实有 230 份；230 = 184 对齐 + 37 未逐条点名 + 3 提取失败 + 6 旧命名，见 06 §1.1）。
- 已知缺口：2003-june 两份卷与 2003-nov `0510/01` 提取失败、2016-june `0510/12` 缺卷；2008-june/nov、2009-june 为旧命名（账本记 11/12/21/22，档案 `qp_1…5`）；**2017–2019 各场的 summary 未被两表逐条列入**（约 42 卷）；，故 W2/W3 计数为已记录下界（118 条 summary 中 62 条来自 REAL_AO2、56 条来自 Knowledge 2020–2023）。
- 阅读/听力主题的「出现次数」按现行卷练习 AO 标注 × 卷数折算，是等效值，不随旧格式逐卷精确复算；口语按每场一次计。
- 0511 与 0510 共用同一份卷，样本不重复计数。
- 本环境无 `flow_*` 工具，**未执行 `flow_evaluate` / `flow_rsi` 的独立评审**；各节点门槛以 `STEP.md` 自检 + 本文件汇总为准。

## 5. 审计整改（2026-12-20）

- 依 `AUDIT_REPORT.md` 完成全链修正，明细见 `AUDIT_FIX_RECORD.md`；§3 主题位置号统一改为 `§3-Read/Write/Listen/Speak-n`。
