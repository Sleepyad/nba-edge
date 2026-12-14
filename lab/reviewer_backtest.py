#!/usr/bin/env python3
"""Lab experiment 8: does a fixed-rule "line reviewer" raise the ladder's daily hit rate?

The ladder takes, each day, the single highest v2 pick in the 65-80% band (no 10+ point spreads, no flux).
A reviewer looks at that day's candidates and may veto or re-rank them with fixed, backtestable rules.
This script rebuilds every past case with lab/ladder_backtest.py (priced from earlier games only), then
compares the baseline daily pick against each reviewer rule.

Limitation: players who did not play are not in the game log, so voids (DNPs) cannot be measured here.
Rules aimed at voids (long layoffs) are only scored on hit rate.

Usage: python lab/reviewer_backtest.py --db PATH --start A --end B
Only reads data.
"""
import argparse
import math
import os
import sqlite3
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import nba_edge as N  # noqa: E402
import ladder_backtest as L  # noqa: E402

LO, HI = 0.65, 0.80


def against10(c, over):
    """How many of the last 10 games went the other way from the pick."""
    xs = c["xs"][:10]
    return sum(1 for x in xs if (x < c["line"] if over else x > c["line"]))


def min_sd(c):
    ms = c["ms"][:10]
    m = sum(ms) / len(ms)
    return (sum((x - m) ** 2 for x in ms) / len(ms)) ** 0.5


def candidates(cases, probs):
    day = defaultdict(list)
    for c, p in zip(cases, probs):
        over = p >= 0.5
        conf = p if over else 1 - p
        if not (LO <= conf <= HI):
            continue
        if c["spread"] is not None and abs(c["spread"]) >= 10:
            continue
        win = c["y"] > c["line"] if over else c["y"] < c["line"]
        day[c["date"]].append(dict(c=c, conf=conf, over=over, win=win, ag=against10(c, over), msd=min_sd(c)))
    for v in day.values():
        v.sort(key=lambda x: -x["conf"])
    return day


def top(cands, keep):
    for x in cands:
        if keep(x):
            return x
    return None


RULES = {
    "baseline (highest pick)": lambda v: top(v, lambda x: True),
    "skip 5+ days without a game": lambda v: top(v, lambda x: x["c"]["rest"] < 5),
    "skip 3+ days without a game": lambda v: top(v, lambda x: x["c"]["rest"] < 3),
    "skip if 6+ of last 10 went against": lambda v: top(v, lambda x: x["ag"] < 6),
    "skip if 5+ of last 10 went against": lambda v: top(v, lambda x: x["ag"] < 5),
    "skip if 4+ of last 10 went against": lambda v: top(v, lambda x: x["ag"] < 4),
    "top 2, steadier minutes": lambda v: min(v[:2], key=lambda x: x["msd"]) if v else None,
    "top 3, fewest against in last 10": lambda v: min(v[:3], key=lambda x: (x["ag"], -x["conf"])) if v else None,
    "unders only": lambda v: top(v, lambda x: not x["over"]),
    "starters only": lambda v: top(v, lambda x: x["c"]["starter"]),
    "combo: rest<5 and against<6": lambda v: top(v, lambda x: x["c"]["rest"] < 5 and x["ag"] < 6),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=os.environ.get("NBA_DB", N.DEFAULT_DB))
    ap.add_argument("--start", required=True)
    ap.add_argument("--end", required=True)
    a = ap.parse_args()
    mem = sqlite3.connect(":memory:")
    mem.row_factory = sqlite3.Row
    sqlite3.connect(a.db).backup(mem)
    mem.execute("DELETE FROM game_log WHERE game_date > ?", (a.end,))
    mem.execute("DELETE FROM games WHERE game_date > ?", (a.end,))
    ctx, boost = N.compute_ctx(mem, before=a.start), N.compute_boost(mem, before=a.start)
    by, games, played = L.load(mem)
    cases = L.build(mem, by, games, played, a.start, a.end, ctx, boost)
    probs = [L.v_live(c) for c in cases]
    day = candidates(cases, probs)
    print("%d cases, %d days with a candidate, %s to %s\n" % (len(cases), len(day), a.start, a.end))
    base = {d: RULES["baseline (highest pick)"](v) for d, v in day.items()}
    for name, f in RULES.items():
        n = w = changed = cw = bw = 0
        for d, v in sorted(day.items()):
            x = f(v)
            if x is None:
                continue
            n += 1
            w += x["win"]
            if x is not base[d]:
                changed += 1
                cw += x["win"]
                bw += base[d]["win"]
        se = math.sqrt(w / n * (1 - w / n) / n) if n else 0
        print("%-38s days %4d  hit %5.1f%% (+/- %.1f)  changed %3d days: new %d wins vs baseline %d" % (
            name, n, 100 * w / n, 100 * se, changed, cw, bw))


if __name__ == "__main__":
    main()
