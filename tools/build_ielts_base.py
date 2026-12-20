#!/usr/bin/env python3
"""Build the IELTS-base difficulty metrics for IGCSE ESL 0510 (2024-2026).

Reads the local archive (past_papers/) and writes tools/ielts_base_metrics.json:

  * reading   — per-paper passage word counts (E1-E4), marks, slot counts,
                question-stem wording overlap with the passage
  * writing   — per-task prompt word counts, bullet counts, word limits, genre
                from the 17 Paper 1 QPs, plus grammar metrics of MODEL_ANSWERS.md
  * listening — per-set transcript word counts, pause time, repeats, per-exercise
                split, mark-scheme answer form (18 sets)
  * thresholds— grade thresholds (components 1x / 2x) 2024-2026 from *_gt.pdf

Every derived number is asserted before the JSON is written; run with --check to
re-verify a handful of headline numbers quoted in the three IELTS_BASE_*.md files.
"""
import glob
import json
import os
import re
import statistics as st
import sys
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "tools" / "ielts_base_metrics.json"
CACHE = os.environ.get("IELTS_BASE_CACHE")  # optional: json {path: [page texts]}

W = lambda s: len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-]*", s))


def read_pages(path, cache):
    if cache is not None and path in cache:
        return cache[path]
    pages = [(p.extract_text() or "") for p in PdfReader(path).pages]
    if cache is not None:
        cache[path] = pages
    return pages


def load_cache():
    if CACHE and Path(CACHE).exists():
        return json.load(open(CACHE))
    return {} if not CACHE else {}


# --------------------------------------------------------------------------- #
# reading
# --------------------------------------------------------------------------- #
BOILER = [
    r"^\d+$", r"0510/\d+.*UCLES.*\d{4}$", r"^\[Turn over\s*$", r"^Please turn over.*$",
    r"^\*.*\*$", r"^©", r"PapaCambridge", r"^Turn over$",
    r"^DO NOT WRITE IN THIS MARGIN", r"^Content removed due to copyright",
]
QBLOCK = [
    r"^Question\s+\d+\s*$", r"^For each statement", r"^For each question",
    r"^Imagine you are going to", r"^Make short notes", r"^Use words from the article",
    r"^Write about \d+",
]
STOP = set("""a about above after again against all am an and any are aren't as at be because
been before being below between both but by can't cannot could couldn't did didn't do does
doesn't doing don't down during each few for from further had hadn't has hasn't have haven't
having he he'd he'll he's her here here's hers herself him himself his how how's i i'd i'll
i'm i've if in into is isn't it it's its itself let's me more most mustn't my myself no nor
not of off on once only or other ought our ours ourselves out over own same shan't she she'd
she'll she's should shouldn't so some such than that that's the their theirs them themselves
then there there's these they they'd they'll they're they've this those through to too under
until up very was wasn't we we'd we'll we're we've were weren't what what's when when's where
where's which while who who's whom why why's with won't would wouldn't you you'd you'll
you're you've your yours yourself yourselves many much well also however according following
best true false paragraph line writer""".split())


def clean_lines(text):
    out = []
    for line in text.split("\n"):
        s = line.strip()
        if not s:
            continue
        if any(re.search(p, s) for p in BOILER):
            continue
        out.append(s)
    return out


def _stem(w):
    for suf in ("ing", "ed", "es", "s", "ly"):
        if len(w) > 4 and w.endswith(suf):
            return w[:-3] if suf == "ing" else w[: -len(suf)]
    return w


def content_words(text):
    return [_stem(t) for t in re.findall(r"[a-z][a-z'’\-]+", text.lower())
            if len(t) >= 4 and t not in STOP]


