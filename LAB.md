# Lab notes

One entry per experiment: question, result, decision. Dropped ideas stay here so we do not retry them.
Rule: nothing goes into the live model without AD's approval, a win on two time splits, and 30+ settled paper bets for anything about picks.
Scripts live in `lab/`. They only read data; they never change the model.

## 1. Do overs run cold early in a season? (Oct 24, 2026)
Script: `lab/overs_early_season.py START END`. Prices each player from earlier games only, at a line equal to his last-10 average, and compares the model's average P(over) with the real over rate.
- Oct 20 to 23, 2026 (first 4 days, n=1200 lines): model said 47.7% over, actual 36.9%. Points 36.1%, rebounds 42.6%, assists 38.0%, threes 31.0%. Players scored 1.8 points under their line on average.
- Nov 10 to 25, 2025: model 47.8%, actual 47.2% (no gap). Dec 1, 2025 to Jan 15, 2026: model 46.7%, actual 44.8% (small gap).
- Not caused by playoff minutes: players whose last 10 games were regular season missed more (33.6% over) than playoff-heavy ones (41.4%). Minutes were only 0.8 below their last-10 average.
- League scoring: average game total this week 226.3 (28 games) vs 230.4 for the rest of last regular season and 234.4 for the first two weeks last year. Only about 1 standard error, so not conclusive alone.
- Paper log agrees: overs 9 of 22, unders 11 of 12 (small sample).

## 2. Does the league-wide miss persist day to day? (Oct 24, 2026)
Script: `lab/league_drift.py`. For 148 regular-season days in 2025-26, the correlation between the previous 7 days' miss and the next day's miss was -0.04. A day's miss has sd about 7.6 points of probability.
- Meaning: during a season, a bad day does not predict the next day, so a rolling "league drift" correction would not have helped. The first-week gap is about 3.8 standard deviations of a normal 4-day window, so it is unusual, but we have only one season of data and cannot tell if it repeats every October.

## 3. Does the first-week over gap repeat every October? (Oct 24, 2026)
Backfilled 2023-24 and 2024-25 into a separate lab database (not the repo): `NBA_DB=<path> python nba_edge.py --db <path> sync --since 2023-10-01 --until 2025-10-19 --no-lines`, then ran `lab/overs_early_season.py` with `NBA_DB` set. Each October is priced with the full previous season as history, the same situation as now.

| Window | Model P(over) | Actual over | Gap |
|---|---|---|---|
| Oct 22 to 26, 2024 (first 5 days) | 46.9% | 40.6% | -6.3 |
| Oct 27 to Nov 9, 2024 | 47.1% | 45.5% | -1.6 |
| Oct 21 to 25, 2025 (first 5 days) | 47.1% | 42.8% | -4.3 |
| Oct 26 to Nov 8, 2025 | 47.2% | 46.9% | -0.3 |
| Oct 20 to 23, 2026 (first 4 days) | 47.8% | 37.3% | -10.5 |

- The cold first week repeats in every October we have (about -4 to -6 points), and fades within two weeks. This year is colder than usual.
- Mechanism is unproven (defense ahead of offense early, new rosters, players still ramping up). It does not matter for the rule below, which is calendar-based.

### Proposal for AD to approve (NOT live)
Early-season discount on P(over), mirrored on P(under): about -5 points for the first 7 days of the regular season, about -1 point for days 8 to 21, none after. Test it first on one October fit and another October held out (2024 fit, 2025 test already points the same way). Until approved, the rule of thumb in NOTES.md stays: shade overs, prefer unders, for the first two weeks.

## Decision (pending AD approval)
- No model change yet. One week of data and one prior season is not enough to build a correction.
- Practical rule for now: treat overs as weaker than the model says for the first two weeks of the season, and prefer unders when the edge is similar.
- Re-run `python lab/overs_early_season.py 2026-10-20 <today>` in two weeks (around Nov 7). If the gap is still over 5 points, propose a temporary early-season over discount for AD to approve; if it closes, drop the idea and record that here.
- Experiment 3 answered the missing-data question: it repeats. See the proposal above.

## 4. Re-check, Nov 7 2026
Same script, same method, current data (through Nov 6). No model change, `EARLY_ON` stays False.

