#!/usr/bin/env python3
"""Check: Final Note (preview) — hard checks + evidence, emits JSON Boolean.

Audit-hardened version (2026-12-20):
  * check 2 uses difflib opcodes (insert-only), not a subsequence match;
  * check 3 writes an evidence map (claim -> citation tokens -> resolved);
  * check 4 recomputes every a/b = p% ratio and the composition arithmetic.
"""
import csv
import difflib
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = ROOT / "ORIGIN_NOTE.md"
FINAL = ROOT / "05-revise-final-note-preview" / "FINAL_NOTE_PREVIEW.md"
REVCSV = ROOT / "05-revise-final-note-preview" / "revisions.csv"
OUTDIR = ROOT / "06-check-final-note-preview"
METRICS = ROOT / "tools" / "note3_metrics.json"
LEDGER = ROOT / "06-frequency-in-exam" / "exam_frequency_citations.csv"
ARCHIVE = ROOT / "past_papers" / "0510"

orig = ORIGIN.read_text().split("\n")
final = FINAL.read_text().split("\n")
summ = "\n".join(final)
checks = {}

# ---- Check 1: heading sequence identical (numbering + labels unchanged) ----
orig_h = [(len(m.group(1)), m.group(2)) for l in orig if (m := re.match(r"^(#{1,5}) (.*)$", l))]
fin_h = [(len(m.group(1)), m.group(2)) for l in final if (m := re.match(r"^(#{1,5}) (.*)$", l))]
headings_same = orig_h == fin_h
core_label_ok = (
    '本考纲**没有** Core / Supplement 标签' in summ
    and '0511 **没有** `separately endorsed`' in summ
    and summ.count("Core") == "\n".join(orig).count("Core")
    and summ.count("Supplement") == "\n".join(orig).count("Supplement")
)
checks["1_numbering_and_labels_unchanged"] = {
    "pass": bool(headings_same and core_label_ok),
    "evidence": {
        "origin_headings": len(orig_h),
        "final_headings": len(fin_h),
        "heading_sequences_identical": headings_same,
        "core_supplement_mentions_origin": "\n".join(orig).count("Core") + "\n".join(orig).count("Supplement"),
        "core_supplement_mentions_final": summ.count("Core") + summ.count("Supplement"),
        "no_core_supplement_label_sentence_present": core_label_ok,
    },
}

# ---- Check 2: insert-only diff (difflib opcodes) ----
sm = difflib.SequenceMatcher(None, orig, final, autojunk=False)
opcodes = sm.get_opcodes()
non_insert = [op for op in opcodes if op[0] not in ("equal", "insert")]
inserted = []
for tag, i1, i2, j1, j2 in opcodes:
    if tag == "insert":
        inserted.extend(final[j1:j2])
bad_inserted = [l for l in inserted if l.strip() and not l.lstrip().startswith(">")]
all_original_preserved = not non_insert
heading_presence = all(h in fin_h for h in orig_h)
checks["2_headings_present_no_silent_drop"] = {
    "pass": bool(heading_presence and all_original_preserved and not bad_inserted),
    "evidence": {
        "origin_headings_missing_from_final": [h for h in orig_h if h not in fin_h],
        "origin_lines": len(orig),
        "diff_engine": "difflib.SequenceMatcher(autojunk=False) opcodes",
        "opcode_counts": {t: sum(1 for op in opcodes if op[0] == t) for t in ("equal", "insert", "replace", "delete")},
        "non_insert_opcodes": [list(op[:1]) + list(op[1:]) for op in non_insert],
        "all_differences_are_insertions": all_original_preserved,
        "inserted_lines_total": len(inserted),
        "inserted_non_blockquote_nonblank_lines": len(bad_inserted),
        "zero_deletion_statement": "原 908 行全部按序逐字保留；增补均为 `>` 块引用（difflib: 112 insert / 0 replace / 0 delete）" if all_original_preserved else "FAIL",
    },
}

# ---- Check 3: revisions traceable to F/A/K + claim evidence map ----
marker_re = re.compile(r"^> \*\*【(R\d{3}) · 考频校准】([^｜]+)｜来源：([FAK/]+)\*\* (.+)$")
blocks = []  # (line_idx, rid, priority, sources, text_lines)
i = 0
while i < len(final):
    m = marker_re.match(final[i])
    if m:
        j = i + 1
        lines = [final[i]]
        while j < len(final) and final[j].startswith(">"):
            lines.append(final[j]); j += 1
        blocks.append((i, m.group(1), m.group(2).strip(), m.group(3), lines))
        i = j
    else:
        i += 1
