import pandas as pd
import numpy as np

def calc_returns(data: pd.DataFrame, tickers: list[str]) -> pd.DataFrame:

    """
    
    Calculate one day returns

    """

    data = data.copy()

    for i in tickers:
        data[("Returns", i)] = data[("Close", i)].pct_change()
    
    return data


def calc_log_returns(data: pd.DataFrame, tickers: list[str]) -> pd.DataFrame:

    """

    Calculate one day logarithmic returns

    """

    data = data.copy()

    for i in tickers:
        data[("Log Returns", i)] = np.log(data[("Close", i)] / data[("Close", i)].shift(1))

    return data