| Window | Model P(over) | Actual over | Gap |
|---|---|---|---|
| Oct 20 to 26, 2026 (week 1, n=2164) | 47.9% | 41.6% | -6.3 |
| Oct 27 to Nov 6, 2026 (weeks 2 to 3, n=3184) | 48.2% | 45.9% | -2.3 |

- Week 1 is now -6.3 with a bigger sample (it was -10.5 on the first 4 days), in line with 2024 (-6.3) and 2025 (-4.3). Weeks 2 to 3 are -2.3, versus -1.6 in 2024 and -0.3 in 2025.
- Does it fade like prior years? Yes, mostly: the gap shrinks by about 4 points, but it stays a bit wider than in 2024 and 2025 (points still -5.9, threes and rebounds back near zero), so the proposed -1 point for days 8 to 21 looks about right, maybe slightly light for points.

## 7. Model v2: backtest of the ladder's exact situation (Dec 7, 2026), LIVE
Asked by AD after 23 of 37 ladder picks hit (62%) against a stated 65-70%. Script: `lab/ladder_backtest.py --start A --end B`.
It rebuilds every past player-game the ladder could have picked (last-10 minutes 20+, 15+ games with the team, proxy line = last-10 mean rounded to x.5, pts/reb/ast/3pm at the usual minimum lines), priced only from earlier games, with opponent factors refit weekly from earlier games. 2023-24 and 2024-25 come from the lab database (rebuild command in experiment 3). Splits: A = 2024-25, B = 2025-26, C = 2026-27 through Dec 6 (Nov 1 or Oct 27 onward, about 42,000 / 43,000 / 9,400 cases).

What the old model (v1) got wrong, the same way in every season:
- It was a bit overconfident overall and regressed too little toward the 40-game mean when the proxy line sat far from it.
- In the 65-70% band, overs hit only 60-65% while unders hit about 70% (assist and three overs worst).
- Rebound overs, bench players' overs and players coming off 3+ days without a game (often back from injury) went over less often than priced.
- Tried and dropped: back-to-back, home/away, minutes trend (coefficients flipped sign between seasons).

v2 (live, `V2` at the top of nba_edge.py, mirrored in docs/index.html through meta.json):
1. per-minute rate times a minutes projection with a 5-game half-life; 2. negative binomial instead of the bell curve for the smooth part, prior 40; 3. logistic calibration of P(over): slope on logit, offsets for reb/ast/3pm, bench, 3+ days rest, and the gap between the line and the 40-game mean. Coefficients fitted on A+B+C; held-out checks below were fitted on earlier seasons only.

| Test | v1 log loss | v2 log loss | v1 65-70% band (pred / actual) | v2 65-70% band (pred / actual) |
|---|---|---|---|---|
| B (cal fitted on A) | 0.6676 | 0.6641 | 67.2 / 69.0, month sd 3.0 | 67.2 / 67.8, month sd 2.6 |
| C (cal fitted on A+B) | 0.6617 | 0.6569 | 67.2 / 68.5, month sd 4.2 | 67.2 / 68.2, month sd 0.4 |

The ladder's choice (each day, the single highest pick in the band), 347 test days pooled over A, B, C:

| Band | v1 | v2 |
|---|---|---|
| 65-70% | 70.6% | 69.5% |
| 65-75% | 77.2% | 76.7% |
| 65-80% | 78.7% | 80.1% |
| 70-80% | 78.7% | 80.1% |

- For the one daily pick, v1 and v2 are about equal (+/- 2.3 points). v2's gain is honest probabilities everywhere (overs and unders, every stat, month to month), not a better top pick.
- The 70% cap costs about 8 to 10 points of hit rate. Above 70% the model is NOT fooled in this test: 70-75% picks hit 72-75%, 75-80% hit 77-80%. But on a real book a 78% prop is priced near -350, so at the ladder's flat -110 a higher cap flatters the paper balance. AD decides.
- The "normal and hit-rate agree" filter did not help (65-75% band: 76.7% without it, 74.6% with it). Skipping 10+ point spreads: +0.8 (noise).
- The ladder's real 62% sits inside the noise of the backtest's 70.6% for the same rule (37 picks, +/- 8 points).