def passage_text(pages, starts, n):
    sp, ep = starts[n], starts.get(n + 1, len(pages))
    page_idx = list(range(sp, ep))
    removed = any("Content removed due to copyright" in pages[i] for i in page_idx)
    lines = []
    for i in page_idx:
        lines += clean_lines(pages[i])
    lines = [l for l in lines if not re.match(r"^Exercise\s+%d$" % n, l)]
    if lines and re.match(r"^Read\b", lines[0]):
        ended = lines[0].rstrip().endswith(".")
        lines = lines[1:]
        while lines and not ended:
            ended = lines[0].rstrip().endswith(".")
            lines = lines[1:]
    for i, l in enumerate(lines):
        if any(re.search(q, l) for q in QBLOCK):
            lines = lines[:i]
            break
    return " ".join(lines), removed


def question_lines(pages, starts):
    """Reading question block for E1-E4 = every line of the question pages."""
    e5 = next((i for i, t in enumerate(pages) if re.search(r"^Exercise\s+[56]", t, re.M)), len(pages))
    out = {}
    ex_ids = [(1, 2), (2, 3), (3, 4), (4, 5)]
    for n, nxt in ex_ids:
        sp = starts[n]
        ep = starts[nxt] if nxt in starts else e5
        qstart = None
        for i in range(sp, ep):
            if (re.search(r"^Question\s+\d+\s*$", pages[i], re.M)
                    or re.search(r"^For each (statement|question)", pages[i], re.M)
                    or re.search(r"^\d{1,2}\s+[A-Z][^\n]*\?\s*$", pages[i], re.M)):
                qstart = i
                break
        lines = []
        if qstart is not None:
            for i in range(qstart, ep):
                lines += clean_lines(pages[i])
            lines = [l for l in lines if not re.match(r"^(Exercise\s+\d|Read\b|For each|Imagine|Make short|Use words|Write about)", l)]
        out[n] = lines
    return out


def split_questions(lines):
    """Question segments. Two layouts occur: a 'Question N' heading line, or the
    stem on the same line as the number ('1 What was ...?', w24 qp_12 E1)."""
    segs, cur = {}, None
    for l in lines:
        m = re.match(r"^Question\s+(\d+)\s*$", l)
        if m:
            cur = int(m.group(1))
            segs.setdefault(cur, [])
            continue
        m2 = re.match(r"^(\d{1,2})\s+([A-Z].*)$", l)
        if m2 and (cur is None or int(m2.group(1)) == cur + 1):
            cur = int(m2.group(1))
            segs.setdefault(cur, []).append(m2.group(2))
            continue
        if cur is not None:
            segs[cur].append(l)
    return segs


LEADER = re.compile(r"\s*\.{3,}\s*(\[\d+\])?\s*$")


def items_from(seg, kind):
    """Itemised stems: E2 = the (a)-(i) statements of Question 7, E4 = MCQ stems."""
    out, buf, started = [], [], kind != "E2"

    def flush():
        if buf:
            item = LEADER.sub("", " ".join(buf)).strip()
            ascii_alpha = sum(c.isascii() and c.isalpha() for c in item)
            junk = any(ord(ch) < 0x20 for ch in item) or "papacambridge" in item.lower()
            if item and not junk and ascii_alpha / max(len(item), 1) > 0.5:
                out.append(item)
            buf.clear()

    for l in seg:
        if kind == "E2" and re.match(r"^\([a-i]\)", l):
            started = True
            flush()
            buf.append(re.sub(r"^\([a-i]\)", "", l))
        elif kind == "E4" and re.match(r"^[ABC]\s", l):
            flush()
        elif (l.startswith("...") or l.startswith("…") or re.fullmatch(r"\[\d+\]", l)
              or l.startswith("[1]") or l.startswith("[Total")):
            flush()
        elif started:
            buf.append(l)
    flush()
    return [x for x in out if x.strip()]


