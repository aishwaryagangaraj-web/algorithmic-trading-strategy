import backtrader as bt


class EMARSI_Strategy(bt.Strategy):

    params = (
        ('fast_ma', 5),
        ('slow_ma', 20),
        ('rsi_period', 14),
        ('rsi_buy', 45),
        ('atr_period', 14),
        ('atr_multiplier', 1.5),
    )

    def __init__(self):

        self.fast_ma = bt.indicators.SMA(
            self.data.close,
            period=self.params.fast_ma
        )

        self.slow_ma = bt.indicators.SMA(
            self.data.close,
            period=self.params.slow_ma
        )

        self.rsi = bt.indicators.RSI(
            self.data.close,
            period=self.params.rsi_period
        )

        self.atr = bt.indicators.ATR(
            self.data,
            period=self.params.atr_period
        )

        self.crossover = bt.indicators.CrossOver(
            self.fast_ma,
            self.slow_ma
        )

        self.order = None
        self.stop_price = None

    def next(self):

        if self.order:
            return

        # BUY
        if not self.position:

            if (
                self.crossover > 0
                and self.rsi > self.params.rsi_buy
            ):

                self.order = self.buy()

                self.stop_price = (
                    self.data.close[0]
                    - (
                        self.atr[0]
                        * self.params.atr_multiplier
                    )
                )

        # SELL
        else:

            if (
                self.data.close[0]
                < self.stop_price
            ):

                self.order = self.sell()

            elif self.crossover < 0:

                self.order = self.sell()

    def notify_order(self, order):

        if order.status in [
            order.Completed,
            order.Canceled,
            order.Margin,
            order.Rejected
        ]:
            self.order = None