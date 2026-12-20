# IGCSE English as a Second Language（0510 / 0511）备考仓库

### [制作所有IG/AP类REPO流程文档](https://github.com/LG-leo/LG-leo/blob/main/self-study.md)

一份**可执行的备考系统**：三条主线——**写作**（官方分档 + 34 题 W1–W4 分层 + 6 篇示范 + 6 周计划 + 自评/重写闭环）、**阅读**（R-L1–R-L4 分层 + wpm/定位/限时 + 17 卷六周）、**听力**（L-L1–L-L4 分层 + 倍速/语速 + 18 套六周）——外加考纲笔记、考频命题地图与本地历年真题档案（85 场、2,200 份 PDF）。**口语不做**（需真人互动）。

- **科目**：Cambridge IGCSE English as a Second Language — **0510**（Speaking Endorsement）与 **0511**（Count-in Speaking）
- **考纲版本**：2024–2026（`637160-2024-2026-syllabus.pdf` / `637163-2024-2026-syllabus.pdf`）
- **真题范围**：0510 2002-nov – 2026-may-june（58 场）；0511 2011-jun – 2026-may-june（27 场）

> 本仓库不承诺分数；它提供的是可验证的材料与训练闭环。写作可独立练到有据可查的自评；口语需要搭档；真题档案需遵守版权（见 `past_papers/README.md`）。

---

## 1. 从这里开始（按目标选入口）

| 你想做的事 | 打开 |
|---|---|
| **练写作、拿分数**（主线 1） | `WRITING_MARK_SCHEME.md` → `CURRENT_WRITING_TASKS_2024_2026.md`（34 题，W1–W4 分层）→ 写 → `MODEL_ANSWERS.md` → `SELF_STUDY_WORKBOOK.md`（六周按层推进） |
| **练阅读**（主线 2） | `READING_TRACK.md`（R-L1–R-L4、150–220 wpm、定位 ≤15–45 秒、E1–E4 限时、17 卷 Set A–D + 六周计划） |
| **练听力**（主线 3） | `LISTENING_TRACK.md`（L-L1–L-L4、0.85×–1.1× 倍速、E1–E5 分项达标、18 套六周；音频说明与 `fetch_audio.py`） |
| 搞清「考纲到底考什么、怎么被真题考」 | `ORIGIN_NOTE.md`（考纲逐节笔记）、`AO2_SYLLABUS` 系列（`04-ao2-read-from-syllabus/`） |
| 看哪类题/哪个技能最常考 | `06-frequency-in-exam/EXAM_FREQUENCY.md`（AO2 考频）、`07-frequency-of-topic-in-exam/TOPIC_FREQUENCY.md`（18 主题）、`08-cross-topic/CROSS_TOPIC_MAP.md`（跨主题组合）；交付表在 `09/10/11-*` |
| 口语（Paper 3） | 本仓库**不做**口语训练线（需真人搭档与即时反馈）；考纲与评分标准见 `ORIGIN_NOTE.md` §4 与 `04-*` |
| **把难度对标雅思**（IELTS BASE） | `IELTS_BASE_READING.md`（词量/题量/定位/用时，17 卷 QP 实测）、`IELTS_BASE_WRITING.md`（题面/字数/语法/用时，34 题 + ms 分档）、`IELTS_BASE_LISTENING.md`（词量/播放次数/答案形态 + **雅思分数需求**，18 套） |
| 找真题、答案、原文 | `past_papers/`（先读 `past_papers/README.md` 与 `past_papers/INDEX.md`） |
| 复核数据口径与已知缺口 | `AUDIT_REPORT.md`、`AUDIT_FIX_RECORD.md`、`FLOW_RUN.md`、`FLOW_RUN_NOTE4.md` |

**写作最短闭环（25–45 分钟）**：读评分表（5 分钟）→ 从题库抽 1 题限时写 120–160 词（25 分钟）→ 按评分表逐项写证据句自评（10 分钟）→ 对照同体裁示范只取结构/2–3 个句型 → 合上示范重写。计划与模板见 `SELF_STUDY_WORKBOOK.md`。

---

## 2. 仓库资产清单

### 2.1 三条训练主线（本次新增）