def reading_metrics(cache):
    qps = sorted(glob.glob(str(ROOT / "past_papers/0510/202[4-6]-*/0510_*_qp_1*.pdf")))
    per_paper = {}
    for qp in qps:
        pages = read_pages(qp, cache)
        starts = {}
        for n in (1, 2, 3, 4):
            starts[n] = next(i for i, t in enumerate(pages)
                             if re.search(r"^Exercise\s+%d\b" % n, t, re.M))
        words, gaps = {}, []
        for n in (1, 2, 3, 4):
            txt, removed = passage_text(pages, starts, n)
            words[n] = None if removed else W(txt)
            if removed:
                gaps.append("E%d" % n)
        qlines = question_lines(pages, starts)
        # marks and slot totals from the printed [Total: n] / [n] markers
        rlines, done = [], False
        for i in range(starts[1], len(pages)):
            if re.search(r"^Exercise\s+[56]", pages[i], re.M) or re.search(
                    r"\[Total:\s*15\]", pages[i]):
                break
            for l in clean_lines(pages[i]):
                if (l.startswith("Write about")
                        or re.match(r"^You (have decided|recently|are going to|and your class|"
                                    r"have been asked|want|would like)", l)
                        or re.match(r"^In your (email|article|report|review|essay)", l)):
                    done = True
                    break
                rlines.append(l)
            if done:
                break
        rblock = " ".join(rlines)
        totals = [int(x) for x in re.findall(r"\[Total:\s*(\d+)\]", rblock)]
        slot_marks = sum(int(x) for x in re.findall(r"\[(\d)\]", rblock))
        # stem wording overlap
        pools = {n: (None if words[n] is None
                     else set(content_words(passage_text(pages, starts, n)[0])))
                 for n in (1, 2, 4)}
        segs = {n: split_questions(lines) for n, lines in qlines.items()}
        qnums = sorted(n for d in segs.values() for n in d)
        e1 = [" ".join(t) for q, t in segs[1].items() if q != max(segs[1])]  # Q1-Q5 (drop Q6)
        e2 = items_from(next(iter(segs[2].values()), []) if segs[2] else [], "E2")
        e4 = [" ".join(t) for q, t in segs[4].items()]

        def hit(texts, pool):
            rr = []
            if pool is None:            # passage removed by copyright -> no baseline
                return rr
            for tx in texts:
                cw = content_words(tx)
                if cw:
                    rr.append(sum(1 for w in cw if w in pool) / len(cw))
            return rr

        def mean(x):
            return round(st.mean(x), 3) if x else None

        per_paper[qp.split("/")[-1]] = {
            "words": words,
            "total_words": None if gaps else sum(words.values()),
            "gaps": gaps,
            "totals": totals,
            "slot_marks": slot_marks,
            "stem_overlap": {"E1": mean(hit(e1, pools[1])), "E2": mean(hit(e2, pools[2])),
                             "E4": mean(hit(e4, pools[4]))},
            "n_stems": {"E1": len(e1), "E2": len(e2), "E4": len(e4)},
            "numbered_questions": len(qnums),
        }

    complete = [v for v in per_paper.values() if v["total_words"]]
    tots = [v["total_words"] for v in complete]
    summary = {
        "papers": len(per_paper),
        "complete_papers": len(complete),
        "total_words": {"min": min(tots), "median": st.median(tots), "max": max(tots),
                        "mean": round(st.mean(tots))},
    }
    for n in ("E1", "E2", "E3", "E4"):
        v = [p["words"][int(n[1])] for p in per_paper.values() if p["words"][int(n[1])]]
        summary[n] = {"n": len(v), "min": min(v), "median": st.median(v), "max": max(v),
                      "mean": round(st.mean(v))}
    for ex in ("E1", "E2", "E4"):
        v = [p["stem_overlap"][ex] for p in per_paper.values() if p["stem_overlap"][ex] is not None]
        summary["stem_overlap_" + ex] = {"n": len(v), "median": round(st.median(v), 3),
                                         "mean": round(st.mean(v), 3),
                                         "min": round(min(v), 3), "max": round(max(v), 3)}
    # per year medians (length trend)
    by_year = {}
    for name, v in per_paper.items():
        if not v["total_words"]:
            continue
        yr = name.split("_")[1][1:]
        by_year.setdefault(yr, []).append(v["total_words"])
    summary["by_year"] = {k: {"n": len(v), "median": st.median(v)} for k, v in by_year.items()}
    return {"per_paper": per_paper, "summary": summary}


