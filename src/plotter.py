import matplotlib.pyplot as plt

def plot_analysis(
    dates,
    prices,
    sma,
    ema,
    support,
    resistance,
    volume,
    breakouts
):
    fig, axs = plt.subplots(2, 1, figsize=(14, 9), sharex=True)

    axs[0].plot(dates, prices, label="Price", color="blue")
    axs[0].plot(dates[len(dates)-len(sma):], sma, label="SMA20", color="orange")
    axs[0].plot(dates, ema, label="EMA20", color="purple")

    axs[0].plot(dates, support, "--", color="red", label="Support")
    axs[0].plot(dates, resistance, "--", color="green", label="Resistance")

    axs[0].scatter(
        dates[breakouts],
        prices[breakouts],
        color="green",
        marker="^",
        s=80,
        label="Breakout"
    )

    axs[0].legend()
    axs[0].grid(True)
    axs[0].set_title("Stock Price Analysis")

    axs[1].bar(dates, volume, color="gray", alpha=0.5)
    axs[1].set_title("Volume")
    axs[1].grid(True)

    plt.tight_layout()
    plt.show()
