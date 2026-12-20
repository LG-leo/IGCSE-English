#!/usr/bin/env python3
"""Build the Note-3 exam-frequency ledger from REAL_AO2_LIST.md.

Counting unit = one documented demand entry (one bullet in REAL_AO2_LIST.md).
Every count emitted here is traceable to the entry list in
06-frequency-in-exam/exam_frequency_citations.csv.
"""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "REAL_AO2_LIST.md"
KNOW = ROOT / "KNOWLEDGE_IN_EXAM_LIST.md"
OUT_CSV = ROOT / "06-frequency-in-exam" / "exam_frequency_citations.csv"
OUT_JSON = ROOT / "tools" / "note3_metrics.json"


def expand_codes(text: str):
    out = []
    for m in re.finditer(r"0510/(\d+)((?:[、,]/?\d+)*)", text):
        out.append(m.group(1))
        out.extend(re.findall(r"(\d+)", m.group(2)))
    return ["0510/" + x.zfill(2) for x in out]


def parse():
    txt = SRC.read_text()
    secs = re.split(r"\n(?=## )", txt)
    recs = []
    for s in secs:
        head = s.split("\n", 1)[0]
        if not re.match(r"## \d{4}-", head):
            continue
        sess = re.match(r"## (\d{4}-[a-z-]+)", head).group(1)
        hcodes = expand_codes(head)
        for line in s.split("\n")[1:]:
            if not line.startswith("- ") or not re.search(r"\*\*\[(Q|Part|Exercise)", line):
                continue
            lab = re.split(r"[\"“”]", line)[0]
            codes = expand_codes(lab) or hcodes
            q = re.search(r"\*\*\[([^\]]+)\]", line).group(1)
            low = line.lower()
            if "summary" in q.lower() or "文体：summary" in low:
                g = "summary"
            elif "short paragraph" in q.lower() or "short paragraph" in low:
                g = "short paragraph"
            else:
                gm = re.search(r"·\s*([a-z /]+)$", q)
                g = gm.group(1).strip() if gm else None
                if not g:
                    tags = re.findall(r"文体：([^）]+)", line)
                    g = tags[-1].strip() if tags else None
                if not g:
                    m = re.search(r"write (?:a|an) (article|report|review|essay)\b", low)
                    if m:
                        g = m.group(1)
                    elif "email" in low:
                        g = "informal email"
                    elif "write a letter" in low:
                        g = "letter"
                    else:
                        g = "unclassified"
            g = {"email": "informal email"}.get(g, g)
            codes = sorted(set(codes))
            # variant tag: entries written as "variant A（主题 …）" / "variant B（主题 …）"
            # keep it so same-session/same-code/same-title rows are distinguishable
            vm = re.match(r"- \*\*variant ([AB])\*\*（([^）]+)）", line)
            variant = ""
            if vm:
                variant = vm.group(1) + "（" + vm.group(2) + "）"
            elif line.startswith("- **variant A/B 共享**"):
                variant = "A/B 共享"
            # one row per documented entry; paper_codes keeps bundled variants
            recs.append(dict(session=sess, paper_codes=";".join(codes), question=q, genre=g,
                             variant=variant, source="REAL_AO2_LIST.md"))
    recs.extend(parse_knowledge_summaries())
    return recs


def parse_knowledge_summaries():
    """Add the 2020-2023 summary tasks that REAL_AO2_LIST.md records only
    indirectly, taken from KNOWLEDGE_IN_EXAM_LIST.md (`概括写作` lines)."""
    out = []
    for s in re.split(r"\n(?=## )", KNOW.read_text()):
        head = s.split("\n", 1)[0]
        m = re.match(r"## (\d{4}-[a-z-]+)", head)
        if not m:
            continue
        sess = m.group(1)
        for line in s.split("\n")[1:]:
            if "概括写作" not in line:
                continue
            q = re.search(r"\*\*\[Q(\d+)", line)
            c = re.search(r"0510/(\d+)", line)
            if q and c:
                out.append(dict(session=sess, paper_codes="0510/" + c.group(1),
                                question="Q" + q.group(1) + " · 概括写作",
                                genre="summary", variant="", source="KNOWLEDGE_IN_EXAM_LIST.md"))
    return out


def papers(recs, genre_filter=None):
    out = set()
    for r in recs:
        if genre_filter and not genre_filter(r):
            continue
        for c in r["paper_codes"].split(";"):
            out.add((r["session"], c))
    return out


def main():
    recs = parse()
    tiers = {
        "W1": lambda r: r["genre"] not in ("summary", "short paragraph"),
        "W2": lambda r: True,
        "W3": lambda r: r["genre"] != "short paragraph",
        "W4": lambda r: r["genre"] not in ("summary", "short paragraph"),
    }
    # ledger rows: one row per (entry, AO) so citation coverage is explicit
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ao2", "session", "paper_codes", "question", "genre", "variant", "source", "tier_rule"])
        rule = {"W1": "full writing task", "W2": "full + summary + short paragraph",
                "W3": "full + summary", "W4": "full writing task"}
        for ao, fn in tiers.items():
            for r in recs:
                if fn(r):
                    w.writerow([ao, r["session"], r["paper_codes"], r["question"], r["genre"], r["variant"], r["source"], rule[ao]])

    metrics = {"entries_total": len(recs), "papers_documented": len(papers(recs)),
               "sessions_documented": len({r["session"] for r in recs}), "ao": {}, "genres": {},
               "eras": {}}
    for ao, fn in tiers.items():
        rs = [r for r in recs if fn(r)]
        metrics["ao"][ao] = {"entries": len(rs), "papers": len(papers(rs)),
                             "by_genre": dict(Counter(r["genre"] for r in rs).most_common())}
    for g, n in Counter(r["genre"] for r in recs).most_common():
        rs = [r for r in recs if r["genre"] == g]
        metrics["genres"][g] = {"entries": n, "papers": len(papers(rs))}
    for lo, hi, lab in [(2002, 2005, "A_2002_2005"), (2006, 2018, "B_2006_2018"),
                        (2019, 2023, "C_2019_2023"), (2024, 2026, "D_2024_2026")]:
        rs = [r for r in recs if r["genre"] not in ("summary", "short paragraph")
              and lo <= int(r["session"][:4]) <= hi]
        metrics["eras"][lab] = {"entries": len(rs), "papers": len(papers(rs)),
                                "by_genre": dict(Counter(r["genre"] for r in rs).most_common())}
    OUT_JSON.write_text(json.dumps(metrics, ensure_ascii=False, indent=1))
    print(json.dumps(metrics, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
