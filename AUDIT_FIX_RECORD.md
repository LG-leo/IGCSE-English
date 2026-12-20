# 审计整改记录 — AUDIT_REPORT.md 逐项处理（2026-12-20）

> 对应 `AUDIT_REPORT.md`。审计只读；本文件记录**已落地的修改**及其复验。
> 复验：`python3 tools/check_note4_preview.py` → `result.json` = `true`（4/4）；`check_runs.jsonl` 两次确定性重跑均 `true`；FINAL `sha256 0f05c76129e462f1a880ab4a6af93a30f404f7ab671e27706a8733f0b5b01928`。

## 一、必须马上修的（§一）

| # | 审计发现 | 处理 | 位置 / 证据 |
|---:|---|---|---|
| 1 | 374/497 误写 **84.8%** | 改为 **75.3%**（374/497）；重建 FINAL / TRACE / revisions.csv，并同步 `08-final-note-preview/`；check 4 新增逐条 `a/b = p%` 复算与 `84.8%` 不存在断言 | `tools/build_note4_final_preview.py`（R040/R041/R044）；FINAL:439/455/499 → 现 75.3%；CHECK_RESULT `ratios_recomputed` 4 条全 ok |
| 2 | 口语「58/58 场（100%）」把考纲应考当档案观测 | 全链改为：**考纲 58/58 场必考；档案核对 57/58 场存有口试材料（2003-june 缺）**。口语次数 58 保留为考纲结构值，不再写「100% 观测」 | build_note4 全部 S 条目 + 前言表；`07` §1/§2 脚注、§3 读法；`10` 样本/脚注；`FINAL` 前言与 R027–R031/R050–R055/R071–R072 |
| 3 | 「100% 覆盖率」循环分母 | 全部限定为**被点名样本内**（W2/W3 196 点名卷；W1/W4 190 含完整写作题卷），并明示**非 230 份全档**；`06 §1.1`、`05`、`09`、`FINAL` 前言与 R017 加限定/脚注 | `06` §1.1/§3 表脚注†/读法；`09` 表脚注†；FINAL check 4 `coverage_claim_qualified` |
| 4 | 2008–2009 引用 12 个档案不存在的卷号 | 不改账本原始记法（来源为清单），在 `06 §1.1`、§6 附注、`05` 样本提示写明：3 场 × 4 个 `0510/11,12,21,22` 属清单记法，档案为旧命名 `qp_1…qp_5`（01/02），未能按文件名对齐、未独立核订 | `06` §1.1 表「旧命名场次 6」行 + §6 说明；`09` 样本；`05` 样本提示 |
| 5 | 缺口漏列 2003-nov `0510/01`；196 vs 230 对不上 | 新增 **§1.1 样本核对表**：230 = 184（账本按号对齐）+ 37（2012–2018 多 variant/Extended 未逐条点名）+ 3（提取失败：2003-june 2 份 + 2003-nov `0510/01`）+ 6（旧命名 2008/09 三场）；账本 196 = 184 + 12 旧记法；另 2016-june `0510/12` 缺卷 | `06 §1.1`；`05`、`09`、`FLOW_RUN.md` 同步 |
| 6 | 同 CSV 重复键（2007-june/nov `0510/01` variant A/B） | 账本 CSV 增 `variant` 列（A（summary 主题 birds）/ B（…apples）等）；附录 ref 也显示 variant；计数规则写明「同卷号不同 variant 各记 1 条」；键去重：W1–W4 各行 **dup 0** | `tools/build_note3_frequency.py`；CSV 1,737 行 + `variant`；`06` §2.2 / §6；`09` 计数规则 |

## 二、跨主题与表述（§二）

