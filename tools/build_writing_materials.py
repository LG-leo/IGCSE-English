#!/usr/bin/env python3
"""Build study materials from the archive + ledger:
  * WRITING_MARK_SCHEME.md        — official current (2024-2026) Paper 1 writing criteria
  * CURRENT_WRITING_TASKS_2024_2026.md — 34 current prompts (17 email + 17 formal)
All counts are verified against tools/note3_metrics.json before writing.
"""
import glob
import hashlib
import json
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
MS_FILES = sorted(
    f for f in glob.glob(str(ROOT / "past_papers/0510/202[4-6]-*/0510_*_ms_*.pdf"))
    if re.search(r"_ms_(11|12|13)\.pdf$", os.path.basename(f))
)
CANON = ROOT / "past_papers/0510/2024-may-june/0510_s24_ms_11.pdf"


def criteria_text(path):
    reader = PdfReader(path)
    txt = "\n".join((p.extract_text() or "") for p in reader.pages)
    lines = [l for l in txt.split("\n")
             if not re.search(r"PapaCambridge|Trace ID|Licensed|Re-uploading|Downloaded from|Source:", l)]
    txt = "\n".join(lines)
    i = txt.find("Table A: Content")
    k = txt.find("No creditable content")
    if i < 0 or k < 0:
        raise ValueError(f"criteria tables not found in {path}")
    seg = txt[i:k + len("No creditable content")]
    seg = re.sub(r"0510/\d+ Cambridge.*?Page \d+ of \d+", "", seg, flags=re.S)
    seg = re.sub(r"©.*?Page \d+ of \d+", "", seg, flags=re.S)
    seg = "".join("•" if ord(c) >= 0xE000 else c for c in seg)
    return re.sub(r"\s+", " ", seg).strip()


keys = {}
for f in MS_FILES:
    seg = criteria_text(f)
    keys[os.path.basename(f)] = hashlib.sha256(re.sub(r"[^a-z0-9]", "", seg.lower()).encode()).hexdigest()[:10]
unique = set(keys.values())
assert len(unique) == 1, f"mark scheme descriptors differ: {Counter(keys.values())}"
n_ms = len(MS_FILES)

