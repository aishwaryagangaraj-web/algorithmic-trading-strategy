import backtrader as bt
import yfinance as yf
import pandas as pd

from strategies.ema_strategy import EMARSI_Strategy

# Download stock data
data = yf.download(
    "AAPL",
    start="2019-01-01",
    end="2025-01-01",
    auto_adjust=False
)

# Fix multi-index columns
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(0)

# Remove NaN values
data.dropna(inplace=True)

# Save CSV
data.to_csv("data/aapl.csv")

# Create Cerebro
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

# Add analyzers
cerebro.addanalyzer(
    bt.analyzers.DrawDown,
    _name='drawdown'
)

cerebro.addanalyzer(
    bt.analyzers.Returns,
    _name='returns'
)

cerebro.addanalyzer(
    bt.analyzers.SharpeRatio,
    _name='sharpe'
)

# Add data feed
feed = bt.feeds.PandasData(
    dataname=data
)

cerebro.adddata(feed)

print(
    f"Starting Portfolio Value: "
    f"${cerebro.broker.getvalue():.2f}"
)

# Run strategy
results = cerebro.run()

strategy = results[0]

final_value = cerebro.broker.getvalue()

print(
    f"Final Portfolio Value: "
    f"${final_value:.2f}"
)

# Return %
return_pct = (
    (final_value - starting_cash)
    / starting_cash
) * 100

# Drawdown
drawdown = (
    strategy.analyzers
    .drawdown
    .get_analysis()
)

max_drawdown = drawdown.max.drawdown

# Sharpe Ratio
sharpe = (
    strategy.analyzers
    .sharpe
    .get_analysis()
)

print(f"Percentage Return: {return_pct:.2f}%")
print(f"Maximum Drawdown: {max_drawdown:.2f}%")

if sharpe.get('sharperatio'):
    print(
        f"Sharpe Ratio: "
        f"{sharpe['sharperatio']:.2f}"
    )

# Save results
results_df = pd.DataFrame({
    "Metric": [
        "Starting Capital",
        "Final Portfolio",
        "Return %",
        "Maximum Drawdown"
    ],
    "Value": [
        starting_cash,
        round(final_value, 2),
        round(return_pct, 2),
        round(max_drawdown, 2)
    ]
})

results_df.to_csv(
    "results/backtest_results.csv",
    index=False
)

print(
    "\nResults saved to "
    "results/backtest_results.csv"
)

# Plot
cerebro.plot()