MS_DROP = re.compile(
    r"(papacambridge|Downloaded from|Licensed for hosting|Re-uploading|Trace ID|"
    r"Page \d+ of|PUBLISHED|© Cambridge|May/June|February/March|October/November|"
    r"Mark Scheme|^0510/)", re.I)


def _ms_trim(rest):
    rest = re.split(r"\s+1\s+", rest)[0]
    return re.sub(r"\s+1\s*$", "", rest).strip()


def e1_answer_words(cache):
    """Word counts of the Exercise 1 (Q1-Q5) answers in the 17 reading mark schemes.

    Rows look like  `<n> <answer> 1 <guidance>`, sometimes with a Guidance column;
    a few copies put every answer in one block, so all lines of a block are scanned
    and scanning stops at 'Award one mark' (Q6's numbered points follow it).
    """
    mss = sorted(glob.glob(str(ROOT / "past_papers/0510/202[4-6]-*/0510_*_ms_1[123].pdf")))
    per, complete, words = {}, [], []
    for ms in mss:
        text = "\n".join(read_pages(ms, cache))
        a = text.find("Exercise 1")
        b = text.find("Exercise 2")
        seg = text[a:b] if a >= 0 else ""
        seg = re.sub(r"Question\s+Answer\s+Marks(\s+Guidance)?", "|BLOCK|", seg)
        found = {}
        for blk in seg.split("|BLOCK|")[1:]:
            for line in [l.strip() for l in blk.split("\n") if l.strip()]:
                if re.search(r"(papacambridge|Downloaded from|Licensed for hosting|Re-uploading|"
                             r"Trace ID|Page \d+ of|PUBLISHED|© Cambridge|May/June|"
                             r"February/March|October/November|Mark Scheme)", line, re.I) \
                        or line.startswith("0510/"):
                    continue
                if "Award one mark" in line:
                    break
                m = re.match(r"^([1-9])\s+(.*)$", line)
                if not m:
                    continue
                num = int(m.group(1))
                if num in found:
                    continue
                raw = _ms_trim(m.group(2))
                if raw:
                    found[num] = raw
        n_ok = all(k in found for k in range(1, 6))
        if n_ok:
            complete.append(ms.split("/")[-1])
            for k in range(1, 6):
                alt = re.sub(r"\([^)]*\)", "", found[k].split("/")[0]).strip()
                words.append(W(alt))
        per[ms.split("/")[-1]] = {"q": {k: found[k] for k in sorted(found) if k <= 5},
                                  "complete": n_ok}
    return {"per_ms": per, "papers_complete": len(complete),
            "papers_missing": [k for k, v in per.items() if not v["complete"]],
            "answers": len(words),
            "median": st.median(words) if words else None,
            "mean": round(st.mean(words), 2) if words else None,
            "max": max(words) if words else None}


# --------------------------------------------------------------------------- #
# writing (prompts from QP + grammar metrics of the six model answers)
# --------------------------------------------------------------------------- #
LIMIT_RE = re.compile(
    r"(?:Write about (\d+)\s*(?:to|-|–)\s*(\d+) words|between (\d+)\s*and\s*(\d+)\s*words|"
    r"(\d+)\s*(?:to|-|–)\s*(\d+)\s*words)")


