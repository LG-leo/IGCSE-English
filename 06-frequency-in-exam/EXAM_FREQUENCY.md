# Frequency in exam — AO2 考频表

> **步骤**：`freq-exam`（Frequency in exam）
> **源文件**：`05-ao2-fixed-by-real-paper/AO2_FIXED_BY_REAL_PAPER.md`（含 W1–W4 框架与 summary / short paragraph 联合题）
> **数据底稿**：`REAL_AO2_LIST.md`（441 条任务项目）＋ `KNOWLEDGE_IN_EXAM_LIST.md`（题型-知识映射；补入 2020–2023 的 56 条 `概括写作`）= **497 条**（完整写作题 374 + summary 118 + short paragraph 5）；脚本 `tools/build_note3_frequency.py`
> **账本**：`exam_frequency_citations.csv`（1,737 行 = 每个 AO×任务一条引用；含 `variant` 列区分同卷号下的 variant A/B）

---

## 1. 样本（Sample）

| 项 | 数值 | 说明 |
|---|---:|---|
| 年份范围 | 2002-nov – 2026-may-june | 0510 档案 58 个场次（含 India March 场） |
| 试卷文件总数 | 478 qp | 读写卷 230 + 听力卷 232 + 其他（口语等）16 |
| 档案读写卷 | **230** | 58 场，按归档文件名清点（见下方核对表） |
| 被清单点名的读写卷 | **196** | 覆盖 57 场（缺 2003-june 整场）；190 份含完整写作题，6 份仅记 summary（2012-nov `0510/21–23`、2014-june `0510/21`、2015-june `0510/21`、2016-june `0510/21`） |
| 已记录任务条目 | **497** | 完整写作题 374 + summary 118 + short paragraph 5 |
| 未覆盖 / 缺口 | 见 §1.1 核对表 | 2003-june 2 份、2003-nov `0510/01` 1 份提取失败；2016-june `0510/12` 档案缺卷；2012–2018 共 37 份 Extended/多 variant 卷未逐条点名；约 42 卷的 summary 未逐条列；2008-june/2008-nov/2009-june 为旧命名。W2/W3 的任务条数是**已记录下界**，不是满分母数 |

### 1.1 样本核对表（档案 230 份读写 qp ↔ 账本 196 个点名卷号）

| 档案读写 qp 去向 | 份数 | 说明 |
|---|---:|---|
| 账本按卷号点名，且档案有同名文件 | 184 | 54 场；账本 196 个卷号中可按文件名对齐的部分 |
| 同场但未逐条点名（清单以「同 Paper 1」合并记法） | 37 | 集中在 2012–2018 的 `0510/21–23`、`/13`、2017-march/2018-march `0510/22` 等 Extended / 多 variant 卷；未为它们单列写作条目 |
| 提取失败 | 3 | 2003-june `0510/01`、`0510/02`（整场；PDF 仅水印）＋ 2003-nov `0510/01`（REAL 标 `[提取不全]`） |
| 旧命名场次 | 6 | 2008-june、2008-nov、2009-june 各 2 份：档案名为 `qp_1`、`qp_2`（即 0510/01、02），账本沿用清单记法 `0510/11,12,21,22`（每场 4 个卷号、共 12 个），无法按文件名一一对齐；本表未对这些旧卷号作独立核订 |
| **合计** | **230** | 184 + 37 + 3 + 6 = 230 |

- 账本点名卷号 196 = 184（同名档案）＋ 12（3 个旧命名场次的 `11/12/21/22` 记法）；2003-june 一场未进入账本。
- 另有 1 处档案缺卷：2016-june `0510/12` 不在档案，清单也注明缺卷，故两边都不计。
- 结论：**「覆盖率 100%」只相对被点名样本（196 / 190 份）成立，不是对档案 230 份读写卷的普查**；档案中未与账本卷号一一对齐的 46 份（37 未逐条点名 + 3 提取失败 + 6 旧命名，后者对应账本 12 个旧记法卷号），以及 2003-june 整场，均未进入任何分母。

## 2. 计数规则（Counting rule）

1. **计数单位 = 一条已记录的任务条目**：`REAL_AO2_LIST.md` 一条 `- **[Q…]** …` 记 1 条；`KNOWLEDGE_IN_EXAM_LIST.md` 2020–2023 中一条 `[Q… · 概括写作 · 0510/xx]` 补记 1 条 summary（两源按是否同一题去重：REAL_AO2 未在 2020–2023 列 summary 条目，无重复）。一条若同时列多个 variant（如 `0510/11、/13`），任务仍记 1 条，其「涉及试卷」按所列 variant 各计 1 份。
2. **variant 区分**：同一场次、同一卷号下的不同 variant 按**各自条目**计数（各记 1 条），CSV `variant` 列保留标注。实例：2007-june `0510/01` 与 2007-nov `0510/01` 各有 variant A（summary 主题 birds / kite surfing）与 variant B（summary 主题 apples / …）两条 summary，故同一键（场次/卷号/题号）下有 2 行且不合并。
3. **AO2 映射**（沿用 `KNOWLEDGE_IN_EXAM_LIST.md` 的标注，并在 05 修正）：
   - 完整写作题（informal email / email / letter / article / short article / report / review / essay / speech / account / nomination）：**W1 + W2 + W3 + W4** 各记 1。
   - summary（读后概括）：**W2 + W3**（不计 W1、W4；另在 AO1 侧记 R3）。
   - short paragraph（60 词短段）：**W2**（不计 W1、W3、W4；另在 AO1 侧记 R3）。
4. **试卷数**：该 AO 下所有条目的「场次 + 卷号」去重后的数量；分母为被点名的 196 份读写卷（W1/W4 用 190 份含完整写作题的卷）。**该分母只描述被点名样本，不代表全部 230 份档案卷**（见 §1.1）。
5. **不做分值加权**：旧格式分值多次变动（5+5 / 6+6 / 7+6 / 8+8 / 10+9，现行 6+9），加权会把分值改革误读成考频变化；故一律按**任务条数**计。