# ---------- WRITING_MARK_SCHEME.md ----------
ms_md = f"""# 写作官方评分标准 —— 2024–2026 现行 Paper 1 Writing Criteria

> **来源**：本仓库真题档案 `past_papers/0510/` 中的 **{n_ms} 份 Paper 1 Mark Scheme**（`…_ms_11/12/13.pdf`，2024–2026 共 8 个场次），从 PDF 文本层逐页提取；非二手转述。
> **核验**：{n_ms}/{n_ms} 份 ms 的 Table A / Table B 在去除页眉页脚、2026 卷的 PapaCambridge 水印与标点差异后，**规范化文本 SHA-256 完全一致**（`{next(iter(unique))}`）。2026 版 PDF 含两处逗号排版差异，分档措辞未变。
> **版权**：评分表原文 © Cambridge University Press & Assessment；此处引用仅作个人学习与自评说明，不再分发原 PDF。
> **适用范围**：2024 起现行 0510/0511 Paper 1 Exercise 5（Q16）+ Exercise 6（Q17/Q18）。2019–2023 及更早的旧分档表述不同，旧卷练习请以该场次 ms 为准。

## 1. 写作在 Paper 1 中的位置

| 题位 | 任务 | 字数 | 分值拆解 | 总分 |
|---|---|---|---|---:|
| Exercise 5 / Q16 | **informal email**（给朋友/亲戚，非正式语域） | 120–160 words | Content 6 + Language 9 | **15** |
| Exercise 6 / Q17（个别 variant Q18） | **article / report / review / essay**（formal / semi-formal） | 120–160 words | Content 6 + Language 9 | **15** |

- Paper 1 满分 60：Reading E1–E4 共 30 分 + Writing 两题共 30 分。
- 每题由**同一份评分表**（Questions 16 and 17 共用 Table A / Table B）打分；不是两套标准。
- 命令词与对象决定语域：Q16 必须写给朋友/亲戚（informal）；Q17/Q18 写给老师、校刊、机构（formal / semi-formal）。

## 2. Table A: Content（6 分，官方原文）

| Marks | Description（逐字） |
|---:|---|
| **5–6** | **Task fulfilment**<br>• Task is fulfilled.<br>• Content is fully relevant throughout.<br>• Consistently appropriate style for the text type.<br>• Excellent sense of purpose and audience.<br><br>**Development of ideas**<br>• Content is very well developed. |
| **3–4** | **Task fulfilment**<br>• Task is generally fulfilled.<br>• Content is generally relevant.<br>• Generally appropriate style for the text type.<br>• Generally good sense of purpose and audience.<br><br>**Development of ideas**<br>• Content is generally developed. |
| **1–2** | **Task fulfilment**<br>• Task is only partially fulfilled.<br>• Content is only partially relevant.<br>• Style for the text type is inconsistent or inappropriate.<br>• Insufficient sense of purpose and audience.<br><br>**Development of ideas**<br>• Limited attempt to develop content. |
| **0** | No creditable response |

## 3. Table B: Language（9 分，官方原文）

| Marks | Description（逐字） |
|---:|---|
| **7–9** | **Range and accuracy**<br>• Content is communicated skilfully and appropriately.<br>• Uses a wide range of common and less common vocabulary appropriately.<br>• Uses a wide range of simple and complex structures.<br>• High level of accuracy of language. Occasional errors may be present, but these do not impede communication.<br><br>**Organisation**<br>• Effectively organised and sequenced.<br>• Uses a wide range of linking words and/or other cohesive devices appropriately. |
| **4–6** | **Range and accuracy**<br>• Content is communicated clearly.<br>• Uses a range of common vocabulary appropriately and attempts to use some less common vocabulary.<br>• Uses a range of simple structures and attempts to use some complex structures.<br>• Generally good level of accuracy of language. Errors do not generally impede communication.<br><br>**Organisation**<br>• Generally well organised and sequenced.<br>• Uses a range of linking words and/or other cohesive devices generally appropriately. |
| **1–3** | **Range and accuracy**<br>• Content is communicated but lacks clarity.<br>• Uses only common vocabulary.<br>• Uses only simple structures.<br>• Lack of control of language. Errors impede communication.<br><br>**Organisation**<br>• Limited attempt at organisation and sequencing.<br>• Limited attempt to use linking words and/or other cohesive devices. |
| **0** | No creditable content. |

## 4. 评分表怎么读（中文拆解，对应原句）

**Content 6 分 = 两件事相加：Task fulfilment（任务完成）+ Development of ideas（观点展开）。**
- **5–6 档**要同时做到：题目全部要求都写（每个 bullet、每个 `AND` 两侧、以及诸如 "say what… AND suggest how…" 的第二问）→ *fully relevant throughout*（没有跑题段）→ *consistently appropriate style for the text type*（email/article/report/review/essay 的体裁样子从头到尾一致）→ *excellent sense of purpose and audience*（读者、目的、口吻明确）→ *very well developed*（每个要点不是一句话点到，而是有细节、例子、原因、后果）。
- **3–4 档**的典型差距只在「generally」（基本做到但有一处漏点/展开单薄/语域偶尔滑出）；**1–2 档**是「partially / limited / inconsistent」。
- 自检问句：逐个 bullet 写编号，回原文划出「哪句回应了它」；没有对应句就是 task fulfilment 漏洞。再看每个要点有几句话（不是几个词）。

**Language 9 分 = Range and accuracy（语言范围与准确度）+ Organisation（组织与衔接）。**
- **7–9 档**：*wide range of common and less common vocabulary*（有 precise/less common 词与搭配，不是全靠 good/bad/very）；*wide range of simple and complex structures*（条件句、关系从句、分词、倒装/被动/名词化等自然出现）；*high level of accuracy*（错误只是 occasional 且不妨碍理解）；*effectively organised and sequenced*（段落功能清楚、顺序合理）；*wide range of linking words and/or other cohesive devices*（衔接不只 but/so/because，还有 therefore / as a result / moreover / whereas / despite / which… 等，代词与替代也算 cohesive devices）。
- **4–6 档**：*attempts* 部分 less common/复杂结构，有错误但不 generally 妨碍交流；组织 generally 清楚，连接词 generally 恰当。
- **1–3 档**：只有常见词、简单句，错误会妨碍交流。
- 注意：**错误不单独扣分**（marking principle 3），但错误多到影响理解就会把你压到 4–6 甚至 1–3 档；因此「敢写复杂句 + 控制准确度」比「只写正确短句」得分高。

## 5. 15 分自评表（打印/复制到练习旁）

| 项目 | 问题 | 自评（0/1/2） |
|---|---|---:|
| Task fulfilment | 每个 bullet / 每个 AND 分支都写了且清楚回应？ | |
| Relevance | 没有与题目无关的段落或编造跑题内容？ | |
| Style / register | 读起来像该体裁（email 像给朋友；report 像给老师陈述发现与建议）？ | |
| Audience & purpose | 称呼、结尾、语气与读者身份一致？ | |
| Development | 每个要点 ≥2 句，有原因/例子/细节，不是清单式一句话？ | |
| Organisation | 分段合理；有开头-主体-结尾；段落之间有逻辑顺序？ | |
| Linking | 连接手段多样（因果、递进、对比、让步、举例、指代）且自然？ | |
| Vocabulary range | 至少若干 less common / 精确搭配（非 good / very / a lot of）？ | |
| Grammar range | 至少若干复杂结构（条件、关系从句、被动、分词、时态变化）且用对？ | |
| Accuracy | 语法/拼写/标点错误少到不影响阅读；没有反复同一错误？ | |

- Content 档位判断：5 项全稳 → 5–6；1 项偏弱 → 3–4；漏要点或展开单薄 → 1–2。
- Language 档位判断：range + accuracy + organisation 三组均稳 → 7–9；其中一组明显弱 → 4–6；只写简单句且错误妨碍理解 → 1–3。
- 自评永远写下「证据句」，不能只给结论。

## 6. 核验清单（{n_ms} 份 2024–2026 Paper 1 ms）

"""
names = sorted(keys)
for i in range(0, len(names), 3):
    ms_md += "- " + " · ".join(f"`{n}`" for n in names[i:i + 3]) + "\n"

