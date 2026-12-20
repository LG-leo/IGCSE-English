#!/usr/bin/env python3
"""Build FINAL NOTE (PREVIEW) from ORIGIN_NOTE.md (Note 4 flow).

Insert-only revision layer:
  * every original line / heading / label is preserved byte-for-byte;
  * one calibration block (R001..R112) is inserted under each ORIGIN NOTE heading;
  * high-frequency headings carry an extra "定稿校准" paragraph using exam wording.
Emits:
  05-revise-final-note-preview/FINAL_NOTE_PREVIEW.md
  05-revise-final-note-preview/revisions.csv
  05-revise-final-note-preview/REVISION_TRACE.md
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "ORIGIN_NOTE.md"
OUTDIR = ROOT / "05-revise-final-note-preview"
if not OUTDIR.exists():
    OUTDIR.mkdir()

M = json.loads((ROOT / "tools" / "note3_metrics.json").read_text())

# ---------- source legend ----------
# F = Frequency in exam (06-frequency-in-exam, note3) ; A = REAL AO2 list ; K = Knowledge in Exam list
SRC_LEGEND = {
    "F": "Frequency in exam（06-frequency-in-exam/EXAM_FREQUENCY.md，497 条/196 卷）",
    "A": "Real AO2（REAL_AO2_LIST.md，374 条完整写作题等）",
    "K": "Knowledge in Exam（KNOWLEDGE_IN_EXAM_LIST.md，题型-AO 标注）",
}


def spec(priority, sources, note, extra=None):
    return dict(priority=priority, sources=sources, note=note, extra=extra or [])


# ---------- per-heading specifications ----------
def classify(level, text, chapter, sub, appendix, in_p3, in_p2):
    t = text

    # ---- document title / appendix root / 口径 ----
    if level == 1 and not appendix:
        return spec("总纲",
                    "F/A/K",
                    "定稿预览版：在 ORIGIN NOTE 原文上叠加考频校准层；原 112 个标题、全部编号与标签逐字保留、零删除。改动清单见 revisions.csv（R001–R112）。")
    if level == 1 and appendix:
        return spec("B 0511 对照",
                    "F/A/K",
                    "0511 与 0510 共用同一份 Paper 1 试卷（题目逐字相同），本笔记考频结论对 0511 同场次同样适用，样本不重复计数；差异只在权重：0511 = Paper 1 50% + Paper 2 25% + Paper 3 25%，Speaking 计入总评（25%）。",
                    ["**0511 考频口径**：06 考频表以 0510 为规范载体；0511 场次（2011–2026，27 场）同卷同题，故 W1–W4 与五类写作体裁的考频排序不变。现行写作体裁仍只 email/article/report/review/essay 五种。"])
    if t.startswith("口径（非考纲章节）") or t.startswith("B.0 口径"):
        return spec("说明·非考核", "F",
                    "体例说明，不是考纲考核条目；真题不考。")

    # ---- appendix B ----
    if appendix:
        if t.startswith("B.1"):
            return spec("B 0511 对照", "F",
                        "0511 仅 June/November，无 India March 场；考频样本同 0510（0511 不另计）。")
        if t.startswith("International recognition"):
            return spec("说明·非考核", "F", "CEFR/认可口径，非考核条目。")
        if t.startswith("B.2"):
            return spec("B 0511 对照", "F",
                        "0511 权重 50/25/25（Speaking 25% 计入总评）；0510 为 Paper 1 70% + Paper 2 30%，Speaking 单独认证。")
        if t.startswith("B.3"):
            return spec("B 0511 对照", "F",
                        "0511 四条 AO 各 25%（含 AO4 Speaking）；考频数据未单独对 0511 重算，沿用同一试卷的 0510 结论。")
        if t.startswith("B.4") or t.startswith("B.5") or t.startswith("B.6"):
            return spec("B 0511 对照", "F", "0511 对照/档案说明；非新增考核内容。")
        return spec("B 0511 对照", "F", "0511 对照条目；与 0510 同卷同题。")

    # ---- Chapter 1 ----
    if chapter and chapter.startswith("1 Why choose"):
        return spec("X 非考核内容（说明）", "F/K",
                    "考纲宣传/支持说明，真题不直接考核；两表均无对应题目记录。")
    if chapter and chapter.startswith("2 Syllabus overview"):
        if t == "Aims":
            return spec("X 非考核内容（说明）", "F",
                        "四条课程目标，非题目；落到 AO1–AO4 与 §3 技能内容，本身不出题。")
        if t in ("Content overview", "International recognition and acceptance", "Supporting teachers"):
            return spec("X 非考核内容（说明）", "F", "课程/认可说明，非考核条目；真题不直接考。")
        if t == "Assessment overview":
            return spec("B 框架依据", "F",
                        "三组件结构依据考频样本：Paper 1（60 分读写）与 Paper 2（40 分听力）计入 0510 总评；Paper 3（40 分口语）separately endorsed。",
                        ["**考频样本界**：本流程考频只统计读写卷（230 份，其中 196 份被清单点名）与听力卷（232 份）；0510 的 Speaking 单独认证、不计总评，0511 才按 25% 计入。"])
        if t == "Assessment objectives":
            return spec("P1 高频·框架", "F/A/K",
                        "AO1–AO4 共 16 条；真正被真题写作题高频反复要求的是 AO2 的 W1–W4，其中 W2、W3 因 summary 题而条数最高。",
                        ["**AO2 考频置顶（F）**：W1–W4 在被点名样本内覆盖率均为 100%（196 份点名卷 / 190 份含完整写作题卷；非 230 份全档）；任务条数 **W2 497 > W3 492 > W1 374 = W4 374**。W2/W3 多出的 123 条来自 summary（118）与 short paragraph（5），二者只计 W2/W3。",
                         "**AO1/AO3 口径（F）**：阅读 R1–R3 各 30/60 分、R4 15/60 分；听力 L1–L3 各 40/40 分、L4 24/40 分。**AO4（F）**：考纲 58/58 场必考（档案核对 57/58 场存有口试材料，2003-june 缺），但 0510 为 separately endorsed（0% 总评）。"])
        if t == "AO1 Reading":
            return spec("P1 高频", "F",
                        "阅读四条中 R1/R2/R3 覆盖 E1–E4（30/60 marks），R4 仅在 E2/E4（15/60）——R4 属控制投入但不缺席。")
        if t.startswith("R1 "):
            return spec("P1 高频", "F/K", "R1：E1–E4 四个阅读练习全考；练习位出现 920/920（100%），占 30/60 marks。")
        if t.startswith("R2 "):
            return spec("P1 高频", "F/K", "R2：E1–E4 全考；920/920（100%），30/60 marks。")
        if t.startswith("R3 "):
            return spec("P1 高频", "F/K", "R3：E1–E4 全考；920/920（100%），30/60 marks；另在 summary/short paragraph 中与 W2/W3 联合出现 123 条。")
        if t.startswith("R4 "):
            return spec("P3 低频·控制投入", "F/K",
                        "R4：仅 E2、E4 两个练习考；460/920（50%），15/60 marks；为 18 个 §3 主题中归一化占比最低（唯一最低，50%）。")
        if t == "AO2 Writing":
            return spec("P1 最高频", "F/A/K",
                        "考纲 AO2 = Writing；W1–W4 全部被考（被点名样本内覆盖率 196/196 = 100%），且高频差异只在题型位：W2 497 > W3 492 > W1 374 = W4 374。",
                        ["**真题措辞层（A/K）**：完整写作题固定两种指令槽——Exercise 5/Q16 为 `Write an email to a friend… In your email, you should: • … • … • …`（informal, content 6 + language 9）；Exercise 6/Q17–Q18 为 `Write an article / report / review / essay …, giving your views`（formal/semi-formal, content 6 + language 9）。summary 题（118 条，2002–2023）为 `Write a summary…`，只计 W2+W3（另加 AO1 R3）。"])
        if t.startswith("W1 "):
            return spec("P1 高频", "F/A/K",
                        "W1 = content 维度的落点：374 条完整写作题（190 卷）；现行卷每卷 2 题必考。",
                        ["**真题实际措辞（A）**：题干给出 3 个 bullet（describe… / explain… / say…）或用 AND 连接两任务（say what… AND suggest…）；评分 `content (task fulfilment and the development of ideas)` 6/15。训练自检 = 每条 bullet 都回应并展开细节。考例：2024-may-june `0510/11 Q16`（describe the sports event / say why you decided to help / explain what you will be doing）；`0510/12 Q17`（report：say what you found useful AND how it could be improved）。",
                         "**边界（K）**：summary 与 short paragraph 不计 W1（只计 W2/W3），故 W1 少于 W2/W3。"])
        if t.startswith("W2 "):
            return spec("P1 最高频", "F/A/K",
                        "W2 是任务条数第一的 AO2（497 条 / 196 卷，2.54 条/卷）；来自完整写作题 374 + summary 118 + short paragraph 5。",
                        ["**真题实际措辞（A/K）**：分点作答必须连成连贯文本——`In your email, you should: …` 之间用连接手段；summary 题要求把选出的要点「组织成连贯文本」（K 逐条标注 R3 + W2 + W3）。评分并入 `language (range, accuracy and organisation)` 的 organisation。考例：2024-may-june `0510/11 Q17`（review）；2023-oct-nov `0510/11 Q13`（summary，R3+W2+W3）。",
                         "**复习优先级（F）**：W2 排 AO2 第 1；summary（历史）与 email/正式文本（现行）都要练分段与连接词（考纲 §3-Write-3 Examples：因果/递进/对比与让步三组）。"])
        if t.startswith("W3 "):
            return spec("P1 高频", "F/A/K",
                        "W3 为 AO2 条数第二（492 条 / 196 卷，2.51 条/卷）；完整写作题 374 + summary 118。",
                        ["**真题实际措辞（A/K）**：评分 `language (range, accuracy and organisation)` 9/15；summary 明确要求用自己的话改写要点（K 标 W3）。考例：2024-may-june `0510/11 Q17`（review，语言 9 分）；2010-nov `0510/11 Exercise 6`（letter，旧分值 5+5）。",
                         "**口径提示（F）**：分值从 5+5 / 6+6 / 7+6 / 8+8 / 10+9 变到现行 6+9，考频按任务条数统计，未按分值加权，避免把改革误读成频次变化。"])
        if t.startswith("W4 "):
            return spec("P1 高频", "F/A/K",
                        "W4 与 W1 同频（374 条 / 190 卷，1.97 条/卷），每份含完整写作题的现行卷 1:1 考两类语域各一次。",
                        ["**真题把语域固定成两个槽位（A/F）**：① Exercise 5/Q16 = **informal email**（给朋友/亲戚；全样本 111 条 / 111 卷，2024–2026 为 17 条 / 17 卷）；② Exercise 6/Q17–Q18 = **formal / semi-formal**（article/report/review/essay；全样本正式/半正式类（含旧格式）263 条 / 190 卷，其中现行四体裁 181 条 / 185 卷；现行 2024–2026 为 17 条 / 17 卷：article 6、report 4、review 4、essay 3）。同卷对照：2024-may-june `0510/11 Q16`（email）vs `Q17`（review）。",
                         "**历史体裁（A）**：旧卷还考 letter 75、speech 2、account 2、short article 2、nomination 1（合计 82 条），现行 2024–2026 已不出现。"])
        if t == "AO3 Listening":
            return spec("P1 高频", "F",
                        "L1–L3 覆盖 E1–E5（40/40 marks）；L4 只覆盖 E2、E4、E5（24/40 = 60%）。")
        if t.startswith("L1 "):
            return spec("P1 高频", "F/K", "L1：E1–E5 全考；1160/1160 练习位（100%），40/40 marks。")
        if t.startswith("L2 "):
            return spec("P1 高频", "F/K", "L2：E1–E5 全考；1160/1160（100%），40/40 marks。")
        if t.startswith("L3 "):
            return spec("P1 高频", "F/K", "L3：E1–E5 全考；1160/1160（100%），40/40 marks。")
        if t.startswith("L4 "):
            return spec("P3 低频·控制投入", "F/K",
                        "L4：仅 E2、E4、E5 三练习考；696/1160（60.0%），24/40 marks；主题总排名第 17/18。")
        if t == "AO4 Speaking":
            return spec("S 单独认证（考）", "F",
                        "考纲每场必考（58/58 场；档案 57/58 场有口试材料，2003-june 缺），40 分 = 4 维度×10；0510 下 separately endorsed，不计总评；0511 下计 25%。")
        if re.match(r"^S\d ", t):
            return spec("S 单独认证（考）", "F/K",
                        "考纲要求口语 5 个内容点在每场 Part 1–3 覆盖（58/58 场；档案 57/58 场有材料，2003-june 缺）；Speaking 单独认证，不计入 0510 总评。")
        if t == "Weighting for assessment objectives":
            return spec("B 框架依据", "F",
                        "权重 35/35/30 + separately endorsed（AO4），但考频≠权重：AO2 内部任务条数 W2 497 > W3 492 > W1 374 = W4 374。",
                        ["**用权重定投入、用考频定题型**：AO1 35%、AO2 35%、AO3 30%（0510）；Paper 1 内部 AO1:AO2 = 50:50（30:30 分）。AO4 在 0510 不计总评。0511 见附录 B.3（四条各 25%）。"])
        return spec("B 框架依据", "F", "考纲框架条目。")

    # ---- Chapter 3 ----
    if chapter and chapter.startswith("3 Subject content"):
        if t == "Reading":
            return spec("P1 高频", "F",
                        "阅读主题四条的现行试卷出现次数：R1=R2=R3 920/920（100%，E1–E4），R4 460/920（50%，仅 E2/E4）。",
                        ["**考频置顶（F）**：§3 四技能 18 主题中，阅读 R1/R2/R4 并列第 1 档（100%），§3-Read-3（understand what is implied → R4）为全表最低（50%，排名 18/18）。阅读题位共 4 练习、30/60 分；E2/E4 同时承担 R4。"])
        if t.startswith("identify and understand factual information"):
            return spec("P1 高频", "F/K", "映射 R1（§3-Read-1）：E1–E4 全考；920 次（230 卷×4 练习），30/60 marks。")
        if t.startswith("identify and understand ideas, opinions and attitudes"):
            return spec("P1 高频", "F/K", "映射 R2（§3-Read-2）：E1–E4 全考；920 次，30/60 marks。")
        if t.startswith("understand what is implied"):
            return spec("P3 低频·控制投入", "F/K",
                        "映射 R4（§3-Read-3）：仅 E2、E4 考；460 次（50%，全 18 主题最低，第 18 名），15/60 marks。",
                        ["**定稿校准**：不是不考——每份读写卷的 E2 与 E4 必含 R4；只是题位少（2/4 练习），复习投入应低于 R1/R2/R3，但必须保留推断词义/作者态度/文本目的的专项练习。"])
        if t.startswith("select relevant details"):
            return spec("P1 高频", "F/A/K",
                        "映射 R3（§3-Read-4）：阅读 E1–E4 全考；920 次（100%），30/60 marks。",
                        ["**跨主题高频桥（A/K）**：§3-Read-4 还通过写作联合题出现 123 次——summary 118 条（R3+W2+W3）＋ short paragraph 5 条（R3+W2）。这是阅读唯一直接跨到 AO2 的高频接口，对应 §3-Write-3 与 §3-Write-4。",
                         "**考例（K）**：2023-oct-nov `0510/11 Q13`（概括去音乐节的建议，R3+W2+W3）；2020-may-june `0510/11 Q12`（概括 Arctic World Archive 为何安全）。"])
        if t == "Writing":
            return spec("P1 最高频", "F/A/K",
                        "写作五条 Content 主题按考频排序：**§3-Write-3（497）> §3-Write-4（492）> §3-Write-1（374）= §3-Write-2（374）= §3-Write-5（374）**。",
                        ["**现行卷真实结构（A）**：每卷两道写作题——Exercise 5 非正式 email（Q16）+ Exercise 6 formal/semi-formal article/report/review/essay（Q17，个别 variant Q18）；每道 15 分 = content 6 + language 9，120–160 词。2024–2026 共 34 条 / 17 卷。",
                         "**历史联合题（A/K）**：summary 118 条（2002–2023，2024 起取消）与 short paragraph 5 条（2002–2005）只计 §3-Write-3/§3-Write-4（或仅 §3-Write-3），是 W2/W3 条数高于 W1/W4 的原因。"])
        if t.startswith("communicate factual information, ideas and arguments"):
            return spec("P1 高频", "F/A/K",
                        "映射 §3-Write-1 → W1：374 条 / 190 卷（每份完整写作题）；占比 374/497 = 75.3%（段内第 3 档）。",
                        ["**用真题措辞重述**：把题目 3 个 bullet（或 AND 两任务）逐条展开成段，即 content（task fulfilment and development of ideas）6 分的来源；不是自由发挥——偏离 bullet 即 task fulfilment 失分。考例：2024-may-june `0510/11 Q16`。summary 不考 W1。"])
        if t.startswith("produce written texts that show control of language"):
            return spec("P1 高频", "F/A/K",
                        "映射 §3-Write-2 → W3（accuracy 侧）：374 条 / 190 卷，占 75.3%。",
                        ["**真题措辞（A）**：评分 language 9 分中的 accuracy（拼写、标点、时态一致、词形）；短小失分而非内容。考例：2024-may-june `0510/11 Q17`；旧卷 2010-nov `0510/11 Exercise 6`（5+5 制）。"])
        if t.startswith("select and organise relevant information"):
            return spec("P1 最高频", "F/A/K",
                        "映射 §3-Write-3 → W2（organisation 侧）：**497 条 / 196 卷，全段第 1**（374 完整写作题 + 118 summary + 5 short paragraph）。",
                        ["**真题措辞（A/K）**：`In your email, you should…` 分点需成连贯文本；summary `Write a summary…` 要求选点后按因果/递进/对比组织（考纲 §3-Write-3 Examples 三组连接词）。考例：2023-oct-nov `0510/11 Q13`（summary）；2024-may-june `0510/11 Q17`（review）。"])
        if t.startswith("produce written texts with a range"):
            return spec("P1 高频", "F/A/K",
                        "映射 §3-Write-4 → W3（range 侧）：**492 条 / 196 卷，全段第 2**（374 完整写作题 + 118 summary，改写要点同时考词汇与句式多样性）。",
                        ["**真题落点（A/K）**：language 9 分中的 range——条件句、不同时态、复杂句、搭配与同义替换；summary 用「自己的话」即直接考 lexical/grammatical range（K 标 W3）。考例：2024-may-june `0510/11 Q17`；2023-oct-nov `0510/11 Q13`。"])
        if t.startswith("respond to a written stimulus"):
            return spec("P1 高频", "F/A/K",
                        "映射 §3-Write-5 → W4：374 条 / 190 卷（75.3%，段内第 3 档）；每卷两个相反语域槽位各 1 题。",
                        ["**真题体裁分布（A/F，全样本 497 条）**：article 132、summary 118、informal email（含旧 email）111、letter 75、report 26、review 20、short paragraph 5、essay 3、speech/account/short article 各 2、nomination 1。**现行 2024–2026（34 条/17 卷）**：email 17；article 6；report 4；review 4；essay 3。letter/speech/account/short article/nomination 为旧格式历史体裁，现行不再出现。",
                         "**同卷语域对照（A）**：2024-may-june `0510/11 Q16`（informal email，写给朋友）vs `Q17`（review，发给校刊/网站，formal）；2026-may-june `0510/12 Q17`（essay：数学是否必修）vs `0510/13 Q17`（article：社交媒体利弊）。"])
        if t == "Listening":
            return spec("P1 高频", "F",
                        "听力四条：L1/L2/L3 在 E1–E5 全考（40/40 分，1160/1160 练习位）；L4 只在 E2、E4、E5 考（24/40 分，696/1160 = 60%）。")
        if t.startswith("identify and understand factual detail"):
            return spec("P1 高频", "F/K", "映射 L1：E1–E5 全考；1160 次（100%），40/40 marks。")
        if t.startswith("identify and understand speakers"):
            return spec("P1 高频", "F/K", "映射 L2：E1–E5 全考；1160 次（100%），40/40 marks。")
        if t.startswith("show understanding of the connections"):
            return spec("P1 高频", "F/K", "映射 L3：E1–E5 全考；1160 次（100%），40/40 marks。")
        if t.startswith("show understanding of what is implied"):
            return spec("P3 低频·控制投入", "F/K",
                        "映射 L4：仅 E2、E4、E5 三练习考；696 次（60.0%，总排名 17/18），24/40 marks。",
                        ["**定稿校准**：E2（2 题×5 段）、E4（6 段匹配）、E5（访谈 8 题）承载 L4；E1、E3 明确只标 L1–L3。复习优先 L1–L3 的细节/观点，L4 用推断专项保底。"])
        if t == "Speaking":
            return spec("S 单独认证（考）", "F/K",
                        "口语五条主题考纲要求在每场 Part 1–3 覆盖（58/58 场；档案 57/58 场有材料，2003-june 缺），40 分（Grammar / Vocabulary / Development / Pronunciation 各 10）；0510 下 separately endorsed，不计总评。",
                        ["**频率说明（F）**：口语每场必考但单独认证，不进入 0510 的 70%+30% 总评；0511 才按 Paper 3 25% 计入。本流程 06/07 的考频表把口语列为考纲口径 58/58 场（档案 57/58 场有材料），不做卷面题位统计。"])
        if t.startswith("communicate factual information, ideas and opinions with expansion"):
            return spec("S 单独认证（考）", "F/K", "映射 S1：Part 1–3 全程；58/58 场（考纲；档案 57/58 场有材料）；Development 10 分维度。")
        if t.startswith("produce coherent and relevant responses"):
            return spec("S 单独认证（考）", "F/K", "映射 S3：Part 2–3；58/58 场（考纲；档案 57/58 场有材料）；Development 10 分。")
        if t.startswith("engage in different types of interaction"):
            return spec("S 单独认证（考）", "F/K", "映射 S3：Part 1 Interview、Part 2 Short talk、Part 3 Discussion；58/58 场（考纲；档案 57/58 场有材料）。")
        if t.startswith("produce responses using a range of grammatical"):
            return spec("S 单独认证（考）", "F/K", "映射 S2：Grammar 10 + Vocabulary 10；58/58 场（考纲；档案 57/58 场有材料）。")
        if t.startswith("communicate showing control of pronunciation"):
            return spec("S 单独认证（考）", "F/K", "映射 S4：Pronunciation 10 分；58/58 场（考纲；档案 57/58 场有材料）。")
        if t == "Glossary of text types":
            return spec("P2 常考（输入体裁）", "F/A/K",
                        "术语表是体裁定义，不是独立考点；现行写作只产出 5 种，其余仅作阅读/听力输入或已退出。",
                        ["**现行写作 5 种（A/F，2024–2026 34 条）**：informal email（17，Exercise 5/Q16）、article（6）、report（4）、review（4）、essay（3）（后四者 Exercise 6/Q17–Q18）。",
                         "**全样本出现体裁（A）**：article 132、summary 118、email 111、letter 75、report 26、review 20、short paragraph 5、essay 3、speech 2、account 2、short article 2、nomination 1。",
                         "**已不产出 / 仅输入（A/K）**：letter / speech / account / short article / nomination 只属旧格式写作（82 条，2002–2018 为主）；leaflet、notice、instructions、blog、web page 等在已记录写作任务中出现 0 次，只在阅读文本类型（K 的阅读题材与考纲 Examples）出现。"])
        return spec("B 框架", "F", "§3 主题条目。")

    # ---- Chapter 4 ----
    if chapter and chapter.startswith("4 Details"):
        if t == "Paper 1 – Reading and Writing":
            return spec("P1 高频·主战场", "F/A/K",
                        "60 分 / 2 小时：阅读 30 + 写作 30；考频样本 230 份读写卷（196 份被点名）。写作 30 分全部由 W1–W4 承接。",
                        ["**考频落点（F）**：阅读四练习（E1–E4）覆盖 R1–R4，其中 E2/E4 额外承载 R4（15/60）；写作 E5/E6 各 15 分（content 6 + language 9）、各 120–160 词，固定一道 informal email + 一道 formal/semi-formal 文本。",
                         "**分值结构（原文）**：E1 8 + E2 9 + E3 7 + E4 6 + E5 15 + E6 15 = 60。"])
        if in_p2 and re.match(r"Exercise [1-5]$", t):
            p2 = {
                "Exercise 1": "听力 E1：8 分、8 段短录音、图像四选一；AO L1,L2,L3（不考 L4）。现行 Paper 2 每卷均设（听力主题次数按 232 份听力样本折算）。",
                "Exercise 2": "听力 E2：10 分、5 段×2 题三选一；AO L1–L4——**L4 承载位之一**。",
                "Exercise 3": "听力 E3：8 分、长独白 8 句补全三选一；AO L1,L2,L3（不考 L4）。",
                "Exercise 4": "听力 E4：6 分、6 段短独白匹配 8 个陈述；AO L1–L4——**L4 承载位之一**。",
                "Exercise 5": "听力 E5：8 分、两人访谈 8 题三选一；AO L1–L4——**L4 承载位之一**。",
            }[t]
            return spec("P1 高频", "F/K", p2)
        if t == "Exercise 1":
            if in_p3:
                return spec("X 非考核内容（考务）", "F", "口语 Administration 子标题；非试卷题目。")
            return spec("P1 高频", "F/K",
                        "阅读 E1：8 分、6 题（5×1 + 末题 3）；AO R1,R2,R3（不含 R4）；现行 2024–2026 每卷均设（阅读主题次数按 230 份读写样本折算）。",
                        ["**考频口径（F）**：E1 是 R1/R2/R3 四个阅读练习位之一（各 920 次）；题例 2024-may-june `0510/11 Q1–Q6`。"])
        if t == "Exercise 2":
            return spec("P1 高频", "F/K",
                        "阅读 E2：9 分、9 题 matching；AO R1,R2,R3,R4——**R4 的两个承载位之一**（与 E4 共 15/60 marks）。现行卷均设。",
                        ["**考频口径（F）**：E2 同时贡献 R4 的 460 次中的一半；题例 2024-may-june `0510/11 Q7`（匹配 9 条陈述到 A–D）。"])
        if t == "Exercise 3":
            return spec("P1 高频", "F/K",
                        "阅读 E3：7 分、brief notes；AO R1,R2,R3（不含 R4）；现行卷均设。",
                        ["**考例（K）**：2024-may-june `0510/11 Q8–Q9`（笔记填空）。"])
        if t == "Exercise 4":
            return spec("P1 高频", "F/K",
                        "阅读 E4：6 分、6 题三选一；AO R1,R2,R3,R4——**R4 的第二个承载位**；现行卷均设。",
                        ["**考频口径（F）**：E4 贡献 R4 的另一半 460 次；题例 2024-may-june `0510/11 Q10–Q15`。"])
        if t == "Exercise 5":
            return spec("P1 最高频·必练", "F/A/K",
                        "写作 E5 = **informal email** 固定槽位：15 分（content 6 + language 9）、120–160 词、3 个 bullet；全样本 informal email 111 条 / 111 卷；现行 2024–2026 17 条 / 17 卷（每卷 1 题）。",
                        ["**真题措辞（A）**：`Write an email to a friend about … In your email, you should: • describe … • explain … • say …`（给朋友/亲戚，informal register）。考例：2024-may-june `0510/11 Q16`（体育赛事志愿）；2025-may-june `0510/13 Q16`（家人移居国外）；2026-march `0510/12 Q16`（演唱会票与家庭庆祝冲突）；2024-oct-nov `0510/13 Q16`（开博客）。",
                         "**评分对应**：content 6 分 = W1（逐条 bullet 展开）；language 9 分 = W2（organisation）+ W3（range/accuracy）+ W4（informal register/style）。"])
        if t == "Exercise 6":
            return spec("P1 最高频·必练", "F/A/K",
                        "写作 E6 = **formal / semi-formal** 槽位（article / report / review / essay）：15 分（content 6 + language 9）、120–160 词；全样本正式类 263 条 / 190 卷；现行 2024–2026 17 条 / 17 卷（article 6、report 4、review 4、essay 3）。",
                        ["**真题措辞（A）**：`Write an article / report / review / essay …, giving your views`；report 常为 `say what … AND suggest how it could be improved`（两项都要写）。考例：2024-may-june `0510/11 Q17`（review：teenage magazine）；2024-oct-nov `0510/13 Q17`（essay：computer games 对青少年影响）；2025-oct-nov `0510/13 Q18`（report：博物馆旅行）；2026-may-june `0510/12 Q17`（essay：数学是否必修）、`0510/13 Q17`（article：社交媒体利弊）。",
                         "**评分对应**：content 6 = W1（观点展开＋任务完成）；language 9 = W2/W3/W4（连贯、语言范围、正式/半正式语域与体裁格式）。"])
        if t == "Paper 2 – Listening":
            return spec("P1 高频", "F/K",
                        "40 分 / 约 50 分钟（含 6 分钟转涂）；E1–E5 共 40 题全选择；考频样本 232 份听力卷。L1–L3 占 40/40 分，L4 占 24/40 分（仅 E2/E4/E5）。",
                        ["**考频置顶（F）**：听力五题位中 E2、E4、E5 额外承载 L4；复习顺序 L1→L2→L3→L4（L4 为控制投入项，但仍每卷必考 3 个练习）。"])
        if t == "Exercise 1" and in_p2:
            return spec("P1 高频", "F/K", "听力 E1：8 分、8 段短录音、图像四选一；AO L1,L2,L3（不考 L4）。232/232 卷均设。")
        if t == "Exercise 2" and in_p2:
            return spec("P1 高频", "F/K", "听力 E2：10 分、5 段×2 题三选一；AO L1–L4——**L4 承载位之一**。")
        if t == "Exercise 3" and in_p2:
            return spec("P1 高频", "F/K", "听力 E3：8 分、长独白 8 句补全三选一；AO L1,L2,L3（不考 L4）。")
        if t == "Exercise 4" and in_p2:
            return spec("P1 高频", "F/K", "听力 E4：6 分、6 段短独白匹配 8 个陈述；AO L1–L4——**L4 承载位之一**。")
        if t == "Exercise 5" and in_p2:
            return spec("P1 高频", "F/K", "听力 E5：8 分、两人访谈 8 题三选一；AO L1–L4——**L4 承载位之一**。")
        if t == "Paper 3 – Speaking":
            return spec("S 单独认证（考）", "F/K",
                        "40 分、约 10–15 分钟、录音、校内评卷 + 外部审核；考纲 58/58 场必考（档案 57/58 场有材料，2003-june 缺）但 0510 为 separately endorsed（不计总评）。",
                        ["**考频口径（F）**：口语不计入 0510 的 70% + 30%；0511 中占 Paper 3 25% 总权重。Part 1–3 计分（Introduction / Warm-up 明确 not assessed）。"])
        if t == "Description of the Speaking test":
            return spec("S 单独认证（考）", "F/K", "口试五段流程；只有 Part 1 Interview / Part 2 Short talk / Part 3 Discussion 三段 assessed；58/58 场（考纲；档案 57/58 场有材料）。")
        if t in ("Administration of the Speaking test", "Using the samples database",
                 "Recording and submitting candidates' marks and work", "Internal moderation", "External moderation"):
            return spec("X 非考核内容（考务）", "F", "口试考务/审核流程，非题目，不出现在试卷；不影响考频。")
        if t in ("Speaking assessment criteria", "Guidance on using levels-based mark schemes",
                 "Marking criteria – interview, short talk and discussion (40 marks)", "Level descriptors"):
            return spec("S 单独认证（考）", "F/K",
                        "口语评分标准：四维（Grammar / Vocabulary / Development / Pronunciation）各 10 = 40 分；只用于 Part 1–3；0510 下 separately endorsed。")
        return spec("P1/P2 考频条目", "F", "§4 评估细节条目。")

    # ---- Chapter 5 ----
    if chapter and chapter.startswith("5 What else"):
        return spec("X 非考核内容（说明/考务）", "F",
                    "考纲行政、报名、成绩使用与版本变更说明；真题不考，两表无对应题目。")

    return spec("B 说明", "F", "考纲说明条目。")


def main():
    raw = SRC.read_text()
    lines = raw.split("\n")
    out = []
    trace = []
    n = 0
    level = 1
    chapter = ""
    sub = ""
    appendix = False
    in_p3 = False
    in_p2 = False
    chapter_seen = False

    for idx, line in enumerate(lines):
        m = re.match(r"^(#{1,5}) (.*)$", line)
        if m:
            level = len(m.group(1))
            text = m.group(2)
            if level == 1:
                if text.startswith("附录 B"):
                    appendix = True
                    chapter = ""
                    sub = ""
                else:
                    appendix = False
            elif level == 2:
                chapter_seen = True
                chapter = text
                sub = ""
                in_p3 = False
                in_p2 = False
            elif level == 3:
                sub = text
            if "Paper 3" in text:
                in_p3 = True
            elif "Paper 2" in text or "Paper 1" in text:
                in_p3 = False
            if "Paper 2 – Listening" in text:
                in_p2 = True
            elif "Paper 1 – Reading" in text or "Paper 3 – Speaking" in text:
                in_p2 = False

            n += 1
            rid = f"R{n:03d}"
            s = classify(level, text, chapter if chapter_seen else "", sub, appendix, in_p3, in_p2)
            # heading path for trace
            path = " > ".join(x for x in ([chapter] if chapter else []) + ([sub] if sub and sub != text else []))
            out.append(line)
            out.append("")
            out.append(f"> **【{rid} · 考频校准】{s['priority']}｜来源：{s['sources']}** {s['note']}")
            for e in s["extra"]:
                out.append(">")
                out.append(f"> {e}")
            trace.append(dict(rev_id=rid, seq=n, level=level, section=chapter, heading=text,
                              priority=s["priority"], sources=s["sources"], note=s["note"],
                              heading_path=path, extra_count=len(s["extra"])))
            continue

        out.append(line)

    # ----- front matter inserted right after the H1 title (line 0) -----
    ao = M["ao"]
    fr = [
        "",
        "> **▲ FINAL NOTE (PREVIEW) · 考频定稿版** —— 本文件是 `ORIGIN_NOTE.md` 的考频修订预览：**原文零删除**，原文每个标题、编号、标签保持原样；修订全部以 `【Rxxx · 考频校准】` 块插在对应标题下（R001–R%03d，共 %d 处）。完整映射见 `REVISION_TRACE.md` / `revisions.csv`。" % (n, n),
        ">",
        "> **三类修订来源（下文标记）**：**F** = 考频（`06-frequency-in-exam/EXAM_FREQUENCY.md`；样本 0510 档案 58 场 / 478 qp，196 份被点名读写卷 / 497 条已记录写作任务）；**A** = Real AO2（`REAL_AO2_LIST.md`：374 条完整写作题 + 118 summary + 5 short paragraph，逐条带年份/卷号/题号）；**K** = Knowledge in Exam（`KNOWLEDGE_IN_EXAM_LIST.md`：题型→AO 标注与各场题材）。",
        ">",
        "> **考频置顶顺序（先练什么）**：",
        ">",
        "> | 层面 | 考频顺序（数字 = 已记录任务条数 / 出现次数） | 结论 |",
        "> |---|---|---|",
        "> | AO2 写作 | **W2 497 > W3 492 > W1 374 = W4 374**（被点名样本内覆盖率 100%；196 点名卷 / 190 含完整写作题卷） | 四条全考；W2/W3 高出的 123 条来自 summary 118 + short paragraph 5 |",
        "> | 写作体裁 | article 132 · summary 118 · informal email 111 · letter 75 · report 26 · review 20 · short paragraph 5 · essay 3 · 其余历史体裁 7 | **现行 2024–2026（34 条/17 卷）**：email 17；article 6；report 4；review 4；essay 3（letter/speech/account/nomination/short article 已不考） |",
        "> | 阅读 | R1 = R2 = R3 920 > R4 460（练习位，230 卷） | R1–R3 占 30/60 分；**R4 仅 E2/E4，15/60 分**（§3-Read-3 为 18 主题最低，50%） |",
        "> | 听力 | L1 = L2 = L3 1160 > L4 696（练习位，232 卷） | L1–L3 占 40/40 分；**L4 仅 E2/E4/E5，24/40 分**（60%） |",
        "> | 口语 | 考纲 58/58 场（档案 57/58 场有材料） | 40 分；0510 **separately endorsed**（0% 总评），0511 计 25% |",
        "> | 跨主题主链 | summary（§3-Read-4 → §3-Write-3＋§3-Write-4，118 条）→ short paragraph（5 条）→ informal email（§3-Write-5＋§3-Write-1＋§3-Write-3）→ 正式扩展写作（加 §3-Write-2；全历史含旧格式 263 条/190 卷，现行四体裁 17 条/17 卷） | 顺序按所依托 AO2 考频：W2 497 → W3 492 |",
        ">",
        "> **三类标记图例**：`P1 高频 / 最高频·必练`、`P2 常考`、`P3 低频·控制投入`、`S 单独认证（考）`、`X 非考核内容（说明/考务）`、`B 框架依据 / 0511 对照`。",
        ">",
        "> **口径声明（本前言对应修订 R001）**：考纲 §3 的 Content 行**没有小数编号**，`§3-Read-1…4 / §3-Write-1…5 / §3-Listen-1…4 / §3-Speak-1…5` 是本流程按出现顺序添加的位置号（非考纲原有编号）；原笔记的标签用法与 p.31 的分层声明逐字保留未改。",
        "",
    ]
    out = [out[0]] + fr + out[2:]  # replace the single blank after H1 with the front matter

    # ----- revision note for the H1 row: append front-matter marker wording to trace -----
    trace[0]["note"] = "插入考频定稿版前言：三类来源、考频置顶顺序表、标记图例；原文零删除，R001–R%03d 共 %d 处插入式校准。" % (n, n)
    trace[0]["action"] = "insert_front_matter_and_markers"

    final = "\n".join(out)
    (OUTDIR / "FINAL_NOTE_PREVIEW.md").write_text(final)

    # ----- trace CSV -----
    with (OUTDIR / "revisions.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["rev_id", "seq", "level", "section", "heading",
                                          "heading_path", "priority", "sources",
                                          "source_legend", "note", "extra_count"])
        w.writeheader()
        fields = ["rev_id", "seq", "level", "section", "heading", "heading_path",
                  "priority", "sources", "source_legend", "note", "extra_count"]
        for r in trace:
            row = {k: r.get(k, "") for k in fields}
            row["source_legend"] = "F=Frequency in exam; A=REAL AO2; K=Knowledge in Exam"
            row["heading_path"] = (r["heading_path"].replace(" > ", "/")
                                   if r["heading_path"] else r["section"])
            w.writerow(row)

    # ----- trace markdown -----
    groups = {}
    for r in trace:
        groups.setdefault(r["priority"], []).append(r)
    md = ["# Revision Trace — FINAL NOTE (PREVIEW)", "",
          f"> 基于 `ORIGIN_NOTE.md`（{len(lines)} 行 / {n} 个标题）生成 `FINAL_NOTE_PREVIEW.md`。**插入式修订 {n} 处（R001–R{n:03d}），零删除、零改写原文**；原文标题序列与文本逐字保留。",
          "> 来源代码：**F** = Frequency in exam（考频）；**A** = Real AO2；**K** = Knowledge in Exam。",
          "> 机器可读：`revisions.csv`（每行一处修订：rev_id / heading / priority / sources / note）。", "",
          "## 1. 修订类型汇总", "",
          "| 优先级 / 类型 | 处数 | 含义 |", "|---|---:|---|"]
    desc = {
        "P1 最高频": "最高频必练（AO2 W2/W3 与写作五主题、E5/E6）",
        "P1 最高频·必练": "最高频必练（Exercise 5/6 写作槽位）",
        "P1 高频": "高频（每条试卷必考或占主要分值的 AO/题目）",
        "P1 高频·主战场": "Paper 1 主战场",
        "P1 高频·框架": "AO 框架（AO2 置顶导读）",
        "P2 常考（输入体裁）": "输入体裁术语（非独立考点）",
        "P3 低频·控制投入": "低频，控制投入但不可放弃（R4 / L4 及对应 §3 主题）",
        "S 单独认证（考）": "口语：考纲 58/58 场必考（档案 57/58 场有材料），但 0510 单独认证不计总评",
        "X 非考核内容（说明）": "非考核说明（§1、§2 aims/overview、附录 CEFR）",
        "X 非考核内容（说明/考务）": "§5 行政/考务说明，真题不考",
        "X 非考核内容（考务）": "口试考务流程，非题目",
        "B 框架依据": "考纲框架/权重依据（非题目但界定样本）",
        "B 0511 对照": "0511 附录对照（同卷同频；权重不同）",
        "B 说明": "考纲说明条目",
        "B 框架": "章标题/框架说明（非题目）",
        "P1/P2 考频条目": "§4 评估细节条目",
        "总纲": "H1 前言与系列说明",
        "说明·非考核": "口径/CEFR 说明",
    }
    for k, v in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        md.append(f"| {k} | {len(v)} | {desc.get(k, '')} |")
    md.append(f"| **合计** | **{n}** | |")
    md += ["", "## 2. 高影响修订（正文插入的实质校准段落）", "",
           "以下条目除定位说明外，还在正文插入「真题实际措辞 / 考例」，即从教材式释义改为试卷式措辞。", "",
           "| 修订 | 位置（原标题） | 来源 | 实质改动（写入正文的新信息） |", "|---|---|---|---|"]
    for r in trace:
        if r["extra_count"] > 0:
            md.append(f"| {r['rev_id']} | {r['heading'][:110]} | {r['sources']} | {r['note']} |")
    md += ["", "## 3. 全量修订账本（R001–R%03d）" % n, "",
           "| 修订 | 原标题（逐字保留） | 优先级 | 来源 | 内容 |", "|---|---|---|---|---|"]
    for r in trace:
        md.append(f"| {r['rev_id']} | {r['heading']} | {r['priority']} | {r['sources']} | {r['note']} |")
    md += ["", "## 4. 未删除声明", "",
           "- ORIGIN NOTE 112 个标题（含 101 个正文标题 + 附录 B 11 个标题）全部按原顺序、原文本保留。",
           "- 原文正文内容零删除；增补均为块引用（`>`）插入在对应标题之下，原 `原文 / 释义 / 对应 / 术语` 段落逐字未改。",
           "- Core / Supplement 口径未改：本考纲没有这两个标签；原笔记标签（Content/Examples、assessed/not assessed、AO1–AO4、R/W/L/S、separately endorsed、suggested rather than prescribed）逐字保留。"]
    (OUTDIR / "REVISION_TRACE.md").write_text("\n".join(md) + "\n")

    print("headings", n, "final lines", len(out))
    print("priorities", {k: len(v) for k, v in groups.items()})


if __name__ == "__main__":
    main()