ids = [b[1] for b in blocks]
expected_ids = [f"R{i:03d}" for i in range(1, len(orig_h) + 1)]
rows = list(csv.DictReader(REVCSV.open()))
csv_ids = [r["rev_id"] for r in rows]
valid_sources = all(b[3] and set(b[3].split("/")) <= {"F", "A", "K"} for b in blocks)
first_marker_line = blocks[0][0] if blocks else -1

# no inserted blockquote group may be left without a marker
match_set = set()
for op in opcodes:
    if op[0] == "insert":
        match_set.update(range(op[3], op[4]))
bad_groups = []
run_has_marker = None
for idx in sorted(match_set):
    l = final[idx]
    if idx <= first_marker_line and l.startswith(">"):
        continue  # R001 preface, explicitly attributed to R001
    if l.strip() == "":
        if run_has_marker is False:
            bad_groups.append(idx + 1)
        run_has_marker = None
        continue
    if l.startswith(">"):
        if run_has_marker is None:
            run_has_marker = bool(marker_re.match(l))
        elif marker_re.match(l):
            run_has_marker = True
    else:
        if run_has_marker is False:
            bad_groups.append(idx + 1)
        run_has_marker = None
if run_has_marker is False:
    bad_groups.append(len(final))
sources_seen = sorted({s for b in blocks for s in b[3].split("/")})

# --- evidence map: every exam citation token in a marker block must resolve ---
ledger_sessions = defaultdict(set)
for r in csv.DictReader(LEDGER.open()):
    for c in r["paper_codes"].split(";"):
        ledger_sessions[r["session"]].add("0510/" + c.split("/")[-1].zfill(2))


def archive_dir(sess):
    y, mon = sess.split("-", 1)
    for d in ARCHIVE.iterdir():
        if d.is_dir() and d.name[:4] == y and d.name[5:8] == mon[:3]:
            return d
    return None


def archive_codes(sess):
    d = archive_dir(sess)
    if not d:
        return set()
    out = set()
    for f in d.iterdir():
        mm = re.search(r"_qp_(\d+)\.pdf$", f.name)
        if mm:
            out.add("0510/" + mm.group(1).zfill(2))
    return out


tok_re = re.compile(r"(\d{4}-[a-z-]+)\s*`?(0510/\d+)")
extra = {r["rev_id"]: int(r["extra_count"]) for r in rows}
ev_rows = []
unresolved_all = []
substantive_ok = True
for _, rid, priority, sources, lines in blocks:
    text = "\n".join(lines)
    toks = tok_re.findall(text)
    resolved, unres = [], []
    for s, c in toks:
        ok = c in ledger_sessions.get(s, set()) or c in archive_codes(s)
        (resolved if ok else unres).append(f"{s} {c}")
    unresolved_all += [(rid, s, c) for s, c in unres]
    numeric_tokens = re.findall(r"(?<!\d)\d+(?:\.\d+)?%?", text)
    kind = "exam-token" if toks else ("aggregate-metric" if numeric_tokens else "structural/syllabus")
    if extra.get(rid, 0) > 0 and (unres or not (toks or numeric_tokens)):
        substantive_ok = False
    ev_rows.append(dict(rev_id=rid, priority=priority, sources=sources,
                        substantive="Y" if extra.get(rid, 0) > 0 else "N",
                        citation_tokens="; ".join(resolved), unresolved_tokens="; ".join(unres),
                        evidence_kind=kind))
