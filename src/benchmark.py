import numpy as np
import time

def numpy_vs_loop(prices):
    start = time.time()
    result_loop = []
    for p in prices:
        result_loop.append(p * 1.1)
    loop_time = time.time() - start

    start = time.time()
    result_np = prices * 1.1
    numpy_time = time.time() - start

    return loop_time, numpy_time
