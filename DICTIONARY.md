# What each column means

Dates are US sessions, written as year-month-day. "SPY", "IEF" and so on are the funds whose closing prices each figure is worked out from.

## stock-market-corrections.csv
Falls of 10% or more in SPY's closing price, without dividends, from a record close until the record is regained. Newest first.

| Column | Meaning |
|---|---|
| `high_date` | the record close the fall began from |
| `reached_10pct` | the first close 10% or more below it |
| `low_date` | the lowest close (so far, if the fall is not over) |
| `fall_pct` | how far the lowest close was below the record, in percent |
| `days_high_to_low` | calendar days |
| `days_low_to_recovery` | calendar days; empty while the record has not been regained |
| `recovered_date` | the first close at or above the old record; empty if none yet |

SPY can differ from the index by a few tenths of a point: late 2018 was 20.2% in the fund and 19.8% in the index.

## sp500-volatility.csv
`sp500_realised_volatility_21d_pct`: the standard deviation of SPY's last 21 daily changes, times the square root of 252, in percent.

## sp500-regimes.csv

| Column | Meaning |
|---|---|
| `regime` | Calm, Normal, Choppy or Crisis, from a hidden Markov model of volatility ([method](https://regimeforecast.com/methodology)) |
| `probability_pct` | the model's own certainty about that day; not the odds of anything happening next |
| `source` | `live`: published that day. `replay`: worked out later with only the data available that day |

## stock-bond-correlation.csv
`stock_bond_correlation_63d`: the correlation of the daily changes of SPY and IEF (7-10 year Treasuries) over the last 63 sessions.

## stock-bond-correlation-since-1980.csv

| Column | Meaning |
|---|---|
| `stock_bond_correlation_63d` | the same correlation at the end of the month |
| `ten_year_yield_pct` | the month's average 10-year Treasury yield |
| `source` | `index`: the S&P 500 index against the 10-year yield with its sign turned round. `funds`: SPY and IEF, from March 2012 |

The last row is the month so far.

## volatility-control-share.csv

| Column | Meaning |
|---|---|
| `volatility_used_pct` | the higher of two weighted averages of SPY's squared daily moves (daily weights 0.94 and 0.97), as a yearly rate |
| `share_in_stocks_pct` | 10 divided by that volatility, as a percentage, at most 150 |

It is arithmetic on one published formula, not a measure of anyone's money. Real funds differ in target, ceiling and formula.

## risk-on-risk-off.csv

| Column | Meaning |
|---|---|
| `reading` | Risk-on (6 points or more), Risk-off (2 or fewer) or Mixed |
| `points_of_8` | how many of the eight signals are on the risky side |
| `A_vs_B` columns | 1 if A, the riskier of the two, did better than B over the last 21 sessions, otherwise 0 |
| `dollar_weaker` | 1 if the dollar fund UUP fell over the last 21 sessions |
| `sp500_quieter` | 1 if the S&P 500's 21-session volatility is lower than it was 21 sessions before |

## macro-quadrants.csv

| Column | Meaning |
|---|---|
| `quadrant` | the name for the pair: growth and inflation each rising or falling |
| `growth`, `inflation` | `rising` or `falling`, from the figures that had been published by that date, later revisions left out |
| `latest_gdp_quarter`, `latest_inflation_month` | the newest figures known on that date |

The quadrants sorted past returns well only with hindsight. They are a map, not a signal.

## recession-probability.csv

| Column | Meaning |
|---|---|
| `spread_pct_points` | the 10-year Treasury yield minus the 3-month bill rate, averaged over the month |
| `probability_pct` | the New York Fed's published yield-curve formula applied to it |
| `probability_is_for` | the month the odds are for, twelve months later |
| `month_was_in_recession` | 1 if the month itself was inside a recession dated by the NBER |

It can differ slightly from the New York Fed's own figure. The curve was inverted from late 2022 to 2024 without a recession dated within a year.