## 3. 考频总表（AO2 → 按任务条数降序）

| 排名 | AO2 | 考纲原文（p.9） | 任务条数 | 涉及试卷 / 分母（点名样本内） | 样本内覆盖率 | 强度（条/卷） |
|---:|---|---|---:|---:|---:|---:|
| 1 | **W2** | `organise ideas into coherent text using a range of linking devices` | **497** | 196 / 196 | 100.0% | 2.54 |
| 2 | **W3** | `use a range of appropriate grammatical structures and vocabulary` | **492** | 196 / 196 | 100.0% | 2.51 |
| 3= | **W1** | `communicate information, ideas and opinions` | **374** | 190 / 190* | 100.0%*（196 份被点名卷中 96.9%） | 1.97 |
| 3= | **W4** | `use appropriate register and style for the given purpose and audience` | **374** | 190 / 190* | 100.0%*（196 份被点名卷中 96.9%） | 1.97 |

\* W1/W4 只在「完整写作题」中出现；6 份仅记录 summary 的被点名卷（见 §1）不计入其分母，故分母为 190。若以 196 为分母则为 190/196 = 96.9%，缺口来自清单记录不全，而非真题不考。
† **覆盖率限定**：上表分母是「被清单点名的读写卷」（196 份，其中 190 份有完整写作记录），**不是档案全部 230 份读写卷**；档案中未与账本卷号对齐的 46 份（§1.1）未进入分母，故「100%」不外推至全档。

**读法**：在被点名样本内，四条 AO2 的覆盖率均为 100%；差别在**每份卷被要求的次数/题型位**——W2、W3 因 summary/short paragraph 额外出现而多于 W1、W4；W1 与 W4 完全同频（同进同出于每一道完整写作题）。所有计数均为**已记录条目下界**（2017–2019 summary 约 42 卷未逐条列）。

**逐场次引用**：见 §6 附录（按体裁列出全部 374 条完整写作题引用 + 118 条 summary + 5 条 short paragraph）；机器可读账本 `exam_frequency_citations.csv`。

## 4. 题型 / 体裁频次表（W1–W4 的真题载体，共 497 条）

| 排名 | 体裁（真题标签） | 任务条数 | 涉及试卷 | 占 497 条 | 被哪些 AO 要求 | 代表引用 |
|---:|---|---:|---:|---:|---|---|
| 1 | article | 132 | 136 | 26.6% | W1–W4 | 2024-may-june `0510/12 Q17`；2025-may-june `0510/11 Q17` |
| 2 | summary（读后概括） | 118 | 120 | 23.7% | **W2 + W3**（+R3） | 2023-oct-nov `0510/11 Q13`；2020-may-june `0510/11 Q12`；2010-nov `0510/11 Exercise 5` |
| 3 | informal email（含旧标签 email） | 111 | 111 | 22.3% | W1–W4 | 2024-may-june `0510/11 Q16`；2026-may-june `0510/13 Q16` |
| 4 | letter（旧格式书信） | 75 | 79 | 15.1% | W1–W4 | 2010-nov `0510/11 Exercise 6`；2017-march `0510/12 Exercise 6` |
| 5 | report | 26 | 26 | 5.2% | W1–W4 | 2024-may-june `0510/13 Q17`；2025-oct-nov `0510/13 Q18` |
| 6 | review | 20 | 20 | 4.0% | W1–W4 | 2024-may-june `0510/11 Q17`；2025-oct-nov `0510/12 Q17` |
| 7 | short paragraph（60 词短段） | 5 | 5 | 1.0% | **W2**（+R3） | 2004-june `0510/02 Part 1 Q(g)`；2004-nov `0510/02 Part 1 Q(f)` |
| 8 | essay | 3 | 3 | 0.6% | W1–W4 | 2024-oct-nov `0510/13 Q17`；2026-may-june `0510/12 Q17` |
| 9= | speech | 2 | 2 | 0.4% | W1–W4 | 2008-june `0510/12 Exercise 7`；2008-june `0510/22 Exercise 6` |
| 9= | account | 2 | 2 | 0.4% | W1–W4 | 2002-nov `0510/01 & 0510/02 Part 3 Exercise 1` |
| 9= | short article | 2 | 2 | 0.4% | W1–W4 | 2004-nov `0510/01 & 0510/02 Part 3 Exercise 1` |
| 12 | nomination/recommendation | 1 | 1 | 0.2% | W1–W4 | 2003-nov `0510/02 Part 3 Exercise 1` |
| — | **合计** | **497** | — | 100% | | |

> 占比保留一位小数，各行四舍五入相加可能为 99.9% 而非 100%。

**W4 语域二分（现行 2024–2026，34 条 / 17 卷）**：informal email（Exercise 5 / Q16）17 条（17 卷）；formal/semi-formal（Exercise 6 / Q17–Q18：article 6、report 4、review 4、essay 3）17 条（17 卷）→ **每份现行卷 1:1 各考一次**。

## 5. 分年代趋势（完整写作题，不含 summary / short paragraph）

| 年代段 | 任务条数 | 试卷 | article | informal email | letter | report | review | essay | 其他 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| A 2002–2005（旧 Part 结构） | 28 | 11 | 10 (35.7%) | 0 | 13 (46.4%) | 0 | 0 | 0 | 5 (17.9%) |
| B 2006–2018（Exercise 5/6/7） | 172 | 92 | 84 (48.8%) | 24 (14.0%) | 62 (36.0%) | 0 | 0 | 0 | 2 (1.2%) |
| C 2019–2023（连续题号） | 140 | 70 | 32 (22.9%) | 70 (50.0%) | 0 | 22 (15.7%) | 16 (11.4%) | 0 | 0 |
| D 2024–2026（现行） | 34 | 17 | 6 (17.6%) | 17 (50.0%) | 0 | 4 (11.8%) | 4 (11.8%) | 3 (8.8%) | 0 |