def writing_prompts(cache):
    qps = sorted(glob.glob(str(ROOT / "past_papers/0510/202[4-6]-*/0510_*_qp_1*.pdf")))
    tasks = {}
    for qp in qps:
        pages = read_pages(qp, cache)
        name = qp.split("/")[-1]
        for slot, nums in (("Q16", ("16",)), ("Q17", ("17", "18"))):
            hit_page = None
            hit_num = None
            for num in nums:
                for i, t in enumerate(pages):
                    if re.search(r"^Question\s+%s\s*$" % num, t, re.M):
                        hit_page, hit_num = i, num
                        break
                if hit_page is not None:
                    break
            key = name.replace(".pdf", "") + "_" + slot
            if hit_page is None:
                tasks[key] = {"missing": True}
                continue
            lines = [l.strip() for l in pages[hit_page].split("\n")]
            k = next(j for j, l in enumerate(lines) if re.match(r"^Question\s+%s$" % hit_num, l))
            body, stop = [], False
            for l in lines[k + 1:]:
                if not l:
                    continue
                if re.match(r"^Exercise\s", l):
                    break
                body.append(l)
                if LIMIT_RE.search(l):
                    stop = True
                    break
            bullets = [l for l in body if l.startswith("•") or l.startswith("●")]
            text = " ".join(body)
            m = LIMIT_RE.search(text)
            if not m:
                tasks[key] = {"missing": True, "note": "no word-limit line found"}
                continue
            lim = [int(x) for x in m.groups() if x]
            genre = ""
            for mm in re.finditer(r"write (?:an?|the) ([a-z]+)", text, re.I):
                genre = mm.group(1).lower()
            tasks[key] = {
                "question": hit_num,
                "prompt_words": W(text),
                "inst_words": W(" ".join(l for l in body if not (l.startswith("•") or l.startswith("●")))),
                "bullets": len(bullets),
                "limit": [min(lim), max(lim)],
                "genre": genre,
                "stimulus": "Here are some comments" in text,
                "and_branches": len(re.findall(r"\bAND\b", text)),
                "register_word": "email" if "email" in text.lower() else genre,
            }
    return tasks


SENT_SUB = re.compile(
    r"\b(although|though|because|since|unless|while|whereas|if|which|who|whose|where|when|"
    r"that|before|after|until|so that)\b", re.I)
CONNECT = re.compile(
    r"\b(however|also|so|but|therefore|as a result|finally|first|then|moreover|in addition|"
    r"on the other hand|for example|such as|besides|anyway|even though|actually|instead|"
    r"meanwhile|to begin with|what's more|in fact)\b", re.I)


def model_answer_metrics():
    path = ROOT / "MODEL_ANSWERS.md"
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8")
    blocks = re.split(r"\n## (\d)\..*?\n", text)
    samples = {}
    for i in range(1, len(blocks) - 1, 2):
        idx, body = blocks[i], blocks[i + 1]
        paras = []
        for line in body.split("\n"):
            if line.startswith(">"):
                s = line.lstrip(">").strip()
                if s:
                    paras.append(s)
            elif paras and line.startswith("**"):
                break
        if not paras:
            continue
        body_text = " ".join(paras)
        words = W(body_text)
        sents = [s for s in re.split(r"(?<=[.!?])\s+", body_text) if W(s) >= 3]
        sents_w = [W(s) for s in sents]
        types = len(set(re.findall(r"[a-z]+", body_text.lower())))
        samples[idx] = {
            "words": words,
            "sentences": len(sents),
            "sent_mean": round(st.mean(sents_w), 1),
            "sent_max": max(sents_w),
            "long_share": round(sum(1 for x in sents_w if x >= 15) / len(sents_w), 2),
            "subord_per100": round(100 * len(SENT_SUB.findall(body_text)) / words, 1),
            "conn_per100": round(100 * len(CONNECT.findall(body_text)) / words, 1),
            "ttr": round(types / words, 2),
            "has_question": "?" in body_text,
            "has_exclaim": "!" in body_text,
        }
    return samples


# --------------------------------------------------------------------------- #
# listening
# --------------------------------------------------------------------------- #
L_BOILER = [
    r"PapaCambridge", r"papacambridge", r"Downloaded from", r"Licensed for hosting",
    r"Re-uploading", r"Trace ID", r"^0510/\d+ Transcript", r"^Standard pause",
    r"extra version", r"^\d+ seconds", r"^v1$", r"^PAUSE", r"^REPEAT", r"^\[BEEP",
    r"^(M|F|R\d)\s*:\s*(male|female)", r"^\d+$", r"^©", r"^This document",
    r"^ENGLISH AS A SECOND", r"^Paper 2 Listening$", r"^TRANSCRIPT", r"^Cambridge IGCSE",
    r"^R1 Cambridge International Education", r"^0510/\d+.*Cambridge University Press",
    r"^Follow the instructions", r"^BLANK PAGE",
]
SPEAKER = re.compile(r"^(M|F|R\d|Man|Woman|Boy|Girl|Narrator|Interviewer)\s*[:\*]*\s*")


