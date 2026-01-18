import numpy as np
import datetime as dt

def load_stock_data(filepath):
    data = np.genfromtxt(
        filepath,
        delimiter=",",
        skip_header=1,
        dtype=None,
        encoding="utf-8"
    )

    dates = np.array([dt.datetime.strptime(d, "%Y-%m-%d") for d in data["f0"]])
    close = data["f4"].astype(float)
    volume = data["f6"].astype(float)

    return dates, close, volume


def filter_by_days(dates, prices, volume, days):
    cutoff = dates[-1] - dt.timedelta(days=days)
    mask = dates >= cutoff
    return dates[mask], prices[mask], volume[mask]
