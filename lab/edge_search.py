#!/usr/bin/env python3
"""Lab experiment 10: simple reasons a DraftKings prop might be mispriced, each tested on two halves of the season.

Every bet is priced at the OPENING or CLOSING real odds. An idea only counts if it holds in both halves.
Usage: python lab/edge_search.py --db PATH --cache FILE --end <yesterday>   (cache from book_backtest.py)
Only reads data.
"""
import argparse
import os
import random
import sqlite3
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book_backtest as B  # noqa: E402

L, N = B.L, B.N


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True)
    ap.add_argument("--cache", default="/tmp/book_props.json")
    ap.add_argument("--start", default="2026-10-27")
    ap.add_argument("--split", default="2026-11-28")
    ap.add_argument("--end", required=True)
    a = ap.parse_args()
    mem = sqlite3.connect(":memory:")
    mem.row_factory = sqlite3.Row
    sqlite3.connect(a.db).backup(mem)
    mem.execute("DELETE FROM game_log WHERE game_date > ?", (a.end,))
    ctx, boost = N.compute_ctx(mem, before=a.start), N.compute_boost(mem, before=a.start)
    by, games, played = L.load(mem)
    gid = {(r["player_id"], r["game_date"]): r["game_id"] for lst in by.values() for r in lst}
    props = B.book([g for g, r in games.items() if a.start <= r["game_date"] <= a.end], a.cache)
    L.MIN_LINE = {s: 0 for s in L.STATS}
    bets = []
    for c in L.build(mem, by, games, played, a.start, a.end, ctx, boost):
        pair = props.get((gid[c["pid"], c["date"]], c["pid"], c["stat"]), [])
        op, cl = B.side_price(pair, "open"), B.side_price(pair, "close")
        if not op or not cl:
            continue
        for when, p in (("open", op), ("close", cl)):
            c["line"] = p[0]
            m = L.v_live(c)
            io, iu = 1 / N.dec(p[1]), 1 / N.dec(p[2])
            q = io / (io + iu)
            for over in (1, 0):
                s = 1 if over else -1
                bets.append(dict(date=c["date"], when=when, over=over, stat=c["stat"], line=p[0], odds=p[1] if over else p[2],
                                 m=m if over else 1 - m, b=q if over else 1 - q, pid=c["pid"], won=(c["y"] > p[0]) == bool(over),
                                 rest=c["rest"], out=c["n_out"], starter=c["starter"], spread=abs(c["spread"] or 0),
                                 move=s * (cl[0] - op[0]), hot=s * (sum(c["xs"][:5]) / 5 - sum(c["xs"]) / len(c["xs"]))))
    ideas = [
        ("every over", "baseline", lambda x: x["over"]),
        ("every under", "fans like betting overs", lambda x: not x["over"]),
        ("unders, line 20+ pts", "stars' overs are the popular bet", lambda x: not x["over"] and x["stat"] == "pts" and x["line"] >= 20),
        ("threes under", "threes are streaky, fans chase overs", lambda x: not x["over"] and x["stat"] == "3pm"),
        ("against a hot or cold last 5", "recent form is overrated", lambda x: x["hot"] < -2 and x["stat"] == "pts"),
        ("with a hot or cold last 5", "the opposite", lambda x: x["hot"] > 2 and x["stat"] == "pts"),
        ("closing: with a line move of 1+", "sharp money keeps winning", lambda x: x["when"] == "close" and x["move"] >= 1),
        ("closing: against a line move of 1+", "moves overshoot", lambda x: x["when"] == "close" and x["move"] <= -1),
        ("overs with 3+ teammates out", "book slow on extra usage", lambda x: x["over"] and x["out"] >= 3),
        ("unders in 10+ spreads, starters", "blowouts cut minutes", lambda x: not x["over"] and x["spread"] >= 10 and x["starter"]),
        ("unders after 3+ days off", "rust", lambda x: not x["over"] and x["rest"] >= 3),
        ("book favorites 65%+", "longshots are overpriced", lambda x: x["b"] >= .65),
        ("book longshots under 38%", "the opposite", lambda x: x["b"] < .38),
        ("model beats price by 5%+", "the model sees something", lambda x: x["m"] * N.dec(x["odds"]) > 1.05),
        ("  same, unders only", "two ideas together", lambda x: not x["over"] and x["m"] * N.dec(x["odds"]) > 1.05),
        ("model and book both 60%+", "agreement", lambda x: x["m"] >= .6 and x["b"] >= .6),
    ]
    rng = random.Random(1)

    def stats(g):
        if not g:
            return "      none          "
        r = [(N.dec(x["odds"]) - 1) if x["won"] else -1 for x in g]
        return "n=%5d hit %.1f%% ret %+5.1f%%" % (len(g), 100 * sum(x["won"] for x in g) / len(g), 100 * sum(r) / len(r))

    print("%d tests: with this many, one or two look good by luck. Break-even is a return of 0%%.\n" % (2 * len(ideas)))
    for when in ("open", "close"):
        print("Bet at the %s price        first half (to %s)              second half                  all, 95%% range" % (when, a.split))
        for name, why, f in ideas:
            g = [x for x in bets if x["when"] == when and f(x)]
            if not g:
                continue
            days = defaultdict(lambda: [0.0, 0])
            for x in g:
                d = days[x["date"]]
                d[0] += (N.dec(x["odds"]) - 1) if x["won"] else -1
                d[1] += 1
            v = list(days.values())
            bs = []
            for _ in range(400):
                t = rng.choices(v, k=len(v))
                bs.append(sum(p[0] for p in t) / sum(p[1] for p in t))
            bs.sort()
            print("  %-36s %s | %s | [%+.1f, %+.1f]" % (name, stats([x for x in g if x["date"] < a.split]),
                                                   stats([x for x in g if x["date"] >= a.split]), 100 * bs[10], 100 * bs[389]))
        print()

    def chance(x):
        return .25 * x["m"] + .75 * x["b"]

    def value(x):
        return x["m"] * N.dec(x["odds"])

    print("Top picks per day, one per player, spreads of 10+ skipped")
    for when in ("open", "close"):
        for name, score, keep in (("safest blend", chance, lambda x: chance(x) <= .8),
                                  ("safest blend, unders only", chance, lambda x: chance(x) <= .8 and not x["over"]),
                                  ("best model value, book 45%+, unders", value, lambda x: not x["over"] and x["b"] >= .45 and x["m"] <= .8)):
            day = defaultdict(list)
            for x in bets:
                if x["when"] == when and x["spread"] < 10 and keep(x):
                    day[x["date"]].append(x)
            for k in (1, 5):
                g = []
                for v in day.values():
                    seen = set()
                    for x in sorted(v, key=score, reverse=True):
                        if x["pid"] not in seen:
                            seen.add(x["pid"])
                            g.append(x)
                        if len(seen) == k:
                            break
                print("  %-5s %-36s top %d  %s | %s | all %s" % (when, name, k, stats([x for x in g if x["date"] < a.split]),
                                                                stats([x for x in g if x["date"] >= a.split]), stats(g)))


if __name__ == "__main__":
    main()
