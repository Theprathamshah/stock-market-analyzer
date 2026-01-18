from src.loader import load_stock_data, filter_by_days
from src.indicators import sma, ema, support, resistance
from src.signals import breakout_signal
from src.plotter import plot_analysis

DATA_FILE = "data/AAPL.csv"
DAYS_BACK = 100
WINDOW = 20

dates, prices, volume = load_stock_data(DATA_FILE)
dates, prices, volume = filter_by_days(dates, prices, volume, DAYS_BACK)

sma20 = sma(prices, WINDOW)
ema20 = ema(prices, WINDOW)

support_levels = support(prices, WINDOW)
resistance_levels = resistance(prices, WINDOW)

breakouts = breakout_signal(
    prices,
    resistance_levels,
    ema20,
    volume
)

plot_analysis(
    dates,
    prices,
    sma20,
    ema20,
    support_levels,
    resistance_levels,
    volume,
    breakouts
)