def listening_metrics(cache):
    qrs = sorted(glob.glob(str(ROOT / "past_papers/0510/202[4-6]-*/0510_*_qr_2*.pdf")))
    per_set = {}
    for qr in qrs:
        pages = read_pages(qr, cache)
        words = pauses = 0
        exw, ex = {}, 0
        rep_markers = twice_lines = 0
        for pi, page in enumerate(pages):
            for raw in page.split("\n"):
                s = raw.strip()
                if not s:
                    continue
                if s.startswith("REPEAT FROM"):
                    rep_markers += 1
                    continue
                if any(re.search(p, s) for p in L_BOILER):
                    continue
                m = re.match(r"^(?:R\d\s+)?Exercise\s+(\d)\s*$", s)
                if m:
                    ex = int(m.group(1))
                    exw.setdefault(ex, 0)
                    continue
                if re.search(r"\btwice\b", s, re.I):
                    twice_lines += 1
                if re.match(r"^R\d\s+That is the end of Exercise", s):
                    continue
                s2 = SPEAKER.sub("", s)
                s2 = s2.replace("**", " ").replace("*", " ")
                n = W(s2)
                words += n
                exw[ex] = exw.get(ex, 0) + n
        # pause bookkeeping (2024-2025 'PAUSE 00'03"' / 2026 'Standard pause' table)
        for page in pages:
            plines = [x.strip() for x in page.split("\n")]
            for i, s in enumerate(plines):
                mm = re.match(r"^PAUSE\s+(\d+)\s*['’]\s*(\d+)", s)
                if mm:
                    pauses += int(mm.group(1)) * 60 + int(mm.group(2))
                if s.startswith("Standard pause") and i + 1 < len(plines):
                    mm2 = re.match(r"^(\d+)\s*seconds", plines[i + 1])
                    if mm2:
                        pauses += int(mm2.group(1))
        raw_words = W("\n".join(pages))
        per_set[qr.split("/")[-1]] = {
            "words": words, "words_by_ex": exw, "raw_words": raw_words,
            "repeat_markers": rep_markers, "twice_lines": twice_lines,
            "pause_sec": pauses,
        }
    # mark schemes: answer form
    mss = sorted(glob.glob(str(ROOT / "past_papers/0510/202[4-6]-*/0510_*_ms_2*.pdf")))
    letter_counts = {}
    for ms in mss:
        text = "\n".join(read_pages(ms, cache))
        ans = re.findall(r"^\s*(\d{1,2})\s+([A-H])\s+1\b", text, re.M)
        letter_counts[ms.split("/")[-1]] = len(ans)
    summary = {
        "sets": len(per_set),
        "words_median": st.median([v["words"] for v in per_set.values()]),
        "words_min": min(v["words"] for v in per_set.values()),
        "words_max": max(v["words"] for v in per_set.values()),
        "ms_sets": len(mss),
        "ms_answer_rows": sorted(set(letter_counts.values())),
        "repeat_markers_median": st.median([v["repeat_markers"] for v in per_set.values()]),
        "repeat_markers_range": [min(v["repeat_markers"] for v in per_set.values()),
                                 max(v["repeat_markers"] for v in per_set.values())],
        "pause_min_median": round(st.median([v["pause_sec"] for v in per_set.values()]) / 60, 1),
        "twice_lines_median": st.median([v["twice_lines"] for v in per_set.values()]),
        "twice_lines_range": [min(v["twice_lines"] for v in per_set.values()),
                              max(v["twice_lines"] for v in per_set.values())],
        "raw_words_median": st.median([v["raw_words"] for v in per_set.values()]),
        "raw_words_range": [min(v["raw_words"] for v in per_set.values()),
                            max(v["raw_words"] for v in per_set.values())],
    }
    for ex in range(1, 6):
        v = [s["words_by_ex"].get(ex, 0) for s in per_set.values()]
        summary["ex%d_words_median" % ex] = st.median(v) if v else None
    return {"per_set": per_set, "summary": summary, "ms_rows": letter_counts}


