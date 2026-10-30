"""逐格只读 dump：从产物读 seed_admit 及其上游（glyph_match、rare_candidates、align_ref、context_decision）的字段。

用法：
  python dump_seed_admit.py --new <新产物根(含 vol/步/p0001.json)> --base <基线产物根> \
      --book vol11 --cells vol11:83:1:6,vol11:12:2:14 --out out.tsv \
      [--seed-py <open-guji-cv/open_guji_cv/steps/seed_admit.py>]
只读，不写产物。新旧两边都读；缺字段写空。doubt 名取自 seed_admit.py 里的 doubts.append("…")，
triggered = 该格 doubts 里有的，untriggered = 其余已定义的 doubt 名。
"""
import argparse
import csv
import json
import os
import re
from collections import defaultdict


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def page_of(cell_id):
    return int(cell_id.split(":")[1])


def seed_index(root, book, page):
    p = os.path.join(root, book, "seed_admit", f"p{page:04d}.json")
    if not os.path.exists(p):
        return {}
    d = load_json(p)["seed_admit"]
    return {c["id"]: c for col in d["columns"] for c in col.get("chars", [])}


def glyph_index(root, book, page):
    p = os.path.join(root, book, "glyph_match", f"p{page:04d}.json")
    if not os.path.exists(p):
        return {}
    d = load_json(p)["glyph_match"]
    out = {}
    for col in d.get("columns", []):
        for c in col.get("chars", []):
            out[c["id"]] = c
    return out


def rare_index(root, book, page):
    p = os.path.join(root, book, "rare_candidates", f"p{page:04d}.json")
    if not os.path.exists(p):
        return {}
    d = load_json(p)["rare_candidates"]
    out = {}
    for col in d.get("columns", []):
        for c in col.get("chars", []):
            out[c["id"]] = c
    for c in d.get("chars", []) if isinstance(d.get("chars"), list) else []:
        out[c["id"]] = c
    return out


def align_index(root, book, page):
    p = os.path.join(root, book, "align_ref", f"p{page:04d}.json")
    if not os.path.exists(p):
        return {}, {}
    d = load_json(p)["align_ref"]
    chars = {c["id"]: c for c in d.get("chars", [])}
    coord = {c["id"]: c for c in d.get("coord", [])}
    return chars, coord


def ctx_index(root, book, page):
    p = os.path.join(root, book, "context_decide", f"p{page:04d}.json")
    if not os.path.exists(p):
        return {}
    d = load_json(p)["context_decision"]
    out = {}
    for col in d.get("columns", []):
        for c in col.get("chars", []):
            out[c["id"]] = c
    return out


def defined_doubts(seed_py):
    if not seed_py or not os.path.exists(seed_py):
        return []
    src = open(seed_py, encoding="utf-8").read()
    names = set(re.findall(r'doubts\.append\("([a-z_]+)"\)', src))
    return sorted(names)


def top_k(pairs, k=3):
    return ";".join(f"{c}:{round(float(s), 4)}" for c, s in pairs[:k] if c is not None)


def describe(root, book, cell_id, seed_py, defined):
    page = page_of(cell_id)
    seed = seed_index(root, book, page).get(cell_id, {})
    ev = seed.get("evidence") or {}
    gm = glyph_index(root, book, page).get(cell_id, {})
    rc = rare_index(root, book, page).get(cell_id, {})
    al_chars, al_coord = align_index(root, book, page)
    al = al_chars.get(cell_id, {})
    co = al_coord.get(cell_id, {})
    cx = ctx_index(root, book, page).get(cell_id, {})
    triggered = list(seed.get("doubts") or [])
    untriggered = [d for d in defined if d not in triggered]
    rare_top = sorted(((c["char"], c["score"]) for c in (rc.get("candidates") or [])), key=lambda x: -x[1])
    return {
        "channel": seed.get("channel"),
        "char": seed.get("char"),
        "admit": seed.get("admit"),
        "verdict": ev.get("verdict"),
        "cov": ev.get("cov"),
        "guard": ev.get("guard"),
        "wmax": ev.get("wmax"),
        "glyph_top3": top_k(sorted(gm.get("candidates") or [], key=lambda x: -x[1])),
        "rare_top3": top_k(rare_top),
        "align_char": al.get("align_char", ""),
        "align_op": al.get("align_op", ""),
        "coord_ref_char": co.get("ref_char", ""),
        "ctx_char": cx.get("char", ""),
        "ctx_margin": cx.get("margin", ""),
        "ctx_used": cx.get("used_context", ""),
        "ctx_ranked_top3": top_k(cx.get("ranked") or []),
        "doubts_triggered": ";".join(triggered),
        "doubts_untriggered": ";".join(untriggered),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--new", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--book", default="vol11")
    ap.add_argument("--cells", required=True, help="逗号分隔的 cell_id")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed-py", default="")
    a = ap.parse_args()
    defined = defined_doubts(a.seed_py)
    ids = [x for x in a.cells.split(",") if x]
    fields = ["cell_id", "page",
              "base_channel", "base_char", "base_admit", "base_verdict", "base_cov",
              "new_channel", "new_char", "new_admit", "new_verdict", "new_cov", "new_guard", "new_wmax",
              "glyph_top3", "rare_top3", "align_char", "align_op", "coord_ref_char",
              "ctx_char", "ctx_margin", "ctx_used", "ctx_ranked_top3",
              "doubts_triggered", "doubts_untriggered"]
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, delimiter="\t")
        w.writeheader()
        for cid in ids:
            n = describe(a.new, a.book, cid, a.seed_py, defined)
            b = describe(a.base, a.book, cid, a.seed_py, defined)
            row = {"cell_id": cid, "page": page_of(cid),
                   "base_channel": b["channel"], "base_char": b["char"], "base_admit": b["admit"],
                   "base_verdict": b["verdict"], "base_cov": b["cov"],
                   "new_channel": n["channel"], "new_char": n["char"], "new_admit": n["admit"],
                   "new_verdict": n["verdict"], "new_cov": n["cov"], "new_guard": n["guard"],
                   "new_wmax": n["wmax"]}
            for k in ["glyph_top3", "rare_top3", "align_char", "align_op", "coord_ref_char",
                      "ctx_char", "ctx_margin", "ctx_used", "ctx_ranked_top3",
                      "doubts_triggered", "doubts_untriggered"]:
                row[k] = n[k]
            w.writerow(row)
    print("wrote", a.out, len(ids), "cells")


if __name__ == "__main__":
    main()
