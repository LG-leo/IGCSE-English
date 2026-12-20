# IGCSE English as a Second Language（0510 / 0511）备考仓库

一份**可执行的备考系统**：考纲笔记 → 考频命题地图 → 官方写作评分标准 → 34 道现行写作题库 → 原创示范 → 6 周自学工作簿；外加一套本地历年真题档案（85 场、2,200 份 PDF）。

- **科目**：Cambridge IGCSE English as a Second Language — **0510**（Speaking Endorsement）与 **0511**（Count-in Speaking）
- **考纲版本**：2024–2026（`637160-2024-2026-syllabus.pdf` / `637163-2024-2026-syllabus.pdf`）
- **真题范围**：0510 2002-nov – 2026-may-june（58 场）；0511 2011-jun – 2026-may-june（27 场）

> 本仓库不承诺分数；它提供的是可验证的材料与训练闭环。写作可独立练到有据可查的自评；口语需要搭档；真题档案需遵守版权（见 `past_papers/README.md`）。

---

## 1. 从这里开始（按目标选入口）

| 你想做的事 | 打开 |
|---|---|
| **练写作、拿分数**（推荐主线） | `WRITING_MARK_SCHEME.md` → `CURRENT_WRITING_TASKS_2024_2026.md` → 写 → `MODEL_ANSWERS.md` → `SELF_STUDY_WORKBOOK.md` |
| 搞清「考纲到底考什么、怎么被真题考」 | `ORIGIN_NOTE.md`（考纲逐节笔记）、`AO2_SYLLABUS` 系列（`04-ao2-read-from-syllabus/`） |
| 看哪类题/哪个技能最常考 | `06-frequency-in-exam/EXAM_FREQUENCY.md`（AO2 考频）、`07-frequency-of-topic-in-exam/TOPIC_FREQUENCY.md`（18 主题）、`08-cross-topic/CROSS_TOPIC_MAP.md`（跨主题组合）；交付表在 `09/10/11-*` |
| 找真题、答案、原文 | `past_papers/`（先读 `past_papers/README.md` 与 `past_papers/INDEX.md`） |
| 复核数据口径与已知缺口 | `AUDIT_REPORT.md`、`AUDIT_FIX_RECORD.md`、`FLOW_RUN.md`、`FLOW_RUN_NOTE4.md` |

**写作最短闭环（25–45 分钟）**：读评分表（5 分钟）→ 从题库抽 1 题限时写 120–160 词（25 分钟）→ 按评分表逐项写证据句自评（10 分钟）→ 对照同体裁示范只取结构/2–3 个句型 → 合上示范重写。计划与模板见 `SELF_STUDY_WORKBOOK.md`。

---

## 2. 仓库资产清单

### 2.1 写作训练系统（本次新增）

| 文件 | 内容 | 来源 / 校验 |
|---|---|---|
| `WRITING_MARK_SCHEME.md` | 2024–2026 现行 Paper 1 Writing 官方分档：**Table A Content（6 分）** 与 **Table B Language（9 分）** 逐条原文 + 中文拆解 + 自评表 | 从 `past_papers/0510/` 的 **17 份** Paper 1 ms（`ms_11/12/13`，2024–2026）提取；17/17 规范化文本哈希一致（2026 版含水印与两处逗号差异，分档措辞相同） |
| `CURRENT_WRITING_TASKS_2024_2026.md` | **34 道现行写作真题**（17 卷）：informal email 17、article 6、report 4、review 4、essay 3；逐题带场次 / 卷号 / 题号 / 体裁 / 题面 | 取自 `REAL_AO2_LIST.md`，题量与 `tools/note3_metrics.json` 自动校验一致 |
| `MODEL_ANSWERS.md` | **6 篇原创示范**（email ×2、article、review、report、essay），逐篇标注 bullet 覆盖、分档依据、可迁移句型 | 对应真实 2024–2026 题面；**非官方范文**，仅作一种可达写法 |
| `SELF_STUDY_WORKBOOK.md` | 6 周 × 每周 4 次的自学计划、45–60 分钟流程、五体裁速查、自评表、错误日志模板、进度表 | 与评分表、题库、示范互相引用 |
| `tools/build_writing_materials.py` | 生成评分标准与题库的脚本（含核验断言） | 可复跑；`pypdf` 读取 ms/qp |

