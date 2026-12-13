import numpy as np


def inventory_statistics(stock_values):
    values = np.array(stock_values)

    return {
        "total": np.sum(values),
        "average": np.mean(values),
        "maximum": np.max(values),
        "minimum": np.min(values)
    }