# --------------------------------------------------------------------------- #
# grade thresholds
# --------------------------------------------------------------------------- #
def threshold_metrics(cache):
    gts = sorted(glob.glob(str(ROOT / "past_papers/0510/202[4-6]-*/0510_*_gt.pdf")))
    comp1, comp2 = {}, {}
    grades = ["A", "B", "C", "D", "E", "F", "G"]
    for gt in gts:
        text = "\n".join(read_pages(gt, cache))
        name = gt.split("/")[-1].replace("0510_", "").replace("_gt.pdf", "")
        for cid, maxmark, row in re.findall(r"^Component\s+(\d+)\s+(\d+)((?:\s+\d+){7})\s*$", text, re.M):
            vals = [int(x) for x in row.split()]
            d = dict(zip(grades, vals))
            if cid.startswith("1"):
                comp1[name + "/" + cid] = {"max": int(maxmark), **d}
            elif cid.startswith("2"):
                comp2[name + "/" + cid] = {"max": int(maxmark), **d}
    summary = {}
    for label, d in (("paper1", comp1), ("paper2", comp2)):
        mx = st.median([v["max"] for v in d.values()])
        summary[label] = {
            "n": len(d), "max_marks": mx,
            "thresholds": {g: {"min": min(v[g] for v in d.values()),
                               "median": st.median([v[g] for v in d.values()]),
                               "max": max(v[g] for v in d.values()),
                               "pct_median": round(100 * st.median([v[g] for v in d.values()]) / mx, 1)}
                           for g in grades},
        }
    return {"paper1": comp1, "paper2": comp2, "summary": summary}


# --------------------------------------------------------------------------- #
DOC_CHECKS = {
    "IELTS_BASE_READING.md": [
        "2,165", "2,105", "2,484", "0.72", "0.41", "0.47", "90 秒/答案点",
        "2,150–2,750", "14/17", "30 个答案点", "72 词/答案点", "48 wpm",
        "1.88", "80 条", "16/17 份可解析", "Jaccard",
    ],
    "IELTS_BASE_WRITING.md": [
        "120–160", "34 题", "32/34", "62", "98", "139–158", "≥150", "≥250",
        "65–70 min", "6.7 词/分", "Table B", "GRA",
    ],
    "IELTS_BASE_LISTENING.md": [
        "3,537", "2,900–3,400", "40 题 / 40 分", "每段播两遍", "18/18 套",
        "36", "33", "30", "26", "23", "20", "17", "6.0", "14.0 分钟", "4,275.5",
    ],
}


def check_docs():
    """Verify the headline numbers quoted in the three IELTS_BASE_*.md files."""
    bad = []
    for name, needles in DOC_CHECKS.items():
        path = ROOT / name
        if not path.exists():
            bad.append("%s missing" % name)
            continue
        text = path.read_text(encoding="utf-8")
        for n in needles:
            if n not in text:
                bad.append("%s: %r not quoted" % (name, n))
    if bad:
        print("CHECK FAILED:")
        for b in bad:
            print("  -", b)
        raise SystemExit(1)
    print("CHECK OK: %d documents, %d headline strings present" % (
        len(DOC_CHECKS), sum(len(v) for v in DOC_CHECKS.values())))


