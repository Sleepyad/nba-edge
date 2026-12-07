#!/usr/bin/env python3
"""Lab experiment 7: backtest the ladder's exact pick situation and test model changes against it.

The ladder prices regular rotation players (last-10 minutes >= 20, 15+ games with the team) at a PROXY line
(last-10 mean rounded to x.5) and takes picks the model rates 65% to 70%. The older `calibrate` command tests
lines at mu +/- k*sd, which is not that situation. This script rebuilds every past player-game as it looked the
day before (only earlier games, opponent factors and context fitted on earlier dates), prices it with several
model variants, and reports:
  - log loss and Brier on every proxy-line case (both sides: the over is priced, the under is 1 - P(over))
  - calibration in the pick zone (55% to 75%) by bucket
  - the 65-70% band: how many picks, predicted vs actual hit rate, and the month-to-month spread of that rate

Usage: python lab/ladder_backtest.py --db PATH --fit-start A --test-start B --test-end C [--variants a,b]
Only reads data.
"""
import argparse
import bisect
import math
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import nba_edge as N  # noqa: E402

STATS = ("pts", "reb", "ast", "3pm")
MIN_LINE = {"pts": 9.5, "reb": 3.5, "ast": 2.5, "3pm": 1.5}
COLS = {"pts": "pts", "reb": "reb", "ast": "ast", "3pm": "fg3m"}


def load(con):
    by = defaultdict(list)
    for r in con.execute("SELECT player_id, team, game_id, game_date, season, season_type, home, opp, mins, starter, "
                         "pts, reb, ast, fg3m FROM game_log WHERE mins>0 ORDER BY player_id, game_date, game_id"):
        by[r["player_id"]].append(dict(r))
    games = {r["game_id"]: dict(r) for r in con.execute("SELECT * FROM games")}
    played = defaultdict(set)
    for pid, lst in by.items():
        for r in lst:
            if r["mins"] >= 5:
                played[r["game_id"]].add(pid)
    return by, games, played


