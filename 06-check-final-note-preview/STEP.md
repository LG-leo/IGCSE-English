# STEP 06 · Check: Final Note (preview)（agent `check-complete`）

- **状态**：**done**（v3 通过；确定性重跑 2 次均 true）
- **输出**：`result.json` = `true`（纯 JSON 布尔）；`CHECK_RESULT.json`（4 项硬检 + 证据）；`CHECK_REPORT.md`；`evidence_map.csv`（112 条修订 → 引用 token → 解析）；`iteration_history.json`；`check_runs.jsonl`（sha256 `0f05c761…`，`run_kind: deterministic script re-run`）
- **检查器加固**：check 2 用 difflib opcode（仅 insert）；check 3 增证据映射；check 4 复算全部 `a/b = p%` 与合计（497=374+118+5；492=374+118），断言 `84.8%` 不存在、口语与覆盖率限定存在。
- **Gate**：`{"result": true, "failed": []}`；4/4 通过。
- **备注**：两次 true 为同一确定性脚本重跑，不是独立审阅；原 v1 false 保留在报告与 history 中。