| 文件 | 内容 | 来源 / 校验 |
|---|---|---|
| `WRITING_MARK_SCHEME.md` | 2024–2026 现行 Paper 1 Writing 官方分档：**Table A Content（6 分）** 与 **Table B Language（9 分）** 逐条原文 + 中文拆解 + 自评表 | 从 `past_papers/0510/` 的 **17 份** Paper 1 ms（`ms_11/12/13`，2024–2026）提取；17/17 规范化文本哈希一致（2026 版含水印与两处逗号差异，分档措辞相同） |
| `CURRENT_WRITING_TASKS_2024_2026.md` | **34 道现行写作真题**（17 卷）：informal email 17、article 6、report 4、review 4、essay 3；逐题带场次 / 卷号 / 题号 / 体裁 / 题面 + **难度层 W1–W4**（W1 3 / W2 19 / W3 9 / W4 3，含目标档与升级门槛） | 取自 `REAL_AO2_LIST.md`；题量、体裁分布与层计数由脚本断言 |
| `MODEL_ANSWERS.md` | **6 篇原创示范**（email ×2、article、review、report、essay），逐篇标注 bullet 覆盖、分档依据、可迁移句型 | 对应真实 2024–2026 题面；**非官方范文**，仅作一种可达写法 |
| `SELF_STUDY_WORKBOOK.md` | **写作主线**：6 周 × 每周 4 次按 W 层推进的计划、45–60 分钟流程、五体裁速查、自评表、错误日志、进度表 | 与评分表、题库 W 层、示范互相引用 |
| `READING_TRACK.md` | **阅读主线**：E1–E4 结构（30 分）、R-L1–R-L4 级别（目标分/通读 150→220 wpm/定位 45→15 秒/限时 55→38 min）、题型打法、17 卷 Set A–D 与六周计划、错误码 | 据 2024–2026 现行卷 `qp` + `ms` 结构与分值核对；级别为训练标尺（非官方等级线） |
| `LISTENING_TRACK.md` | **听力主线**：E1–E5 结构（40 分）、L-L1–L-L4 级别（17–20 → 33–40/40；0.85×→1.1×；≈85→110 wpm 折算；分项达标表）、播放两遍规则、18 套六周、错误码 + 音频说明 | 18 份现行 `qp`/`qr`/`ms`；转写稿原始文本层中位约 4,275.5 词/套（净语音 3,537 词）；音频 0 个（拉取方法见 §2.3） |
| `tools/build_writing_materials.py` | 生成评分标准与题库的脚本（含核验断言） | 可复跑；`pypdf` 读取 ms/qp |

> 写作四件套补上此前缺失的三块：**分档标准**（不再只躺在 ms PDF 里）、**现行题量化的练习池（带 W1–W4 难度层）**、**写后自评—对照—重写闭环**；`READING_TRACK.md` 与 `LISTENING_TRACK.md` 把同一套「分级 → 限时 → 对 ms → 证据句/错误码 → 重做」推广到阅读与听力，三条线各有独立级别与六周计划；**口语不做**。

### 2.2 考纲与考频（Note 3 / Note 4 flow 产物）

| 路径 | 内容 |
|---|---|
| `ORIGIN_NOTE.md` | 考纲笔记正文（101 标题）+ 附录 B（0511 与 0510 逐页对照）；配套 `ORIGIN_NOTE_PREVIEW.md` |
| `syllabus_whole.md` / `syllabus_whole_0511.md` | 两份考纲 PDF 的文本层（本地生成，已 gitignore） |
| `04-ao2-read-from-syllabus/AO2_SYLLABUS.md` | AO2 = Writing，W1–W4 逐字引自考纲 p.9 |
| `05-ao2-fixed-by-real-paper/AO2_FIXED_BY_REAL_PAPER.md` | 真题如何考 W1–W4；考纲未列但真题提出的要求（summary、short paragraph、语域二分等） |
| `06-frequency-in-exam/EXAM_FREQUENCY.md` + `exam_frequency_citations.csv` | AO2 考频账本：**497 条**已记录写作任务（374 完整写作题 + 118 summary + 5 short paragraph），1,737 行引用，`variant` 列区分同卷号 variant A/B |
| `07-frequency-of-topic-in-exam/TOPIC_FREQUENCY.md` | 考纲 §3 的 18 条 Content 主题考频（主题号 `§3-Read/Write/Listen/Speak-n`，避免与 AO 代码撞名） |
| `08-cross-topic/CROSS_TOPIC_MAP.md` | 按 AO2 考频排序的跨主题链接（summary / short paragraph / informal email / 正式扩展写作） |
| `09-*`、`10-*`、`11-*` | 两张考频表与跨主题图的交付版（md + csv） |
| `08-final-note-preview/FINAL_NOTE_PREVIEW.md` | Note 4 定稿预览：ORIGIN NOTE 插入式考频校准层（112 处，原文 908 行零删除）；检查见 `06-check-final-note-preview/CHECK_REPORT.md` |

