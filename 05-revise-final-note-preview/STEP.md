# STEP 05 · Revise: Final Note (preview)（agent `revise-note`）

- **状态**：**done**（迭代 2 版；第 2 版通过全部硬检）
- **输入**：`ORIGIN_NOTE.md` + 02 考频 + 03 Real AO2 + 04 Knowledge in Exam
- **输出**：
  - `FINAL_NOTE_PREVIEW.md`（112 标题全保留、908 行原文零删除；插入 329 行 `>` 校准层；112 个校准标记 R001–R112；30 个高影响条目带真题措辞段）
  - `REVISION_TRACE.md`、`revisions.csv`（112 行：rev_id / heading / priority / sources / note / extra_count）
- **Gate 自检**：
  - 每处修订标「来源：F/A/K」，F=Frequency、A=Real AO2、K=Knowledge in Exam。
  - 编号与标签未改：标题序列 112=112、Core/Supplement 计数 7=7。
  - 标题无丢失，零删除；所有增补均带 R 标记块。
- **反馈回改**：评估 1 返回 false（见 `../06-check-final-note-preview/CHECK_REPORT.md`）→ 去掉前言中新增的 Core/Supplement 字样、前言明示属 R001、收紧历史格式措辞与空行 → v2。
