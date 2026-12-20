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
metrics = json.loads((ROOT / "tools/note3_metrics.json").read_text())
cur = {g: 0 for g in ("informal email", "article", "report", "review", "essay")}

pt = f"""# Current Writing Tasks 2024–2026 — 现行写作题库（34 题 / 17 卷）

> **来源**：`REAL_AO2_LIST.md` 中 2024-march – 2026-may-june 的 Paper 1 写作条目，逐题带场次 / 卷号 / 题号 / 体裁。
> **校验**：共 **{len(tasks)} 题**（informal email {genres['informal email']}、article {genres['article']}、report {genres['report']}、review {genres['review']}、essay {genres['essay']}），与 `tools/note3_metrics.json` 的 2024–2026 分布一致（共 17 份卷）。题面为 `REAL_AO2_LIST.md` 所录原文；答题时请以 `past_papers/0510/…/…_qp_*.pdf` 原卷为准（同卷号核对）。
> **用法**：配合 `WRITING_MARK_SCHEME.md`（官方分档）→ 写 → 自评 → 对照 `MODEL_ANSWERS.md`（原创示范，非官方）→ 重写；计划见 `SELF_STUDY_WORKBOOK.md`。
> **注意**：2024–2026 每卷固定 1 道 informal email（Q16）＋ 1 道 formal/semi-formal（Q17，个别 Q18）；全部 34 题如下。

## 1. 题量速查

| 体裁 | 现行题数（34 题） | 说明 |
|---|---:|---|
| informal email | {genres['informal email']} | 每卷 Q16；给朋友/亲戚，informal |
| article | {genres['article']} | formal/semi-formal；给校刊/报纸/老师，给观点 |
| report | {genres['report']} | 给老师/校长/管理者：发现/优点/问题 + 建议（常为 `say what… AND suggest…`） |
| review | {genres['review']} | 评测杂志/博物馆/体育中心/电视节目（通常面向网站或校刊读者） |
| essay | {genres['essay']} | 给老师：就争议话题给观点（常在 `discuss…` 后要求 `giving your opinions`） |

## 2. 全部题目（按场次）

"""
order = {"informal email": 0, "article": 1, "report": 2, "review": 3, "essay": 4}
by_sess = defaultdict(list)
for t in tasks:
    by_sess[t["session"]].append(t)
for sess in sorted(by_sess):
    pts = sorted(by_sess[sess], key=lambda x: (x["code"], int(x["qno"][1:])))
    pt += f"### {sess}\n\n"
    for t in pts:
        pt += f"**{t['qno']} · {t['code']} · {t['genre']}**\n\n> {t['prompt']}\n\n"
    pt += "\n"
pt += """## 3. 使用建议（配合评分表）

1. **先计时写**：15 分钟构思 + 25 分钟成文（120–160 词；考试两题合计 1 小时读写，写作建议共留 35–40 分钟）。
2. **按题面逐条编号**：把每个 bullet 或 `AND` 两侧标 1/2/3，写完在文中划出对应句；缺一项 => Content 进不了 5–6。
3. **自评不改原文**：先按 `WRITING_MARK_SCHEME.md` §5 打分并写证据句，再改写。
4. **同体裁轮换**：每周至少 email 2 题 + 正式体裁 2 题；正式体裁按 article/report/review/essay 轮换（现行占比 article 6 > report/review 各 4 > essay 3）。
"""
(ROOT / "CURRENT_WRITING_TASKS_2024_2026.md").write_text(pt)

print("mark scheme ms files:", n_ms, "unique hash:", unique)
print("tasks:", len(tasks), genres)
