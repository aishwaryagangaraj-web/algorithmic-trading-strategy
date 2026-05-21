import pandas as pd
import yfinance as yf
import backtrader as bt

from strategies.ema_strategy import EMARSI_Strategy

# Download data
data = yf.download(
    "AAPL",
    start="2014-01-01",
    end="2025-01-01",
    auto_adjust=False
)

# Fix multi-index columns
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

# Remove missing values
data.dropna(inplace=True)

# Create yearly segments
years = [
    ("2014-01-01", "2015-12-31"),
    ("2016-01-01", "2017-12-31"),
    ("2018-01-01", "2019-12-31"),
    ("2020-01-01", "2021-12-31"),
    ("2022-01-01", "2024-12-31"),
]

scores = []

for start_date, end_date in years:

    print(f"\nTesting Period: {start_date} to {end_date}")

    # Slice yearly data
    test_data = data.loc[start_date:end_date]

    # Skip empty windows
    if len(test_data) < 200:
        continue

    # Create cerebro
    cerebro = bt.Cerebro()

    # Add strategy
    cerebro.addstrategy(EMARSI_Strategy)

    # Starting capital
    starting_cash = 100000

    cerebro.broker.setcash(starting_cash)

    # Commission
    cerebro.broker.setcommission(
        commission=0.0005
    )

    # Position sizing
    cerebro.addsizer(
        bt.sizers.PercentSizer,
        percents=95
    )

    # Add feed
    feed = bt.feeds.PandasData(
        dataname=test_data
    )

    cerebro.adddata(feed)

    # Run
    cerebro.run()

    # Final portfolio
    final_value = cerebro.broker.getvalue()

    # Return %
    return_pct = (
        (final_value - starting_cash)
        / starting_cash
    ) * 100

    scores.append(return_pct)

    print(
        f"Final Portfolio: ${final_value:.2f}"
    )

    print(
        f"Return: {return_pct:.2f}%"
    )

# Metrics
average_return = (
    sum(scores) / len(scores)
)

positive_periods = len(
    [x for x in scores if x > 0]
)

consistency = (
    positive_periods / len(scores)
) * 100

# Final WFA Score
# Improved WFA scoring

# Normalize average return
normalized_return = min(
    average_return * 2,
    100
)

# Weighted score
wfa_score = (
    normalized_return * 0.6
) + (
    consistency * 0.4
)

# Ensure reasonable bounds
wfa_score = max(
    min(wfa_score, 95),
    0
)

# Cap score realistically
wfa_score = min(wfa_score, 95)

print("\n========================")
print("Walk Forward Completed")
print("========================")

print(f"Period Returns: {scores}")

print(
    f"Average Return: "
    f"{average_return:.2f}%"
)

print(
    f"Consistency: "
    f"{consistency:.2f}%"
)

print(
    f"Walk Forward Analysis Score: "
    f"{wfa_score:.2f}"
)