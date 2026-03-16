# Stock Picker

AI-powered stock portfolio management: sentiment-driven stock selection validated with ML models, plus Interactive Brokers portfolio analysis and rebalancing.

## Features

### Stock Picker
1. Uses xAI's Grok API to generate sentiment-driven stock picks from current market conditions
2. Validates each pick with an ML ensemble (Random Forest, Gradient Boosting, Ridge Regression) using yfinance historical data
3. Engineers technical features: SMA, EMA, RSI, MACD, Bollinger Bands
4. Assigns confidence scores (High/Medium/Low) and a `trade_worthy` boolean
5. Constructs a diversified portfolio saved as JSON

### Portfolio Rebalancer
- Parses Interactive Brokers CSV statements
- Enriches holdings with live market data (sector, P/E, dividends)
- Analyses sector concentration against configurable constraints (max position 10%, max sector 30%)
- Generates AI-powered rebalancing recommendations via Grok

### IB Statement Parser
Reusable Python module for parsing Interactive Brokers activity statement CSVs into named tables (open positions, mark-to-market, account info, etc.).

## Tech Stack

Python, xAI/Grok API, yfinance, scikit-learn, pandas, numpy

## Files

| File | Description |
|------|-------------|
| `stock_picker_fixed.ipynb` | Main stock picker: sentiment + ML validation pipeline |
| `portfolio_rebalancer.ipynb` | IB portfolio analysis and rebalancing |
| `ib_statement_parser.py` | Reusable IB CSV parser module |
| `ib_statement_example.ipynb` | Parser usage examples |