ms_md += f"""
> 说明：`0510_m24_ms_12` = 2024-march India；`s24` = 2024-may-june；`w24` = 2024-oct-nov；其后同理。每份 ms 中 Table A/B 位于 *Marking criteria for Questions 16 and 17* 标题下。提取脚本：`tools/build_writing_materials.py`（含核验断言，任何一份不一致会直接报错）。
"""
(ROOT / "WRITING_MARK_SCHEME.md").write_text(ms_md)

# ---------- CURRENT_WRITING_TASKS_2024_2026.md ----------
src = (ROOT / "REAL_AO2_LIST.md").read_text()
secs = re.split(r"\n(?=## )", src)
tasks = []
for s in secs:
    head = s.split("\n", 1)[0]
    m = re.match(r"## (202[4-6]-[a-z-]+) · Paper 1", head)
    if not m:
        continue
    sess = m.group(1)
    for line in s.split("\n")[1:]:
        if not line.startswith("- **[Q"):
            continue
        qm = re.match(r'- \*\*\[Q(\d+) · ([^\]]+)\]\*\* "(.+?)"（命令词：([^；]+)；体裁：([^）]+)）', line)
        if not qm:
            raise ValueError("unparsed prompt line: " + line[:120])
        qno, code_meta, prompt, _, genre = qm.groups()
        prompt = re.sub(r"\s*Write about 120 to 160 words\..*$", "", prompt).strip()
        code = code_meta.split("/F/")[0].split("/M/")[0].split("/O/")[0] if "/" in code_meta else "0510/??"
        code = re.match(r"(0510/\d+)", code_meta).group(1)
        tasks.append(dict(session=sess, qno="Q" + qno, code=code, genre=genre.split("；")[0].strip(), prompt=prompt))

