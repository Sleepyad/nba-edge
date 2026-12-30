#!/usr/bin/env python3
"""Lab experiment 9: the ladder's pick rule against real DraftKings lines and odds.

ESPN's feed keeps the pregame DraftKings props of finished games, so past days can be priced at the real line
and paid at the real odds. The first run downloads them (about 30 seconds) into a cache file; later runs reuse it.
Each case is one the ladder could have picked (same filters as ladder_backtest.py) with only earlier games as history.

Usage: python lab/book_backtest.py --db PATH --start 2026-10-27 --end <yesterday> [--which close|open]
Only reads data.
"""
import argparse
import csv
import json
import math
import os
import random
import sqlite3
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ladder_backtest as L  # noqa: E402

N = L.N
URL = "https://sports.core.api.espn.com/v2/sports/basketball/leagues/nba/events/%s/competitions/%s/odds/100/propBets?limit=1000&page=%d"
KINDS = {"Total Points": "pts", "Total Rebounds": "reb", "Total Assists": "ast", "Total 3-Point Field Goals": "3pm"}


def fetch(gid):
    rows, page = [], 1
    while True:
        j = N.http_json(URL % (gid, gid, page))
        for i in j.get("items", []):
            if i["type"]["name"] in KINDS and "athlete" in i:
                rows.append([int(i["athlete"]["$ref"].split("/athletes/")[1].split("?")[0]), KINDS[i["type"]["name"]], i["odds"]])
        if page >= j.get("pageCount", 1):
            return rows
        page += 1


def book(games, cache):
    """{(game_id, player_id, stat): [over entry, under entry]}. Entries come in pairs, over first."""
    have = json.load(open(cache)) if os.path.exists(cache) else {}
    todo = [g for g in games if g not in have]
    with ThreadPoolExecutor(6) as ex:
        for g, r in zip(todo, ex.map(fetch, todo)):
            have[g] = r
    if todo:
        json.dump(have, open(cache, "w"))
    out = defaultdict(list)
    for g in games:
        for pid, st, o in have[g]:
            out[g, pid, st].append(o)
    return out


def side_price(pair, which):
    """(line, over odds, under odds) or None when the pair is not usable."""
    k = "open" if which == "open" else "value"
    try:
        lines = [float(o["total"][k]) for o in pair]
        odds = [int(str(o["american"][k]).replace("EVEN", "100")) for o in pair]
    except (KeyError, TypeError, ValueError):
        return None
    if len(pair) != 2 or lines[0] != lines[1] or not lines[0] % 1:
        return None
    return lines[0], odds[0], odds[1]