class OppTable:
    """Opponent factors as the live model computes them, but only from games before a date (cached by week)."""

    def __init__(self, by):
        self.rows = [r for lst in by.values() for r in lst if r["season_type"] == "Regular Season" and r["mins"] >= 15]
        self.rows.sort(key=lambda r: r["game_date"])
        self.dates = [r["game_date"] for r in self.rows]
        self.cache = {}

    def get(self, day, season):
        key = (day[:8] + "%02d" % (int(day[8:]) // 7 * 7), season)
        if key in self.cache:
            return self.cache[key]
        k = bisect.bisect_left(self.dates, key[0])
        cur = [r for r in self.rows[:k] if r["season"] == season]
        seasons = {season}
        if len({r["game_id"] for r in cur}) < 100:
            prev = sorted({r["season"] for r in self.rows[:k] if r["season"] < season})
            if prev:
                seasons.add(prev[-1])
        rows = [r for r in self.rows[:k] if r["season"] in seasons]
        out = {}
        for st in STATS:
            c = COLS[st]
            base = defaultdict(lambda: [0.0, 0])
            for r in rows:
                b = base[r["player_id"]]
                b[0] += r[c]
                b[1] += 1
            num, den, cnt = defaultdict(float), defaultdict(float), defaultdict(int)
            for r in rows:
                b = base[r["player_id"]]
                num[r["opp"]] += r[c]
                den[r["opp"]] += b[0] / b[1]
                cnt[r["opp"]] += 1
            out[st] = {t: 1 + (num[t] / den[t] - 1) * cnt[t] / (cnt[t] + N.OPP_SHRINK) for t in num if den[t] > 0}
        self.cache[key] = out
        return out


def build(con, by, games, played, start, end, ctx, boost):
    """One case per (player-game, stat) in [start, end] that the ladder could have picked."""
    opp = OppTable(by)
    dates_by = {pid: [r["game_date"] for r in lst if r["mins"] >= 5] for pid, lst in by.items()}
    cases = []
    for pid, lst in by.items():
        hist = [r for r in lst if r["mins"] >= 5]
        hdates = [r["game_date"] for r in hist]
        for row in lst:
            d = row["game_date"]
            if not (start <= d <= end) or row["season_type"] != "Regular Season":
                continue
            k = bisect.bisect_left(hdates, d)
            prior = hist[max(0, k - 40):k][::-1]
            if len(prior) < 15:
                continue
            m10 = sum(r["mins"] for r in prior[:10]) / 10
            if m10 < 20:
                continue
            if sum(1 for r in prior if r["team"] == row["team"]) < 15:
                continue  # flux: newcomer to the team
            g = games.get(row["game_id"], {})
            spread, total = g.get("spread"), g.get("total")
            if spread is not None and g.get("home") != row["team"]:
                spread_team = -spread
            else:
                spread_team = spread
            starter = sum(1 for r in prior[:5] if r["starter"]) >= 3
            fm, _ = N.ctx_factors(ctx, "pts", starter, spread, total)
            of = opp.get(d, row["season"])
            # teammates out tonight (rotation players with splits who did not play)
            pdates = [r["game_date"] for r in prior]
            same = [r["team"] == prior[0]["team"] for r in prior]
            comp = {c: sum(r[COLS[c]] for r in prior[:10]) / 10 for c in N.BOOST_STATS}
            ents = []
            for y, arr in (boost or {}).get(pid, {}).items():
                ds = dates_by.get(y, [])
                j = bisect.bisect_left(ds, d)
                f = N.absent_fraction(pdates, N.HALFLIFE, ds[max(0, j - 40):j], same)
                ents.append((arr, y not in played[row["game_id"]], f))
            prev_d = prior[0]["game_date"]
            rest = (_date(d) - _date(prev_d)).days
            for st in STATS:
                xs = [r[COLS[st]] for r in prior]
                line = round(sum(xs[:10]) / 10 - 0.5) + 0.5
                if line < MIN_LINE[st]:
                    continue
                _, ft = N.ctx_factors(ctx, st, starter, spread, total)
                um = N.usage_mult(ents, st, comp) if ents else 1.0
                cases.append(dict(
                    pid=pid, date=d, stat=st, line=line, y=row[COLS[st]], mins=row["mins"],
                    xs=xs, ms=[r["mins"] for r in prior], home=row["home"], rest=rest,
                    fo=of[st].get(row["opp"], 1.0), fm=fm, ft=ft, um=um, spread=spread_team, total=total,
                    starter=starter, n_out=sum(1 for e in ents if e[1])))
    return cases


def _date(s):
    from datetime import date
    return date.fromisoformat(s)


# ----------------------------------------------------------------------------- scoring
def evaluate(name, cases, probs, band=(0.65, 0.70)):
    n = len(cases)
    ll = br = 0.0
    zone = defaultdict(lambda: [0, 0.0, 0])
    picks = []
    for c, p in zip(cases, probs):
        y = 1 if c["y"] > c["line"] else 0
        q = min(max(p, 1e-4), 1 - 1e-4)
        ll -= math.log(q if y else 1 - q)
        br += (p - y) ** 2
        conf, win = (p, y) if p >= 0.5 else (1 - p, 1 - y)
        if 0.55 <= conf < 0.80:
            b = int(conf * 20) / 20
            zone[b][0] += 1
            zone[b][1] += conf
            zone[b][2] += win
        if band[0] <= conf <= band[1]:
            picks.append((c["date"][:7], conf, win, c["stat"], p >= 0.5))
    out = dict(name=name, n=n, ll=ll / n, brier=br / n, zone=dict(zone))
    if picks:
        out["band_n"] = len(picks)
        out["band_pred"] = sum(x[1] for x in picks) / len(picks)
        out["band_act"] = sum(x[2] for x in picks) / len(picks)
        months = defaultdict(lambda: [0, 0])
        for m, _, w, _, _ in picks:
            months[m][0] += 1
            months[m][1] += w
        rates = [v[1] / v[0] for v in months.values() if v[0] >= 30]
        out["band_month_sd"] = (sum((r - out["band_act"]) ** 2 for r in rates) / len(rates)) ** 0.5 if rates else float("nan")
        out["months"] = {m: (v[0], v[1] / v[0]) for m, v in sorted(months.items())}
        by = defaultdict(lambda: [0, 0.0, 0])
        for _, conf, w, st, ov in picks:
            k = st + ("-o" if ov else "-u")
            by[k][0] += 1
            by[k][1] += conf
            by[k][2] += w
        out["by"] = dict(by)
    return out


def report(res, detail=False):
    print("%-28s n=%6d  logloss %.4f  brier %.4f  | 65-70%%: %5d picks  pred %.1f%%  act %.1f%%  month sd %.1f" % (
        res["name"], res["n"], res["ll"], res["brier"], res.get("band_n", 0), 100 * res.get("band_pred", 0),
        100 * res.get("band_act", 0), 100 * res.get("band_month_sd", 0)))
    if detail:
        for b in sorted(res["zone"]):
            v = res["zone"][b]
            print("     conf %.2f-%.2f  n=%6d  pred %.1f%%  act %.1f%%" % (b, b + 0.05, v[0], 100 * v[1] / v[0], 100 * v[2] / v[0]))
        for k, v in sorted(res.get("by", {}).items()):
            print("     band %-6s n=%5d  pred %.1f%%  act %.1f%%" % (k, v[0], 100 * v[1] / v[0], 100 * v[2] / v[0]))
        for m, (n, r) in res.get("months", {}).items():
            print("     band %s n=%5d act %.1f%%" % (m, n, 100 * r))


# ----------------------------------------------------------------------------- model variants
def lgamma_nb_cdf(k, mu, var):
    """P(X <= k) for a negative binomial with this mean and variance (Poisson when var <= mu)."""
    if k < 0:
        return 0.0
    mu = max(mu, 1e-3)
    if var <= mu * 1.0001:
        p = math.exp(-mu)
        s = p
        for i in range(1, k + 1):
            p *= mu / i
            s += p
        return min(s, 1.0)
    r = mu * mu / (var - mu)
    q = mu / (r + mu)  # success prob of the 'count' side
    p0 = math.exp(r * math.log(1 - q))
    s = p = p0
    for i in range(1, k + 1):
        p *= (r + i - 1) / i * q
        s += p
    return min(s, 1.0)


def wstats(xs, halflife):
    w = [0.5 ** (i / halflife) for i in range(len(xs))]
    sw = sum(w)
    mu = sum(a * b for a, b in zip(w, xs)) / sw
    var = sum(a * (b - mu) ** 2 for a, b in zip(w, xs)) / sw
    neff = sw * sw / sum(a * a for a in w)
    var *= neff / max(neff - 1.0, 1.0)
    return w, sw, mu, var, neff


def price_nb(xs, line, scale=1.0, halflife=N.HALFLIFE, prior=N.PRIOR, shrink=N.SHRINK, disp=1.0):
    """Same blend as price_dist, but the smooth part is a negative binomial (counts are skewed, not bell-shaped)."""
    w, sw, mu, var, neff = wstats(xs, halflife)
    mu *= scale
    var *= scale * scale
    var = var * (1 + 1.0 / neff) * disp
    k = math.floor(line)
    n_over = 1 - lgamma_nb_cdf(k, mu, var)
    e_over = sum(a for a, x in zip(w, xs) if x * scale > line) / sw
    p = (e_over * sw + prior * n_over) / (sw + prior)
    return 0.5 + shrink * (p - 0.5)


def base_scale(c, use_opp=True, use_ctx=True, use_boost=True):
    s = 1.0
    if use_opp:
        s *= c["fo"]
    if use_ctx:
        s *= c["fm"] * c["ft"]
    if use_boost:
        s *= c["um"]
    return s


def v_current(c, **kw):
    return N.price_dist(c["xs"], c["line"], "over", N.HALFLIFE, base_scale(c), N.PRIOR)["p_win"]


def v_nb(c, halflife=N.HALFLIFE, prior=N.PRIOR, shrink=N.SHRINK, disp=1.0, **kw):
    return price_nb(c["xs"], c["line"], base_scale(c), halflife, prior, shrink, disp)


def v_rate(c, halflife=N.HALFLIFE, prior=N.PRIOR, shrink=N.SHRINK, min_hl=5.0, disp=1.0, **kw):
    """Per-minute rate times a minutes projection with a shorter memory (roles change faster than skill)."""
    xs, ms = c["xs"], c["ms"]
    rates = [x / m for x, m in zip(xs, ms)]
    wm = [0.5 ** (i / min_hl) for i in range(len(ms))]
    mproj = sum(a * b for a, b in zip(wm, ms)) / sum(wm)
    adj = [r * mproj for r in rates]
    return price_nb(adj, c["line"], base_scale(c), halflife, prior, shrink, disp)


def v_live(c, **kw):
    """The live v2 model (V2 in nba_edge.py) on a backtest case: rate x minutes, negative binomial, calibration."""
    p = v_rate(c, prior=N.V2["prior"])
    co = N.V2["cal"]
    mu40 = sum(c["xs"]) / len(c["xs"])
    gap = max(min((mu40 - c["line"]) / c["line"], co["gap_clip"]), -co["gap_clip"])
    z = co["a"] + co["b"] * N.logit(p) + co["stat"].get(c["stat"], 0.0) + co["gap"] * gap
    z += 0.0 if c["starter"] else co["bench"]
    z += co["rest3"] if c["rest"] >= 3 else 0.0
    return 1 / (1 + math.exp(-z))


def daily_best(cases, probs, lo, hi):
    """The ladder's choice: each day, the single highest-confidence pick inside [lo, hi]. Returns (days, wins)."""
    day = defaultdict(list)
    for c, p in zip(cases, probs):
        conf, win = (p, c["y"] > c["line"]) if p >= 0.5 else (1 - p, c["y"] < c["line"])
        if lo <= conf <= hi:
            day[c["date"]].append((conf, win))
    res = [max(v)[1] for _, v in sorted(day.items())]
    return len(res), sum(res)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=os.environ.get("NBA_DB", N.DEFAULT_DB))
    ap.add_argument("--start", required=True, help="first test date (context and teammate splits fitted before it)")
    ap.add_argument("--end", required=True)
    ap.add_argument("--detail", action="store_true")
    a = ap.parse_args()
    import sqlite3
    mem = sqlite3.connect(":memory:")
    mem.row_factory = sqlite3.Row
    sqlite3.connect(a.db).backup(mem)
    mem.execute("DELETE FROM game_log WHERE game_date > ?", (a.end,))
    mem.execute("DELETE FROM games WHERE game_date > ?", (a.end,))
    ctx, boost = N.compute_ctx(mem, before=a.start), N.compute_boost(mem, before=a.start)
    by, games, played = load(mem)
    cases = build(mem, by, games, played, a.start, a.end, ctx, boost)
    print("%d proxy-line cases from %s to %s\n" % (len(cases), a.start, a.end))
    for name, f in (("v1 (normal, before Dec 2026)", v_current), ("v2 (live)", v_live)):
        probs = [f(c) for c in cases]
        report(evaluate(name, cases, probs), a.detail)
        for lo, hi in ((0.65, 0.70), (0.65, 0.75), (0.65, 0.80)):
            n, w = daily_best(cases, probs, lo, hi)
            if n:
                print("     daily best pick %d-%d%%: %d days, hit %.1f%%" % (lo * 100, hi * 100, n, 100 * w / n))


if __name__ == "__main__":
    main()
