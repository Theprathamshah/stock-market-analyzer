import numpy as np
import matplotlib.pyplot as plt

from src.loader import load_stock_data
from src.indicators import (
    simple_moving_average,
    daily_returns,
    volatility
)
from src.signals import breakout_signal
from src.benchmark import numpy_vs_loop


prices, volume, dates = load_stock_data("./data/AAPL.csv")


sma_20 = simple_moving_average(prices, 20)
returns = daily_returns(prices) 
vol = volatility(returns)


breakouts = breakout_signal(prices)


loop_time, numpy_time = numpy_vs_loop(prices)

print(f"Loop Time   : {loop_time:.6f}s")
print(f"NumPy Time  : {numpy_time:.6f}s")


plt.figure(figsize=(12,6))
plt.plot(prices, label="Price")
plt.plot(range(19, len(sma_20)+19), sma_20, label="SMA 20")
plt.scatter(
    np.where(breakouts)[0],
    prices[breakouts],
    color="red",
    label="Breakout",
    s=10
)
plt.legend()
plt.title("Stock Analysis (NumPy Core)")
plt.show()