def show(name, picks, rng):
    """picks: [(date, conf, win, odds, book_p)] one per day."""
    n = len(picks)
    if n < 5:
        print("%-46s only %d days" % (name, n))
        return
    pnl = [(N.dec(o) - 1) if w else -1 for _, _, w, o, _ in picks]
    bs = sorted(sum(rng.choices(pnl, k=n)) / n for _ in range(1000))
    streak = best = 0
    for p in picks:
        streak = streak + 1 if p[2] else 0
        best = max(best, streak)
    print("%-46s %3d picks  hit %.1f%% (model %.1f%%, book %.1f%%)  avg pays x%.2f  return %+.1f%% [%+.0f, %+.0f]  best run %d" % (
        name, n, 100 * sum(p[2] for p in picks) / n, 100 * sum(p[1] for p in picks) / n,
        100 * sum(p[4] for p in picks) / n, sum(N.dec(p[3]) for p in picks) / n,
        100 * sum(pnl) / n, 100 * bs[25], 100 * bs[975], best))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=N.DEFAULT_DB)
    ap.add_argument("--start", default="2026-10-27")
    ap.add_argument("--end", required=True)
    ap.add_argument("--which", default="close", choices=["close", "open"])
    ap.add_argument("--cache", default="/tmp/book_props.json")
    a = ap.parse_args()
    mem = sqlite3.connect(":memory:")
    mem.row_factory = sqlite3.Row
    sqlite3.connect(a.db).backup(mem)
    mem.execute("DELETE FROM game_log WHERE game_date > ?", (a.end,))
    ctx, boost = N.compute_ctx(mem, before=a.start), N.compute_boost(mem, before=a.start)
    by, games, played = L.load(mem)
    gid = {(r["player_id"], r["game_date"]): r["game_id"] for lst in by.values() for r in lst}
    props = book([g for g, r in games.items() if a.start <= r["game_date"] <= a.end], a.cache)
    L.MIN_LINE = {s: 0 for s in L.STATS}
    cases = []
    for c in L.build(mem, by, games, played, a.start, a.end, ctx, boost):
        proxy = c["line"]
        pr = side_price(props.get((gid[c["pid"], c["date"]], c["pid"], c["stat"]), []), a.which)
        if not pr:
            continue
        c["line"], over, under = pr
        io, iu = 1 / N.dec(over), 1 / N.dec(under)
        c.update(proxy=proxy, over=over, under=under, bp=io / (io + iu), mp=L.v_live(c), won=c["y"] > c["line"])
        cases.append(c)
    n = len(cases)
    print("%d real DraftKings %s lines, %s to %s, %d days" % (n, a.which, a.start, a.end, len({c["date"] for c in cases})))
    print("proxy line equals the real line on %.0f%% of them; mean gap %.2f" % (
        100 * sum(c["proxy"] == c["line"] for c in cases) / n, sum(abs(c["proxy"] - c["line"]) for c in cases) / n))

    def ll(f):
        return -sum(math.log(min(max(f(c) if c["won"] else 1 - f(c), 1e-4), 1)) for c in cases) / n

    print("\nWho predicts better at the real line? log loss, lower is better (0.6931 = coin flip)")
    for w in (0, .25, .5, .75, 1):
        print("   %3.0f%% model + %3.0f%% book   %.4f" % (100 * w, 100 - 100 * w, ll(lambda c: w * c["mp"] + (1 - w) * c["bp"])))

    sides = []
    for c in cases:
        for over in (True, False):
            mp = c["mp"] if over else 1 - c["mp"]
            sides.append((c["date"], mp, c["won"] == over, c["over"] if over else c["under"],
                          c["bp"] if over else 1 - c["bp"], abs(c["spread"] or 0) < 10, c["pid"]))
    print("\nModel confidence at the real line vs what happened (every line)")
    for lo in (.5, .55, .6, .65, .7, .75, .8):
        g = [s for s in sides if lo <= s[1] < lo + .05]
        if g:
            print("   %2.0f-%2.0f%%  n=%5d  book said %.1f%%  hit %.1f%%  return %+.1f%%" % (
                100 * lo, 100 * lo + 5, len(g), 100 * sum(s[4] for s in g) / len(g), 100 * sum(s[2] for s in g) / len(g),
                100 * sum((N.dec(s[3]) - 1) if s[2] else -1 for s in g) / len(g)))

    ok = [s for s in sides if s[5]]

    def daily(keep, score):
        day = {}
        for s in ok:
            if keep(s) and (s[0] not in day or score(s) > score(day[s[0]])):
                day[s[0]] = s
        return [day[d][:5] for d in sorted(day)]

    def ev(s, w=1.0):
        return (w * s[1] + (1 - w) * s[4]) * N.dec(s[3]) - 1

    rng = random.Random(1)
    print("\nOne pick a day, spreads of 10+ skipped, paid at the real odds (brackets: 95% range by resampling days)")
    show("current rule: highest model 65-80%", daily(lambda s: .65 <= s[1] <= .8, lambda s: s[1]), rng)
    show("  same, but must beat the price", daily(lambda s: .65 <= s[1] <= .8 and ev(s) > 0, lambda s: s[1]), rng)
    show("best model edge, model 55%+", daily(lambda s: .55 <= s[1] <= .8, lambda s: ev(s)), rng)
    show("best model edge, model 60%+", daily(lambda s: .60 <= s[1] <= .8, lambda s: ev(s)), rng)
    show("highest book chance", daily(lambda s: s[4] <= .8, lambda s: s[4]), rng)
    show("highest 25% model + 75% book", daily(lambda s: .25 * s[1] + .75 * s[4] <= .8, lambda s: .25 * s[1] + .75 * s[4]), rng)
    show("highest half model, half book", daily(lambda s: (s[1] + s[4]) / 2 <= .8, lambda s: s[1] + s[4]), rng)

    # the ladder's own logged picks, moved to the real line of that day
    n = logged = real = tighter = 0
    units = 0.0
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "paper_bets.csv"), encoding="utf-8") as f:
        for b in csv.DictReader(f):
            pid = int(b["player_id"])
            if not b["ticket"].startswith("LADDER") or b["status"] not in ("win", "lose") or "proxy" not in b["reason"]:
                continue
            pr = side_price(props.get((gid.get((pid, b["game_date"])), pid, b["stat"]), []), a.which)
            if not pr:
                continue
            over = b["side"] == "over"
            won = (float(b["actual"]) > pr[0]) == over
            n, logged, real = n + 1, logged + (b["status"] == "win"), real + won
            tighter += (pr[0] > float(b["line"])) == over and pr[0] != float(b["line"])
            units += N.dec(pr[1] if over else pr[2]) - 1 if won else -1
    if n:
        print("\nLogged proxy ladder picks that had a real line: %d. Won at the proxy line %d, at the real line %d (%+.1f units). "
              "Real line was tougher on %d" % (n, logged, real, units, tighter))

if __name__ == "__main__":
    main()
