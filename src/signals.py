import numpy as np

def breakout_signal(prices, resistance, sma, volume, volume_multiplier=1.5):
    avg_volume = np.mean(volume)
    breakouts = []

    for i in range(len(prices)):
        if (
            not np.isnan(resistance[i]) and
            prices[i] > resistance[i] and
            prices[i] > sma[i] and
            volume[i] > volume_multiplier * avg_volume
        ):
            breakouts.append(i)

    return np.array(breakouts, dtype=int)