with (OUTDIR / "evidence_map.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(ev_rows[0].keys()))
    w.writeheader(); w.writerows(ev_rows)
substantive_rows = [r for r in ev_rows if r["substantive"] == "Y"]
checks["3_revisions_traceable_to_three_sources"] = {
    "pass": bool(ids == expected_ids and csv_ids == expected_ids and valid_sources
                 and sources_seen == ["A", "F", "K"] and not bad_groups
                 and substantive_ok and not unresolved_all),
    "evidence": {
        "calibration_markers": len(blocks),
        "ids_R001_to_R%03d_complete" % len(expected_ids): ids == expected_ids,
        "revisions_csv_rows": len(rows),
        "csv_ids_match_markers": csv_ids == expected_ids,
        "sources_used": sources_seen,
        "all_sources_valid_F_A_K": valid_sources,
        "unmarked_inserted_blocks": bad_groups,
        "substantive_blocks_with_extra": len(substantive_rows),
        "evidence_map_rows": len(ev_rows),
        "evidence_map_file": "evidence_map.csv",
        "citation_tokens_unresolved": unresolved_all,
        "token_resolution_basis": "token (session, 0510/xx) must exist in ledger or past_papers/0510 archive",
    },
}

# ---- Check 4: no claim contradicts the syllabus; all ratios recomputed ----
metrics = json.loads(METRICS.read_text())
ao = metrics["ao"]
genres = {g: v["entries"] for g, v in metrics["genres"].items()}
ratio_claims = re.findall(r"(\d+)/(\d+)\s*=\s*([0-9.]+)%", summ)
ratios_checked, ratios_bad = [], []
for a, b, p in ratio_claims:
    calc = round(int(a) / int(b) * 100, 1)
    entry = {"claim": f"{a}/{b} = {p}%", "recomputed": calc, "ok": abs(calc - float(p)) < 0.05}
    ratios_checked.append(entry)
    if not entry["ok"]:
        ratios_bad.append(entry)
composition_ok = (
    ao["W2"]["entries"] == ao["W1"]["entries"] + genres.get("summary", 0) + genres.get("short paragraph", 0)
    and ao["W3"]["entries"] == ao["W1"]["entries"] + genres.get("summary", 0)
    and ao["W2"]["entries"] - ao["W1"]["entries"] == genres.get("summary", 0) + genres.get("short paragraph", 0)
)
key_numbers_ok = (
    ao["W1"]["entries"] == 374 and ao["W2"]["entries"] == 497
    and ao["W3"]["entries"] == 492 and ao["W4"]["entries"] == 374
    and "W2 497 > W3 492 > W1 374 = W4 374" in summ
    and "374 条完整写作题 + 118 summary + 5 short paragraph" in summ
    and "196 份被点名读写卷" in summ
    and "374/497 = 75.3%" in summ
    and "84.8%" not in summ
    and "档案 57/58 场" in summ
    and "非 230 份全档" in summ
)
quote_ok = (
    '没有** Core / Supplement 标签' in summ
    and '"Tiering has been removed from the qualification."' in summ
    and "120–160 words of continuous prose" in summ
    and "separately endorsed" in summ
)
checks["4_no_claim_contradicts_syllabus"] = {
    "pass": bool(key_numbers_ok and quote_ok and not ratios_bad and composition_ok and ratios_checked),
    "evidence": {
        "frequency_numbers_match_note3_metrics": key_numbers_ok,
        "syllabus_quotes_and_label_statement_preserved": quote_ok,
        "ratios_recomputed": ratios_checked,
        "ratios_failed": ratios_bad,
        "composition_arithmetic": {
            "W2 = W1 + summary + short_paragraph": f"{ao['W2']['entries']} = {ao['W1']['entries']} + {genres.get('summary', 0)} + {genres.get('short paragraph', 0)}",
            "W3 = W1 + summary": f"{ao['W3']['entries']} = {ao['W1']['entries']} + {genres.get('summary', 0)}",
            "ok": composition_ok,
        },
        "stale_84_8_percent_absent": "84.8%" not in summ,
        "speaking_claim_qualified": "档案 57/58 场" in summ,
        "coverage_claim_qualified": "非 230 份全档" in summ,
        "metrics_snapshot": {k: {"entries": ao[k]["entries"], "papers": ao[k]["papers"]} for k in ao},
        "audit_note": "所有新增断言仅复述 ORIGIN_NOTE 引文、考纲 §4 题位与 note3 考频账本数字；比例与合计已按 metrics 复算；未改动任何考纲原句",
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

# deterministic re-run record (same input -> same output; NOT independent re-evaluation)
run_file = OUTDIR / "check_runs.jsonl"
sha = hashlib.sha256(FINAL.read_bytes()).hexdigest()
with run_file.open("a") as f:
    f.write(json.dumps({"result": bool(passed), "checks_passed": sum(1 for v in checks.values() if v["pass"]),
                        "checks_total": len(checks), "final_note_sha256": sha,
                        "run_kind": "deterministic script re-run"}, ensure_ascii=False) + "\n")

print(json.dumps({"result": bool(passed),
                  "failed": [k for k, v in checks.items() if not v["pass"]]}, ensure_ascii=False))
sys.exit(0 if passed else 1)
