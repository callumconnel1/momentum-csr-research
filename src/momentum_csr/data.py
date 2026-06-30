import yfinance as yf
import pandas as pd

def get_ohlcv(tickers: list[str],
              period: str = 'max', 
              interval: str = '1d', 
              start_date: str | None = None, 
              end_date: str | None = None, 
              auto_adjust: bool = True) -> pd.DataFrame:


    """
    
    Takes a list of tickers and downloads
    OHLCV data from Yahoo Finance then 
    returns that data as a pd.DataFrame
    with DateTime index

    """

    data = yf.download(tickers,
                       period=period, 
                       interval=interval, 
                       start=start_date, end=end_date, 
                       auto_adjust=auto_adjust)

    return data