### 2.3 本地真题档案 `past_papers/`（已 gitignore，不随仓库分发）

| 项 | 0510 | 0511 | 合计 |
|---|---:|---:|---:|
| 场次 | **58**（2002-nov – 2026-may-june） | **27**（2011-jun – 2026-may-june；无 2013、2014） | **85** |
| PDF | **1,338**（另有 1 个 ZIP） | **862**（另有 1 个 ZIP） | **2,200**（+2 ZIP） |
| 试卷 `qp` | 478 | 287 | 765 |
| 评分标准 `ms` | 450 | 285 | 735 |
| 听力原文 `qr` / `ts` | 104 / 14 | 93 / 12 | 197 / 26 |
| 口语材料 `rp` / `tn` / 其他 | 90 / 96 / `ir`,`in`,`ci` 各 1 | 70 / 67 / `sf` 1 | — |
| 考官报告 `er` / 等级阈值 `gt` | 53 / 50 | 21 / 26 | 74 / 76 |

- **来源、字节校验、27 份「替代副本」修复清单、文件名后缀对照**：全部写在 `past_papers/README.md`；逐场统计见 `past_papers/INDEX.md`。该文件是**档案索引与说明**（含缺口清单与文件名对照表），不是教材；练习与讲解见 §2.1 写作系统。
- **听力材料现状**：**有听力原文 223 份**（`qr` 197 + `ts` 26；0510 占 118 份：qr 104 + ts 14；0511 105 份：qr 93 + ts 12）；**音频未下载（库内 0 个）**——0510 共 189 个 MP3（约 6.1 GB）、0511 118 个（另 2 个 `.mp3.crdownload` 残档源站跳过）。需要音频时可运行可选脚本 `past_papers/tools/fetch_audio.py`（支持 `.part` 断点续传、跳过已存在文件，`--dry` 只列待下，`--code 0510|0511` 单选）。
- **评分标准现状**：`ms` 共 735 份以原始 PDF 存放；其中 2024–2026 的 **17 份 Paper 1 写作 ms** 的分档原文（Content / Language）已提取并核验到 `WRITING_MARK_SCHEME.md`；其他 paper 与旧格式分档仍以原 PDF 为准。
- **已知缺口**（详见 `past_papers/README.md` §五）：不含 Specimen 卷；0511 无 2013/2014 场次（官方仅 June / November，无 March 场）；档案内文件名保持 CAIE 原始命名；`past_papers/README.md` 附录有 2024 前后题号体系对照（2024+：`qp_1x` 读写、`qp_2x` 听力、`rp_3x` 口语）。

### 2.4 IELTS BASE 三专栏（本次新增：把难度摆到雅思基准旁）

| 文件 | 五个维度 | 实测要点（脚本 `tools/build_ielts_base.py` → `tools/ielts_base_metrics.json`） |
|---|---|---|
| `IELTS_BASE_READING.md` | context length · words · Question Difficulty · 答案难找到度 · time-need | 17 卷 QP：4 篇/卷、全卷中位 **2,165 词**（2,105–2,484，14/17 卷可测）、**15 题 / 30 答案点**、**90 秒/答案点**、题干实词**逐字命中率** E1 0.72 / E2 0.41 / E4 0.47、E1 答案**中位 1 词**（80 条，16 份 ms 可解析）；对照雅思 A 类 3 篇 2,150–2,750 词 / 40 题 / 60 min |
| `IELTS_BASE_WRITING.md` | length · words need · grammar · Question Difficulty-understand · time-need | 34 题（32 题题面可解析）：统一 **120–160 词**；题面中位 email **62** 词（3 bullet）/ formal **98** 词（17/17 带评论框）；Table B 9 分档 ↔ 雅思 GRA band；6 篇示范实测：139–158 词、**平均句长 15.0**、≥15 词长句 44–60%、从属结构 3.0 处/100 词；对照雅思 150/250 词 / 60 min |
| `IELTS_BASE_LISTENING.md` | 题量 · 词量 · 播放次数 · 答案形态 · **雅思分数需求** | 18 套：**40 题/40 分**、转写稿中位 **3,537 词**、**每段播两遍**（REPEAT 15–16 处/套）、**40/40 全为单字母答案**（不考拼写）；等级阈值中位 A 36 / B 33 / C 30 / D 26 / E 23 / F 20 / G 17；**C（30/40）≈ 雅思听力 6.0**（本栏判断，非换算） |