> 这四份文件补上了此前缺失的三块：**分档标准**（不再只躺在 ms PDF 里）、**现行题量化的练习池**、**写后自评—对照—重写的反馈流程**。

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

### 2.4 流程与审计留痕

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
6. **阅读保持**：每周 2 次、每次 20 分钟做现行 Paper 1 的 E1–E4，用同场 `ms` 对答案并归档错因（工作簿 §7）。

---

## 4. 使用边界与口径说明（请随交付一起读）

- **考频数字是「已记录条目」的下界**，不是对 478 份读写/听力 PDF 的重新普查：覆盖 57 个场次、196 个点名卷号；档案共 230 份读写卷，其中 46 份未与账本卷号对齐（37 未逐条点名、3 提取失败、6 旧命名），另有约 42 卷 summary 未逐条列。覆盖率「100%」只指被点名样本内。明细见 `06-frequency-in-exam/EXAM_FREQUENCY.md` §1.1 与 `AUDIT_FIX_RECORD.md`。
- **阅读/听力主题次数**是现行结构等效值（卷数 × 练习位）；**口语**按考纲 58/58 场必考计，档案核对 57/58 场有口试材料（2003-june 缺）。
- **`MODEL_ANSWERS.md` 是原创示范，非 Cambridge 官方答案**；官方只发布 mark scheme 与 examiner report，不发布范文。示范用于对照分档，不是标准答案。
- **口语**：本仓库没有口语对练系统；口语 25% 权重（仅 0511 计入总评；0510 为 separately endorsed）需要真人搭档/老师。
- **写作反馈**：自评 + 重写能抓住要点遗漏、结构、明显语言错误；最终 band 仍以考官/教师判断为准。
- **真题版权**：`past_papers/` 为本地个人学习档案，已写入 `.gitignore`，请勿再分发；`WRITING_MARK_SCHEME.md` 仅引用分档原文并注明版权归属。
- **口径与版本**：考纲 2024–2026；`ORIGIN_NOTE.md` 原文不含本次流程新增的 `§3-*` 位置号，定稿预览对原文零删除；历史审计与修复记录均保留在 `AUDIT_*.md`。

---

## 5. 顶层文件速查

| 文件 | 用途 |
|---|---|
| `WRITING_MARK_SCHEME.md` | 官方写作分档（Table A/B）+ 自评方法 |
| `CURRENT_WRITING_TASKS_2024_2026.md` | 34 道现行写作题（可直接打印/抽题） |
| `MODEL_ANSWERS.md` | 6 篇原创示范 + 分档批注 |
| `SELF_STUDY_WORKBOOK.md` | 6 周计划 + 每次流程 + 模板 + 进度表 |
| `ORIGIN_NOTE.md` / `REAL_AO2_LIST.md` / `KNOWLEDGE_IN_EXAM_LIST.md` | 考纲笔记 / 真题写作任务清单 / 2020–2026 逐卷知识映射 |
| `FLOW_RUN.md` / `FLOW_RUN_NOTE4.md` / `AUDIT_REPORT.md` / `AUDIT_FIX_RECORD.md` | 流程与数据口径留痕 |
| `past_papers/README.md` / `past_papers/INDEX.md` | 真题档案来源、校验、缺口与逐场统计 |
| `AUDIT_REPORT.md` | 2026-12-20 对 Note 3/4 交付物的审计发现（历史对照） |

---

*仓库内容以学习为目的；Cambridge IGCSE 为 Cambridge University Press & Assessment 的商标，本仓库与 Cambridge 无隶属关系。*
