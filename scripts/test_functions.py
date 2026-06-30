from momentum_csr import features, data

tickers = ['AMD', 'AAPL', 'NVDA']

stock_data = data.get_ohlcv(tickers)

stock_data = features.calc_returns(stock_data, tickers)
stock_data = features.calc_log_returns(stock_data, tickers)

print(stock_data.tail())