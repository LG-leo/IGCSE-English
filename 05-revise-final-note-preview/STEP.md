# STEP 05 · Revise: Final Note (preview)（agent `revise-note`）

- **状态**：**done**（v3，审计整改版；四项硬检通过）
- **输入**：`ORIGIN_NOTE.md` + 02 考频 + 03 Real AO2 + 04 Knowledge in Exam
- **输出**：
  - `FINAL_NOTE_PREVIEW.md`（sha256 `0f05c761…`；112 标题全保留、908 行原文零删除；插入 329 行 `>` 校准层；112 个校准标记 R001–R112；30 个高影响条目带真题措辞段）
  - `REVISION_TRACE.md`、`revisions.csv`（112 行：rev_id / heading / priority / sources / note / extra_count）
- **Gate 自检**：
  - 每处修订标「来源：F/A/K」。
  - 编号与标签未改：标题序列 112=112、Core/Supplement 计数 7=7。
  - 标题无丢失，零删除；所有增补均带 R 标记块。difflib：112 insert / 0 replace / 0 delete。
- **迭代**：v1 false（前言新增 Core/Supplement 字样 + 未归属标记）→ v2 true；审计后 v3：修正 374/497 = 75.3%（原误写 84.8%）、口语 58/58 注明「考纲必考 / 档案 57/58 场有材料」、覆盖率限定被点名样本、§3 主题号改名为 `§3-Read/Write/Listen/Speak-n`。