要点（均有上表数字支撑）：
- **informal email/letter 的位置恒定**：2006–2018 的 letter（62）＋ email（24）共 86/172 = 50.0%，2019–2023 为 70/140 = 50.0%，现行 17/34 = 50.0%——每卷必有一道非正式书信。
- **第二道写作题**：2006–2018 为 article（84/86 非书信题，另 2 条 speech）；2019–2023 report/review 进入，占该段非书信题 38/70；现行（34 条）article 6、report 4、review 4、essay 3，占 17 条非书信题。
- **summary 贯穿 2002–2023**（已记录 118 条；2017–2019 未逐条列入清单），2024 起随现行 Paper 1 结构退出。

## 6. 引用附录（Citation coverage：每条计数对应的试卷）

> 下列每条格式为 `场次 · 卷号 · 题号`；同一条目列出多个 variant 时以 `+` 连接；`variant A（…）/ variant B（…）` 标注同卷号下的不同题目，避免同键歧义。完整写作题取自 `REAL_AO2_LIST.md`；summary 取自 `REAL_AO2_LIST.md`（2002–2016）与 `KNOWLEDGE_IN_EXAM_LIST.md` 的 `概括写作` 条目（2020–2023）。按体裁分组，组内按年代先后。2008-june/2008-nov/2009-june 的 `0510/11,12,21,22` 为清单记法，档案为旧命名 `qp_1…qp_5`（见 §1.1）。

### article — 132 条

2024-may-june · 0510/12 · Q17 · 0510/12/M/J/24；2024-oct-nov · 0510/11 · Q17 · 0510/11/O/N/24；2025-may-june · 0510/11 · Q17 · 0510/11/M/J/25；2025-may-june · 0510/13 · Q17 · 0510/13/M/J/25；2026-march · 0510/12 · Q17 · 0510/12/F/M/26；2026-may-june · 0510/13 · Q17 · 0510/13/M/J/26；2020-march · 0510/12 · Q14 · 0510/12；2020-march · 0510/22 · Q15 · 0510/22；2020-may-june · 0510/13 · Q13 · 0510/13；2020-may-june · 0510/23 · Q14 · 0510/23；2020-oct-nov · 0510/12 · Q13 · 0510/12；2020-oct-nov · 0510/22 · Q14 · 0510/22；2021-march · 0510/12 · Q14 · 0510/12；2021-march · 0510/22 · Q15 · 0510/22；2021-may-june · 0510/11 · Q14 · 0510/11；2021-may-june · 0510/21 · Q15 · 0510/21；2021-oct-nov · 0510/11 · Q14 · 0510/11；2021-oct-nov · 0510/12 · Q14 · 0510/12；2021-oct-nov · 0510/21 · Q15 · 0510/21；2021-oct-nov · 0510/22 · Q15 · 0510/22；2022-may-june · 0510/11 · Q13 · 0510/11；2022-may-june · 0510/12 · Q14 · 0510/12；2022-may-june · 0510/21 · Q14 · 0510/21；2022-may-june · 0510/22 · Q15 · 0510/22；2022-oct-nov · 0510/11 · Q14 · 0510/11；2022-oct-nov · 0510/12 · Q14 · 0510/12；2022-oct-nov · 0510/13 · Q14 · 0510/13；2022-oct-nov · 0510/21 · Q15 · 0510/21；2022-oct-nov · 0510/22 · Q15 · 0510/22；2022-oct-nov · 0510/23 · Q15 · 0510/23；2023-march · 0510/12 · Q14 · 0510/12；2023-march · 0510/22 · Q15 · 0510/22；2023-may-june · 0510/13 · Q14 · 0510/13；2023-may-june · 0510/23 · Q15 · 0510/23；2002-nov · 0510/02 · Part 3 Exercise 3 · article；2003-nov · 0510/02 · Part 3 Exercise 3 · article；2004-june · 0510/02 · Part 3 Exercise 3 · article；2004-nov · 0510/02 · Part 3 Exercise 3 · article；2005-june · 0510/01 · Part 3 Exercise 2 · article；2005-june · 0510/02 · Part 3 Exercise 2 · article；2005-june · 0510/02 · Part 3 Exercise 3 · article；2005-nov · 0510/01 · Part 3 Exercise 2 · article；2005-nov · 0510/02 · Part 3 Exercise 2 · article；2005-nov · 0510/02 · Part 3 Exercise 3 · article；2006-june · 0510/01 · Exercise 6 · article；2006-june · 0510/02 · Exercise 6 · article；2006-nov · 0510/01 · Exercise 6 · article；2006-nov · 0510/02 · Exercise 6 · article；2007-june · 0510/01 · Exercise 7 · article · variant A/B 共享；2007-june · 0510/02 · Exercise 7 · article；2007-nov · 0510/01 · Exercise 7 · article · variant A/B 共享；2007-nov · 0510/02 · Exercise 7 · article；2008-june · 0510/11 · Exercise 7 · article；2008-june · 0510/11 + 0510/21 · Exercise 7 · article；2008-nov · 0510/11 · Exercise 7 · article；2008-nov · 0510/12 · Exercise 7 · article；2008-nov · 0510/11 + 0510/21 · Exercise 7 · article；2008-nov · 0510/12 + 0510/22 · Exercise 7 · article；2009-june · 0510/11 · Exercise 7 · article；2009-june · 0510/12 · Exercise 6 · article；2009-june · 0510/11 + 0510/21 · Exercise 7 · article；2009-june · 0510/12 + 0510/22 · Exercise 6 · article；2009-nov · 0510/11 · Exercise 7 · article；2009-nov · 0510/12 · Exercise 7 · article；2009-nov · 0510/11 + 0510/21 · Exercise 7 · article；2009-nov · 0510/12 + 0510/22 · Exercise 7 · article；2010-june · 0510/11 · Exercise 7 · article；2010-june · 0510/12 + 0510/13 · Exercise 7 · article；2010-june · 0510/11 + 0510/21 · Exercise 7 · article；2010-june · 0510/12 + 0510/22 + 0510/23 · Exercise 7 · article；2010-nov · 0510/11 · Exercise 7 · article；2010-nov · 0510/12 · Exercise 7 · article；2010-nov · 0510/13 · Exercise 7 · article；2010-nov · 0510/11 + 0510/21 · Exercise 7 · article；2010-nov · 0510/12 + 0510/22 · Exercise 7 · article；2010-nov · 0510/13 + 0510/23 · Exercise 7 · article；2011-june · 0510/11 · Exercise 7 · article；2011-june · 0510/12 + 0510/13 · Exercise 7 · article；2011-june · 0510/11 + 0510/21 · Exercise 7 · article；2011-june · 0510/12 + 0510/22 + 0510/23 · Exercise 7 · article；2011-nov · 0510/11 · Exercise 7 · article；2011-nov · 0510/12 · Exercise 7 · article；2011-nov · 0510/13 · Exercise 7 · article；2011-nov · 0510/11 + 0510/21 · Exercise 7 · article；2011-nov · 0510/12 + 0510/22 · Exercise 7 · article；2011-nov · 0510/13 + 0510/23 · Exercise 7 · article；2012-june · 0510/11 + 0510/13 · Exercise 7 · article；2012-june · 0510/12 · Exercise 7 · article；2012-june · 0510/11 + 0510/21 · Exercise 7 · article；2012-nov · 0510/11 · Exercise 7 · article；2012-nov · 0510/12 · Exercise 7 · article；2012-nov · 0510/13 · Exercise 7 · article；2013-june · 0510/11 + 0510/13 · Exercise 7 · article；2013-june · 0510/12 · Exercise 7 · article；2013-june · 0510/11 + 0510/21 · Exercise 7 · article；2013-nov · 0510/11 · Exercise 7 · article；2013-nov · 0510/12 · Exercise 7 · article；2013-nov · 0510/13 · Exercise 7 · article；2014-june · 0510/11 · Exercise 7 · article；2014-june · 0510/12 · Exercise 7 · article；2014-june · 0510/13 · Exercise 7 · article；2014-nov · 0510/11 · Exercise 7 · article；2014-nov · 0510/12 · Exercise 7 · article；2015-june · 0510/11 · Exercise 7 · article；2015-june · 0510/12 · Exercise 7 · article；2015-june · 0510/13 · Exercise 7 · article；2015-nov · 0510/11 · Exercise 7 · article；2015-nov · 0510/12 · Exercise 7 · article；2015-nov · 0510/13 · Exercise 7 · article；2016-june · 0510/11 · Exercise 7 · article；2016-june · 0510/13 · Exercise 7 · article；2016-oct-nov · 0510/11 · Exercise 7 · article；2016-oct-nov · 0510/12 · Exercise 7 · article；2016-oct-nov · 0510/13 · Exercise 7 · article；2017-june · 0510/11 · Exercise 7 · article；2017-june · 0510/12 · Exercise 7 · article；2017-june · 0510/13 · Exercise 7 · article；2017-march · 0510/12 · Exercise 7 · article；2017-nov · 0510/11 · Exercise 7 · article；2017-nov · 0510/12 · Exercise 7 · article；2017-nov · 0510/13 · Exercise 7 · article；2018-march · 0510/12 · Exercise 7 · article；2018-may-june · 0510/11 · Exercise 7 · article；2018-may-june · 0510/12 · Exercise 7 · article；2018-may-june · 0510/13 · Exercise 7 · article；2018-oct-nov · 0510/11 · Exercise 7 · article；2018-oct-nov · 0510/12 · Exercise 7 · article；2018-oct-nov · 0510/13 · Exercise 7 · article；2019-may-june · 0510/11 · Q15 (Exercise 6) · article；2019-may-june · 0510/11 + 0510/21 · Q16 (Exercise 6) · article；2019-oct-nov · 0510/13 · Q13 (Exercise 6) · article；2019-oct-nov · 0510/13 + 0510/23 · Q14 (Exercise 6) · article