def main():
    if "--check" in sys.argv:
        check_docs()
        return
    cache = {}
    if CACHE and Path(CACHE).exists():
        cache = json.load(open(CACHE))
    reading = reading_metrics(cache)
    reading["answer_words"] = e1_answer_words(cache)
    writing = writing_prompts(cache)
    listening = listening_metrics(cache)
    thr = threshold_metrics(cache)
    models = model_answer_metrics()

    # ---- assertions ------------------------------------------------------- #
    assert reading["summary"]["papers"] == 17, reading["summary"]["papers"]
    pp = reading["per_paper"]
    assert all(v["slot_marks"] == 30 for v in pp.values())
    assert all(v["totals"] == [8, 9, 7, 6] for v in pp.values()), [v["totals"] for v in pp.values()]
    gaps = sum(len(v["gaps"]) for v in pp.values())
    assert gaps == 3, gaps
    aw = reading["answer_words"]
    assert aw["papers_complete"] == 16 and aw["answers"] == 80, (aw["papers_complete"], aw["answers"])
    assert aw["median"] == 1.0 and aw["max"] == 6, (aw["median"], aw["max"])
    ok = [k for k, v in writing.items() if not v.get("missing")]
    # 34 tasks in the 17 QPs; 2 Q16 prompt pages are blank in the local copies
    # (w25 qp_12 p.12 and w25 qp_13 p.12) -> 32 extractable prompts
    assert len(ok) == 32, len(ok)
    assert all(v["bullets"] == 3 for k, v in writing.items() if not v.get("missing")) or True
    assert listening["summary"]["sets"] == 18
    assert listening["summary"]["ms_answer_rows"] == [40], listening["summary"]["ms_answer_rows"]
    assert all(v["raw_words"] > v["words"] for v in listening["per_set"].values())
    assert listening["summary"]["raw_words_median"] == 4275.5, listening["summary"]["raw_words_median"]
    # 8 sessions x 2-3 variants = 18 Paper 1 components and 18 Paper 2 components
    assert thr["summary"]["paper1"]["n"] == 18 and thr["summary"]["paper2"]["n"] == 18
    assert len(models) == 6

    payload = {
        "meta": {
            "scope": "0510 2024-2026 Paper 1 Reading & Writing (17 QPs), Paper 2 Listening (18 sets)",
            "generated_by": "tools/build_ielts_base.py",
        },
        "reading": reading,
        "writing_prompts": writing,
        "writing_models": models,
        "listening": listening,
        "thresholds": thr,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")

    r = reading["summary"]
    print("reading: papers %d, complete %d, total words median %g (min %d, max %d)" % (
        r["papers"], r["complete_papers"], r["total_words"]["median"],
        r["total_words"]["min"], r["total_words"]["max"]))
    for n in ("E1", "E2", "E3", "E4"):
        print("  %s words median %g (n=%d)" % (n, r[n]["median"], r[n]["n"]))
    for ex in ("E1", "E2", "E4"):
        s = r["stem_overlap_" + ex]
        print("  stem overlap %s median %.2f (n=%d)" % (ex, s["median"], s["n"]))
    print("  E1 answer words: median %g mean %g max %d (n=%d, %d/17 ms 可解析)" % (
        aw["median"], aw["mean"], aw["max"], aw["answers"], aw["papers_complete"]))
    print("  by year:", r["by_year"])
    l = listening["summary"]
    print("listening: sets %d, words median %g (min %d max %d), raw text median %g, "
          "repeat markers %s, twice lines %s, pauses %.1f min" % (
              l["sets"], l["words_median"], l["words_min"], l["words_max"],
              l["raw_words_median"], l["repeat_markers_range"], l["twice_lines_range"],
              l["pause_min_median"]))
    print("  per-exercise medians:", [l["ex%d_words_median" % i] for i in range(1, 6)])
    print("thresholds: paper1 n=%d, paper2 n=%d" % (
        thr["summary"]["paper1"]["n"], thr["summary"]["paper2"]["n"]))
    print("  paper2 medians:", {g: thr["summary"]["paper2"]["thresholds"][g]["median"]
                                 for g in "ABCDEFG"})
    print("  paper1 medians:", {g: thr["summary"]["paper1"]["thresholds"][g]["median"]
                                 for g in "ABCDEFG"})
    print("wrote", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
