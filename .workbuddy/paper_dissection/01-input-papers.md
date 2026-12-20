# 01 · 真题卷 Real Question Paper（input 节点记录）

## 使用的试卷档案

- 科目：Cambridge IGCSE English as a Second Language **0510 (Speaking Endorsement)** / **0511 (Count-in Speaking)**。
- 档案位置：`/Users/leo/Documents/GitHub/IGCSE English/past_papers/`（已 gitignore）。
  - `past_papers/0510/`：2002-nov – 2026-may-june，58 场，1339 文件。
  - `past_papers/0511/`：2011-jun – 2026-may-june，27 场，863 文件。
- 来源：PapaCambridge（`pastpapers.papacambridge.com/papers/caie/igcse-english-0510` 与 `…/igcse-english-0511`）。

## 关键事实（决定拆解口径）

1. **0510 与 0511 用同一份试卷**：同场次 `0510_<session>_qp_<NN>.pdf` 与 `0511_<session>_qp_<NN>.pdf` 的题目正文逐字相同，仅卷首印刷代码、条码字体与"口语是否计入总评"不同。因此**每个场次只拆一次**，以 0510 文件为规范载体，0511 代码仅在引用处标注"0510/0511 共用"。
2. **试卷格式随年份变化**（见 `past_papers/README.md`）：
   - **2024 起（现行）**：Paper 1 读写（`qp_1x`，60 分，2 小时）、Paper 2 听力（`qp_2x`，40 题 40 分，约 50 分钟 + 转涂 6 分钟）、Paper 3 口语（`rp_3x`/`tn_3x`）。
   - **2023 及更早**：Paper 1/2 读写（`qp_1x`/`qp_2x`）、Paper 3/4 听力（`qp_3x`/`qp_4x` + 原文 `qr_3x`/`qr_4x` 或 `ts_3x`/`ts_4x`）、Paper 5 口语（`rp_5x`/`tn_5x`，早期另有 `sf`/`su`）。
3. **AO2 在本考纲 = Writing（W1–W4）**：只由 Paper 1 的 Exercise 5（非正式 email）与 Exercise 6（扩展写作 article/report/review/essay）考核。AO1 = Reading（R1–R4，Exercise 1–4），AO3 = Listening（L1–L4，Paper 2 全部），AO4 = Speaking（S1–S4，Paper 3）。

## 拆解范围（用户口径）

| 年份段 | 处理方式 | 责任 |
|---|---|---|
| 2024 起（现行卷） | 主代理逐卷详读、逐字引用 | 我 |
| 2023–2020 | sub-agent 详读拆解 | sub-agent |
| 2020 之前 | 命令行脚本批量提取文本直写文件（模型不读原文），再由新 sub-agent 整理 | 脚本 + sub-agent |

## 拆分结论

- 2024 起 0510 共有 qp 文件 35 个（0511 共 29 个但内容与 0510 同场重复，不重复拆）。
- 去重后（March 场次为 India-only，仅 0510）2024 起需拆的**独立试卷**数：见 `extracted/_manifest.json`。