## 9. The ladder at real DraftKings lines and odds (Dec 30, 2026)
Asked by AD. Script: `python lab/book_backtest.py --db PATH --start 2026-10-27 --end 2026-12-28 [--which close|open]`. ESPN's odds feed keeps the DraftKings props of finished games, so past days can be priced and paid at real numbers. This corrects the older note that no free prop lines exist. The stored closing line is a pregame one: its miss against the result (2.54) is about the same as the opening line's (2.57), so results have not leaked into it.
16,270 lines, 59 days, same player filters as experiment 7. v2's calibration was fitted on games through Dec 6, so the model is slightly flattered here.

Who predicts better at the real line (log loss, lower is better, 0.6931 is a coin flip):

| | Closing | Opening |
|---|---|---|
| Book alone | 0.6851 | 0.6852 |
| 25% model, 75% book | 0.6856 | 0.6845 |
| 50 / 50 | 0.6879 | 0.6856 |
| Model alone | 0.6989 | 0.6940 |

One pick a day, 59 days, spreads of 10+ skipped, paid at the real odds:

| Rule | Hit rate (close / open) | Average payout | Return per bet (close / open) |
|---|---|---|---|
| Highest model 65-80% (the old rule) | 57.6% / 44.1% | x1.65 | -3.1% / -26.5% |
| Best model edge, model 60%+ | 33.9% / 39.0% | x2.00 | -32.5% / -20.0% |
| Highest book chance | 62.7% / 67.8% | x1.37 | -13.9% / -6.3% |
| Highest 25% model + 75% book | 64.4% / 69.5% | x1.39 | -11.7% / -3.8% |

- The proxy line equals the real line only 45% of the time. A proxy pick with high model confidence is mostly a day where the proxy is off, and the book is not. The proxy backtest's 80% and the real-line 44% to 58% are the same rule.
- Every line where the model said 65-80%: it hit about 56% to 58%, and the book had them at about 56%. The model shows no usable edge over DraftKings.
- The ladder's own proxy picks: 47 had a real line that day. 33 won at the proxy line, 23 at the real line (-3.9 units at closing odds).
- With 59 picks, each hit rate can be off by about 12 points and each return by 15 to 25 points. No rule here is shown to make money.
- The blend weight comes from the 16,270-line log loss, not from the 59 daily picks.

Decision: the ladder uses real lines and odds from day 68. Pick rule: highest blended chance. AD left the choice to Claude on Dec 29.

## 10. Where could the book be wrong? (Dec 29, 2026)
Script: `python lab/edge_search.py --db PATH --cache FILE --end 2026-12-28`. Fifteen or so simple ideas on 8,133 player props, each priced at the opening and the closing DraftKings odds, split at Nov 28. An idea counts only if it holds in both halves.

| Idea | Return, first half / second half (opening odds) | Verdict |
|---|---|---|
| Every over | -8.7% / -7.3% | worst side in both halves |
| Every under | -4.0% / -4.6% | loses less than overs in both halves, still loses |
| Follow hot or cold last 5 games (points) | -6.4% / -6.3% | no |
| Overs with 3+ teammates out | -9.3% / -5.0% | no, the book prices it |
| Starters' unders in 10+ spreads | -4.8% / -3.7% | no |
| Follow a line move of 1+ (closing odds) | -5.0% / -6.6% | no |
| Model beats the price by 5%+ | -3.1% / +1.8% | close to break-even |
| Unders where the model beats the price by 5%+ | -1.3% / +0.6% | best broad group, 4,941 bets, range -3.4% to +2.8% |

- Nothing is shown to make money. The best broad group is about break-even at opening odds and -2.2% at closing odds, so taking a price early matters.
- The ladder stays on the highest blended chance, overs and unders. Limiting it to unders did not raise its hit rate (67.8% against 69.5% at opening odds).

Forward test, fixed now so it can't be tuned later: unders where model chance x decimal odds is above 1.05, at opening odds, games from Dec 30, 2026 to Jan 31, 2027. ESPN keeps the prices, so nothing needs logging. It counts as a real edge only if the 95% range is above 0%. Otherwise the idea is dropped or run longer, and no money rides on it.
