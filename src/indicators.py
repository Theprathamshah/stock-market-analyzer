import numpy as np

def sma(prices, window=20):
    return np.convolve(prices, np.ones(window)/window, mode="valid")


def ema(prices, window=20):
    alpha = 2 / (window + 1)
    ema = np.zeros_like(prices)
    ema[0] = prices[0]

    for i in range(1, len(prices)):
        ema[i] = alpha * prices[i] + (1 - alpha) * ema[i - 1]

    return ema


def daily_returns(prices):
    return np.diff(prices) / prices[:-1]


def volatility(returns, window=20):
    return np.sqrt(
        np.convolve(returns**2, np.ones(window)/window, mode="valid")
    )


def support(prices, lookback=20):
    levels = np.full(len(prices), np.nan)
    for i in range(lookback, len(prices)):
        levels[i] = np.min(prices[i-lookback:i])
    return levels


def resistance(prices, lookback=20):
    levels = np.full(len(prices), np.nan)
    for i in range(lookback, len(prices)):
        levels[i] = np.max(prices[i-lookback:i])
    return levels