- **口径**：三栏一律标注「不是官方换算」；每个 band 折算都写方法与置信度，并单列「敏感性声明」（哪条假设一动，结论就翻转）。数据体检报告写在各文件 §0：3 篇正文版权抽页（`w24/13` E4、`w25/12` E1、`w25/13` E4）、2 份写作题面缺页（`w25/12`、`w25/13` 的 Q16）——**0511 同卷副本已核对，同样缺页、无法互补**；音频 0 个（语速无法定值）。
- **复算**：`python3 tools/build_ielts_base.py` 重算 JSON（含断言）；`--check` 校验三份文档里引用的 43 个关键数字。

### 2.5 流程与审计留痕

- `FLOW_RUN.md`（Note 3：考纲 → 考频 → 交付表）、`FLOW_RUN_NOTE4.md`（Note 4：定稿预览，8 节点）。
- `AUDIT_REPORT.md`（交付物审计发现）→ `AUDIT_FIX_RECORD.md`（逐项修复与复验）。
- 脚本：`tools/build_note3_frequency.py`（账本）、`tools/build_note4_final_preview.py`（定稿预览）、`tools/check_note4_preview.py`（4 项硬检：diff 仅插入、来源/证据映射、比例与合计复算）、`tools/build_writing_materials.py`（本次新增）。

---

## 3. 怎么用这套东西备考（写作主线）

1. **第 0 天（30 分钟）**：读 `WRITING_MARK_SCHEME.md` §2–§4；在 `CURRENT_WRITING_TASKS_2024_2026.md` 看 17 道 email 与 17 道正式体裁的分布。
2. **第 1–6 周**：照 `SELF_STUDY_WORKBOOK.md` §3 表走，每周 2 篇限时 + 1 次重写 + 1 次复盘；正式体裁按 article → review → report → essay 轮换。
3. **每篇的判分**：只用官方 Table A/B 档位描述与 §5 自评表；每项必须写「证据句」；不凭感觉给分。
4. **对照示范**：读 `MODEL_ANSWERS.md` 只抽结构骨架、衔接与 2–3 个可迁移句型；**不要背范文**，考官看的是回应题目。
5. **外部校准**：每 1–2 周找老师/同伴按同一张表复评 1 篇（见工作簿 §5）；自评与复评的分歧就是下一周重点。
6. **阅读保持**：只跑写作线时，每周 2 次 × 20 分钟做现行 Paper 1 的 E1–E4（工作簿 §7）；若把阅读当独立主线，改用 `READING_TRACK.md` 的六周计划（R-L1–R-L4，带速度与限时）。

**阅读主线（6 周）**：`READING_TRACK.md` — 从 E1+E3 细节（R-L1，150 wpm、E1+E3 ≤20 min）→ E1–E3（R-L2，175 wpm、≤27 min）→ 全卷（R-L3，200 wpm、≤45 min）→ 全卷 ≤38 min / ≥27 分（R-L4，220 wpm）；17 卷按 Set A–D 分六周，逐卷对同场 `ms` 记错误码。

**听力主线（6 周）**：`LISTENING_TRACK.md` — L-L1（0.85×，目标 17–20/40）→ L-L2（0.95×，21–26/40）→ L-L3（1.0× 考试原速，27–32/40）→ L-L4（1.1× 抗压 + 1.0× 模考，33–40/40）；18 套 2024–2026 卷按每周 3 套排满六周。**音频未下载（0 个）**：先用 `qr` 转写稿做预测/定位过渡，或运行 `past_papers/tools/fetch_audio.py --code 0510` 拉取原声后再练真实辨音。

---

## 4. 使用边界与口径说明（请随交付一起读）