### informal email — 111 条

2024-march · 0510/12 · Q16 · 0510/12/F/M/24；2024-may-june · 0510/11 · Q16 · 0510/11/M/J/24；2024-may-june · 0510/12 · Q16 · 0510/12/M/J/24；2024-may-june · 0510/13 · Q16 · 0510/13/M/J/24；2024-oct-nov · 0510/11 · Q16 · 0510/11/O/N/24；2024-oct-nov · 0510/12 · Q16 · 0510/12/O/N/24；2024-oct-nov · 0510/13 · Q16 · 0510/13/O/N/24；2025-march · 0510/12 · Q16 · 0510/12/F/M/25；2025-may-june · 0510/11 · Q16 · 0510/11/M/J/25；2025-may-june · 0510/12 · Q16 · 0510/12/M/J/25；2025-may-june · 0510/13 · Q16 · 0510/13/M/J/25；2025-oct-nov · 0510/11 · Q16 · 0510/11/O/N/25；2025-oct-nov · 0510/12 · Q16 · 0510/12/O/N/25；2025-oct-nov · 0510/13 · Q16 · 0510/13/O/N/25；2026-march · 0510/12 · Q16 · 0510/12/F/M/26；2026-may-june · 0510/12 · Q16 · 0510/12/M/J/26；2026-may-june · 0510/13 · Q16 · 0510/13/M/J/26；2020-march · 0510/12 · Q13 · 0510/12；2020-march · 0510/22 · Q14 · 0510/22；2020-may-june · 0510/11 · Q13 · 0510/11；2020-may-june · 0510/12 · Q14 · 0510/12；2020-may-june · 0510/13 · Q12 · 0510/13；2020-may-june · 0510/21 · Q14 · 0510/21；2020-may-june · 0510/22 · Q15 · 0510/22；2020-may-june · 0510/23 · Q13 · 0510/23；2020-oct-nov · 0510/11 · Q13 · 0510/11；2020-oct-nov · 0510/12 · Q12 · 0510/12；2020-oct-nov · 0510/13 · Q13 · 0510/13；2020-oct-nov · 0510/21 · Q14 · 0510/21；2020-oct-nov · 0510/22 · Q13 · 0510/22；2020-oct-nov · 0510/23 · Q14 · 0510/23；2021-march · 0510/12 · Q13 · 0510/12；2021-march · 0510/22 · Q14 · 0510/22；2021-may-june · 0510/11 · Q13 · 0510/11；2021-may-june · 0510/12 · Q12 · 0510/12；2021-may-june · 0510/13 · Q13 · 0510/13；2021-may-june · 0510/21 · Q14 · 0510/21；2021-may-june · 0510/22 · Q13 · 0510/22；2021-may-june · 0510/23 · Q14 · 0510/23；2021-oct-nov · 0510/11 · Q13 · 0510/11；2021-oct-nov · 0510/12 · Q13 · 0510/12；2021-oct-nov · 0510/13 · Q13 · 0510/13；2021-oct-nov · 0510/21 · Q14 · 0510/21；2021-oct-nov · 0510/22 · Q14 · 0510/22；2021-oct-nov · 0510/23 · Q14 · 0510/23；2022-feb-march · 0510/12 · Q12 · 0510/12；2022-feb-march · 0510/22 · Q13 · 0510/22；2022-may-june · 0510/11 · Q12 · 0510/11；2022-may-june · 0510/12 · Q13 · 0510/12；2022-may-june · 0510/13 · Q14 · 0510/13；2022-may-june · 0510/21 · Q13 · 0510/21；2022-may-june · 0510/22 · Q14 · 0510/22；2022-may-june · 0510/23 · Q15 · 0510/23；2022-oct-nov · 0510/11 · Q13 · 0510/11；2022-oct-nov · 0510/12 · Q13 · 0510/12；2022-oct-nov · 0510/13 · Q13 · 0510/13；2022-oct-nov · 0510/21 · Q14 · 0510/21；2022-oct-nov · 0510/22 · Q14 · 0510/22；2022-oct-nov · 0510/23 · Q14 · 0510/23；2023-march · 0510/12 · Q13 · 0510/12；2023-march · 0510/22 · Q14 · 0510/22；2023-may-june · 0510/11 · Q12 · 0510/11；2023-may-june · 0510/12 · Q13 · 0510/12；2023-may-june · 0510/13 · Q13 · 0510/13；2023-may-june · 0510/21 · Q13 · 0510/21；2023-may-june · 0510/22 · Q14 · 0510/22；2023-may-june · 0510/23 · Q14 · 0510/23；2023-oct-nov · 0510/11 · Q14 · 0510/11；2023-oct-nov · 0510/12 · Q13 · 0510/12；2023-oct-nov · 0510/13 · Q13 · 0510/13；2023-oct-nov · 0510/21 · Q15 · 0510/21；2023-oct-nov · 0510/22 · Q14 · 0510/22；2023-oct-nov · 0510/23 · Q14 · 0510/23；2015-june · 0510/11 · Exercise 6 · email；2015-june · 0510/12 · Exercise 6 · email；2015-june · 0510/13 · Exercise 6 · email；2015-nov · 0510/11 · Exercise 6 · email；2015-nov · 0510/13 · Exercise 6 · email；2016-june · 0510/11 · Exercise 6 · email；2016-june · 0510/13 · Exercise 6 · email；2016-oct-nov · 0510/11 · Exercise 6 · email；2016-oct-nov · 0510/12 · Exercise 6 · email；2016-oct-nov · 0510/13 · Exercise 6 · email；2017-june · 0510/11 · Exercise 6 · email；2017-june · 0510/12 · Exercise 6 · email；2017-june · 0510/13 · Exercise 6 · email；2017-march · 0510/12 · Exercise 6 · email；2017-nov · 0510/11 · Exercise 6 · email；2017-nov · 0510/12 · Exercise 6 · email；2017-nov · 0510/13 · Exercise 6 · email；2018-march · 0510/12 · Exercise 6 · email；2018-may-june · 0510/11 · Exercise 6 · email；2018-may-june · 0510/12 · Exercise 6 · email；2018-may-june · 0510/13 · Exercise 6 · email；2018-oct-nov · 0510/11 · Exercise 6 · email；2018-oct-nov · 0510/12 · Exercise 6 · email；2018-oct-nov · 0510/13 · Exercise 6 · email；2019-march · 0510/12 · Q14 (Exercise 5) · email；2019-march · 0510/12 + 0510/22 · Q15 (Exercise 5) · email；2019-may-june · 0510/11 · Q14 (Exercise 5) · email；2019-may-june · 0510/12 · Q13 (Exercise 5) · email；2019-may-june · 0510/13 · Q13 (Exercise 5) · email；2019-may-june · 0510/11 + 0510/21 · Q15 (Exercise 5) · email；2019-may-june · 0510/12 + 0510/22 · Q14 (Exercise 5) · email；2019-may-june · 0510/13 + 0510/23 · Q14 (Exercise 5) · email；2019-oct-nov · 0510/11 · Q14 (Exercise 5) · email；2019-oct-nov · 0510/12 · Q12 (Exercise 5) · email；2019-oct-nov · 0510/13 · Q12 (Exercise 5) · email；2019-oct-nov · 0510/11 + 0510/21 · Q15 (Exercise 5) · email；2019-oct-nov · 0510/12 + 0510/22 · Q13 (Exercise 5) · email；2019-oct-nov · 0510/13 + 0510/23 · Q13 (Exercise 5) · email

