"""Fetch current prices from Yahoo Finance and write data/performance.json.

For each report in data/reports.json, the return is measured from the report's
price (the close on price_date) to the latest close. The S&P 500 return uses SPY
over the same period.
"""
import json
import math
from datetime import date, timedelta
from pathlib import Path

import yfinance as yf

ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "data" / "reports.json"
OUT = ROOT / "data" / "performance.json"
BENCHMARK = "SPY"


def closes(ticker, start):
    hist = yf.Ticker(ticker).history(start=start, auto_adjust=False)
    hist = hist[hist["Close"].notna()]
    if hist.empty:
        raise RuntimeError(f"No price history for {ticker}")
    return hist["Close"]


def close_on_or_before(series, day):
    eligible = series[series.index.date <= day]
    if eligible.empty:
        return float(series.iloc[0])
    return float(eligible.iloc[-1])


def main():
    reports = json.loads(REPORTS.read_text())
    earliest = min(date.fromisoformat(r["price_date"]) for r in reports) - timedelta(days=10)
    spy = closes(BENCHMARK, earliest.isoformat())
    stocks = {}
    as_of = None
    for r in reports:
        day = date.fromisoformat(r["price_date"])
        px = closes(r["ticker"], earliest.isoformat())
        current = float(px.iloc[-1])
        last_day = px.index[-1].date()
        spy_start = close_on_or_before(spy, day)
        spy_now = close_on_or_before(spy, last_day)
        stock_ret = current / r["price"] - 1
        spy_ret = spy_now / spy_start - 1
        if any(math.isnan(x) for x in (current, stock_ret, spy_ret)):
            raise RuntimeError(f"Bad data for {r['ticker']}")
        stocks[r["ticker"]] = {
            "current_price": round(current, 2),
            "return": round(stock_ret, 4),
            "spy_return": round(spy_ret, 4),
            "excess_return": round(stock_ret - spy_ret, 4),
        }
        as_of = max(as_of, last_day) if as_of else last_day
    OUT.write_text(json.dumps({"as_of": as_of.isoformat(), "benchmark": BENCHMARK, "stocks": stocks}, indent=2) + "\n")
    print(OUT.read_text())


if __name__ == "__main__":
    main()