- **考频数字是「已记录条目」的下界**，不是对 478 份读写/听力 PDF 的重新普查：覆盖 57 个场次、196 个点名卷号；档案共 230 份读写卷，其中 46 份未与账本卷号对齐（37 未逐条点名、3 提取失败、6 旧命名），另有约 42 卷 summary 未逐条列。覆盖率「100%」只指被点名样本内。明细见 `06-frequency-in-exam/EXAM_FREQUENCY.md` §1.1 与 `AUDIT_FIX_RECORD.md`。
- **阅读/听力主题次数**是现行结构等效值（卷数 × 练习位）；**口语**按考纲 58/58 场必考计，档案核对 57/58 场有口试材料（2003-june 缺）。
- **`MODEL_ANSWERS.md` 是原创示范，非 Cambridge 官方答案**；官方只发布 mark scheme 与 examiner report，不发布范文。示范用于对照分档，不是标准答案。
- **口语**：本仓库**不做**口语训练线；口语 25% 权重（仅 0511 计入总评；0510 为 separately endorsed）需要真人搭档/老师。
- **阅读/听力的级别与速度**（R-L1–R-L4、L-L1–L-L4、wpm、定位秒数、限时）均为本仓库训练标尺，不是 Cambridge 官方等级线或官方评分表；听力倍速与 wpm 折算依据转写稿中位约 4,300 词（含标注口径 **4,275.5** 词；净语音口径 **3,537** 词，两种口径与语速冲突见 `IELTS_BASE_LISTENING.md` §0）/ 约 44 分钟音频内容（50 分钟含 6 分钟转涂），用原声音频时以 1.0× 为考试原速。
- **写作反馈**：自评 + 重写能抓住要点遗漏、结构、明显语言错误；最终 band 仍以考官/教师判断为准。
- **IELTS BASE 三栏**：`IELTS_BASE_*.md` 里的 band 折算全是**本仓库推断**（方法、置信度、敏感性写在文内），IGCSE 与 IELTS 无官方换算，不得用于报考/签证；词量、题量、阈值、命中率等是可复算的实测数字（含 3 篇版权抽页与 2 份缺页的缺口声明）。
- **真题版权**：`past_papers/` 为本地个人学习档案，已写入 `.gitignore`，请勿再分发；`WRITING_MARK_SCHEME.md` 仅引用分档原文并注明版权归属。
- **口径与版本**：考纲 2024–2026；`ORIGIN_NOTE.md` 原文不含本次流程新增的 `§3-*` 位置号，定稿预览对原文零删除；历史审计与修复记录均保留在 `AUDIT_*.md`。

---

## 5. 顶层文件速查

| 文件 | 用途 |
|---|---|
| `WRITING_MARK_SCHEME.md` | 官方写作分档（Table A/B）+ 自评方法 |
| `CURRENT_WRITING_TASKS_2024_2026.md` | 34 道现行写作题（可直接打印/抽题） |
| `MODEL_ANSWERS.md` | 6 篇原创示范 + 分档批注 |
| `SELF_STUDY_WORKBOOK.md` | 写作主线：6 周按 W 层推进 + 每次流程 + 模板 + 进度表 |
| `READING_TRACK.md` | 阅读主线：R-L1–R-L4 分层 + wpm/定位/限时 + 17 卷六周 |
| `LISTENING_TRACK.md` | 听力主线：L-L1–L-L4 分层 + 倍速/语速 + 18 套六周 |
| `IELTS_BASE_READING.md` | 阅读专栏：IELTS BASE 五维实测（17 卷 QP）+ 折算表 |
| `IELTS_BASE_WRITING.md` | 写作专栏：IELTS BASE 五维实测（34 题 + ms 分档 + 6 篇示范句法） |
| `IELTS_BASE_LISTENING.md` | 听力专栏：IELTS BASE 实测 + 雅思分数需求（三锚点并置） |
| `ORIGIN_NOTE.md` / `REAL_AO2_LIST.md` / `KNOWLEDGE_IN_EXAM_LIST.md` | 考纲笔记 / 真题写作任务清单 / 2020–2026 逐卷知识映射 |
| `FLOW_RUN.md` / `FLOW_RUN_NOTE4.md` / `AUDIT_REPORT.md` / `AUDIT_FIX_RECORD.md` | 流程与数据口径留痕 |
| `past_papers/README.md` / `past_papers/INDEX.md` | 真题档案来源、校验、缺口与逐场统计 |
| `AUDIT_REPORT.md` | 2026-12-20 对 Note 3/4 交付物的审计发现（历史对照） |

---

*仓库内容以学习为目的；Cambridge IGCSE 为 Cambridge University Press & Assessment 的商标，本仓库与 Cambridge 无隶属关系。*