### letter — 75 条

2002-nov · 0510/01 · Part 3 Exercise 2 · letter；2002-nov · 0510/02 · Part 3 Exercise 2 · letter；2003-nov · 0510/02 · Part 3 Exercise 2 · letter；2004-june · 0510/01 · Part 3 Exercise 1 · letter；2004-june · 0510/01 · Part 3 Exercise 2 · letter；2004-june · 0510/02 · Part 3 Exercise 1 · letter；2004-june · 0510/02 · Part 3 Exercise 2 · letter；2004-nov · 0510/01 · Part 3 Exercise 2 · letter；2004-nov · 0510/02 · Part 3 Exercise 2 · letter；2005-june · 0510/01 · Part 3 Exercise 1 · letter；2005-june · 0510/02 · Part 3 Exercise 1 · letter；2005-nov · 0510/01 · Part 3 Exercise 1 · letter；2005-nov · 0510/02 · Part 3 Exercise 1 · letter；2006-june · 0510/01 · Exercise 7 · letter；2006-june · 0510/02 · Exercise 7 · letter；2006-nov · 0510/01 · Exercise 7 · letter；2006-nov · 0510/02 · Exercise 7 · letter；2007-june · 0510/01 · Exercise 6 · letter · variant A/B 共享；2007-june · 0510/02 · Exercise 6 · letter；2007-nov · 0510/01 · Exercise 6 · letter · variant A/B 共享；2007-nov · 0510/02 · Exercise 6 · letter；2008-june · 0510/11 · Exercise 6 · letter；2008-june · 0510/12 · Exercise 6 · letter；2008-june · 0510/11 + 0510/21 · Exercise 6 · letter；2008-june · 0510/12 + 0510/22 · Exercise 6 · letter；2008-nov · 0510/11 · Exercise 6 · letter；2008-nov · 0510/12 · Exercise 6 · letter；2008-nov · 0510/11 + 0510/21 · Exercise 6 · letter；2008-nov · 0510/12 + 0510/22 · Exercise 6 · letter；2009-june · 0510/11 · Exercise 6 · letter；2009-june · 0510/12 · Exercise 7 · letter；2009-june · 0510/11 + 0510/21 · Exercise 6 · letter；2009-june · 0510/12 + 0510/22 · Exercise 7 · letter；2009-nov · 0510/11 · Exercise 6 · letter；2009-nov · 0510/12 · Exercise 6 · letter；2009-nov · 0510/11 + 0510/21 · Exercise 6 · letter；2009-nov · 0510/12 + 0510/22 · Exercise 6 · letter；2010-june · 0510/11 · Exercise 6 · letter；2010-june · 0510/12 + 0510/13 · Exercise 6 · letter；2010-june · 0510/11 + 0510/21 · Exercise 6 · letter；2010-june · 0510/12 + 0510/22 + 0510/23 · Exercise 6 · letter；2010-nov · 0510/11 · Exercise 6 · letter；2010-nov · 0510/12 · Exercise 6 · letter；2010-nov · 0510/13 · Exercise 6 · letter；2010-nov · 0510/11 + 0510/21 · Exercise 6 · letter；2010-nov · 0510/12 + 0510/22 · Exercise 6 · letter；2010-nov · 0510/13 + 0510/23 · Exercise 6 · letter；2011-june · 0510/11 · Exercise 6 · letter；2011-june · 0510/12 + 0510/13 · Exercise 6 · letter；2011-june · 0510/11 + 0510/21 · Exercise 6 · letter；2011-june · 0510/12 + 0510/22 + 0510/23 · Exercise 6 · letter；2011-nov · 0510/11 · Exercise 6 · letter；2011-nov · 0510/12 · Exercise 6 · letter；2011-nov · 0510/13 · Exercise 6 · letter；2011-nov · 0510/11 + 0510/21 · Exercise 6 · letter；2011-nov · 0510/12 + 0510/22 · Exercise 6 · letter；2011-nov · 0510/13 + 0510/23 · Exercise 6 · letter；2012-june · 0510/11 + 0510/13 · Exercise 6 · letter；2012-june · 0510/12 · Exercise 6 · letter；2012-june · 0510/11 + 0510/21 · Exercise 6 · letter；2012-nov · 0510/11 · Exercise 6 · letter；2012-nov · 0510/12 · Exercise 6 · letter；2012-nov · 0510/13 · Exercise 6 · letter；2013-june · 0510/11 + 0510/13 · Exercise 6 · letter；2013-june · 0510/12 · Exercise 6 · letter；2013-june · 0510/11 + 0510/21 · Exercise 6 · letter；2013-nov · 0510/11 · Exercise 6 · letter；2013-nov · 0510/12 · Exercise 6 · letter；2013-nov · 0510/13 · Exercise 6 · letter；2014-june · 0510/11 · Exercise 6 · letter；2014-june · 0510/12 · Exercise 6 · letter；2014-june · 0510/13 · Exercise 6 · letter；2014-nov · 0510/11 · Exercise 6 · letter；2014-nov · 0510/12 · Exercise 6 · letter；2015-nov · 0510/12 · Exercise 6 · letter

