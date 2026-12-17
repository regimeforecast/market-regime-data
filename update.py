"""Download the current files from regimeforecast.com and check them before they replace the copies here.

Standard library only. A file is kept as it was if the new one has different columns, loses rows, has a date
out of order or repeated, or cannot be reached. `python update.py --check` checks the copies without downloading.
"""
import csv
import io
import sys
import urllib.request
from pathlib import Path

SITE = "https://regimeforecast.com/data/"
FOLDER = Path(__file__).parent / "data"
COLUMNS = {
    "sp500-regimes.csv": "date,regime,probability_pct,source",
    "sp500-volatility.csv": "date,sp500_realised_volatility_21d_pct",
    "stock-market-corrections.csv": "high_date,reached_10pct,low_date,fall_pct,days_high_to_low,days_low_to_recovery,recovered_date",
    "risk-on-risk-off.csv": "date,reading,points_of_8,SPY_vs_IEF,HYG_vs_IEF,IWM_vs_SPY,XLY_vs_XLP,EEM_vs_EFA,DBC_vs_GLD,dollar_weaker,sp500_quieter",
    "stock-bond-correlation.csv": "date,stock_bond_correlation_63d",
    "stock-bond-correlation-since-1980.csv": "month,stock_bond_correlation_63d,ten_year_yield_pct,source",
    "volatility-control-share.csv": "date,volatility_used_pct,share_in_stocks_pct",
    "macro-quadrants.csv": "date,quadrant,growth,inflation,latest_gdp_quarter,latest_inflation_month",
    "recession-probability.csv": "month,spread_pct_points,probability_pct,probability_is_for,month_was_in_recession",
}


def problems(name, text, before=None):
    """What is wrong with a file, as a list of sentences. Empty means it is fine."""
    rows = list(csv.reader(io.StringIO(text)))
    if not rows or ",".join(rows[0]) != COLUMNS[name]:
        return ["the columns are not the expected ones"]
    found, width = [], len(rows[0])
    if any(len(r) != width for r in rows[1:]):
        found.append("a row has the wrong number of values")
    dates = [r[0] for r in rows[1:]]
    ordered = sorted(dates, reverse=name == "stock-market-corrections.csv")     # the latest fall comes first in that file
    if dates != ordered or len(set(dates)) != len(dates):
        found.append("the dates are repeated or out of order")
    if before is not None and len(rows) < len(before.splitlines()):
        found.append("it has fewer rows than the copy here")
    return found


def main(check_only):
    bad = 0
    for name in COLUMNS:
        path = FOLDER / name
        before = path.read_text(encoding="utf-8") if path.exists() else None
        try:
            if check_only:
                text = before or ""
            else:
                request = urllib.request.Request(SITE + name, headers={"User-Agent": "market-regime-data"})
                text = urllib.request.urlopen(request, timeout=60).read().decode("utf-8").replace("\r\n", "\n")
            found = problems(name, text, None if check_only else before)
        except (OSError, UnicodeDecodeError) as error:
            found = [f"it could not be read ({type(error).__name__})"]
        if found:
            bad += 1
            print(f"{name}: NOT updated, " + "; ".join(found) if not check_only else f"{name}: " + "; ".join(found))
            continue
        if not check_only and text != before:
            path.write_text(text, encoding="utf-8", newline="\n")
        print(f"{name}: {len(text.splitlines()) - 1} rows, fine")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
