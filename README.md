# Silver Platform

This repository is being transformed from the original Silver Tracker into a production-grade trading platform foundation.

## Current status

Implemented modules 1 to 5:

- FastAPI backend scaffold
- PostgreSQL-ready SQLAlchemy models and schema
- Repository pattern foundation
- Live market data ingestion and read APIs for silver, gold, crude oil, DXY, US10Y, Bitcoin, Nifty, and Bank Nifty
- Technical indicator engine with EMA, SMA, VWAP, RSI, MACD, ATR, ADX, Bollinger Bands, Ichimoku, Pivot Points, SuperTrend, and Fibonacci
- Indicator API exposed through FastAPI
- AI signal engine with BUY, SELL, HOLD output, confidence, target, stop loss, and sentiment-aware scoring
- Signal API exposed through FastAPI
- Risk management engine with position sizing, daily loss limits, drawdown controls, kill switch logic, trailing stop, and breakeven stop
- Risk API exposed through FastAPI
- Backtesting engine with win rate, Sharpe ratio, Sortino ratio, profit factor, max drawdown, average trade, equity curve, and trade log
- Backtest API exposed through FastAPI
- Basic structured logging around the backend services
- Structured logging and environment-based configuration
- Docker Compose for PostgreSQL and Redis
- Backend tests for health, market sync, indicator calculations, signal generation, risk management, and backtesting
- Architecture documentation

## Existing tracker

The original Silver Tracker scripts and reports are still present while the platform is being expanded.

## Run the existing tracker

```powershell
& "C:/Users/Shrey Jain/AppData/Local/Python/pythoncore-3.14-64/python.exe" "c:/Users/Shrey Jain/Desktop/New folder/SHREYS SUMMER PROJECTS/silver/run_tracker.py" --once
```

## Run the backend

```powershell
Set-Location "c:/Users/Shrey Jain/Desktop/New folder/SHREYS SUMMER PROJECTS/silver/backend"
& "C:/Users/Shrey Jain/AppData/Local/Python/pythoncore-3.14-64/python.exe" -m uvicorn app.main:app --reload
```

## Run the tests

```powershell
Set-Location "c:/Users/Shrey Jain/Desktop/New folder/SHREYS SUMMER PROJECTS/silver/backend"
$env:PYTHONPATH = "."
& "C:/Users/Shrey Jain/AppData/Local/Python/pythoncore-3.14-64/python.exe" -m unittest discover "../tests/backend"
```

## Next platform module

The next step is paper trading, which will use the same risk and signal stack to simulate live execution, balances, commissions, and open/closed positions.
# Silver Tracker

This project monitors silver prices, computes support/resistance, and produces a daily report with buy/sell, breakout, and breakdown levels in dollars.

It also pulls recent silver-related headlines and generates an HTML report with a chart that marks the key price levels.

## What it does

- Fetches daily silver price history from Yahoo Finance.
- Pulls recent silver news from Google News RSS.
- Calculates support, resistance, buy point, sell point, breakout point, and breakdown point.
- Generates an HTML report with a proper graph and dollar-level markers.
- Optionally emails the report if SMTP settings are configured.

## Run it

```powershell
"C:/Users/Shrey Jain/AppData/Local/Python/pythoncore-3.14-64/python.exe" run_tracker.py --once
```

## Watch mode

Run every N minutes:

```powershell
"C:/Users/Shrey Jain/AppData/Local/Python/pythoncore-3.14-64/python.exe" run_tracker.py --watch 60
```

## Output

- HTML report: `reports/silver_report_YYYY-MM-DD.html`
- Text summary: `reports/latest_report.txt`

## Optional email setup

Set these environment variables before running:

- `SMTP_HOST`
- `SMTP_PORT`
- `SMTP_USERNAME`
- `SMTP_PASSWORD`
- `ALERT_FROM`
- `ALERT_TO`

## Optional overrides

- `SILVER_SYMBOL` defaults to `SI=F`
- `SILVER_FALLBACK_SYMBOL` defaults to `XAGUSD=X`
- `SILVER_NEWS_QUERY` defaults to `silver OR xag OR xagusd`
- `SILVER_LOOKBACK_DAYS` defaults to `60`
- `SILVER_SUPPORT_WINDOW` defaults to `20`

## Notes

The buy and sell points are derived levels for tracking and alerting, not financial advice.
