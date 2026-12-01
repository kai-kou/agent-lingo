#!/usr/bin/env python3
"""Count tokens for the agent-lingo Issue #2 baseline.

Reads a JSONL corpus with {"id", "shape", "ja", "al0"} and reports
tiktoken cl100k_base token counts for the Japanese text and its AL0
hand conversion, plus the AL0/Japanese ratio (mean and median).

Items without "al0" are counted for Japanese only; their ratio is
skipped (AL0 conversion by yuzu is still pending for those items).

Usage:
    .venv/bin/python bench/count_tokens.py bench/corpus-sample.jsonl

Local runs only; no GitHub Actions (Issue #2 scope).
"""

import json
import statistics
import sys

import tiktoken

ENCODING = "cl100k_base"


def count(text, enc):
    return len(enc.encode(text))


def main(path):
    enc = tiktoken.get_encoding(ENCODING)
    ratios = []
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            item = json.loads(line)
            ja_n = count(item["ja"], enc)
            al0 = item.get("al0") or ""
            al0_n = count(al0, enc) if al0 else None
            ratio = (al0_n / ja_n) if al0_n is not None and ja_n else None
            if ratio is not None:
                ratios.append(ratio)
            rows.append((item["id"], item.get("shape", ""), ja_n, al0_n, ratio))

    for item_id, shape, ja_n, al0_n, ratio in rows:
        ratio_s = f"{ratio:.3f}" if ratio is not None else "-"
        al0_s = str(al0_n) if al0_n is not None else "-"
        print(f"{item_id}\t{shape}\tja={ja_n}\tal0={al0_s}\tratio={ratio_s}")
    print(f"items={len(rows)} with_ratio={len(ratios)}")
    if ratios:
        print(f"mean_ratio={statistics.mean(ratios):.3f}")
        print(f"median_ratio={statistics.median(ratios):.3f}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "bench/corpus-sample.jsonl")
