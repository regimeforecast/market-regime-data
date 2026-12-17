# US market regime and volatility data, in plain CSV files

Nine small, documented files about how turbulent US markets are and have been: every S&P 500 fall of 10% or more since 1993, daily
volatility since 1993, a daily market regime since 2016, and more. No account, no key. Updated once a week here, and after every US close
at the source.

| File | Rows | Period | One row is |
|---|---|---|---|
| [`stock-market-corrections.csv`](data/stock-market-corrections.csv) | 13 | since 1993 | an S&P 500 fall of 10% or more from a record close |
| [`sp500-volatility.csv`](data/sp500-volatility.csv) | 8,500+ | since 1993 | a session: realised volatility over 21 sessions |
| [`sp500-regimes.csv`](data/sp500-regimes.csv) | 2,750+ | since 2016 | a session: Calm, Normal, Choppy or Crisis |
| [`stock-bond-correlation.csv`](data/stock-bond-correlation.csv) | 3,700+ | since 2012 | a session: correlation of SPY and IEF over 63 sessions |
| [`stock-bond-correlation-since-1980.csv`](data/stock-bond-correlation-since-1980.csv) | 560+ | since April 1980 | a month: the same, from index closes and Treasury yields |
| [`volatility-control-share.csv`](data/volatility-control-share.csv) | 8,200+ | since 1994 | a session: the share in stocks of a fund with a 10% volatility target |
| [`risk-on-risk-off.csv`](data/risk-on-risk-off.csv) | 4,900+ | since 2007 | a session: eight risky-against-safe comparisons and their total |
| [`macro-quadrants.csv`](data/macro-quadrants.csv) | 400+ | since 1993 | a month end: US growth and inflation, rising or falling, as known at the time |
| [`recession-probability.csv`](data/recession-probability.csv) | 770+ | since 1962 | a month: the yield-curve odds of a US recession twelve months later |

What each column means, and how it is worked out: [DICTIONARY.md](DICTIONARY.md).

## Use it

```python
import pandas as pd

base = "https://raw.githubusercontent.com/regimeforecast/market-regime-data/main/data/"
regimes = pd.read_csv(base + "sp500-regimes.csv", parse_dates=["date"], index_col="date")
volatility = pd.read_csv(base + "sp500-volatility.csv", parse_dates=["date"], index_col="date").squeeze()

# volatility over the 21 sessions after each call
after = volatility.shift(-21).reindex(regimes.index)
print(after.groupby(regimes["regime"]).median())
```

To December 16, 2026 that gives a median of 8.4% after Calm, 10.4% after Normal, 13.5% after Choppy and 20.4% after Crisis.

## Read this before relying on it

- **A regime says how turbulent a market is, not which way it will go.** A rise to Choppy or Crisis was not followed by a fall more often than
  any other day was.
- **Most of the regime history is a replay.** Calls published since December 2, 2026 are marked `live` and are never revised. Earlier ones are marked
  `replay`: the model was run on each past day with only the data available then.
- **A simpler number forecasts better.** The VIX explains more of the next month's volatility than these regimes do. The comparison is on the
  [track record](https://regimeforecast.com/track-record).
- **The corrections are few.** Thirteen falls, five of them of 20% or more, are too few for firm statistics.
- Prices themselves are not included: they belong to their publishers.

## Keep it current

`update.py` needs only Python. It downloads the nine files, and keeps the old copy of any that has different columns, fewer rows, or dates that
are repeated or out of order. A weekly job in this repository runs it.

## Terms and citation

You may use, share and adapt these files for any purpose, paid work included, with credit to RegimeForecast:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). `update.py` may be used without credit. They come without a guarantee of accuracy or availability, and nothing here is
investment advice.

> RegimeForecast (2026). US market regime and volatility data [data set]. https://github.com/regimeforecast/market-regime-data

Made by [RegimeForecast](https://regimeforecast.com/data). The code for a regime model you can run yourself is in
[market-regimes-hmm](https://github.com/regimeforecast/market-regimes-hmm). Found an error? Please open an issue.