### report — 26 条

2024-march · 0510/12 · Q17 · 0510/12/F/M/24；2024-may-june · 0510/13 · Q17 · 0510/13/M/J/24；2024-oct-nov · 0510/12 · Q17 · 0510/12/O/N/24；2025-oct-nov · 0510/13 · Q18 · 0510/13/O/N/25；2020-may-june · 0510/11 · Q14 · 0510/11；2020-may-june · 0510/21 · Q15 · 0510/21；2020-oct-nov · 0510/13 · Q14 · 0510/13；2020-oct-nov · 0510/23 · Q15 · 0510/23；2021-may-june · 0510/12 · Q13 · 0510/12；2021-may-june · 0510/22 · Q14 · 0510/22；2021-oct-nov · 0510/13 · Q14 · 0510/13；2021-oct-nov · 0510/23 · Q15 · 0510/23；2022-may-june · 0510/13 · Q15 · 0510/13；2022-may-june · 0510/23 · Q16 · 0510/23；2023-may-june · 0510/11 · Q13 · 0510/11；2023-may-june · 0510/12 · Q14 · 0510/12；2023-may-june · 0510/21 · Q14 · 0510/21；2023-may-june · 0510/22 · Q15 · 0510/22；2023-oct-nov · 0510/11 · Q15 · 0510/11；2023-oct-nov · 0510/21 · Q16 · 0510/21；2019-march · 0510/12 · Q15 (Exercise 6) · report；2019-march · 0510/12 + 0510/22 · Q16 (Exercise 6) · report；2019-may-june · 0510/13 · Q14 (Exercise 6) · report；2019-may-june · 0510/13 + 0510/23 · Q15 (Exercise 6) · report；2019-oct-nov · 0510/12 · Q13 (Exercise 6) · report；2019-oct-nov · 0510/12 + 0510/22 · Q14 (Exercise 6) · report