| # | 审计发现 | 处理 |
|---:|---|---|
| 7 | §3 位置号与 AO 代码撞名 | 全链更名：`§3-Read-1…4` / `§3-Write-1…5` / `§3-Listen-1…4` / `§3-Speak-1…5`（覆盖 04/05/06/07/08/09 md/10 md+csv/11、build_note4、check、FLOW_RUN(s)、STEP、FINAL）。`ORIGIN_NOTE.md` 原文不含这些位置号（grep 0），故不受影响 |
| 8 | 跨主题 L3/L4 口径与标题不一致 | `08`：L3 标题改为「informal email（不含旧格式 letter）」，规模 111 条仅 informal email；L4 拆分**现行四体裁 181 条/185 卷** 与 **旧格式 82 条/79 卷（letter 75 等）**；新增「现行 vs 全历史」速查表；`11` 同步；FINAL 前言/正文补「全历史含旧格式」字样 |
| 9 | 占比凑整 | `06 §4` 与 `09` 加「四舍五入各行合计可能为 99.9%–100.1%」 |
| 10 | 「112 标记 vs 30 实质」 | `CHECK_REPORT.md`、`FLOW_RUN_NOTE4.md`、`evidence_map.csv` 分列 30 条实质块与 112 条标记 |
| 11 | 「重排」只是前言导读 | `FLOW_RUN_NOTE4.md` §5 已声明（前言置顶 + 优先级标记，正文顺序/编号未动） |
| 12 | 目录编号冲突 | 未移动既有目录（避免破坏链接）；在整改记录披露此遗留，建议后续把每次 flow 收进 `flows/<flow-id>/` |

## 三、校验器（§三）

| # | 漏洞 | 处理 |
|---:|---|---|
| 13 | check 4 不复算比例 | 新增 `ratios_recomputed`（扫描全部 `a/b = p%` 逐条复算）、合计恒等式（497=374+118+5；492=374+118）、`84.8%` 不存在断言、口语/覆盖率限定断言 |
| 14 | check 3 不验来源支持 | 新增 `06-check-final-note-preview/evidence_map.csv`：112 条修订的 priority/sources/substantive、引用 token 解析（29 个 token 全部命中账本或档案，unresolved=0），其余标 `aggregate-metric` / `structural/syllabus`；`CHECK_REPORT` 如实说明其为规则级校验，非独立人工复核 |
| 15 | check 2 子序列非严格 diff | 改为 `difflib.SequenceMatcher(autojunk=False)` opcode 断言：**112 insert / 0 replace / 0 delete** |
| 16 | 「连续两次通过」来自同脚本重跑 | `check_runs.jsonl` 每行标 `run_kind: deterministic script re-run`；CHECK_REPORT / FLOW_RUN_NOTE4 / iteration_history 均明说非独立评审；两行同 sha `0f05c761…` |
| 17 | 抽查无逐条映射 | 由 `evidence_map.csv` 替代无误映射的口头抽查；30 条实质块逐条列出引用 token/证据类型 |

## 四、方法学披露（§四）

- `06 §1/§3`、`09`、`05` 均写明计数为**已记录下界**（2017–2019 summary 约 42 卷未列；37 份多 variant 卷未逐条列）。
- `07 §1/§3`、`10` 脚注、`FINAL` R 条目均标阅读/听力次数为**现行结构等效值**，口语为考纲结构值。
- `K` 只逐卷覆盖 2020–2026 的局限已在 06 顶注与 04 说明；`FINAL` 来源图例保留 K=Knowledge in Exam 并注明其覆盖。
- 匿名/元数据维度：账本已补 `variant` 列；未补页面/原文链接（属输入清单既有范围）。

## 五、复验留痕

| 项 | 值 |
|---|---|
| FINAL sha256（05 = 08） | `0f05c76129e462f1a880ab4a6af93a30f404f7ab671e27706a8733f0b5b01928` |
| check 结果 | `result.json` = `true`；4/4 |
| check 复跑 | 2 次 `true`（确定性重跑） |
| 账本 | 497 条（W1 374 / W2 497 / W3 492 / W4 374），1,737 行，键重复 0 |
| 论文自查 | 旧 ID `§3-[RWLS]\d` 在交付物中 0 处（AUDIT_REPORT 除外）；`84.8%` 仅存于审计/整改记录及检查器负例断言 |