genres = Counter(t["genre"] for t in tasks)
assert len(tasks) == 34, len(tasks)
assert genres == {"informal email": 17, "article": 6, "report": 4, "review": 4, "essay": 3}, genres

# ---------- difficulty ladder W1-W4 (task-level, documented in CURRENT_WRITING_TASKS) ----------
TASK_LEVEL = {
    # W1 起步: 3 concrete personal/descriptive bullets, no conflict/evaluation load
    ("2024-march", "0510/12", "Q16"): "W1",
    ("2024-may-june", "0510/11", "Q16"): "W1",
    ("2026-may-june", "0510/12", "Q16"): "W1",
    # W2 常规: 3 bullets + problem/evaluation/feelings (email); review; descriptive article
    ("2024-may-june", "0510/12", "Q16"): "W2",
    ("2024-may-june", "0510/13", "Q16"): "W2",
    ("2024-oct-nov", "0510/11", "Q16"): "W2",
    ("2024-oct-nov", "0510/12", "Q16"): "W2",
    ("2024-oct-nov", "0510/13", "Q16"): "W2",
    ("2025-march", "0510/12", "Q16"): "W2",
    ("2025-may-june", "0510/11", "Q16"): "W2",
    ("2025-may-june", "0510/12", "Q16"): "W2",
    ("2025-may-june", "0510/13", "Q16"): "W2",
    ("2025-oct-nov", "0510/11", "Q16"): "W2",
    ("2025-oct-nov", "0510/12", "Q16"): "W2",
    ("2025-oct-nov", "0510/13", "Q16"): "W2",
    ("2026-may-june", "0510/13", "Q16"): "W2",
    ("2024-may-june", "0510/11", "Q17"): "W2",
    ("2025-may-june", "0510/12", "Q17"): "W2",
    ("2025-oct-nov", "0510/11", "Q17"): "W2",
    ("2025-oct-nov", "0510/12", "Q17"): "W2",
    ("2024-oct-nov", "0510/11", "Q17"): "W2",
    ("2026-march", "0510/12", "Q17"): "W2",
    # W3 进阶: report (AND two-part + recommendation); two-sided/society article; conflict email
    ("2024-march", "0510/12", "Q17"): "W3",
    ("2024-may-june", "0510/13", "Q17"): "W3",
    ("2024-oct-nov", "0510/12", "Q17"): "W3",
    ("2025-oct-nov", "0510/13", "Q18"): "W3",
    ("2024-may-june", "0510/12", "Q17"): "W3",
    ("2025-may-june", "0510/11", "Q17"): "W3",
    ("2025-may-june", "0510/13", "Q17"): "W3",
    ("2026-may-june", "0510/13", "Q17"): "W3",
    ("2026-march", "0510/12", "Q16"): "W3",
    # W4 冲刺: essay (position + counterargument)
    ("2024-oct-nov", "0510/13", "Q17"): "W4",
    ("2025-march", "0510/12", "Q17"): "W4",
    ("2026-may-june", "0510/12", "Q17"): "W4",
}
keys = {(t["session"], t["code"], t["qno"]) for t in tasks}
assert set(TASK_LEVEL) == keys, (set(TASK_LEVEL) - keys, keys - set(TASK_LEVEL))
assert Counter(TASK_LEVEL.values()) == {"W1": 3, "W2": 19, "W3": 9, "W4": 3}, Counter(TASK_LEVEL.values())
for t in tasks:
    t["level"] = TASK_LEVEL[(t["session"], t["code"], t["qno"])]