### review — 20 条

2024-may-june · 0510/11 · Q17 · 0510/11/M/J/24；2025-may-june · 0510/12 · Q17 · 0510/12/M/J/25；2025-oct-nov · 0510/11 · Q17 · 0510/11/O/N/25；2025-oct-nov · 0510/12 · Q17 · 0510/12/O/N/25；2020-may-june · 0510/12 · Q15 · 0510/12；2020-may-june · 0510/22 · Q16 · 0510/22；2020-oct-nov · 0510/11 · Q14 · 0510/11；2020-oct-nov · 0510/21 · Q15 · 0510/21；2021-may-june · 0510/13 · Q14 · 0510/13；2021-may-june · 0510/23 · Q15 · 0510/23；2022-feb-march · 0510/12 · Q13 · 0510/12；2022-feb-march · 0510/22 · Q14 · 0510/22；2023-oct-nov · 0510/12 · Q14 · 0510/12；2023-oct-nov · 0510/13 · Q14 · 0510/13；2023-oct-nov · 0510/22 · Q15 · 0510/22；2023-oct-nov · 0510/23 · Q15 · 0510/23；2019-may-june · 0510/12 · Q14 (Exercise 6) · review；2019-may-june · 0510/12 + 0510/22 · Q15 (Exercise 6) · review；2019-oct-nov · 0510/11 · Q15 (Exercise 6) · review；2019-oct-nov · 0510/11 + 0510/21 · Q16 (Exercise 6) · review

### essay — 3 条

2024-oct-nov · 0510/13 · Q17 · 0510/13/O/N/24；2025-march · 0510/12 · Q17 · 0510/12/F/M/25；2026-may-june · 0510/12 · Q17 · 0510/12/M/J/26

### speech — 2 条

2008-june · 0510/12 · Exercise 7 · speech；2008-june · 0510/12 + 0510/22 · Exercise 7 · speech

### account — 2 条

2002-nov · 0510/01 · Part 3 Exercise 1 · account；2002-nov · 0510/02 · Part 3 Exercise 1 · account

### short article — 2 条

2004-nov · 0510/01 · Part 3 Exercise 1 · short article；2004-nov · 0510/02 · Part 3 Exercise 1 · short article

### nomination — 1 条

2003-nov · 0510/02 · Part 3 Exercise 1 · nomination

### summary — 118 条

