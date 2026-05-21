# Algorithmic Trading Strategy Assignment

## Overview

This project implements a trend-following algorithmic trading strategy using Python and the Backtrader framework. The strategy was designed to identify medium-term bullish trends using moving average crossovers and momentum confirmation while managing downside risk using ATR-based stop-loss logic.

The project also includes:

- Historical backtesting
- Walk-forward analysis
- Robustness evaluation
- Risk management techniques
- Performance metrics tracking

---

# Strategy Components

The strategy combines multiple technical indicators to improve signal quality and reduce false entries.

## Indicators Used

### 1. SMA Crossover

- Fast SMA identifies short-term trend direction
- Slow SMA identifies long-term trend direction
- Buy signal occurs when Fast SMA crosses above Slow SMA
- Sell signal occurs when Fast SMA crosses below Slow SMA

### 2. RSI (Relative Strength Index)

RSI is used as a momentum confirmation filter.

- Avoids weak breakout signals
- Reduces unnecessary trades
- Confirms bullish momentum before entering positions

### 3. ATR (Average True Range)

ATR is used for dynamic risk management.

Benefits:
- Volatility-adjusted stop loss
- Better downside protection
- Adaptive risk control across changing market conditions

---

# Trading Logic

## Buy Conditions

A buy order is executed when:

- Fast SMA crosses above Slow SMA
- RSI is above the configured threshold

## Sell Conditions

A sell order is executed when:

- Fast SMA crosses below Slow SMA
- ATR-based stop loss is triggered

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Backtrader | Backtesting Framework |
| Pandas | Data Processing |
| yFinance | Historical Market Data |
| NumPy | Numerical Calculations |
| Matplotlib | Visualization |

---

# Project Structure

```text
algorithmic-trading-strategy/
│
├── data/
│   └── aapl.csv
│
├── results/
│   └── backtest_results.csv
│
├── strategies/
│   └── ema_strategy.py
│
├── main.py
├── walk_forward.py
├── robustness.py
├── requirements.txt
├── README.md