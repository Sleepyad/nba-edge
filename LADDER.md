# 10-day paper ladder (started Sat 2026-10-24, review Wed 2026-11-03)

Goal: measure the real hit rate of ONE best pick per day on a real bet365 line, and see how far a roll-over ladder gets.

## Rules
- One pick per day, single leg, real bet365 line (AD sends it) or the model's proxy line if none was sent (marked "proxy").
- Minimum model confidence 65%, cap 70% (above that the model is usually fooled by a small sample).
- Prefer teams without rotation newcomers (no flux flag), no big blowout risk, healthy minutes. If nothing qualifies, take the best available and say so.
- Never flip a pick if the line moves: take it or pass (pass counts as no pick, the ladder holds).
- Stake is a paper 1.00 unit. Win: whole balance rolls to the next day at the pick's odds. Loss: ladder is dead, restart the next day at 1.00 (count restarts).
- Every pick is logged in data/paper_bets.csv with ticket LADDER-dNN and graded by the bot.
- Also record the plain hit rate (picks won / picks made). That is the number that matters, the ladder is just the story.

## Log
| Day | Date | Pick | Line | Odds | Model % | Result | Balance |
|---|---|---|---|---|---|---|---|
| 1 | 2026-10-24 | Zion Williamson pts OVER | 18.5 | -112 | 69% | loss (17 pts) | 1.00 |
| 2 | 2026-10-25 | Wendell Carter Jr. ast UNDER (proxy) | 2.5 | -110 | 68% | win (2 ast) | 1.91 (1.00 x 1.909) |
| 3 | 2026-10-26 | Jock Landale ast UNDER (proxy) | 2.5 | -110 | 65% | loss (4 ast) | 1.00 (ladder dead, restart #2 at day 4) |
| 4 | 2026-10-27 | OG Anunoby ast UNDER (proxy) | 2.5 | -110 | 68% | win (2 ast) | 1.91 (1.00 x 1.909) |
| 5 | 2026-10-28 | Karl-Anthony Towns ast OVER (proxy) | 2.5 | -110 | 68% | win (5 ast) | 3.64 (1.91 x 1.909) |
| 6 | 2026-10-29 | Dejounte Murray ast UNDER (proxy) | 7.5 | -110 | 70% | void (did not play, no stat line) | 3.64 (stake returned, ladder holds) |
| 7 | 2026-10-30 | Jalen Brunson ast OVER (proxy) | 4.5 | -110 | 68% | win (6 ast) | 6.95 (3.64 x 1.909) |
| 8 | 2026-10-31 | James Harden ast OVER (proxy) | 4.5 | -110 | 68% | win (7 ast) | 13.27 (6.95 x 1.909) |
| 9 | 2026-11-01 | Scottie Barnes reb UNDER (proxy) | 7.5 | -110 | 68% | win (6 reb) | 25.33 (13.27 x 1.909) |
| 10 | 2026-11-02 | Scottie Barnes reb UNDER (proxy) | 7.5 | -110 | 68% | loss (15 reb) | 1.00 (ladder dead from 25.33, restart #3 at next pick) |
| 11 | 2026-11-03 | no pick (no NBA games today) | - | - | - | pass | 1.00 |
| 12 | 2026-11-04 | Derik Queen pts UNDER (proxy) | 15.5 | -110 | 69% | loss (20 pts) | 1.00 (ladder dead, restart #3 only reached 1.00; restart #4 at day 13) |
| 13 | 2026-11-05 | Oso Ighodaro ast UNDER (proxy) | 4.5 | -110 | 68% | win (1 ast) | 1.91 (1.00 x 1.909) |
| 14 | 2026-11-06 | Dejounte Murray ast UNDER (proxy) | 6.5 | -110 | 69% | win (4 ast) | 3.64 (1.91 x 1.909) |
| 15 | 2026-11-07 | Karl-Anthony Towns ast OVER (proxy) | 2.5 | -110 | 68% | win (3 ast) | 6.95 (3.64 x 1.909) |
| 16 | 2026-11-08 | Trey Murphy III pts OVER (proxy) | 14.5 | -110 | 67% | win (26 pts) | 13.27 (6.95 x 1.909) |
| 17 | 2026-11-09 | Stephon Castle ast OVER (proxy) | 4.5 | -110 | 68% | win (7 ast) | 25.33 (13.27 x 1.909) |
| 18 | 2026-11-10 | Franz Wagner reb UNDER (proxy) | 6.5 | -110 | 70% | loss (7 reb) | 1.00 (ladder dead from 25.33, restart #5 at day 19) |
| 19 | 2026-11-11 | Anthony Black reb UNDER (proxy) | 5.5 | -110 | 68% | loss (7 reb) | 1.00 (restart #5 died immediately; restart #6 at day 20) |
| 20 | 2026-11-12 | Devin Booker 3pm UNDER (proxy) | 2.5 | -110 | 69% | loss (4 3pm) | 1.00 (restart #6 died immediately; restart #7 at day 21) |
| 21 | 2026-11-13 | Karl-Anthony Towns pts UNDER (proxy) | 21.5 | -110 | 70% | loss (23 pts) | 1.00 (restart #7 died immediately; restart #8 at day 22) |
| 22 | 2026-11-14 | Donovan Mitchell pts OVER (proxy) | 21.5 | -110 | 69% | void (did not play, no plays in the game) | 1.00 (stake returned, restart #8 holds) |
| 23 | 2026-11-15 | Landry Shamet 3pm UNDER (proxy) | 2.5 | -110 | 69% | loss (4 3pm) | 1.00 (restart #8 died immediately; restart #9 at day 24) |
| 24 | 2026-11-16 | Tristan da Silva 3pm UNDER (proxy) | 3.5 | -110 | 70% | win (3 3pm) | 1.91 (1.00 x 1.909) |
| 25 | 2026-11-17 | De'Aaron Fox ast OVER (proxy) | 4.5 | -110 | 67% | loss (2 ast) | 1.00 (ladder dead from 1.91, restart #10 at day 26) |
| 26 | 2026-11-18 | Anthony Black reb UNDER (proxy) | 5.5 | -110 | 69% | win (2 reb) | 1.91 (1.00 x 1.909) |
| 27 | 2026-11-19 | Karl-Anthony Towns reb UNDER (proxy) | 14.5 | -110 | 68% | win (12 reb) | 3.64 (1.91 x 1.909) |
| 28 | 2026-11-20 | Tristan da Silva pts UNDER (proxy) | 15.5 | -110 | 69% | win (6 pts) | 6.95 (3.64 x 1.909) |
| 29 | 2026-11-21 | Donovan Clingan ast UNDER (proxy) | 2.5 | -110 | 69% | loss (4 ast) | 1.00 (ladder dead from 6.95, restart #11 at day 30) |
| 30 | 2026-11-22 | Karl-Anthony Towns reb UNDER (proxy) | 14.5 | -110 | 69% | win (13 reb) | 1.91 (1.00 x 1.909) |
| 31 | 2026-11-23 | Toumani Camara 3pm OVER (proxy) | 1.5 | -110 | 69% | loss (1 3pm) | 1.00 (ladder dead from 1.91, restart #12 at day 32) |
| 32 | 2026-11-24 | Anthony Black reb UNDER (proxy) | 5.5 | -110 | 68% | win (4 reb) | 1.91 (1.00 x 1.909) |
| 33 | 2026-11-25 | Ajay Mitchell 3pm UNDER (proxy) | 1.5 | -110 | 69% | loss (2 3pm) | 1.00 (ladder dead from 1.91, restart #13 at next pick) |
| 34 | 2026-11-26 | no pick (no NBA games today) | - | - | - | pass | 1.00 |
| 35 | 2026-11-27 | Karl-Anthony Towns 3pm UNDER (proxy) | 2.5 | -110 | 69% | win (1 3pm) | 1.91 (1.00 x 1.909) |
| 36 | 2026-11-28 | Anthony Black reb UNDER (proxy) | 5.5 | -110 | 68% | void (did not play, no box score and no plays) | 1.91 (stake returned, restart #13 holds) |
| 37 | 2026-11-29 | Victor Wembanyama ast UNDER (proxy) | 3.5 | -110 | 68% | win (3 ast) | 3.64 (1.91 x 1.909) |
| 38 | 2026-11-30 | Caleb Martin reb UNDER (proxy) | 4.5 | -110 | 68% | void (did not play) | 3.64 (stake returned, restart #13 holds) |
| 39 | 2026-12-01 | Karl-Anthony Towns reb UNDER (proxy) | 13.5 | -110 | 68% | win (13 reb) | 6.95 (3.64 x 1.909) |
| 40 | 2026-12-02 | Karl-Anthony Towns 3pm UNDER (proxy) | 2.5 | -110 | 69% | void (did not play) | 6.95 (stake returned, restart #13 holds) |
| 41 | 2026-12-03 | Tre Jones pts OVER (proxy) | 12.5 | -110 | 67% | win (13 pts) | 13.27 (6.95 x 1.909) |
| 42 | 2026-12-04 | Daniel Gafford ast UNDER (proxy) | 2.5 | -110 | 68% | loss (5 ast) | 1.00 (ladder dead from 13.27, restart #14 at day 43) |
| 43 | 2026-12-05 | Cedric Coward pts UNDER (proxy) | 18.5 | -110 | 67% | win (9 pts) | 1.91 (1.00 x 1.909) |
| 44 | 2026-12-06 | Tari Eason ast UNDER (proxy) | 2.5 | -110 | 68% | win (0 ast) | 3.64 (1.91 x 1.909) |
| 45 | 2026-12-07 | Julius Randle pts UNDER (proxy) | 24.5 | -110 | 69% | win (24 pts) | 6.95 (3.64 x 1.909) |
| 46 | 2026-12-08 | Stephon Castle ast UNDER (proxy) | 8.5 | -110 | 76% | win (4 ast) | 13.27 (6.95 x 1.909) |
| 47 | 2026-12-09 | no pick (no NBA games today) | - | - | - | pass | 13.27 |
| 48 | 2026-12-10 | De'Anthony Melton ast UNDER (proxy) | 4.5 | -110 | 75% | void (did not play) | 13.27 (stake returned, restart #14 holds) |
| 49 | 2026-12-11 | Stephon Castle 3pm UNDER (proxy) | 3.5 | -110 | 76% | win (3 3pm) | 25.33 (13.27 x 1.909) |
| 50 | 2026-12-12 | Kyshawn George reb UNDER (proxy) | 5.5 | -110 | 78% | loss (7 reb) | 1.00 (ladder dead from 25.33, restart #15 at day 51) |
| 51 | 2026-12-13 | Kenrich Williams 3pm UNDER (proxy) | 2.5 | -110 | 74% | win (1 3pm) | 1.91 (1.00 x 1.909) |
| 52 | 2026-12-14 | Landry Shamet reb UNDER (proxy) | 3.5 | -110 | 79% | loss (5 reb) | 1.00 (ladder dead from 1.91, restart #16 at day 53) |
| 53 | 2026-12-15 | Jarrett Allen ast UNDER (proxy) | 2.5 | -110 | 76% | win (2 ast) | 1.91 (1.00 x 1.909) |
| 54 | 2026-12-16 | Bones Hyland 3pm UNDER (proxy) | 4.5 | -110 | 79% | void (did not play) | 1.91 (stake returned, restart #16 holds) |
| 55 | 2026-12-17 | Kyrie Irving reb UNDER (proxy) | 4.5 | -110 | 70% | void (did not play) | 1.91 (stake returned, restart #16 holds) |
| 56 | 2026-12-18 | Bennett Stirtz ast UNDER (proxy) | 2.5 | -110 | 79% | win (0 ast) | 3.64 (1.91 x 1.909) |
| 57 | 2026-12-19 | Jake LaRavia 3pm UNDER (proxy) | 1.5 | -110 | 71% | loss (2 3pm) | 1.00 (ladder dead from 3.64, restart #17 at day 58) |
| 58 | 2026-12-20 | Kyshawn George reb UNDER (proxy) | 5.5 | -110 | 79% | win (3 reb) | 1.91 (1.00 x 1.909) |
| 59 | 2026-12-21 | Bones Hyland reb UNDER (proxy) | 3.5 | -110 | 76% | void (did not play) | 1.91 (stake returned, restart #17 holds) |
| 60 | 2026-12-22 | Kyshawn George reb UNDER (proxy) | 5.5 | -110 | 78% | win (5 reb) | 3.64 (1.91 x 1.909) |
| 61 | 2026-12-23 | Kris Murray reb UNDER (proxy) | 5.5 | -110 | 79% | win (1 reb) | 6.95 (3.64 x 1.909) |
| 62 | 2026-12-24 | no pick (no NBA games today) | - | - | - | pass | 6.95 |
| 63 | 2026-12-25 | Jake LaRavia 3pm UNDER (proxy) | 1.5 | -110 | 74% | win (1 3pm) | 13.27 (6.95 x 1.909) |
| 64 | 2026-12-26 | Kyshawn George reb UNDER (proxy) | 5.5 | -110 | 79% | void (did not play) | 13.27 (stake returned, restart #17 holds) |
| 65 | 2026-12-27 | Cedric Coward 3pm UNDER (proxy) | 3.5 | -110 | 79% | win (2 3pm) | 25.33 (13.27 x 1.909) |
| 66 | 2026-12-28 | Trey Lyles reb UNDER (proxy) | 6.5 | -110 | 70% | win (4 reb) | 48.36 (25.33 x 1.909) |
| 67 | 2026-12-29 | Cedric Coward pts UNDER (proxy) | 22.5 | -110 | 79% | win (19 pts) | 92.32 (48.36 x 1.909) |
| 68 | 2026-12-30 | Isaiah Joe reb UNDER (DraftKings) | 3.5 | -172 | 63% | loss (4 reb) | 1.00 (ladder dead from 92.32, restart #18 at day 69) |
| 69 | 2026-12-31 | Pelle Larsson 3pm OVER (DraftKings) | 0.5 | -221 | 66% | win (1 3pm) | 1.45 (1.00 x 1.452) |
| 70 | 2027-01-01 | Svi Mykhailiuk ast UNDER (DraftKings) | 2.5 | -170 | 63% | pending | 1.45 (restart #18) |

Running: picks won / picks made = 6 / 9 after day 10 (day 6 void, day 11 pass, neither counts). Restart #2 (day 4) climbed to 25.33 (253 dollars at a 10 dollar start) then died on day 10 (Barnes grabbed 15 reb vs a 7.5 line). Balance is back to 1.00 (10 dollars), restart #3 begins at the next pick. Best balance reached: 25.33.

Day 6 note: all three games today (ATL-CLE, MEM-POR, SAC-NO) have flux flags, so no flux-free pick existed. NO was the lightest flux. Model 69.5% is rounded to 70% in the table.

Day 7 note: NY-PHI is a 1.5 point spread, NY has no flux flag (only Alvarado out). Brunson averages 6.2 ast over the last 10 (36.9 min) against a 4.5 line; model 67.8%. The ORL-TOR unders were skipped because of heavy ORL injuries (flux).

Day 8 note: SA-MIN had the only flux-free players but SA is a 12.5 point favourite (blowout risk), so skipped. CLE at MIL: MIL favoured by 9.5, CLE has only Tyson out. Harden averages 6.3 ast over the last 10 (35.5 min) against a 4.5 line; model 68.0%. CHA-PHI picks skipped (Knueppel, White out, heavy flux).

Day 9 note: BOS-ORL tips 3:30 PM, ORL picks skipped (Banchero and Suggs out, usage should rise against the model's 0.9 factor). BKN-IND and LAC-GS skipped (heavy flux, Curry and Green out). TOR-LAL spread is 2.5, Leonard has been out since Oct 29. Barnes averages 6.0 reb over the last 10 (36.2 min) against a 7.5 line; model 68.4%, 71% hit rate over 40 games.

Day 10 note: 15 game slate. NY-BKN (NY -14.5) and SA-UTAH (SA -15.5) skipped for blowout risk, even though KAT ast over 2.5 (69.5%) and Castle pts over 14.5 (69.1%) priced well. Wagner reb u6.5 skipped because the normal model (61%) and hit-rate model (81%) disagree widely. Barnes reb u7.5 again: TOR +5.5 at LAC, no new flux, last-10 mean 6.1 (36.3 min), model 68.3%, both methods agree (67.7% and 72.6%).

Day 11 note: ESPN scoreboard for 2026-11-03 has no games (next slate is 2026-11-04, first tip 7 PM ET), so there was nothing to pick. This is the first no-pick day; if 2026-11-04 also has no good pick the ladder stops for good.

Day 12 note: 14 game slate (first tip 7 PM ET). The only flux-free players were SA-DAL (SA -11.5, blowout risk), skipped. Queen pts u15.5: NO-UTAH spread 4.5, only Julian Reese flagged, Poole and Missi out long-term, Trey Murphy day-to-day (model 68.7% even if he sits), last-10 mean 15.9, model 69.1%, normal 69.4% and hit-rate 72.5% agree. Barrett ast u4.5 (68.3%) ranked lower because normal 74.5% and hit-rate 64.2% disagree. Pass-day streak reset: day 11 was a no-game pass, day 12 has a pick.

Running: picks won / picks made = 6 / 10 after day 12 (day 6 void, day 11 pass). Restart #3 died immediately on day 12 (Queen scored 20 vs a 15.5 line). Balance 1.00 (10 dollars), restart #4 begins with day 13. Best balance reached: 25.33.

Day 13 note: only 2 games tonight (ORL-PHX 9 PM ET, MIA-GS 10 PM ET). Ighodaro ast u4.5: PHX -1.5, last-10 mean 3.3 (24.6 min), model 68.1%, normal 71.9% and hit-rate 66.8% agree. PHX has some flux (Bridges, Kennard, Spencer flagged), MIA-GS has GS -6.5 and heavy MIA flux. Wagner reb u6.5 (72.4%) skipped: over the 70% cap and normal 67.5% vs hit-rate 82.9% split.

Running: picks won / picks made = 7 / 11 after day 13 (day 6 void, day 11 pass). Restart #4 won day 13 (Ighodaro 1 ast vs 4.5), balance 1.91 (19.09 dollars at a 10 dollar start). Best balance reached: 25.33.

Day 14 note: 9 game slate (first tip 7 PM ET). SA-SAC skipped (SA -17.5, blowout). Murray ast u6.5: NO-MIN spread 3.5, NO only Missi out long-term (Reese flagged), MIN without Edwards, DiVincenzo and Shannon, last-10 mean 6.4 (effective 5.6, 31.7 min), 7 of 10 unders, model 68.7%, normal 65.7% and hit-rate 78.3% agree. Barrett ast u4.5 (68.2%) skipped because Barnes is day-to-day, Fears pts u18.5 (68.3%) skipped for 36 pt outlier games, Bey reb o3.5 (70.0%) at the cap.

Running: picks won / picks made = 8 / 12 after day 14 (day 6 void, day 11 pass). Restart #4 is 2 for 2 (days 13 and 14), balance 3.64 (36.4 dollars at a 10 dollar start). Best balance reached: 25.33.

Day 15 note: 7 game slate, all unstarted at check time (first tip DEN-IND 5 PM ET). Towns ast o2.5: NY at CLE spread 5.5, only Hart out for NY, last-10 mean 2.8 (40-game mean 3.8, 29.9 min), model 67.7%, normal 69.5% and hit-rate 68.9% agree. Wagner ast u7.5 (67.6%) skipped: ORL has Banchero, Suggs, Bane, Isaac out (heavy flux) and normal 62.7% vs hit-rate 77.1% disagree.

Running: picks won / picks made = 9 / 13 after day 15 (day 6 void, day 11 pass). Restart #4 is 3 for 3 (days 13 to 15), balance 6.95 (69.5 dollars at a 10 dollar start). Best balance reached: 25.33.

Day 16 note: 7 game slate, all unstarted at check time (first tip PHI-CHI 4:30 PM ET). Murphy pts o14.5: NO -1.5 at LAC, only Missi out, last-10 mean 14.6 (40-game mean 18.4, 33.3 min), model 67.0%, normal 68.9% and hit-rate 68.0% agree. Skipped: Embiid pts o18.5 (69.6%, PHI +9.5 spread blowout risk), Giddey reb o4.5 (normal 73.0% vs hit-rate 63.8% split), Murphy 3pm o1.5 (72.9%, over the cap).

Day 17 note: 8 game slate, all unstarted at check time (first tip LAL-ATL 7 PM ET). Castle ast o4.5: SA at PHX, SA -8.5 (under the 10 point blowout line), no flux flag, only Vassell, Harris and Quaintance out (usage x1.023), last-10 ast mean 5.3 (40-game mean 5.9, 28.9 min), model 68.3%, normal 71.2% and hit-rate 68.4% agree. Skipped: Harper pts u18.5 (69.9%) and ast u4.5 (68.4%) same game with lower usage risk, DET-WSH unders (DET -10.5 blowout, heavy flux), IND-DAL and NO-GS unders (heavy flux), Vassell reb o3.5 (he is listed out).

Running: picks won / picks made = 10 / 14 after day 16 (day 6 void, day 11 pass). Restart #4 is 4 for 4 (days 13 to 16), balance 13.27 (132.7 dollars at a 10 dollar start). Best balance reached: 25.33.

Day 18 note: 6 game slate, all unstarted at check time (first tip MIL-NY 7:30 PM ET). Best flux-free names were NY-MIL (Towns ast o2.5 69.0%, Anunoby 3pm o1.5 68.9%) but NY is -15.5, so skipped for blowout risk. Wagner reb u6.5: ORL +6.5 vs SAC (total 222.5), Banchero, Suggs, Isaac, Penda out (heavy ORL flux, but the reb usage factor is only x1.022), last-10 reb mean 5.3 (8 of 10 under 6.5, 35.2 min), model 70.3% (rounded 70%), normal 66.6% and hit-rate 78.9% both clear 65% but are not tight. Weaker pick than usual: Wagner ast u8.5 (66.4%, usage x1.17, normal 63.3% vs hit-rate 73.3% split) and Carter 3pm u1.5 (69.7%, normal 65.7% vs hit-rate 78.4%) were similar. Other games have heavy flux.

Running: picks won / picks made = 11 / 15 after day 17 (day 6 void, day 11 pass). Restart #4 is 5 for 5 (days 13 to 17), balance 25.33 (253.3 dollars at a 10 dollar start). Best balance reached: 25.33 (ties restart #2 peak).

Running: picks won / picks made = 11 / 16 after day 18 (day 6 void, day 11 pass). Restart #4 climbed to 25.33 (253.3 dollars at a 10 dollar start, 5 for 5) then died on day 18 (Wagner grabbed 7 reb vs a 6.5 line). Balance back to 1.00 (10 dollars), restart #5 begins with day 19. Best balance reached: 25.33.

Day 19 note: 10 game slate, all unstarted at check time (first tip WSH-IND 7 PM ET). Black reb u5.5: ORL -4.5 vs UTAH, no flux flag (Suggs, Banchero, Isaac, Penda out, already in usage x1.045 for reb), last-10 reb mean 5.4 (last 5 games 2 3 5 3 5, 32.0 min), model 67.5%, normal 68.9% and hit-rate 69.1% agree tightly. Skipped: Wagner ast u8.5 (70.2%, usage x1.15, last-10 mean 8.6 vs line) and reb u6.5 (68.3%, he went over yesterday), SA-CHI (SA -15.5) and LAL-MIL (LAL -14.5) for blowout risk, other games heavy flux.

Running: picks won / picks made = 11 / 17 after day 19 (day 6 void, day 11 pass). Restart #5 died immediately on day 19 (Black grabbed 7 reb vs a 5.5 line). Balance 1.00 (10 dollars), restart #6 begins with day 20. Best balance reached: 25.33.

Day 20 note: 4 game slate (TOR-PHI 7 PM, DET-WSH 7 PM, DAL-MIN 8 PM, CHA-PHX 9 PM ET), all unstarted at check time (3:15 PM ET). Booker 3pm u2.5: PHX -6.5 vs CHA, total 214.5, only Mark Williams out (Bridges and Spencer flagged on the CHA side of flux list), last-10 3pm mean 1.9 (2 3 2 4 2 2 3 0 2 0, 33.8 min), model 68.9%, normal 70.4% and hit-rate 70.8% agree tightly. Skipped: Shead ast u7.5 (71.8%, over the cap, normal 66.5% vs hit-rate 82.7% split), WSH unders (DET -9.5 blowout line, Davis and Dybantsa out, heavy flux), Barrett ast u4.5 (66.9%) and Green pts o11.5 (66.4%) lower ranked.

Running: picks won / picks made = 11 / 18 after day 20 (day 6 void, day 11 pass). Restart #6 died immediately on day 20 (Booker hit 4 threes vs an under 2.5 line). Balance 1.00 (10 dollars), restart #7 begins with day 21. Best balance reached: 25.33.

Day 21 note: 9 game slate, all unstarted at check time (first tip NY-IND 7 PM ET, 3:15 PM ET check). Towns pts u21.5: NY -8.5 at home vs IND (under the 10 point blowout line), no NY flux, no NY injuries (IND has Haliburton, Furphy, Sheppard out), last-10 pts mean 18.3 (21 21 29 17 11 22 19 27 22 22, 32.1 min), model 70.1% (just at the cap), normal 71.4% and hit-rate 72.6% agree tightly. Skipped: Anunoby ast u2.5 (69.8%, normal 65.3% vs hit-rate 79.3% split), Wagner ast u8.5 (usage x1.115, 5 ORL out), SA-GS and UTAH-HOU (blowout lines), other games heavy flux.

Running: picks won / picks made = 11 / 19 after day 21 (day 6 void, day 11 pass). Restart #7 died immediately on day 21 (Towns scored 23 vs an under 21.5 line). Balance 1.00 (10 dollars), restart #8 begins with day 22. Best balance reached: 25.33.

Day 22 note: 5 game slate, all unstarted at check time (first tip DEN-NO 7 PM ET, 3:15 PM ET check). Every team carries a flux flag, so no flux-free pick existed. Donovan Mitchell pts o21.5: CLE +4.5 at home vs DAL, Mobley, Merrill and Tomlin out (usage x1.06), last-10 pts mean 21.9 (25 23 11 37 23 27 17 15 22 19, 31.9 min), model 69.3%, normal 69.8% and hit-rate 72.5% agree. Mitchell is day-to-day (a DNP would void). Skipped: Davion Mitchell pts u17.5 (68.9%, Giannis day-to-day swings his usage), Robinson 3pm u4.5 (68.1%, normal 67.1% vs hit-rate 73.0%), Coward and Saraf unders (82 to 93%, over the cap and a usage x0.70 artifact), DEN-NO (DEN -12.5) and CHI-MIN (MIN -15.5) for blowout risk.

Day 22 note: Mitchell was listed day-to-day and had no plays in the CLE-DAL game (127 to 117), so the pick is a void: stake returned, nothing counts. ESPN published no player box score for the game, so the bot has not graded it, the void is read from the play-by-play.

Day 23 note: 9 game slate, first tip IND-PHI already in progress (excluded), the rest unstarted at the 3:15 PM ET check. Shamet 3pm u2.5: NY at TOR, spread 5.5, total 217.5, no injuries reported, no flux flag, last-10 3pm mean 1.8 (1 2 2 3 1 4 0 4 3 2, 26.0 min), model 68.7%, normal 71.6% and hit-rate 68.8% agree. Skipped: SA-UTAH (SA -15.5) for blowout risk (Harper 3pm u1.5 69.2%, Wembanyama pts u31.5 68.3%), Tatum pts u27.5 (69.8%, Carter and George flux), OKC-SAC and WSH-HOU heavy flux.

Running: picks won / picks made = 11 / 19 after day 21 (day 6 void, day 11 pass, day 22 void). Restart #8 is pending on day 23. Best balance reached: 25.33.

Day 24 note: 8 game slate, all unstarted at the 3:15 PM ET check (first tip ORL-BOS 7 PM ET). Only ORL carries no flux flag. da Silva 3pm u3.5: BOS -8.5 (under the 10 point blowout line), total 212.5, Isaac, Penda, Banchero out (usage x1.051), last-10 3pm mean 3.4 (2 5 4 2 5 2 4 5 1 4, 30.5 min), model 69.9%, normal 72.5% and hit-rate 70.7% agree. Skipped: Black reb u5.5 (69.3%, normal 74.5% vs hit-rate 66.6%, lost this line on day 11), Bane 3pm u4.5 (67.3%), Richardson ast u2.5 (67.3%, normal 72.8% vs hit-rate 63.7%), every other game heavy flux.

Running: picks won / picks made = 11 / 20 after day 23 (day 6 void, day 11 pass, day 22 void). Restart #8 died immediately on day 23 (Shamet hit 4 threes vs an under 2.5 line). Balance 1.00 (10 dollars), restart #9 begins with day 24 (pending). Best balance reached: 25.33.

Day 24 result: da Silva made 3 threes vs an under 3.5 line, win. Restart #9 balance 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 12 / 21 after day 24 (day 6 void, day 11 pass, day 22 void). Best balance reached: 25.33.

Day 25 note: 5 game slate, all unstarted at the 3:15 PM ET check (first tip NY-TOR 7:30 PM ET). Fox ast o4.5: SA -9.5 vs DET (under the 10 point blowout line), total 222.5, no SA flux flag (Harris, Quaintance out, usage x0.991), DET missing Joe, Prince, Holland, Robinson, Duren, last-10 ast mean 5.5 (1 9 6 6 4 4 3 7 4 6, 28.0 min), model 67.1%, normal 67.0% and hit-rate 70.6% agree tightly. Skipped: Towns pts u21.5 (70.0%, normal 67.2% vs hit-rate 77.5% split, lost this line on day 21), Towns 3pm u2.5 (71.0%, over the cap, normal 77.3% vs hit-rate 67.3%), Wembanyama 3pm u2.5 (66.7%, same game with lower ranked agreement), other games heavy flux.

Day 25 result: Fox had 2 assists vs an over 4.5 line, loss. Restart #9 died at 1.91 after one win. Balance 1.00 (10 dollars), restart #10 begins with day 26. Picks won / picks made = 12 / 22 after day 25 (day 6 void, day 11 pass, day 22 void). Best balance reached: 25.33.

Day 26 note (proxy): 12 game slate, all unstarted at the 3:15 PM ET check (first tip MEM-CLE 7 PM ET). Only ORL carries no flux flag. Black reb u5.5 (LADDER-d26): ORL -1.5 at home vs PHI, total 222.5, Banchero, Isaac, Penda, Nelson out (usage x0.979), PHI missing Brown and Bona, last-10 reb mean 5.2 (2 2 7 7 8 7 8 6 2 3, 32.3 min), model 68.7%, normal 71.9% and hit-rate 68.5% agree. Black lost this line on days 11 and 19, noted as a risk. Skipped: da Silva pts u14.5 (65.9%, last-10 mean 14.7), Richardson ast u2.5 (66.3%, normal 70.9% vs hit-rate 63.7%), Wagner ast u8.5 (66.7%, last-10 mean 8.9), every other game heavy flux or over the 70% cap.

Day 26 result: Black had 2 reb vs an under 5.5 line, win. Restart #10 balance 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 13 / 23 after day 26 (day 6 void, day 11 pass, day 22 void). Best balance reached: 25.33.

Day 27 note (proxy): 4 game slate (GS-MEM, POR-MIL, NY-MIN, LAC-SA, first tip 8 PM ET), all unstarted at the 3:15 PM ET check. Towns reb u14.5 (LADDER-d27): NY vs MIN, NY +1.5 (pick'em), total 216.5, no NY flux flag, no NY injuries, last-10 reb mean 14.1 (16 17 15 11 16 13 12 16 12 13), model 68.0%, normal 70.9% and hit-rate 67.8% agree. Skipped: Brunson 3pm u3.5 (69.9%, at the cap), Towns 3pm u2.5 (73.0%, over the cap), Shamet 3pm u2.5 (67.3%, lost this line on day 23), Shamet pts u11.5 (69.1%, two 22+ games in the last 10), Melton 3pm u2.5 (62.1% once injuries applied), Wembanyama and Fox (SA, 65.6% and 65.9%, lower ranked), POR-MIL and MEM heavy flux.

Day 27 result: Towns had 12 reb vs an under 14.5 line, win. Restart #10 is 2 for 2 (days 26 and 27), balance 3.64 (36.4 dollars at a 10 dollar start). Picks won / picks made = 14 / 24 after day 27 (day 6 void, day 11 pass, day 22 void). Best balance reached: 25.33.

Day 28 note (proxy): 9 game slate, all unstarted at the 3:15 PM ET check (first tip CHA-ATL 7 PM ET). Only ORL carries no flux flag. da Silva pts u15.5 (LADDER-d28): ORL -6.5 at BKN (under the 10 point blowout line), total 224.5, Nelson, Isaac, Penda, Banchero out (usage x1.013), last-10 pts mean 15.4 (12 13 12 19 18 10 23 8 20 19, 30.6 min), model 68.9%, normal 70.1% and hit-rate 71.2% agree. Skipped: Wagner ast u9.5 (70.2%, over the cap), Black ast u5.5 (68.0%, over 5.5 in 6 of last 10), every other game heavy flux.

Day 28 result: da Silva scored 6 pts vs an under 15.5 line, win. Restart #10 is 3 for 3 (days 26 to 28), balance 6.95 (69.5 dollars at a 10 dollar start). Picks won / picks made = 15 / 25 after day 28 (day 6 void, day 11 pass, day 22 void). Best balance reached: 25.33.

Day 29 note (proxy): 5 unstarted games at the 3:15 PM ET check (MIL-PHI already in progress, excluded). Clingan ast u2.5 (LADDER-d29): POR at NY, NY -3.5, total 215.5, no flux flag on either side, Morant, Sharpe, Krejci, Youngblood out (usage x1.001, Avdija day-to-day), last-10 ast mean 2.0 (2 5 1 2 2 3 0 1 1 3, 27.4 min), model 68.8%, normal 67.7% and hit-rate 73.8% agree. Skipped: Towns reb u14.5 (70.5%, over the cap, day-to-day void risk), Clingan reb u11.5 (68.7%, normal 66.3% vs hit-rate 75.4% split), Bridges reb u4.5 (normal 75.2% vs hit-rate 62.8%), SA-NO (SA -18.5) and BOS-SAC (BOS -13.5) for blowout risk, DAL and SAC unders heavy flux.

Day 29 result: Clingan had 4 assists vs an under 2.5 line, loss. Restart #10 died at 6.95 after three wins. Balance back to 1.00 (10 dollars), restart #11 begins with day 30. Picks won / picks made = 15 / 26 after day 29 (day 6 void, day 11 pass, day 22 void). Best balance reached: 25.33.

Day 30 note (proxy): 7 game slate, all unstarted at the check time (first tip DET-ATL 3:30 PM ET). Towns reb u14.5 (LADDER-d30): NY -7.5 vs IND (under the 10 point blowout line), total 213.5, no NY flux flag, Anunoby and Clarkson out (usage x0.986), last-10 reb mean 14.0 (12 16 17 15 11 16 13 12 16 12, 33.6 min), model 69.1%, normal 71.6% and hit-rate 69.6% agree tightly. Towns is day-to-day (a DNP would void). He won this line on day 27. Skipped: Hart reb o5.5 (69.4%, normal 74.1% vs hit-rate 67.2%), Lendeborg 3pm u2.5 (69.1%, normal 64.1% vs hit-rate 83.1% split), da Silva pts u14.5 (68.2%, normal 67.3% vs hit-rate 72.8%), DEN-CHI and BOS-GS spreads near blowout, other games heavy flux.

Day 30 result: Towns had 13 reb vs an under 14.5 line, win. Restart #11 balance 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 16 / 27 after day 30 (day 6 void, day 11 pass, day 22 void). Best balance reached: 25.33.

Day 31 note (proxy): 10 game slate, all unstarted at the 3:15 PM ET check (first tip MEM-CHA 7 PM ET). Camara 3pm o1.5 (LADDER-d31): POR at PHI, spread 2.5, total 231.5, no flux flag, Morant, Sharpe, Krejci, Youngblood out (usage x1.021), last-10 3pm mean 2.5 (1 4 2 0 2 2 2 0 4 1, 31.8 min), model 68.9%, normal 70.2% and hit-rate 71.0% agree tightly. Risk: Embiid, Brown and Wade are day-to-day on the PHI side. Skipped: K. Williams ast u2.5 (70.0%, normal 66.6% vs hit-rate 78.0% split, 8 OKC out), Castle 3pm u2.5 (SA -10.5 blowout line), James 3pm u1.5 (67.4%, normal 65.1% vs hit-rate 73.7%), Spencer ast u6.5 (67.3%, normal 72.1% vs hit-rate 64.6%), every flux-flagged game.

Day 31 result: Camara made 1 three vs an over 1.5 line, loss. Restart #11 died at 1.91 after one win. Balance back to 1.00 (10 dollars), restart #12 begins with day 32. Picks won / picks made = 16 / 28 after day 31 (day 6 void, day 11 pass, day 22 void). Best balance reached: 25.33.

Day 32 note (proxy): 3 game slate (DET-ORL 7 PM, BOS-WSH 8 PM, DAL-DEN 10 PM ET), all unstarted at the 3:15 PM ET check. Only ORL carries no flux flag. Black reb u5.5 (LADDER-d32): ORL home vs DET, DET -2.5, total 212.5, Isaac, Nelson, Penda, Banchero out (usage x0.998), last-10 reb mean 4.2 (35.3 min), model 68.1%, normal 70.8% and hit-rate 68.2% agree. Black lost this line on days 11 and 19, won it on day 26. Skipped: Black ast u5.5 (70.3%, over the cap, normal 76.7% vs hit-rate 66.3% split), Richardson ast u2.5 (70.4%, normal 77.3% vs hit-rate 65.8% split), Black pts u16.5 (67.6%, normal 71.3% vs hit-rate 66.5%), da Silva reb u4.5 (68.4%, normal 67.7% vs hit-rate 72.9%), BOS-WSH (BOS -11.5 blowout line) and DAL-DEN heavy flux.

Day 32 result: Black had 4 reb vs an under 5.5 line, win. Restart #12 balance 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 17 / 29 after day 32 (day 6 void, day 11 pass, day 22 void). Best balance reached: 25.33.

Day 33 note (proxy): 9 game slate, all unstarted at the 3:15 PM ET check (first tip MIA-PHI 5 PM ET). Ajay Mitchell 3pm u1.5 (LADDER-d33): OKC -1.5 at home vs MIN, total 221.5, no flux flag, Topic, Jaylin Williams, Mara, Jalen Williams, Sorber, Wallace, Holmgren out (usage x1.012), last-10 3pm mean 1.0 (2 2 1 0 1 0 0 4 1 0, 29.6 min), model 69.0%, normal 69.2% and hit-rate 72.5% agree tightly. Skipped: Grant Williams reb u4.5 (70.4%, over the cap), Keldon Johnson ast u3.5 (70.1%, Fox and Wembanyama day-to-day swing usage), Stirtz ast u2.5 (70.0%, only 16 games), Towns reb u14.5 (69.4%, Towns, Hart and Brunson day-to-day, void risk), Sion James 3pm u1.5 (69.6%, day-to-day, normal 68.2% vs hit-rate 75.2%), Hartenstein ast u4.5 (68.1%, last-10 trending up), every flux-flagged game.

Day 33 result: Ajay Mitchell made 2 threes vs an under 1.5 line, loss. Restart #12 died at 1.91 after one win. Balance back to 1.00 (10 dollars), restart #13 begins with the next pick. Picks won / picks made = 17 / 30 after day 33 (day 6 void, day 11 pass, day 22 void). Best balance reached: 25.33.

Day 34 note: ESPN scoreboard for 2026-11-26 has no games (Thanksgiving, python3 paper.py auto also found nothing), so there was nothing to pick. Pass day, ladder holds at 1.00. Day 33 had a pick, so the two-in-a-row stop rule is not triggered; if 2026-11-27 also has no good pick the ladder stops for good. Picks won / picks made stays 17 / 30 (pass does not count).

Day 35 note (proxy): 11 game slate, all unstarted at the 3:15 PM ET check (first tip MIA-NY 7 PM ET). Towns 3pm u2.5 (LADDER-d35): NY -2.5 at home vs MIA, total 222.5, Anunoby, McBride, Clarkson, Drummond out (usage x0.928), last-10 3pm mean 1.8 (1 4 2 1 3 3 2 2 2 2, 32.8 min), model 69.2%, normal 73.1% and hit-rate 68.1% agree. Towns is day-to-day (a DNP would void). Skipped: Spencer pts u14.5 (69.2%, MEM heavy flux, Edwards-less MIN), Wells 3pm u2.5 (67.5%, normal 72.8% vs hit-rate 64.3% split, MEM flux), Gafford ast u2.5 (66.5%, lower), blowout lines in DET, TOR, BOS, DEN. Picks won / picks made stays 17 / 30 until graded.

Day 35 result: Towns made 1 three vs an under 2.5 line, win. Restart #13 balance 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 18 / 31 after day 35 (day 6 void, day 11 pass, day 22 void, day 34 pass). Best balance reached: 25.33.

Day 36 note (proxy): 5 game slate (ORL-WSH 5 PM, BKN-CHA 6 PM, IND-CHI 8 PM, OKC-MIL 8 PM, PHI-HOU 8:30 PM ET), all unstarted at the 3:15 PM ET check. Black reb u5.5 (LADDER-d36): ORL -3.5 at WSH, total 218.5, no flux flag, Porter Jr., Isaac, Nelson, Penda, Banchero out (usage x0.998), last-10 reb mean 4.9 (4 5 7 2 2 2 7 7 8 7), model 68.3%, normal 69.8% and hit-rate 69.9% agree tightly. Risk: Black is day-to-day (a DNP would void), lost this line on days 11 and 19, won it on days 26 and 32. Skipped: da Silva reb u4.5 (67.7%, normal 65.1% vs hit-rate 74.4%), George pts u17.5 (68.8%, usage x0.839 looks like an artifact), Sion James 3pm u1.5 (68.3%, normal 64.4% vs hit-rate 76.6%), Nembhard 3pm u2.5 (67.6%, IND flux), Nesmith ast u2.5 (63.3%), PHI-HOU and OKC-MIL heavy flux. Picks won / picks made stays 18 / 31 until graded.

Day 36 result: Black did not play in ORL-WSH (116 to 91 ORL, he is absent from the ESPN box score and has no plays in the play-by-play), so the pick is a void: stake returned, nothing counts. Restart #13 balance stays 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 18 / 31 after day 36 (day 6, day 22 and day 36 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 37 note (proxy): 10 game slate, all unstarted at the 3:15 PM ET check (first tip MIA-CLE 3:30 PM ET). Wembanyama ast u3.5 (LADDER-d37): SA -3.5 at home vs BOS, total 214.5, no flux flag, only Harris and Quaintance out (usage x0.992), last-10 ast mean 3.2 (2 3 1 3 4 6 6 1 3 3, 30.6 min), model 67.8%, normal 68.0% and hit-rate 71.1% agree tightly. Risk: two 6 assist games in the last 10. Skipped: Harper ast u4.5 (68.8%, normal 65.6% vs hit-rate 76.5% split), Grimes 3pm u2.5 (68.8%, normal 63.6% vs hit-rate 79.0% split), Allen pts o10.5 (68.8%, Mobley out, one 0 pt game in the last 10), LaRavia reb u5.5 and White 3pm u2.5 (70.5%, over the cap), POR-NO (POR -10.5 blowout line), MIN-SAC (MIN -9.5), other games heavy flux. Picks won / picks made stays 18 / 31 until graded.

Day 37 result: Wembanyama had 3 assists vs an under 3.5 line, win. Restart #13 is 2 for 2 (days 35 and 37), balance 3.64 (36.4 dollars at a 10 dollar start). Picks won / picks made = 19 / 32 after day 37 (day 6, day 22 and day 36 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 38 note (proxy): 7 game slate (WSH-CHA, DEN-DET, OKC-BKN, LAL-HOU, BOS-DAL, SA-MIL, NO-SAC, first tip 7 PM ET), all unstarted at check time. Martin reb u4.5 (LADDER-d38): BOS -1.5 at DAL, total 218.5, no flux flag, Lively, Lawal, de Larrea, Biberovic out (usage x0.966), last-10 reb mean 4.2 (3 4 6 4 5 5 8 2 3 2, 23.9 min), model 68.1%, normal 71.0% and hit-rate 67.9% agree. Risk: Martin is day-to-day (a DNP would void). Skipped: Gafford ast u2.5 (70.0%, at the cap, also day-to-day), Grimes pts u14.5 (normal 65.7% vs hit-rate 78.6% split), George reb u4.5 (WSH usage x0.815 with two out), Thompson, Kuzma and Ware picks (flux flags).

Day 38 result: Caleb Martin did not play in BOS-DAL (absent from the ESPN box score, only listed day-to-day), so the pick is a void: stake returned, nothing counts. Restart #13 balance stays 3.64 (36.4 dollars at a 10 dollar start). Picks won / picks made = 19 / 32 after day 38 (day 6, day 22, day 36 and day 38 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 39 note (proxy): 8 game slate (first tip IND-CLE 7 PM ET), all unstarted at the 3:15 PM ET check. Towns reb u13.5 (LADDER-d39): NY -8.5 at CHI (under the 10 point blowout line), total 221.5, no NY flux flag (Hart, Clarkson, Drummond out, usage x0.991), last-10 reb mean 12.2, model 67.7%, normal 67.5% and hit-rate 71.4% agree. Towns is not on the ESPN injury list. Skipped: Shamet pts u13.5 (71.6%, over the cap), Towns ast u5.5 (70.7%, over the cap), Mitchell reb o3.5 (70.8%, over the cap), George reb u3.5 (69.5%, usage x0.804 with two out, normal 67.0% vs hit-rate 76.3% split), Melton ast u4.5 (68.2%, Curry, Butler, Porzingis, Moody out), every other game flux flagged. Picks won / picks made stays 19 / 32 until graded.

Day 39 result: Towns had 13 reb vs an under 13.5 line, win. Restart #13 is 3 for 3 (days 35, 37 and 39, with days 36 and 38 void), balance 6.95 (69.5 dollars at a 10 dollar start). Picks won / picks made = 20 / 33 after day 39 (day 6, day 22, day 36 and day 38 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 40 note (proxy): 11 game slate (first tip MEM-DET 7 PM ET), all unstarted at the 3:15 PM ET check. Towns 3pm u2.5 (LADDER-d40): NY +7.5 at MIL (under the 10 point blowout line), total 220.5, no NY flux flag (Clarkson, Drummond out, usage x1.007), last-10 3pm mean 1.9 (2 2 1 1 4 2 1 3 3 2, 34.1 min), model 69.1%, normal 68.7% and hit-rate 73.4% agree. Risk: Hart is day-to-day, Towns is not on the injury list. He won this line on day 35. Skipped: Grimes pts u14.5 (69.5%, normal 63.8% vs hit-rate 80.4% split, 47 pt game in the last 10), Caleb Martin ast u3.5 (69.3%, normal 74.9% vs hit-rate 66.2% split, day-to-day void risk), Martin reb u4.5 (68.5%, void on day 38), Thybulle reb u3.5 (68.2%, 8 reb game in the last 10), P.J. Washington 3pm u2.5 (67.5%, normal 62.9% vs hit-rate 76.7%), BKN-OKC picks (blowout line), Nembhard pts (model favors the over). Picks won / picks made stays 20 / 33 until graded.

Day 40 result: Towns did not play in NY-MIL (absent from the ESPN box score and no plays in the play-by-play, he was listed day-to-day), so the pick is a void: stake returned, nothing counts. Restart #13 balance stays 6.95 (69.5 dollars at a 10 dollar start). Picks won / picks made = 20 / 33 after day 40 (day 6, day 22, day 36, day 38 and day 40 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 41 note (proxy): 3 game slate (WSH-MIA 7:30 PM, CLE-CHI 8 PM, UTAH-POR 10 PM ET), all unstarted at the 3:15 PM ET check. Tre Jones pts o12.5 (LADDER-d41): CHI home vs CLE, CLE -4.5, total 237.5, Powell and Caleb Wilson out (usage x1.118), model 66.9%, normal 69.1% and hit-rate 67.5% agree. Risk: Claxton flux flag, minutes have ranged 12 to 36 over recent games, and he went over 12.5 in only 5 of the last 10 (the model's number leans on the usage boost). Skipped: WSH-MIA and UTAH-POR (spreads 10.5, blowout line), Mitchell 3pm o1.5 (70.7%, over the cap), Buzelis reb o5.5 and Okoro reb u4.5 (over the cap), Okoro ast u2.5 (67.5%, normal 65.0% vs hit-rate 74.1% split), Allen reb u9.5 (64.5%, under 65%). Picks won / picks made stays 20 / 33 until graded.

Day 41 result: Tre Jones scored 13 pts vs an over 12.5 line, win. Restart #13 is 4 for 4 (days 35, 37, 39 and 41, with days 36, 38 and 40 void), balance 13.27 (132.7 dollars at a 10 dollar start). Picks won / picks made = 21 / 34 after day 41 (day 6, day 22, day 36, day 38 and day 40 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 42 note (proxy): 2 game slate (PHI-ATL 7 PM, SA-DAL 9:30 PM ET), both unstarted at the 3:15 PM ET check. Gafford ast u2.5 (LADDER-d42): DAL home vs SA, SA -8.5 (under the 10 point blowout line), total 223.5, no DAL flux flag, Lively, Lawal, Biberovic, de Larrea out (usage x1.008), last-10 ast mean 2.0 (0 3 1 3 4 3 2 2 1 1, 23.4 min), model 67.7%, normal 69.6% and hit-rate 68.8% agree tightly. Risk: he had 3 or more in 4 of the last 10. Skipped: Castle ast u8.5 (68.7%, over 8.5 in 6 of last 10), Castle pts u22.5 and 3pm u3.5 and Risacher 3pm u1.5 (over the 70% cap), Caleb Martin ast u3.5 (69.5%, day-to-day, normal 75.3% vs hit-rate 66.2%), Alexander-Walker ast u3.5 (68.2%, ATL flux). Picks won / picks made stays 21 / 34 until graded.

Day 42 result: Gafford had 5 assists vs an under 2.5 line, loss. Restart #13 dies at 13.27 (132.7 dollars at a 10 dollar start) and the balance resets to 1.00 (10 dollars), restart #14 at day 43. Picks won / picks made = 21 / 35 after day 42 (day 6, day 22, day 36, day 38 and day 40 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 43 note (proxy): 2 game slate (BOS-DET 7:30 PM, MEM-POR 10 PM ET), both unstarted at the 3:15 PM ET check. Coward pts u18.5 (LADDER-d43): MEM at POR, POR -4.5, total 223.5, no MEM flux flag, Pippen, Boozer, Grant, GG Jackson, Saunders out (usage x0.994), model 66.6%, normal 68.7% and hit-rate 67.2% agree, not on the ESPN injury list. Risk: over 18.5 in 5 of the last 10 (12 24 16 22 14 16 23 19 20 18), the edge leans on the longer 40 game sample. Skipped: Spencer reb u3.5 (73.0%) and Coward reb u6.5 (71.0%), over the cap; Mashack reb u3.5 (64.1%, under 65%); White 3pm u2.5 (69.8%, BOS flux), Reed ast u2.5 (69.6%, DET flux, normal 74.7% vs hit-rate 67.1%), Camara reb u5.5 (66.0%, POR flux). Picks won / picks made stays 21 / 35 until graded.

Day 43 result: Coward scored 9 pts vs an under 18.5 line, win. Restart #14 balance 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 22 / 36 after day 43 (day 6, day 22, day 36, day 38 and day 40 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 44 note (proxy): 7 game slate (PHX-HOU 3:30 PM ET first tip), all unstarted at the 3:15 PM ET check. Tari Eason ast u2.5 (LADDER-d44): HOU -9.5 vs PHX (just under the 10 point blowout line), total 218.5, no flux flag, no teammates out (usage x1.014), last-10 ast mean 1.9 (3 2 4 0 4 1 3 3 1 2, 23.8 min), model 67.7%, normal 68.8% and hit-rate 69.7% agree tightly. Risk: Eason is day-to-day (a DNP would void). Skipped: Keyonte George reb u3.5 (67.7%, normal 61.1% vs hit-rate 79.5% split, UTAH usage x0.823 with three out), Raynaud pts u15.5 (SAC -14.5 blowout line), Hunter pts u14.5 (SAC blowout line), Allen ast u2.5 (65.6%, normal 63.6% vs hit-rate 71.3%, day-to-day, usage x1.211), SGA pts u34.5 (67.6%, star usage swing, not checked further). Picks won / picks made stays 22 / 36 until graded.

Day 44 result: Eason had 0 assists vs an under 2.5 line, win. Restart #14 is 2 for 2 (days 43 and 44), balance 3.64 (36.4 dollars at a 10 dollar start). Picks won / picks made = 23 / 37 after day 44 (day 6, day 22, day 36, day 38 and day 40 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 45 note (proxy): 4 game slate (MIA-IND 7 PM, CHA-TOR 7:30 PM, BKN-CHI 8 PM, GS-NO 8 PM ET), all unstarted at the 3:15 PM ET check. Randle pts u24.5 (LADDER-d45): BKN at CHI, CHI -2.5, total 228.5, no BKN flux flag, Wagner and Traore out (usage x0.984), model 69.1%, normal 70.1% and hit-rate 71.7% agree. Risk: last-10 mean 24.3 is above the 21.1 model mean (18 20 28 21 28 29 27 17 33 22), under 24.5 in only 5 of the last 10. Skipped: Saraf ast u3.5 (68.6%, usage x0.772 looks like an artifact, 5 of 10 under), Nembhard pts o12.5 (68.9%, IND flux), Zubac ast u2.5 (69.2%, IND flux), Quickley, Naz Reid and Diabate picks (TOR and CHA flux), Murphy ast o2.5 (65.8%, NO flux). Picks won / picks made stays 23 / 37 until graded.

Day 45 result: Randle scored 24 pts vs an under 24.5 line, win. Restart #14 is 3 for 3 (days 43 to 45), balance 6.95 (69.5 dollars at a 10 dollar start). Picks won / picks made = 24 / 38 after day 45 (day 6, day 22, day 36, day 38 and day 40 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 46 note (proxy, first day under the Dec 7 rule change): 2 game slate, both NBA Cup semifinals (ATL-BOS and SA at MEM, SA-MEM tips 9:30 PM ET), unstarted at the 3:15 PM ET check. Stephon Castle ast u8.5 (LADDER-d46): SA -8.5 at MEM (under the 10 point blowout line), total 219.5, no SA flux flag, model 75.9% (v2, 17:01 UTC fair_lines snapshot; 75.0% repriced by hand without injury inputs, normal 75.6% and hit-rate 81.8%). Risk: over 8.5 in 6 of the last 10 (9 7 12 6 11 9 9 9 8 4), the edge leans on the 40 game sample and SA minutes in a lopsided game. Skipped: Mashack ast u4.5 (89.8%) and Wells reb u4.5 (85.2%), over the 80% cap; Coward 3pm u2.5 (78.7%, highest in the band but it rests on a MEM usage x0.700 artifact from four teammates out, 67.0% without it, over 2.5 in 4 of the last 10); Alexander-Walker ast u3.5 and every ATL pick (Jalen Wilson flux flag); White and Hauser 3pm (BOS flux, Devin Carter). Run note: ESPN was blocked from this run, so live injuries came from the bot snapshot and news (tip time and spread from SportsBettingDime, Dec 8). Castle is not mentioned on any injury note found. Picks won / picks made stays 24 / 38 until graded.

Day 46 result: Castle had 4 assists vs an under 8.5 line, win (SA beat MEM 109 to 91). Restart #14 is 4 for 4 (days 43 to 46), balance 13.27 (132.7 dollars at a 10 dollar start). Picks won / picks made = 25 / 39 after day 46 (day 6, day 22, day 36, day 38 and day 40 void, day 11 and day 34 pass). Best balance reached: 25.33.

Day 47 note: no NBA games on 2026-12-09 (day after the NBA Cup semifinals; the bot's 15:45 UTC run found no slate and the next game lines are for 2026-12-10). Pass day, ladder holds at 13.27. Day 46 had a pick, so the two-in-a-row stop rule is not triggered; if 2026-12-10 also has no good pick the ladder stops for good. Picks won / picks made stays 25 / 39 (pass does not count). Run note: ESPN is still blocked from this routine's cloud setup, the slate check used the bot's data.

Day 48 note (proxy): 13 game slate, all unstarted at the 3:15 PM ET check (evening tips). Day 47 was a no-game pass, so this pick also keeps the ladder alive. Melton ast u4.5 (LADDER-d48): GS vs DEN, spread 1.5, total 231.5, no GS flux flag, Porzingis, Moody and Butler out, Melton not on the ESPN injury list, last-10 ast 3 1 2 5 7 7 3 9 3 3 (24.0 min), model 75.3% (v2, 06:30 UTC fair_lines snapshot). Risk: over 4.5 in 4 of the last 10. Skipped: Caleb Martin ast u3.5 (78.4%, highest in the band but no game since Nov 27 and he voided day 38, DNP risk), Hunter ast u3.5 (78.3%, SAC-MIN spread 9.5 at the blowout edge), Thybulle reb u3.5 (75.6%, within 0.3 of Melton but was a game-time decision on Dec 3), Sharpe ast u4.5 (75.5%, over 4.5 in 6 of the last 10), 14 flux flagged teams (CHA, CHI, DEN, DET, IND, LAC, MIA, MIL, NO, ORL, PHI, PHX, POR, TOR). Run note: ESPN still blocked from this routine, injuries from the ESPN team pages via web fetch. Picks won / picks made stays 25 / 39 until graded.

Day 48 result: Melton did not play in GS-DEN (142 to 117 GS, he is absent from the box score while 12 Warriors played), so the pick is a void: stake returned, nothing counts. He was not on the ESPN injury list we could see, so this void was not a day-to-day miss. Restart #14 balance stays 13.27 (132.7 dollars at a 10 dollar start). Picks won / picks made = 25 / 39 after day 48 (day 6, day 22, day 36, day 38, day 40 and day 48 void, day 11, day 34 and day 47 pass). Best balance reached: 25.33.

Day 49 note (proxy): 1 game slate (SA vs BOS), unstarted at the 3:15 PM ET check. Castle 3pm u3.5 (LADDER-d49): spread 2.5, total 211.5, no SA flux flag (BOS carries one, Devin Carter), Castle played 32 min on Dec 8 and is not on the ESPN injury list, last-10 3pm 2 2 5 4 2 4 3 5 3 2, model 76.0% (v2, 08:17 UTC fair_lines snapshot). Risk: over 3.5 in 4 of the last 10. Skipped: Harper ast u4.5 (75.1%, played only 8 min on Dec 8, possible knock), Champagnie ast u2.5 (72.4%, lower), every BOS pick (flux). Run note: ESPN still blocked from this routine. Picks won / picks made stays 25 / 39 until graded.

Day 49 result: Castle made 3 threes vs an under 3.5 line, win (BOS beat SA 94 to 84). Restart #14 is 5 for 5 (days 43 to 46 and 49, with day 48 void and day 47 pass), balance 25.33 (253.3 dollars at a 10 dollar start), which ties the best balance ever reached (25.33 on days 9 and 17). Picks won / picks made = 26 / 40 after day 49 (day 6, day 22, day 36, day 38, day 40 and day 48 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 49): 2 / 2 graded, plus one void.

Day 50 note (proxy): 8 game slate, all unstarted at the 3:15 PM ET check. Kyshawn George reb u5.5 (LADDER-d50): WSH vs CHA, spread 1.5, total 217.5, no WSH flux flag (CHA is flagged), Ayton, Vukcevic, Champagnie, Watkins out, George played 36 min on Dec 10 and is not on the ESPN injury list, last-10 reb 6 2 7 3 9 5 4 6 3 8, model 77.5% (v2, 08:30 UTC fair_lines snapshot). Risk: over 5.5 in 5 of the last 10, the edge leans on the longer sample. Skipped: Meleek Thomas ast u2.5 (76.8%, no game since Dec 3), McDaniels 3pm u2.5 (76.1%, lower), Melton ast u4.5 (75.9%, voided day 48), Coward reb u7.5 (75.8%, MEM-MIL spread 9.5 at the blowout edge), 9 flux flagged teams (ATL, CHA, DEN, MIA, MIL, ORL, PHI, PHX, POR). Run note: ESPN still blocked from this routine. Picks won / picks made stays 26 / 40 until graded.

Day 50 result: Kyshawn George had 7 reb vs an under 5.5 line, loss (CHA beat WSH 96 to 90). Restart #14 dies at 25.33 (253.3 dollars at a 10 dollar start) after five straight wins, the third time the ladder has died at 25.33. Balance back to 1.00 (10 dollars), restart #15 begins with day 51. Picks won / picks made = 26 / 41 after day 50 (day 6, day 22, day 36, day 38, day 40 and day 48 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 50): 2 / 3 graded, plus one void. Best balance reached: 25.33.

Day 51 note (proxy): 6 game slate, all unstarted at the 3:15 PM ET check. Kenrich Williams 3pm u2.5 (LADDER-d51): OKC -4.5 at home vs TOR, total 223.5, no OKC flux flag (TOR is flagged), Jalen Williams, Sorber, Wallace, Holmgren out, Williams played 24 min on Dec 10 and is not on the ESPN injury list, last-10 3pm 0 1 2 4 3 2 1 3 3 2, model 73.7% (v2, 06:40 UTC fair_lines snapshot). Risk: over 2.5 in 4 of the last 10. Skipped: Eason ast u2.5 (77.1%, HOU-CHI spread 10.5, blowout line), Raynaud ast u2.5 (76.5%, only 3 games this season at 11 to 19 min, the sample is mostly last season), LaVine reb u4.5 (76.2%, out, knee), Mara ast u2.5 (73.0%, close but lower), Castle 3pm u3.5 (72.4%), 8 flux flagged teams (BKN, BOS, CHI, DET, IND, LAC, NO, TOR). Run note: ESPN still blocked from this routine. Picks won / picks made stays 26 / 41 until graded.

Day 51 result: Kenrich Williams made 1 three vs an under 2.5 line, win (OKC beat TOR 116 to 110). Restart #15 balance 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 27 / 42 after day 51 (day 6, day 22, day 36, day 38, day 40 and day 48 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 51): 3 / 4 graded, plus one void. Best balance reached: 25.33.

Day 52 note (proxy): 11 game slate, all unstarted at the 3:15 PM ET check. Landry Shamet reb u3.5 (LADDER-d52): NY at HOU, HOU -4.5, total 212.5, no NY flux flag, Shamet played 26 min on Dec 12 and is not on the ESPN injury list, last-10 reb 1 2 2 7 0 5 3 2 7 2, model 79.3% (v2, 06:52 UTC fair_lines snapshot), the highest pick in the band. Risk: two 7 reb games in the last 10. Next in line: Caleb Martin ast u3.5 (76.7%), Grimes 3pm u2.5 (76.6%), Markkanen 3pm u3.5 (76.6%), Melton ast u4.5 (76.4%). Skipped: BOS-WSH (spread 10.5), 13 flux flagged teams. Run note: ESPN still blocked from this routine. Picks won / picks made stays 27 / 42 until graded.

Reviewer shadow d52 (lab experiment 8, not live): R1 (skip 3+ days since last game) picks Shamet reb u3.5, same as the ladder (Martin and Grimes, rest 4, would be skipped anyway). R2 (of the top 2, steadier last-10 minutes) picks Shamet (minutes sd 3.9 vs Martin 6.9). All three agree today.

Day 52 result: Shamet had 5 reb vs an under 3.5 line, loss (NY beat HOU 113 to 107). Restart #15 dies at 1.91 after one win. Balance back to 1.00 (10 dollars), restart #16 begins with day 53. Picks won / picks made = 27 / 43 after day 52 (day 6, day 22, day 36, day 38, day 40 and day 48 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 52): 3 / 5 graded, plus one void. Best balance reached: 25.33.

Reviewer shadow d52 graded: ladder, R1 and R2 all had Shamet, all loss. Shadow totals since Dec 14: ladder 0 / 1, R1 0 / 1, R2 0 / 1.

Day 53 note (proxy): 2 game slate (CLE-SA, POR-DEN), unstarted at the 3:15 PM ET check. SA, POR and DEN all carry flux flags, so only CLE players qualify. Jarrett Allen ast u2.5 (LADDER-d53): CLE vs SA, spread 4.5, total 224.5, Tomlin out, Allen not on the ESPN injury list, last-10 ast 4 4 0 1 2 3 1 4 1 0, model 75.8% (v2, 13:06 UTC fair_lines snapshot), the highest pick in the band. Risk: 3 or more assists in 4 of the last 10. Others in the band: Harden 3pm u3.5 (72.4%), Merrill ast u2.5 (71.3%), Harden ast u7.5 (70.1%), Mitchell reb o3.5 (66.6%). Run note: ESPN still blocked from this routine. Picks won / picks made stays 27 / 43 until graded.

Reviewer shadow d53 (not live): R1 (skip 3+ days since last game) has NO pick today: every candidate is a Cavalier and CLE last played Dec 12 (3 days), so R1 would pass the day. R2 (of the top 2, steadier minutes) picks Allen (minutes sd 3.1 vs Harden 3.6), same as the ladder.

Day 53 result: Allen had 2 assists vs an under 2.5 line, win (SA beat CLE 117 to 113). Restart #16 balance 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 28 / 44 after day 53 (day 6, day 22, day 36, day 38, day 40 and day 48 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 53): 4 / 6 graded, plus one void. Best balance reached: 25.33.

Reviewer shadow d53 graded: ladder (Allen) win, R1 passed (no pick, so it missed a win), R2 (Allen) win. Shadow totals since Dec 14: ladder 1 / 2, R1 0 / 1 with 1 pass, R2 1 / 2.

Day 54 note (proxy): 13 game slate, all unstarted at the 3:15 PM ET check. Bones Hyland 3pm u4.5 (LADDER-d54): MIN vs LAL, spread 2.5, total 225.5, no MIN flux flag, Hyland played Dec 14 and is not on the ESPN injury list, last-10 3pm 4 1 4 3 3 8 3 6 7 4, model 78.9% (v2, 07:49 UTC fair_lines snapshot), the highest pick in the band. Risk: 6 or more in 3 of the last 10. Next in line: Melton ast u4.5 (77.9%), Caleb Martin ast u3.5 and reb u4.5 (75.2%), Grimes 3pm u2.5 (74.1%). Skipped: OKC-SAC and HOU-MIL (spread 14.5), BOS-WSH (11.5), 15 flux flagged teams. Run note: ESPN still blocked from this routine. Picks won / picks made stays 28 / 44 until graded.

Reviewer shadow d54 (not live): R1 (skip 3+ days since last game) picks Hyland, same as the ladder. R2 (of the top 2, steadier minutes) picks Melton ast u4.5 (minutes sd 2.9 vs Hyland 5.0).

Day 54 result: Hyland did not play in MIN-LAL (121 to 118 LAL, absent from the box score while 9 Timberwolves played), so the pick is a void: stake returned, nothing counts. He was not on the ESPN injury page we could read, but that page copy was days old because ESPN is blocked from this routine: this is the second void (with day 48) that live injury data would likely have caught. Restart #16 balance stays 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 28 / 44 after day 54 (day 6, day 22, day 36, day 38, day 40, day 48 and day 54 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 54): 4 / 6 graded, plus two voids. Best balance reached: 25.33.

Reviewer shadow d54 graded: ladder and R1 (Hyland) void, R2 (Melton) also void, he did not play either. Shadow totals since Dec 14: ladder 1 / 2 with 1 void, R1 0 / 1 with 1 pass and 1 void, R2 1 / 2 with 1 void.

Day 55 note (proxy): 3 game slate, all unstarted at the 3:15 PM ET check. ATL, DEN, IND, PHI and POR carry flux flags, so only DAL players reach the band. Kyrie Irving reb u4.5 (LADDER-d55): DAL vs PHI, spread 7.5, last-10 reb 6 6 6 1 5 2 5 4 4 2, model 70.1% (v2, 10:14 UTC fair_lines snapshot), the highest pick in the band. Risk: DAL played Dec 16, so this is the second night of a back-to-back (rest DNP risk), and he went over 4.5 in 6 of the last 10. Others: Caleb Martin ast u3.5 and 3pm u1.5 (69.3%). Run note: ESPN still blocked, no current injury report found. Picks won / picks made stays 28 / 44 until graded.

Reviewer shadow d55 (not live): R1 picks Irving (rest 1 day), R2 picks Irving (minutes sd 5.1 vs Martin 7.5). All three agree.

Day 55 result: Irving did not play in DAL at PHI (111 to 108 PHI, absent from the box score while 10 Mavericks played; second night of a back-to-back), so the pick is a void: stake returned, nothing counts. Third void in the last six picks (days 48, 54 and 55) while ESPN's live injury report is blocked from this routine. Restart #16 balance stays 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 28 / 44 after day 55 (day 6, day 22, day 36, day 38, day 40, day 48, day 54 and day 55 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 55): 4 / 6 graded, plus three voids. Best balance reached: 25.33.

Reviewer shadow d55 graded: all three had Irving, all void. Shadow totals since Dec 14: ladder 1 / 2 with 2 voids, R1 0 / 1 with 1 pass and 2 voids, R2 1 / 2 with 2 voids.

Day 56 note (proxy): 14 flux flagged teams on the slate. Bennett Stirtz ast u2.5 (LADDER-d56): OKC vs CHA, spread 4.5, no OKC flux flag (CHA is flagged), Jalen Williams, Sorber, Wallace, Holmgren out, Stirtz played Dec 16 (2 days rest, not a back-to-back) and is not on the ESPN injury page we can read, last-10 ast 5 3 2 0 3 1 0 1 1 4, model 79.0% (v2, 11:46 UTC fair_lines snapshot), the highest pick in the band. Risk: 3 or more in 4 of the last 10. Next in line: Coulibaly 3pm u1.5 (77.3%), Kyshawn George ast u4.5 (77.0%), Lyles 3pm u2.5 (76.3%). Run note: ESPN still blocked from this routine. Picks won / picks made stays 28 / 44 until graded.

Day 56 injury check (live ESPN report via the project chat, 20:15 UTC): Stirtz not listed. New: Caruso ruled out tonight (he played only 8 min on Dec 16), on top of Jalen Williams, Wallace, Holmgren and Sorber; CHA without Coby White and Knueppel. Repriced with Caruso out: still 79.1% (no measurable Caruso split for Stirtz), so the pick stands, but extra guard minutes are a real risk for the under (his last game, the one Caruso left early, was 5 assists).

Reviewer shadow d56 (not live): R1 picks Stirtz (rest 2), same as the ladder. R2 picks Coulibaly 3pm u1.5 (minutes sd 4.1 vs Stirtz 5.7).

Day 56 result: Stirtz had 0 assists in 26 min vs an under 2.5 line, win (CHA beat OKC 121 to 109). Restart #16 is 2 for 2 (days 53 and 56, with days 54 and 55 void), balance 3.64 (36.4 dollars at a 10 dollar start). Picks won / picks made = 29 / 45 after day 56 (day 6, day 22, day 36, day 38, day 40, day 48, day 54 and day 55 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 56): 5 / 7 graded, plus three voids. Best balance reached: 25.33.

Reviewer shadow d56 graded: ladder and R1 (Stirtz) win, R2 (Coulibaly 3pm u1.5, 0 threes) win. Shadow totals since Dec 14: ladder 2 / 3 with 2 voids, R1 1 / 2 with 1 pass and 2 voids, R2 2 / 3 with 2 voids.

Day 57 note (proxy): 4 game slate (CHA-POR, ATL-ORL, DAL-CHI, DEN-LAL), all unstarted at the 3:15 PM ET check. ATL, CHI, DEN, ORL and POR carry flux flags, and no candidate tops 72% today. Jake LaRavia 3pm u1.5 (LADDER-d57): LAL at DEN, total 231.5, no LAL flux flag, LaRavia played 34 min on Dec 18, last-10 3pm 1 2 1 1 0 2 0 2 0 2, model 71.1% (v2, latest fair_lines snapshot). Risk: second night of a back-to-back, and 2 threes in 4 of the last 10. Skipped: Coby White 3pm u3.5 (71.5%, highest, but ruled out on Dec 18 per the live ESPN report and no game since Dec 16, void risk). Next in line: Diabate ast u2.5 (70.7%, also a back-to-back), Caleb Martin 3pm u1.5 (70.5%). Run note: ESPN still blocked from this thread. Picks won / picks made stays 29 / 45 until graded.

Reviewer shadow d57 (not live): R1 (skip 3+ days since last game) also drops White (rest 3) and picks LaRavia, same as the ladder. R2 (top 2, steadier minutes) would compare White and LaRavia; with White out it takes LaRavia (the next pair, LaRavia 5.6 vs Diabate 6.0, gives LaRavia too).

Day 57 result: LaRavia made 2 threes vs an under 1.5 line, loss (LAL beat DEN 114 to 106). Restart #16 dies at 3.64 after two wins. Balance back to 1.00 (10 dollars), restart #17 begins with day 58. Picks won / picks made = 29 / 46 after day 57 (day 6, day 22, day 36, day 38, day 40, day 48, day 54 and day 55 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 57): 5 / 8 graded, plus three voids. Best balance reached: 25.33.

Reviewer shadow d57 graded: all three had LaRavia, all loss. Shadow totals since Dec 14: ladder 2 / 4 with 2 voids, R1 1 / 3 with 1 pass and 2 voids, R2 2 / 4 with 2 voids.

Day 58 note (proxy): 10 game slate, all unstarted at the 3:15 PM ET check. Kyshawn George reb u5.5 (LADDER-d58): WSH at BKN, spread 3.5, total 223.5, no WSH flux flag (BKN is flagged), George played Dec 18 (2 days rest), last-10 reb 9 5 4 6 3 8 7 9 2 6, model 79.0% (v2, 07:24 UTC fair_lines snapshot), the highest pick in the band. Risk: over 5.5 in 5 of the last 10, and the same line lost on day 50 (7 reb). Skipped: Melton ast u4.5 (77.5%, no game since Dec 14, void risk), Kobe Brown (no game since Nov 23), MIA-SAC (13.5) and NO-SA (10.5) spreads, 11 flux flagged teams. Next in line: Oubre 3pm u2.5 (77.0%), Zubac reb u12.5 (75.9%), Coward reb u7.5 (75.5%). Run note: ESPN still blocked from this thread. Picks won / picks made stays 29 / 46 until graded.

Reviewer shadow d58 (not live): R1 (skip 3+ days since last game) picks George, same as the ladder (it also drops Melton, Oubre and Zubac). R2 (top 2, steadier minutes) picks Melton ast u4.5 (minutes sd 2.9 vs George 3.1), the void-risk pick the ladder skipped; graded as is.

Day 58 result: Kyshawn George had 3 reb vs an under 5.5 line, win (BKN beat WSH 105 to 102). Restart #17 balance 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 30 / 47 after day 58 (day 6, day 22, day 36, day 38, day 40, day 48, day 54 and day 55 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 58): 6 / 9 graded, plus three voids. Best balance reached: 25.33.

Reviewer shadow d58 graded: ladder and R1 (George) win, R2 (Melton) void, he did not play again. Shadow totals since Dec 14: ladder 3 / 5 with 2 voids, R1 2 / 4 with 1 pass and 2 voids, R2 2 / 4 with 3 voids.

Day 59 note (proxy): 10 game slate, all unstarted at the 3:15 PM ET check. Bones Hyland reb u3.5 (LADDER-d59): MIN vs PHX, spread 8.5 to 9.5 (under the 10 point line), total 223.5, no MIN flux flag (PHX is flagged), Hyland played Dec 18 (19 min) after missing Dec 16 (the day 54 void), last-10 reb 1 4 4 5 2 5 3 5 8 0, model 76.1% (v2, 10:58 UTC fair_lines snapshot), the highest pick in the band. Risk: he missed a game last week (void risk) and went over 3.5 in 5 of the last 10. Skipped: ORL-SAC (11.5), SA-MIL (14.5), LAL-IND (10.5) spreads, 11 flux flagged teams. Next in line: Kuminga 3pm u2.5 (74.5%), Bridges ast u4.5 (73.9%), Miller 3pm o1.5 (70.7%). Run note: ESPN still blocked from this thread. Picks won / picks made stays 30 / 47 until graded.

Reviewer shadow d59 (not live): R1 (skip 3+ days since last game) drops Hyland, Kuminga and Bridges (MIN and NY last played Dec 18) and picks Brandon Miller 3pm o1.5 (70.7%). R2 (of the top 2 players, steadier minutes) picks Kuminga 3pm u2.5 (minutes sd 3.6 vs Hyland 4.6).

Day 59 result: Hyland did not play in MIN vs PHX (119 to 113 PHX, absent from the box score while 20 players logged minutes), so the pick is a void: stake returned, nothing counts. Fourth void since Dec 10 (days 48, 54, 55, 59), all players with no current injury status visible to this thread. Restart #17 balance stays 1.91 (19.09 dollars at a 10 dollar start). Picks won / picks made = 30 / 47 after day 59 (day 6, day 22, day 36, day 38, day 40, day 48, day 54, day 55 and day 59 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 59): 6 / 9 graded, plus four voids. Best balance reached: 25.33.

Reviewer shadow d59 graded: ladder (Hyland) void; R1 (Brandon Miller 3pm o1.5, 2 threes) win; R2 (Kuminga 3pm u2.5, 0 threes) win. Shadow totals since Dec 14: ladder 3 / 5 with 3 voids, R1 3 / 5 with 1 pass and 2 voids, R2 3 / 5 with 3 voids. R1 is the only one that has dodged a void so far (it dropped Hyland for his layoff).

Day 60 note (proxy): 3 game slate (WSH-TOR, OKC-DET, GS-DAL), all unstarted at the 3:15 PM ET check. Only DET carries a flux flag. Kyshawn George reb u5.5 (LADDER-d60): WSH vs TOR, spread 1.5, total 221.5, George played Dec 20 (2 days rest, won this line on day 58 with 3 reb), last-10 reb 5 4 6 3 8 7 9 2 6 3, model 78.1% (v2, 11:10 UTC fair_lines snapshot), the highest pick in the band. Risk: over 5.5 in 4 of the last 10. Next in line: George ast u4.5 (77.7%), Mara reb u10.5 (74.0%). Skipped: Anthony Gill (no game since Nov 15). Run note: ESPN still blocked from this thread. Picks won / picks made stays 30 / 47 until graded.

Reviewer shadow d60 (not live): R1 and R2 both pick George reb u5.5. All three agree.

Day 60 result: Kyshawn George had 5 reb vs an under 5.5 line, win (WSH beat TOR 109 to 102). Restart #17 is 2 for 2 (days 58 and 60, with day 59 void), balance 3.64 (36.4 dollars at a 10 dollar start). Picks won / picks made = 31 / 48 after day 60 (day 6, day 22, day 36, day 38, day 40, day 48, day 54, day 55 and day 59 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 60): 7 / 10 graded, plus four voids. Best balance reached: 25.33.

Reviewer shadow d60 graded: all three had George, all win. Shadow totals since Dec 14: ladder 4 / 6 with 3 voids, R1 4 / 6 with 1 pass and 2 voids, R2 4 / 6 with 3 voids.

Day 61 note (proxy): 15 game slate, all unstarted at the 3:15 PM ET check. 15 teams carry flux flags. Kris Murray reb u5.5 (LADDER-d61): MEM vs TOR, spread 7.5, total 217.5, no flux flag on either side, Murray played Dec 21 (2 days rest), last-10 reb 7 7 7 1 9 5 6 2 6 7, model 78.6% (v2, 08:04 UTC fair_lines snapshot), the highest pick in the band. Risk: over 5.5 in 7 of the last 10; the model leans on the longer sample and the calibration. Skipped: Kobe Brown (no game since Nov 23), BKN-SA (11.5) and MIL-MIN (10.5) spreads. Next in line: Wells reb u3.5 (78.1%), Coward reb u7.5 (77.2%), Siakam 3pm u2.5 (77.1%). Run note: ESPN still blocked from this thread. Picks won / picks made stays 31 / 48 until graded.

Reviewer shadow d61 (not live): R1 and R2 both pick Murray (R2: minutes sd 2.8 vs Wells 4.3). All three agree.

Day 61 result: Kris Murray had 1 reb vs an under 5.5 line, win (MEM beat TOR 141 to 104). Restart #17 is 3 for 3 (days 58, 60 and 61, with day 59 void), balance 6.95 (69.5 dollars at a 10 dollar start). Picks won / picks made = 32 / 49 after day 61 (day 6, day 22, day 36, day 38, day 40, day 48, day 54, day 55 and day 59 void, day 11, day 34 and day 47 pass). Under the Dec 7 rule (days 46 to 61): 8 / 11 graded, plus four voids. Best balance reached: 25.33.

Reviewer shadow d61 graded: all three had Murray, all win. Shadow totals since Dec 14: ladder 5 / 7 with 3 voids, R1 5 / 7 with 1 pass and 2 voids, R2 5 / 7 with 3 voids.

Day 62 note: no NBA games on 2026-12-24 (Christmas Eve; no game lines or model snapshot for the date). Pass day, ladder holds at 6.95. Day 61 had a pick, so the two-in-a-row stop rule is not triggered; Christmas Day has games. Picks won / picks made stays 32 / 49.

Day 63 note (proxy): Christmas, 5 game slate (SA-NY 12 PM, MIA-BOS 2:30 PM, PHI-LAL 5 PM, OKC-MIN 8 PM, DEN-GS 10:30 PM ET, per NBA.com). The first two had already tipped at the 3:15 PM ET check and are excluded. Jake LaRavia 3pm u1.5 (LADDER-d63): LAL vs PHI, spread 1.5, total 223.5, no LAL flux flag (PHI is flagged), LaRavia played Dec 23 (2 days rest), last-10 3pm 1 0 2 0 2 0 2 2 1 1, model 73.8% (v2, latest fair_lines snapshot), the highest unstarted pick in the band. Risk: he lost this same line on day 57, and made 2 in 4 of the last 10. Next in line: Grimes 3pm u2.5 (73.7%), Kuminga 3pm u2.5 (72.5%), Ziaire Williams reb u3.5 (71.8%). Run note: ESPN still blocked from this thread. Picks won / picks made stays 32 / 49 until graded.

Reviewer shadow d63 (not live): R1 and R2 both pick LaRavia (R2: minutes sd 6.2 vs Grimes 7.4). All three agree.

Day 63 result: LaRavia made 1 three vs an under 1.5 line, win (PHI beat LAL 126 to 104). Restart #17 is 4 for 4 (days 58, 60, 61 and 63, with day 59 void and day 62 pass), balance 13.27 (132.7 dollars at a 10 dollar start). Picks won / picks made = 33 / 50 after day 63 (day 6, day 22, day 36, day 38, day 40, day 48, day 54, day 55 and day 59 void, day 11, day 34, day 47 and day 62 pass). Under the Dec 7 rule (days 46 to 63): 9 / 12 graded, plus four voids. Best balance reached: 25.33.

Reviewer shadow d63 graded: all three had LaRavia, all win. Shadow totals since Dec 14: ladder 6 / 8 with 3 voids, R1 6 / 8 with 1 pass and 2 voids, R2 6 / 8 with 3 voids.

Day 64 note (proxy): 8 game slate, all unstarted at the 3:15 PM ET check. Kyshawn George reb u5.5 (LADDER-d64): WSH vs POR, spread 5.5, total 223.5, no WSH flux flag (POR is flagged), George last played Dec 23 (Christmas break), last-10 reb 6 3 8 7 9 2 6 3 5 2, model 79.1% (v2, 07:59 UTC fair_lines snapshot), the highest pick in the band. Risk: over 5.5 in 4 of the last 10; this line lost on day 50 and won on days 58 and 60. Skipped: Kobe Brown (no game since Nov 23), 7 flux flagged teams. Next in line: Oubre 3pm u2.5 (78.8%), Kris Murray reb u5.5 (78.7%), Coward reb u7.5 (78.4%). Run note: ESPN still blocked from this thread. Picks won / picks made stays 33 / 50 until graded.

Reviewer shadow d64 (not live): R1 (skip 3+ days since last game) has NO pick: no team playing today played on Christmas, so every candidate has 3+ days of rest after the break. This is a weakness of R1 around holidays and the All-Star break. R2 (of the top 2 players, steadier minutes) picks George (minutes sd 2.8 vs Oubre 3.2), same as the ladder.

Day 64 result: Kyshawn George did not play in WSH vs POR (123 to 113 WSH, absent from the box score while 21 players logged minutes), so the pick is a void: stake returned, nothing counts. Fifth void since Dec 10 (days 48, 54, 55, 59, 64). Restart #17 balance stays 13.27 (132.7 dollars at a 10 dollar start). Picks won / picks made = 33 / 50 after day 64 (day 6, day 22, day 36, day 38, day 40, day 48, day 54, day 55, day 59 and day 64 void, day 11, day 34, day 47 and day 62 pass). Under the Dec 7 rule (days 46 to 64): 9 / 12 graded, plus five voids. Best balance reached: 25.33.

Reviewer shadow d64 graded: ladder and R2 (George) void, R1 had passed. Shadow totals since Dec 14: ladder 6 / 8 with 4 voids, R1 6 / 8 with 2 passes and 2 voids, R2 6 / 8 with 4 voids.

Day 65 note (proxy): 12 game slate, all unstarted at the 3:15 PM ET check. Cedric Coward 3pm u3.5 (LADDER-d65): MEM at LAL, spread 2.5, total 221.5, no flux flag on either side, Coward played Dec 26, last-10 3pm 1 3 6 4 2 1 7 4 5 2, model 78.9% (v2, 13:45 UTC fair_lines snapshot). Risk: 4 or more in 5 of the last 10, and second night of a back-to-back. Skipped: Nesmith 3pm u3.5 (79.5%, highest, but IND-DEN spread 9.5 at the blowout edge, the same call as days 48 and 50), Siakam 3pm u2.5 (78.4%, same game), Kobe Brown (no game since Nov 23), HOU-OKC (13.5), CLE-WSH and NY-BKN (11.5) spreads, 8 flux flagged teams. Run note: ESPN still blocked from this thread. Picks won / picks made stays 33 / 50 until graded.

Reviewer shadow d65 (not live): R1 and R2 follow the backtest's fixed spread rule (skip only 10+), so both pick Nesmith 3pm u3.5 (R1: rest 1; R2: minutes sd 3.5 vs Coward 4.1). The ladder differs today.

Day 65 result: Coward made 2 threes vs an under 3.5 line, win (LAL beat MEM 110 to 98). Restart #17 is 5 for 5 (days 58, 60, 61, 63 and 65, with days 59 and 64 void and day 62 pass), balance 25.33 (253.3 dollars at a 10 dollar start), tying the best balance (fourth time at 25.33). Picks won / picks made = 34 / 51 after day 65 (day 6, day 22, day 36, day 38, day 40, day 48, day 54, day 55, day 59 and day 64 void, day 11, day 34, day 47 and day 62 pass). Under the Dec 7 rule (days 46 to 65): 10 / 13 graded, plus five voids. Best balance reached: 25.33.

Reviewer shadow d65 graded: ladder (Coward) win; R1 and R2 (Nesmith) void, he did not play in DEN vs IND. Skipping the 9.5 spread game also dodged a void. Shadow totals since Dec 14: ladder 7 / 9 with 4 voids, R1 6 / 8 with 2 passes and 3 voids, R2 6 / 8 with 5 voids.

Day 66 note (proxy): 4 game slate (TOR-NO, BOS-CLE, PHX-GS, DEN-MIN), all unstarted at the 3:15 PM ET check. BOS-CLE (10.5) out on spread, BOS, DEN, NO and PHX flux flagged. Nothing above 71% today. Trey Lyles reb u6.5 (LADDER-d66): MIN at DEN, spread 4.5, total 229.5, no MIN flux flag, Lyles played Dec 27, last-10 reb 10 7 6 4 7 4 5 3 6 11, model 70.4% (v2, 08:30 UTC fair_lines snapshot), the highest pick in the band. Risk: second night of a back-to-back, over 6.5 in 4 of the last 10. Skipped: Battle reb u4.5 (70.4%, tied, but no game since Dec 22, void risk). Next in line: Barrett pts o17.5 (68.1%). Run note: ESPN still blocked from this thread. Picks won / picks made stays 34 / 51 until graded.

Reviewer shadow d66 (not live): R1 picks Lyles (rest 1). R2 (of the top 2 players, steadier minutes) picks Battle reb u4.5 (minutes sd 3.9 vs Lyles 5.4), the layoff pick the ladder skipped.

Day 66 result: Lyles had 4 reb vs an under 6.5 line, win (MIN beat DEN 113 to 101). Restart #17 is 6 for 6 (days 58, 60, 61, 63, 65 and 66, with days 59 and 64 void and day 62 pass), balance 48.36 (483.6 dollars at a 10 dollar start), a NEW BEST BALANCE (old best 25.33). Picks won / picks made = 35 / 52 after day 66 (day 6, day 22, day 36, day 38, day 40, day 48, day 54, day 55, day 59 and day 64 void, day 11, day 34, day 47 and day 62 pass). Under the Dec 7 rule (days 46 to 66): 11 / 14 graded, plus five voids. Best balance reached: 48.36.

Reviewer shadow d66 graded: ladder and R1 (Lyles) win; R2 (Battle reb u4.5, 5 reb) loss. Shadow totals since Dec 14: ladder 8 / 10 with 4 voids, R1 7 / 9 with 2 passes and 3 voids, R2 6 / 9 with 5 voids.

Day 67 note (proxy): 9 game slate, all unstarted at the 3:15 PM ET check. Cedric Coward pts u22.5 (LADDER-d67): MEM vs SA, spread 4.5, total 217.5, no MEM flux flag (SA is flagged), Coward played Dec 27 (33 min), last-10 pts 17 25 44 27 11 31 18 24 15 16, model 78.8% (v2, 07:50 UTC fair_lines snapshot). Risk: over 22.5 in 5 of the last 10 (a 44 in there). Skipped: Siakam 3pm u2.5 (80.0%, highest, but he missed IND's Dec 27 game, void risk), OKC-MIL (12.5) spread, 7 flux flagged teams. Next in line: LaVine reb u4.5 (77.2%), Wells reb u3.5 (76.0%). Run note: ESPN still blocked from this thread. Picks won / picks made stays 35 / 52 until graded.

Reviewer shadow d67 (not live): R1 drops Siakam (rest 3) and picks Coward. R2 (of the top 2 players, steadier minutes) picks Coward (minutes sd 4.0 vs Siakam 4.8). All three agree.

Day 67 result: Coward had 19 pts vs an under 22.5 line, win. Restart #17 is 7 for 7 (days 58, 60, 61, 63, 65, 66 and 67), balance 92.32 (923.2 dollars at a 10 dollar start), a NEW BEST BALANCE and past the 50 milestone. Picks won / picks made = 36 / 53 after day 67. Under the Dec 7 rule (days 46 to 67): 12 / 15 graded, plus five voids. This is the last proxy-line pick.

Reviewer shadow d67 graded: ladder, R1 and R2 (all Coward) win. Final proxy-line totals since Dec 14: ladder 9 / 11 with 4 voids, R1 8 / 10 with 2 passes and 3 voids, R2 7 / 10 with 5 voids.

Day 68 note (first pick on real DraftKings odds; Model % column is now the blended chance): 6 game slate, all unstarted at the 3:12 PM ET check, BOS-CHI (12.5) out on spread. Isaiah Joe reb u3.5 at -172 (LADDER-d68): DET vs NO, spread 9.5, total 217.5, blended 62.7% (book 59.3%, model 73.2%), the highest of 222 eligible prices. Last-10 reb 5 0 1 0 4 0 4 3 5 1, starter, 24 to 35 min. Risk: 4 or more in 4 of the last 10, and DET is short on size (Collins and Prince out, Duren questionable). Next in line: Coulibaly reb u4.5 -149 (62.4%), Dybantsa 3pm u1.5 -166 (62.3%). A win pays x1.581 and takes the balance to 145.99. Picks won / picks made stays 36 / 53 until graded.

Reviewer shadow d68 (not live, real lines, new count): R1 drops everyone with 3+ days off and picks Gui Santos 3pm u1.5 -188. R2 picks Joe.

Day 68 result: Joe had 4 reb vs an under 3.5 line, loss by one rebound. Restart #17 ends 7 for 8 at a peak of 92.32, the best balance so far. Balance 1.00 (10 dollars), restart #18 begins with day 69. Picks won / picks made = 36 / 54 after day 68. On real lines: 0 / 1.

Reviewer shadow d68 graded: ladder and R2 (Joe) loss, R1 (Santos 3pm u1.5, 2 threes) loss. Real-line totals from day 68: ladder 0 / 1, R1 0 / 1, R2 0 / 1.

Day 69 note: 5 games unstarted at the 3:12 PM ET check (4 already in progress), LAL-NO (10.5) out on spread. Pelle Larsson 3pm o0.5 at -221 (LADDER-d69): MIA at OKC, spread 2.5, total 226.5, blended 65.7% (book 64.6%, model 69.0%), last-10 threes 1 1 0 2 2 1 1 2 0 0. Hartenstein 3pm u0.5 (-219, 65.9%) was 0.2 points higher, a tie in practice, and skipped by hand: he has made a three in 5 of his last 6 after none in the 8 games before, a role change the 40-game history misses. Risk: Larsson made none in 3 of the last 10. A win pays x1.452 and takes the balance to 1.45. Picks won / picks made stays 36 / 54 until graded.

Reviewer shadow d69 (not live): R1 and R2 both pick Hartenstein 3pm u0.5 -219.

Day 69 result: Larsson made 1 three vs an over 0.5 line, win. Restart #18 is 1 for 1, balance 1.45 (14.5 dollars at a 10 dollar start). Picks won / picks made = 37 / 55 after day 69. On real lines: 1 / 2. Best balance reached: 92.32.

Reviewer shadow d69 graded: ladder (Larsson) win, R1 and R2 (Hartenstein, 0 threes) win. Real-line totals from day 68: ladder 1 / 2, R1 1 / 2, R2 1 / 2.

Day 70 note: 6 game slate, all unstarted at the 3:12 PM ET check, SA-WSH (11.5), PHI-MIL (12.5) and DAL-HOU (13.5) out on spread. Svi Mykhailiuk ast u2.5 at -170 (LADDER-d70): UTAH vs BOS, spread 7.5, total 224.5, blended 62.6% (book 58.9%, model 73.6%), last-10 ast 3 1 0 3 3 0 2 2 1 0, minutes steady at 18 to 28. Skipped two picks rated slightly higher: Vucevic 3pm u1.5 (63.7%, role change, last-5 minutes up 48% on the ten games before) and Pritchard 3pm u3.5 (62.8%, Tatum rests tonight and he took 12 threes in each of the last 2). Risk: 3 assists in 3 of the last 5, and he started the last 2. A win pays x1.588 and takes the balance to 2.31. Picks won / picks made stays 37 / 55 until graded.

Role check, used from day 70 on among picks within 2 points of the top: skip a player whose last-5 minutes moved 25% or more from the ten games before, or whose star teammate is newly out tonight. To see whether it helps, the raw top pick is graded too. Raw top pick so far: d68 Joe loss, d69 Hartenstein win (1 / 2), d70 Vucevic pending.

Reviewer shadow d70 (not live): R1 picks Vucevic 3pm u1.5 -196. R2 picks Pritchard 3pm u3.5 -177.

## Extension (instruction from AD, 2026-11-02)
The ladder keeps going past day 10 under these rules: Claude decides when to cash out (stop once enough is made) or runs it up to a 10k dollar paper balance (balance 1000.00 on a 1.00 unit scale at a 10 dollar start, i.e. 1000x). Stop only for one day if a day has no good pick, and stop for good only if the following day also has none. Everything else in the rules above still applies. Tickets continue as LADDER-d11, d12 and so on.

## Rule change (Dec 7, 2026, from day 46)
AD asked for the highest hit rate and left the call to Claude. Based on lab experiment 7 (LAB.md), from day 46 on:
- Model v2 is live (calibrated probabilities, see LAB.md). Day 45 was already priced with it (Randle 69.9%).
- Band is now 65% to 80% model confidence (was 65% to 70%), and the pick is the highest-confidence candidate inside it. Backtest of this exact rule over 347 days: about 80% hit rate, versus about 70% for the old 65-70% rule.
- Dropped: "normal and hit-rate outputs must agree" (it lowered the hit rate in the backtest).
- Kept: no flux teams, no 10+ point spreads, check injuries, and skip players listed day-to-day when a similar pick exists (four of the five voids, days 22, 36, 38 and 40, were players listed day-to-day).
- Honest caveat: a real book would price an 80% prop far shorter than -110, so the paper balance now grows faster than real betting could. The hit rate (picks won / picks made) stays the number that matters.

## Rule change (Dec 30, 2026, from day 68): real book lines and odds
AD asked for the ladder to use real books. From day 68 on:
- Every pick is a real DraftKings line at its real odds, read from ESPN's odds feed with `python3 paper.py --db PATH book`. No more proxy lines and no more flat -110. If AD sends a bet365 line for the pick, that one takes priority.
- The balance moves by the real odds logged with the pick. Days 1 to 67 stay as they were logged (proxy lines, -110).
- If no props are posted yet at the run, check again before the first tip. If there is still nothing, pass. Never fall back to a proxy line.
- The pick is the highest blended chance (25% model, 75% the book's own chance with its margin removed), 80% at most. The 65% minimum no longer applies, because real prices rarely give a blended 65%.
- Kept: no flux teams, no 10+ point spreads, check injuries, and skip day-to-day players when a similar pick exists.
- Reviewer shadow test: R1 and R2 now review the real-line candidates. Count them separately from day 68 on.
- Why (LAB.md experiment 9): at real lines the model's 65-80% picks hit 44% to 58%, not 77%. The proxy lines were too easy. Of 47 past proxy picks that had a real line, 33 won at the proxy line and 23 would have won at the real one. Expect a small loss per bet over time under any rule tested.