2002-nov · 0510/01 · Part 2 Exercise 2 · summary；2002-nov · 0510/02 · Part 2 Exercise 2 · summary；2003-nov · 0510/02 · Part 2 Exercise 2 · summary；2004-june · 0510/01 · Part 2 Exercise 2 · summary；2004-june · 0510/02 · Part 2 Exercise 2 · summary；2004-nov · 0510/01 · Part 2 Exercise 2 · summary；2004-nov · 0510/02 · Part 2 Exercise 2 · summary；2005-june · 0510/01 · Part 2 Exercise 2 · summary；2005-june · 0510/02 · Part 2 Exercise 2 · summary；2005-nov · 0510/01 · Part 2 Exercise 2 · summary；2005-nov · 0510/02 · Part 2 Exercise 2 · summary；2006-june · 0510/01 · Exercise 5 · summary；2006-june · 0510/02 · Exercise 5 · summary；2006-nov · 0510/01 · Exercise 5 · summary；2006-nov · 0510/02 · Exercise 5 · summary；2007-june · 0510/01 · Exercise 5 · summary · variant A（summary 主题 birds）；2007-june · 0510/01 · Exercise 5 · summary · variant B（summary 主题 apples）；2007-june · 0510/02 · Exercise 5 · summary；2007-nov · 0510/01 · Exercise 5 · summary · variant A（summary 主题 kite surfing）；2007-nov · 0510/01 · Exercise 5 · summary · variant B（summary 主题 chewing gum）；2007-nov · 0510/02 · Exercise 5 · summary；2008-june · 0510/11 · Exercise 5 · summary；2008-june · 0510/11 + 0510/12 · Exercise 5 · summary；2008-june · 0510/21 · Exercise 5 · summary；2008-june · 0510/21 + 0510/22 · Exercise 5 · summary；2008-nov · 0510/11 · Exercise 5 · summary；2008-nov · 0510/11 + 0510/12 · Exercise 5 · summary；2008-nov · 0510/21 · Exercise 5 · summary；2008-nov · 0510/21 + 0510/22 · Exercise 5 · summary；2009-june · 0510/11 · Exercise 5 · summary；2009-june · 0510/11 + 0510/12 · Exercise 5 · summary；2009-june · 0510/21 · Exercise 5 · summary；2009-june · 0510/21 + 0510/22 · Exercise 5 · summary；2009-nov · 0510/11 · Exercise 5 · summary；2009-nov · 0510/11 + 0510/12 · Exercise 5 · summary；2009-nov · 0510/21 · Exercise 5 · summary；2009-nov · 0510/21 + 0510/22 · Exercise 5 · summary；2010-june · 0510/11 · Exercise 5 · summary；2010-june · 0510/12 + 0510/13 · Exercise 5 · summary；2010-june · 0510/21 · Exercise 5 · summary；2010-june · 0510/22 + 0510/23 · Exercise 5 · summary；2010-nov · 0510/11 · Exercise 5 · summary；2010-nov · 0510/12 · Exercise 5 · summary；2010-nov · 0510/13 · Exercise 5 · summary；2010-nov · 0510/21 · Exercise 5 · summary；2010-nov · 0510/22 · Exercise 5 · summary；2010-nov · 0510/23 · Exercise 5 · summary；2011-june · 0510/11 · Exercise 5 · summary；2011-june · 0510/12 + 0510/13 · Exercise 5 · summary；2011-june · 0510/21 · Exercise 5 · summary；2011-june · 0510/22 + 0510/23 · Exercise 5 · summary；2011-nov · 0510/21 · Exercise 5 · summary；2011-nov · 0510/22 · Exercise 5 · summary；2011-nov · 0510/23 · Exercise 5 · summary；2012-june · 0510/21 · Exercise 5 · summary；2012-nov · 0510/21 · Exercise 5 · summary；2012-nov · 0510/22 · Exercise 5 · summary；2012-nov · 0510/23 · Exercise 5 · summary；2013-june · 0510/21 · Exercise 5 · summary；2014-june · 0510/21 · Exercise 5 · summary；2015-june · 0510/21 · Exercise 5 · summary；2016-june · 0510/21 · Exercise 5 · summary；2020-march · 0510/12 · Q12 · 概括写作；2020-march · 0510/22 · Q13 · 概括写作；2020-may-june · 0510/11 · Q12 · 概括写作；2020-may-june · 0510/12 · Q13 · 概括写作；2020-may-june · 0510/13 · Q11 · 概括写作；2020-may-june · 0510/21 · Q13 · 概括写作；2020-may-june · 0510/22 · Q14 · 概括写作；2020-may-june · 0510/23 · Q12 · 概括写作；2020-oct-nov · 0510/11 · Q12 · 概括写作；2020-oct-nov · 0510/12 · Q11 · 概括写作；2020-oct-nov · 0510/13 · Q12 · 概括写作；2020-oct-nov · 0510/21 · Q13 · 概括写作；2020-oct-nov · 0510/22 · Q12 · 概括写作；2020-oct-nov · 0510/23 · Q13 · 概括写作；2021-march · 0510/12 · Q12 · 概括写作；2021-march · 0510/22 · Q13 · 概括写作；2021-may-june · 0510/11 · Q12 · 概括写作；2021-may-june · 0510/12 · Q11 · 概括写作；2021-may-june · 0510/13 · Q12 · 概括写作；2021-may-june · 0510/21 · Q13 · 概括写作；2021-may-june · 0510/22 · Q12 · 概括写作；2021-may-june · 0510/23 · Q13 · 概括写作；2021-oct-nov · 0510/11 · Q12 · 概括写作；2021-oct-nov · 0510/12 · Q12 · 概括写作；2021-oct-nov · 0510/13 · Q12 · 概括写作；2021-oct-nov · 0510/21 · Q13 · 概括写作；2021-oct-nov · 0510/22 · Q13 · 概括写作；2021-oct-nov · 0510/23 · Q13 · 概括写作；2022-feb-march · 0510/12 · Q11 · 概括写作；2022-feb-march · 0510/22 · Q12 · 概括写作；2022-may-june · 0510/11 · Q11 · 概括写作；2022-may-june · 0510/12 · Q12 · 概括写作；2022-may-june · 0510/13 · Q13 · 概括写作；2022-may-june · 0510/21 · Q12 · 概括写作；2022-may-june · 0510/22 · Q13 · 概括写作；2022-may-june · 0510/23 · Q14 · 概括写作；2022-oct-nov · 0510/11 · Q12 · 概括写作；2022-oct-nov · 0510/12 · Q12 · 概括写作；2022-oct-nov · 0510/13 · Q12 · 概括写作；2022-oct-nov · 0510/21 · Q13 · 概括写作；2022-oct-nov · 0510/22 · Q13 · 概括写作；2022-oct-nov · 0510/23 · Q13 · 概括写作；2023-march · 0510/12 · Q12 · 概括写作；2023-march · 0510/22 · Q13 · 概括写作；2023-may-june · 0510/11 · Q11 · 概括写作；2023-may-june · 0510/12 · Q12 · 概括写作；2023-may-june · 0510/13 · Q12 · 概括写作；2023-may-june · 0510/21 · Q12 · 概括写作；2023-may-june · 0510/22 · Q13 · 概括写作；2023-may-june · 0510/23 · Q13 · 概括写作；2023-oct-nov · 0510/11 · Q13 · 概括写作；2023-oct-nov · 0510/12 · Q12 · 概括写作；2023-oct-nov · 0510/13 · Q12 · 概括写作；2023-oct-nov · 0510/21 · Q14 · 概括写作；2023-oct-nov · 0510/22 · Q13 · 概括写作；2023-oct-nov · 0510/23 · Q13 · 概括写作

### short paragraph — 5 条

2002-nov · 0510/02 · Part 1 Q(g) · short paragraph；2004-june · 0510/02 · Part 1 Q(g) · short paragraph；2004-nov · 0510/02 · Part 1 Q(f) · short paragraph；2005-june · 0510/02 · Part 1 Q(g) · short paragraph；2005-nov · 0510/02 · Part 1 Q(g) · short paragraph

## 7. 门槛（Gate）自检

- [x] 每个计数均列出支撑试卷：总表 → §6 附录（374 + 118 + 5 条逐条）＋ CSV 账本（1,737 行，含 variant 列）。
- [x] 样本与计数规则已写明（§1–§2），并披露 §1.1 核对表与 2017–2019 summary 未逐条列入的缺口。
- [x] 无「无引用的计数」：W1 374 行、W2 497 行、W3 492 行、W4 374 行，与 §3 表逐一对应。
- [x] 覆盖率与「100%」均限定为被点名样本内，不作全档外推；口语不计入本表（见 07）。
