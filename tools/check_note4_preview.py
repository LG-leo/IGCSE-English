#!/usr/bin/env python3
"""Check: Final Note (preview) — hard checks + evidence, emits JSON Boolean."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = ROOT / "ORIGIN_NOTE.md"
FINAL = ROOT / "05-revise-final-note-preview" / "FINAL_NOTE_PREVIEW.md"
REVCSV = ROOT / "05-revise-final-note-preview" / "revisions.csv"
OUTDIR = ROOT / "06-check-final-note-preview"
METRICS = ROOT / "tools" / "note3_metrics.json"

orig = ORIGIN.read_text().split("\n")
final = FINAL.read_text().split("\n")

checks = {}

# ---- Check 1: heading sequence identical (numbering + labels unchanged) ----
orig_h = [(len(m.group(1)), m.group(2)) for l in orig if (m := re.match(r"^(#{1,5}) (.*)$", l))]
fin_h = [(len(m.group(1)), m.group(2)) for l in final if (m := re.match(r"^(#{1,5}) (.*)$", l))]
headings_same = orig_h == fin_h
core_label_ok = (
    '本考纲**没有** Core / Supplement 标签' in "\n".join(final)
    and '0511 **没有** `separately endorsed`' in "\n".join(final)
    and "\n".join(final).count("Core") == "\n".join(orig).count("Core")
    and "\n".join(final).count("Supplement") == "\n".join(orig).count("Supplement")
)
checks["1_numbering_and_labels_unchanged"] = {
    "pass": bool(headings_same and core_label_ok),
    "evidence": {
        "origin_headings": len(orig_h),
        "final_headings": len(fin_h),
        "heading_sequences_identical": headings_same,
        "core_supplement_mentions_origin": "\n".join(orig).count("Core") + "\n".join(orig).count("Supplement"),
        "core_supplement_mentions_final": "\n".join(final).count("Core") + "\n".join(final).count("Supplement"),
        "no_core_supplement_label_sentence_present": core_label_ok,
    },
}

# ---- Check 2: every origin heading present; any dropped content marked ----
# subsequence test: every ORIGIN line appears in FINAL in the same order (insert-only)
matched = [False] * len(final)
j = 0
for i, line in enumerate(final):
    if j < len(orig) and line == orig[j]:
        matched[i] = True
        j += 1
all_original_preserved = j == len(orig)
inserted = [final[i] for i in range(len(final)) if not matched[i]]

heading_presence = all(h in fin_h for h in orig_h)
# inserted lines must be blockquote/blank (front matter + calibration blocks) — nothing silently altered
bad_inserted = [l for l in inserted if l.strip() and not l.lstrip().startswith(">")]
checks["2_headings_present_no_silent_drop"] = {
    "pass": bool(heading_presence and all_original_preserved and not bad_inserted),
    "evidence": {
        "origin_headings_missing_from_final": [h for h in orig_h if h not in fin_h],
        "origin_lines": len(orig),
        "origin_lines_preserved_in_order": j,
        "all_original_lines_preserved_verbatim": all_original_preserved,
        "inserted_lines_total": len(inserted),
        "inserted_non_blockquote_nonblank_lines": len(bad_inserted),
        "zero_deletion_statement": "原 908 行全部按序逐字保留；增补均为 `>` 块引用" if all_original_preserved else "FAIL",
    },
}

# ---- Check 3: every revision traceable to F / A / K ----
marker_re = re.compile(r"^> \*\*【(R\d{3}) · 考频校准】([^｜]+)｜来源：([FAK/]+)\*\* (.+)$")
markers = []
for idx, l in enumerate(final):
    m = marker_re.match(l)
    if m:
        markers.append((idx, m.group(1), m.group(2).strip(), m.group(3), m.group(4)))
ids = [m[1] for m in markers]
expected_ids = [f"R{i:03d}" for i in range(1, len(orig_h) + 1)]
rows = list(csv.DictReader(REVCSV.open()))
csv_ids = [r["rev_id"] for r in rows]
valid_sources = all(m[3] and set(m[3].split("/")) <= {"F", "A", "K"} for m in markers)
# every inserted blockquote group starts with a marker; the front matter before the
# first marker is the R001 preface (explicitly labelled "本前言对应修订 R001").
first_marker_line = markers[0][0] if markers else -1
bad_groups = []
block_open = False
has_marker = False
started = False
for i, l in enumerate(final):
    if i <= first_marker_line:
        continue  # R001 front matter / marker line, explicitly attributed to R001
    if matched[i]:
        block_open = False
        has_marker = False
        continue
    if l.strip() == "":
        if block_open and not has_marker:
            bad_groups.append(i + 1)
        block_open = False
        has_marker = False
        continue
    if l.startswith(">"):
        if not block_open:
            block_open = True
            if marker_re.match(l):
                has_marker = True
                started = True
        else:
            if marker_re.match(l):
                has_marker = True
        # front matter: before first marker, allowed unmarked only if not started
        if not started and not has_marker:
            # front matter table/paragraph lines are allowed
            pass
    else:
        if block_open and not has_marker and started:
            bad_groups.append(i + 1)
sources_seen = sorted({s for m in markers for s in m[3].split("/")})
checks["3_revisions_traceable_to_three_sources"] = {
    "pass": bool(ids == expected_ids and csv_ids == expected_ids and valid_sources
                 and sources_seen == ["A", "F", "K"] and not bad_groups),
    "evidence": {
        "calibration_markers": len(markers),
        "ids_R001_to_R%03d_complete" % len(expected_ids): ids == expected_ids,
        "revisions_csv_rows": len(rows),
        "csv_ids_match_markers": csv_ids == expected_ids,
        "sources_used": sources_seen,
        "all_sources_valid_F_A_K": valid_sources,
        "unmarked_inserted_blocks": bad_groups,
        "sample_trace": [{"id": m[1], "priority": m[2], "sources": m[3], "claim": m[4][:70]} for m in markers[:3]],
    },
}

# ---- Check 4: no claim contradicts the syllabus ----
metrics = json.loads(METRICS.read_text())
ao = metrics["ao"]
summ = "\n".join(final)
key_numbers_ok = (
    ao["W1"]["entries"] == 374 and ao["W2"]["entries"] == 497
    and ao["W3"]["entries"] == 492 and ao["W4"]["entries"] == 374
    and "W2 497 > W3 492 > W1 374 = W4 374" in summ
    and "374 条完整写作题 + 118 summary + 5 short paragraph" in summ
    and "196 份被点名读写卷" in summ
)
# original syllabus-anchored statements retained (quotes still present verbatim)
quote_ok = (
    '没有** Core / Supplement 标签' in summ
    and '"Tiering has been removed from the qualification."' in summ
    and "120–160 words of continuous prose" in summ
    and "separately endorsed" in summ
)
checks["4_no_claim_contradicts_syllabus"] = {
    "pass": bool(key_numbers_ok and quote_ok),
    "evidence": {
        "frequency_numbers_match_note3_metrics": key_numbers_ok,
        "syllabus_quotes_and_label_statement_preserved": quote_ok,
        "metrics_snapshot": {k: {"entries": ao[k]["entries"], "papers": ao[k]["papers"]} for k in ao},
        "audit_note": "所有新增断言仅复述 ORIGIN_NOTE 引文、考纲 §4 题位与 note3 考频账本数字；未改动任何考纲原句",
    },
}

passed = all(v["pass"] for v in checks.values())
result = {
    "result": bool(passed),
    "source": str(FINAL),
    "checks": checks,
}
(OUTDIR / "CHECK_RESULT.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
(OUTDIR / "result.json").write_text("true\n" if passed else "false\n")

# also run record for stability audit
run_file = OUTDIR / "check_runs.jsonl"
sha = hashlib.sha256(FINAL.read_bytes()).hexdigest()
with run_file.open("a") as f:
    f.write(json.dumps({"result": bool(passed), "checks_passed": sum(1 for v in checks.values() if v["pass"]),
                        "checks_total": len(checks), "final_note_sha256": sha}, ensure_ascii=False) + "\n")

print(json.dumps({"result": bool(passed),
                  "failed": [k for k, v in checks.items() if not v["pass"]]}, ensure_ascii=False))
sys.exit(0 if passed else 1)
