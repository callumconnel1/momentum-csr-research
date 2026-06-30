# Combining Momentum Indicators with Cross-Sectional Ranking to Predict Future Returns

## Research Question

Can momentum-based technical indicators improve future return prediction when combined with cross-sectional ranking across a stock universe?

## Core Idea

A normal momentum indicator, such as RSI, MACD, or past returns, looks at one asset in isolation.

Cross-sectional ranking compares that asset against the rest of the market at the same point in time.

The hypothesis is that an asset's momentum signal may be more useful when judged relative to the wider universe.

## Initial Hypothesis

Stocks with extreme momentum indicator values relative to the cross-section may show stronger forward return predictability than stocks selected using raw indicator thresholds alone.

## Planned Workflow

1. Download historical OHLCV data.
2. Calculate momentum indicators.
3. Cross-sectionally rank indicators across the universe each day.
4. Create forward return targets.
5. Analyse bucket returns, IC, rank IC, and long-short portfolios.
6. Backtest simple strategies with transaction costs.
7. Write up results.

## Project Structure

- data/raw: raw downloaded data
- data/processed: cleaned and feature-engineered data
- notebooks: exploratory notebooks
- scripts: runnable research scripts
- src/momentum_csr: reusable research code
- results: backtest and statistical outputs
- reports/figures: charts for final report
