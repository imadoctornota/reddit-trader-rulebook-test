# Does a full-time trader's Reddit rulebook work?

A full-time trader posted his complete technical analysis rulebook in a viral Reddit post ("How Trading Really Works: Technical Analysis (fulltime trader, 11K hours of charts)", r/Stocks_Picks, Nov 2026: [LINK]). Every rule had a number on it, so I coded all of them and tested them on 1,480 US stocks, every trading day from January 2010 to November 24, 2026.

Video: [LINK]

**Short answer:** followed literally, the rules made 37 trades in almost 17 years. A looser "workable" reading made 916 trades and lost a little. Neither beat holding cash.

| $10,000 on Jan 4, 2010 | Ending value | Per year | Worst drop |
| --- | --- | --- | --- |
| His rules, strict reading (37 trades) | $12,408 | 1.3% | −2.5% |
| His rules, workable reading (916 trades) | $9,321 | −0.4% | −20.6% |
| Cash (3-month T-bills) | $12,810 | 1.5% | 0% |
| SPY buy & hold | $86,640 | 13.7% | −33.7% |
| QQQ buy & hold | $161,037 | 17.9% | −35.1% |

## What he said vs. how I tested it

Left column: **replace with his exact wording before publishing** (these are paraphrases from my notes). Where the post is vague, "strict" is one fixed choice and "workable" is the looser alternative.

| His rule (paraphrase) | Strict daily-bar reading | Workable reading (post hoc) |
| --- | --- | --- |
| Morning checklist: QQQ trending, IWM above its 20 EMA, breadth healthy | QQQ above a rising 20 EMA; IWM above its 20 EMA; > 50% of stocks above their 50 SMA, all at the prior close | same |
| Only trade when VIX is under 15 | VIX close < 15 | same |
| "Are breakouts working?" | Share of recent 50-day-high breakouts still holding 5 days later > 50% (my cutoff) | Hold rate above its own trailing 1-year median |
| 50 SMA is the line in the sand; stage-2 stocks | Close > 50 SMA > 200 SMA, 200 SMA rising | same |
| Stocks with an ADR of 4–8% | ADR(20) between 4% and 8% | Top 25% of ADR among liquid stocks that day |
| Don't chase extended stocks ("3x / 7x / 2x") | < 3 ATR above 20 EMA, < 7 ATR above 50 SMA, < 2x the 200 SMA | same |
| Volume dries up in the base, then confirms | 10-day (5-day) volume < 50-day; entry-day volume ≥ 1.5x average, else sell at the close | same |
| Breakouts: ~10-week base, tight, near highs | 50-day base ≤ 30% deep, ATR10 < 0.7x ATR50, close within 10% of the high; buy-stop at the 50-day high | same |
| Pullbacks to the 10/20 EMA | Inside day or NR7 near the 10/20 EMA; buy-stop at the prior day's high | same |
| Get in before half the day's range is used | Skip if the fill is > 0.5 ADR above the prior close | same |
| Stop under the prior day's low | Entry-day order unknown: assume the worst | Assume the extreme nearer the open came first |
| Sell part at 1:1, trail the rest on the 20 MA | Sell 1/3 at 1R; exit next open after a close below the 20 EMA | Trail starts after 1R |
| Short side with puts | Not tested (no options history) | — |

I wrote the workable reading down before running it, but after seeing the 37 strict trades, so it is post hoc. Its 2018+ results are a validation period, not a true out-of-sample test.

## Main results

- **The rules barely trade.** VIX < 15 holds on 34% of days. Only 5.5% of liquid stock-days have a 4–8% ADR on calm days (17.3% otherwise), so two rules cancel each other.
- **Average trade:** workable −0.11R (41% winners), strict −0.21R. The volume rule closes 77% of workable trades on day one.
- **Better stocks?** Against matched stocks (same ADR decile and dollar-volume tercile, same buy-stop, stop and fill), all 183,000 triggered pullbacks beat their controls by +0.05% over 5 days (95% CI +0.02 to +0.09). Real, but about a quarter of the 20 bps round-trip cost. His 995 filtered trades: no significant edge.
- **Monkey:** random stocks bought at the open on his days with his exits averaged −0.44R vs his −0.11R (p = 0.002); most of that is the buy-stop trigger, not stock selection.
- **Market checklist:** with the checklist off (5,923 trades), trades on green mornings were no better than on red ones for any check (all BH q ≥ 0.30).
- **"Breakouts sucked this year":** bare breakout setup, 2026 = 50 trades, +0.49R, not worse than 2010–2025 (difference +0.51, 95% CI −1.02 to +0.76).
- **Industries:** his rules beat holding the sector in 0 of 9 testable sectors; sector spread vs shuffled labels p = 0.33; 2010–17 vs 2018+ sector rank correlation −0.08.
- **Tuning:** best of 450 settings on 2010–17 had a Sharpe of −0.26 after 2018 (QQQ 0.70); 0 of 450 beat QQQ; White's Reality Check p = 1.0. Per-sector tuning added +0.05R (p = 0.01 vs random settings); the average trade stays negative.
- **Entry-day assumption:** the same 37 strict trades score −0.21R / +0.13R / +0.20R (worst case / by the open / certain stops only); all intervals cross zero. Workable stays negative under all three.

Full numbers: `outputs_ta_v3/recording_brief.txt` and `results.json`.

## Limits

- Today's S&P 500/400/600 and Nasdaq-100 members only (survivorship bias). The monkey and matched-stock tests draw from the same survivors.
- Daily bars: no intraday or premarket data; the order of the day's high and low is assumed (shown three ways).
- His short side (puts) isn't tested.
- "Stage 2", the extension ratios, his custom MACD-based indicator ("SMACK-D") and the breakout-gate cutoff are my readings of vague descriptions.
- His chart reading by eye can't be coded. This tests what fits in a post.
- Costs: 10 bps round trip + 5 bps slippage on entry and exit. Cash earns T-bills.

## How to run

```
pip install -r requirements.txt
jupyter notebook reddit_ta_rules_v3.ipynb
```

The first run downloads ~1,500 tickers from Yahoo Finance into `outputs_ta_v1/cache/` (prices aren't included here). Needs ~4–6 GB RAM; install numba first. Outputs go to `outputs_ta_v3/`. 25 of 26 built-in checks pass; the one that fails ("strict has ≥ 100 trades", at 37) is the finding.

## Not financial advice

For education only. I'm not a financial adviser, and I don't know the poster. If you're the author and your trade log disagrees with me, open an issue: I'd like to see it.

MIT license.
