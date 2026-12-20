# Deliverable — Frequency in exam table（AO2 考频表）

> 文件路径：`/Users/leo/Documents/GitHub/IGCSE English/09-frequency-in-exam-table/frequency_in_exam_table.md`
> 配套数据：`frequency_in_exam_table.csv`（本目录）、`../06-frequency-in-exam/exam_frequency_citations.csv`（497 条逐条引用账本）、`../06-frequency-in-exam/EXAM_FREQUENCY.md`（完整版＋逐条附录）
> 上游：`../06-frequency-in-exam/EXAM_FREQUENCY.md`

## 样本

- 0510 档案 2002-nov – 2026-may-june，58 场 / 478 qp（读写 230、听力 232、其他 16）；`REAL_AO2_LIST.md` 点名 196 个读写卷号（57 场；184 个可按档案文件名对齐，3 场 12 个卷号用旧命名记法），其中 190 份含完整写作题、6 份仅记 summary。
- 档案 230 份中未与账本卷号对齐的 46 份：2012–2018 多 variant/Extended 卷 37 份、提取失败 3 份（2003-june `0510/01`、`0510/02`、2003-nov `0510/01`）、旧命名 6 份（2008-june/nov、2009-june）；另 2016-june `0510/12` 档案缺卷。故下表覆盖率只相对被点名样本（196 / 190 份），**不是 230 份全档普查**。0511 共用卷不重复计数。明细见 `../06-frequency-in-exam/EXAM_FREQUENCY.md` §1.1。

## 计数规则

- 计数单位 = `REAL_AO2_LIST.md` 中一条任务项目（共 497 条）；一条列多个 variant 记 1 条、试卷按所列 variant 各计 1 份。**同一卷号下的不同 variant 分别各记 1 条**（CSV `variant` 列；如 2007-june/2007-nov `0510/01` 的 summary variant A/B 各 1 条，共 2 条）。
- 完整写作题 → W1、W2、W3、W4 各 1；summary → W2、W3（+AO1 R3）；short paragraph → W2（+AO1 R3）。
- 试卷覆盖率分母：W1/W4 = 190 份含完整写作题卷；W2/W3 = 196 份被点名卷——两者都只属**被点名样本**（非 230 份全档）。不按分值加权；所有计数为已记录条目**下界**（2017–2019 summary 约 42 卷未逐条列）。

## 考频表（按任务条数排名）

| 排名 | AO2 | 考纲原文（p.9） | 任务条数 | 涉及试卷 / 分母 | 覆盖率 | 条/卷 | 引用 |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | **W2** | `organise ideas into coherent text using a range of linking devices` | **497** | 196 / 196 | 100.0% | 2.54 | 2023-oct-nov `0510/11 Q13`；2020-may-june `0510/11 Q12`；全部 497 条见 CSV/appendix |
| 2 | **W3** | `use a range of appropriate grammatical structures and vocabulary` | **492** | 196 / 196 | 100.0% | 2.51 | 2023-oct-nov `0510/11 Q13`；2024-may-june `0510/11 Q17`；全部 492 条见 CSV |
| 3= | **W1** | `communicate information, ideas and opinions` | **374** | 190 / 190 | 100.0%* | 1.97 | 2024-may-june `0510/11 Q16`、`Q17`；2024-oct-nov `0510/13 Q17`；全部 374 条见 CSV |
| 3= | **W4** | `use appropriate register and style for the given purpose and audience` | **374** | 190 / 190 | 100.0%* | 1.97 | 2024-may-june `0510/11 Q16`（informal）vs `Q17`（formal review）；2026-may-june `0510/12 Q17`；全部 374 条见 CSV |

\* 以 196 份为分母为 96.9%（190/196）；缺口 6 份是清单仅记 summary 的卷，不是真题不考。
† 覆盖率列的分母均为被点名样本（196 或 190 份），不对档案 230 份作全档外推。

## 体裁载体频次（W1–W4 的题型分布）

| 体裁 | 条数 | 试卷 | 占比 | 涉及 AO |
|---|---:|---:|---:|---|
| article | 132 | 136 | 26.6% | W1–W4 |
| summary | 118 | 120 | 23.7% | W2 + W3 |
| informal email（含 email） | 111 | 111 | 22.3% | W1–W4 |
| letter | 75 | 79 | 15.1% | W1–W4 |
| report | 26 | 26 | 5.2% | W1–W4 |
| review | 20 | 20 | 4.0% | W1–W4 |
| short paragraph | 5 | 5 | 1.0% | W2 |
| essay | 3 | 3 | 0.6% | W1–W4 |
| account / short article / speech | 2 / 2 / 2 | 2 / 2 / 2 | 各 0.4% | W1–W4 |
| nomination | 1 | 1 | 0.2% | W1–W4 |
| 合计 | 497 | — | 100% | |

> 占比保留一位小数，四舍五入相加可能为 99.9%–100.1%。

## 现行卷（2024–2026，34 条 / 17 卷）载体

informal email 17（E5/Q16）｜article 6｜report 4｜review 4｜essay 3（E6/Q17–Q18）——非正式 : 正式 = 17 : 17，每卷各一次。

## 引用

每条计数对应的试卷出处见 `../06-frequency-in-exam/EXAM_FREQUENCY.md` §6 附录（按体裁分组的 497 条 `场次 · 卷号 · 题号`，含 variant 标注）与 `exam_frequency_citations.csv`（1,737 行 = 4 个 AO × 条目，含 `variant` 列）。