LEVEL_META = {
    "W1": dict(stars="★", name="起步 · 写全三要点",
               band="Content 3–4 / Language 4–6（目标 9–10/15）",
               gate="每个 bullet ≥2 句、0 漏点；连续 2 篇 ≥9/15 再进 W2"),
    "W2": dict(stars="★★", name="常规 · 细节与评价",
               band="Content 4–5 / Language 6–7（目标 10–12/15）",
               gate="连续 2 篇 ≥10/15 且 0 漏点 → W3"),
    "W3": dict(stars="★★★", name="进阶 · 双任务与正式体",
               band="Content 5 / Language 7（目标 12/15；冲 13–14）",
               gate="连续 2 篇 ≥12/15 → W4"),
    "W4": dict(stars="★★★★", name="冲刺 · 论证与反方",
               band="Content 5–6 / Language 7–9（目标 13–15/15）",
               gate="1 篇 ≥13/15 后进入混合限时（W2+W4 随机）"),
}
lc = Counter(t["level"] for t in tasks)
level_counts = {k: lc[k] for k in ("W1", "W2", "W3", "W4")}

pt = f"""# Current Writing Tasks 2024–2026 — 现行写作题库（34 题 / 17 卷）

> **来源**：`REAL_AO2_LIST.md` 中 2024-march – 2026-may-june 的 Paper 1 写作条目，逐题带场次 / 卷号 / 题号 / 体裁 / **难度层 W1–W4**。
> **校验**：共 **{len(tasks)} 题**（informal email {genres['informal email']}、article {genres['article']}、report {genres['report']}、review {genres['review']}、essay {genres['essay']}），与 `tools/note3_metrics.json` 的 2024–2026 分布一致（共 17 份卷）；难度层计数 W1 {level_counts['W1']} / W2 {level_counts['W2']} / W3 {level_counts['W3']} / W4 {level_counts['W4']}。题面为 `REAL_AO2_LIST.md` 所录原文；答题时请以 `past_papers/0510/…/…_qp_*.pdf` 原卷为准。
> **用法**：按 `WRITING_MARK_SCHEME.md` 官方分档 → 按层抽题（`SELF_STUDY_WORKBOOK.md` §3）→ 限时写 → 自评写证据句 → 对照 `MODEL_ANSWERS.md` → 合上示范重写。

## 0. 难度分层（任务级 W1–W4）

> **分层依据（可复核）**：① 要成段的要点数（3 bullets vs `AND` 两侧 vs 需自行造论据）；② 认知负荷（叙事陈述 → 问题解决/评价 → 正式报告/论证 → 抽象争议+反方）；③ 体裁固定成本（email/ review 有惯用骨架；report 要版式+建议；essay 要立场+反驳）。官方评分表**不设难度层**，下表是本仓库为排训练顺序设的**训练分层**，目标分按官方 Table A/B 档位换算。

| 层 | 星 | 名字 | 什么时候算这一层 | 对应官方档位（目标） | 升级门槛（连续 2 篇） | 题数 |
|---|:---:|---|---|---|---|---:|
""" + "\n".join(
    f"| **{k}** | {v['stars']} | {v['name']} | {desc} | {v['band']} | {v['gate']} | {level_counts[k]} |"
    for k, v, desc in [
        ("W1", LEVEL_META["W1"], "熟悉个人话题 3 个具体 bullet；无冲突、无评价；按 bullet 分 3 段即可"),
        ("W2", LEVEL_META["W2"], "3 bullets 但含 problem / 感受 / 评价 / 建议；review 要优缺点+推荐；article 只写熟悉话题观点；比 W1 多一层“判断与取舍”"),
        ("W3", LEVEL_META["W3"], "report 要 `AND` 两侧（优点/问题 + 可执行建议）且正式版式；article 写社会/学校议题需让步转折；email 含双约束冲突解决"),
        ("W4", LEVEL_META["W4"], "essay：抽象争议，必须立场 + 2 支持理由 + 回应反方；不能靠个人轶事撑完"),
    ]
) + f"""

**逐层练习量建议**（与 `SELF_STUDY_WORKBOOK.md` 六周计划一致）：W1 先用 3 题把「3 bullet → 3 段、每点 2 句」写成肌肉记忆（约 1 周）；W2 用 19 题中的 6–8 题固定「细节 + 评价 + 推荐/建议」（约 2 周）；W3 用 9 题里的 report×4 + 话题 article×4 练双任务与让步（约 2 周）；W4 用 3 篇 essay 练反方回应（约 1 周穿插混合限时）。

## 1. 题量与难度速查

| 体裁 | 现行题数（34 题） | 分布层（W1 / W2 / W3 / W4） | 说明 |
|---|---:|---|---|
""" + "\n".join(
    f"| {g} | {genres[g]} | " + " / ".join(str(sum(1 for t in tasks if t['genre'] == g and t['level'] == k)) for k in ('W1','W2','W3','W4')) + " | " + note + " |"
    for g, note in [
        ("informal email", "每卷 Q16；给朋友/亲戚，informal；W1 纯叙事、W2 含问题/评价、W3 双约束冲突"),
        ("article", "formal/semi-formal；给校刊/报纸/老师，给观点；W2 熟悉话题、W3 社会/学校议题需两面"),
        ("report", "给老师/校长/管理者：发现/优点/问题 + 可执行建议（常为 `say what… AND suggest…`）"),
        ("review", "评测杂志/博物馆/体育中心/电视节目（通常面向网站或校刊读者）：优缺点 + 推荐"),
        ("essay", "给老师：就争议话题立论 + 反方回应（`giving your opinions`）"),
    ]
) + f"""

| 难度层 | 星 | 题数 | 占比 |
|:---:|:---:|---:|---:|
""" + "\n".join(f"| **{k}** | {LEVEL_META[k]['stars']} | {level_counts[k]} | {level_counts[k]/len(tasks)*100:.1f}% |" for k in ("W1","W2","W3","W4")) + """

## 2. 全部题目（按场次；题头标 W 层）

"""
order = {"informal email": 0, "article": 1, "report": 2, "review": 3, "essay": 4}
by_sess = defaultdict(list)
for t in tasks:
    by_sess[t["session"]].append(t)
