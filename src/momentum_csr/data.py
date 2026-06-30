import yfinance as yf
import pandas as pd
import numpy as np

def get_ohlcv(tickers: list[str],
              period: str = 'max', 
              interval: str = '1d', 
              start_date: str | None = None, 
              end_date: str | None = None, 
              auto_adjust: bool = True) -> pd.DataFrame:


    """
    
    TAKES A LIST OF TICKERS AND RETURNS OHLCV FROM
    YAHOO FINANCE DATA IN A PANDAS DATAFRAME
    
    """

    data = yf.download(tickers,
                       period=period, 
                       interval=interval, 
                       start=start_date, end=end_date, 
                       auto_adjust=auto_adjust)

    return data