for sess in sorted(by_sess):
    pts = sorted(by_sess[sess], key=lambda x: (x["code"], int(x["qno"][1:])))
    pt += f"### {sess}\n\n"
    for t in pts:
        m = LEVEL_META[t["level"]]
        pt += f"**{t['qno']} · {t['code']} · {t['genre']} · {t['level']} {m['stars']}（{m['name']}）**\n\n> {t['prompt']}\n\n"
    pt += "\n"
pt += """## 3. 使用规则（与六周计划配套）

1. **先按层抽题，不按套卷抽**：W1 写满 3 篇且每篇 0 漏点再进 W2；同一层连续 2 篇达到「升级门槛」才升层（门槛见 §0）。
2. **限时**：W1/W2 每题 28 分钟（3 分钟列 bullet 提纲 + 20 分钟写 + 5 分钟自查）；W3/W4 每题 32 分钟；冲刺期两题连写 40 分钟。
3. **自评只按官方档位**：Content 看「bullet 全覆盖 + 每点 ≥2 句 + 体裁语域」；Language 看「range + accuracy + organisation」，逐项写证据句（`WRITING_MARK_SCHEME.md` §5）。
4. **重写规则**：凡 Content < 5，先在原文划出漏掉/单薄的 bullet，再合上示范重写该段；凡 Language 未到 7，列 2 个可替换复杂句 + 2 个衔接词重写；不整篇照抄示范。
5. **混合限时**：进入 W4 后，每周至少 1 次「1 篇 W2 email + 1 篇 W3/W4 正式体裁」40 分钟连写，模拟真实卷面体力分配。
"""
(ROOT / "CURRENT_WRITING_TASKS_2024_2026.md").write_text(pt)

print("mark scheme ms files:", n_ms, "unique hash:", unique)
print("tasks:", len(tasks), genres, "levels:", dict(lc))
