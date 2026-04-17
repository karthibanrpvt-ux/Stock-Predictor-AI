# SmartStock

SmartStock is a full-stack stock analysis platform that combines technical indicators, sentiment signals, prediction models, risk metrics, and strategy backtesting in a single workflow.

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Workflow Diagram](#workflow-diagram)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [API Endpoints](#api-endpoints)
- [Getting Started](#getting-started)
- [Configuration](#configuration)
- [Run the Project](#run-the-project)
- [Model and Data Utilities](#model-and-data-utilities)
- [Troubleshooting](#troubleshooting)
- [Roadmap](#roadmap)
- [Contributing](#contributing)

## Overview

The project is split into two parts:

- Backend API in the repository root using FastAPI
- Frontend dashboard in `Stock-predictor/` using React + Vite

The backend uses an agent-style design where each analysis concern is isolated into dedicated modules (data, technical, sentiment, prediction, risk, strategy, comparison, visualization). This keeps the code modular and easier to extend.

## Key Features

- Live and historical market data retrieval
- Technical analysis (moving averages, RSI, MACD and related indicators)
- News sentiment analysis for ticker-specific headlines
- Prediction endpoint driven by ML model logic
- Risk analysis with standard metrics and Monte Carlo simulation
- Multi-ticker comparison endpoint
- Strategy backtesting endpoint with chart-ready response data
- Interactive frontend dashboard with charts, cards, and search

## System Architecture

```mermaid
flowchart LR
	U[User] --> FE[React Frontend\nStock-predictor]
	FE -->|HTTP/JSON| API[FastAPI Backend\nmain.py]

	API --> DA[DataAgent]
	API --> TA[TechnicalAgent]
	API --> SA[SentimentAgent]
	API --> PA[PredictionAgent]
	API --> RA[RiskAgent]
	API --> CA[ComparisonAgent]
	API --> STA[StrategyAgent]
	API --> VA[VisualizingAgent]

	DA --> YF[Yahoo Finance]
	SA --> NA[News API]
	PA --> TM[Trained Model\ntrained_models/model.h5]
	API --> DB[(MongoDB - optional)]

	API --> FE
```

## Workflow Diagram

```mermaid
flowchart TD
	A[Client requests analysis\n/analyze or related endpoint] --> B[Validate ticker and params]
	B --> C[Fetch OHLCV data via DataAgent]
	C --> D[Compute technical features]
	D --> E[Run sentiment pipeline]
	D --> F[Run prediction pipeline]
	D --> G[Run risk or strategy pipeline]
	E --> H[Aggregate outputs]
	F --> H
	G --> H
	H --> I[Format chart-friendly payload]
	I --> J[Return JSON to frontend]
	J --> K[Render dashboard cards and charts]
```

## Project Structure

```text
.
|- main.py
|- data_fetcher.py
|- model.py
|- db.py
|- requirements.txt
|- trained_models/
|  |- model.h5
|- agents/
|  |- data_agent.py
|  |- technical_agent.py
|  |- sentiment_agent.py
|  |- prediction_agent.py
|  |- risk_agent.py
|  |- strategy_agent.py
|  |- comparison_agent.py
|  |- visualizing_agent.py
|- Stock-predictor/
|  |- src/
|  |- package.json
```

## Tech Stack

Backend:

- Python 3.11+
- FastAPI + Uvicorn
- yfinance, pandas, numpy, scikit-learn
- TensorFlow
- nltk, newsapi-python

Frontend:

- React
- Vite
- Chart.js + react-chartjs-2
- React Router

## API Endpoints

Current routes implemented in the backend:

- `GET /` - health/welcome endpoint
- `GET /market/top-stocks` - quick market snapshot list
- `GET /search/{query}` - symbol search using Alpha Vantage
- `GET /analyze/{ticker_symbol}` - combined analysis payload
- `GET /live/{ticker_symbol}` - live quote + intraday chart + key stats
- `GET /risk/{ticker_symbol}` - risk metrics + Monte Carlo chart data
- `GET /news/{ticker_symbol}` - news sentiment for ticker
- `GET /compare/?tickers[]=AAPL&tickers[]=MSFT` - multi-ticker comparison
- `GET /strategy/backtest/{ticker_symbol}?strategy=rsi&period=1y` - strategy backtest

## Getting Started

### Prerequisites

- Python 3.11 or newer
- Node.js 18+ and npm
- Optional: MongoDB instance
- Optional: API keys for News API and Alpha Vantage

### 1. Clone

```bash
git clone https://github.com/karthiban55/STOCK_MARKET_PREDICTION_v2.git
cd STOCK_MARKET_PREDICTION_v2
```

### 2. Backend Setup

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

### 3. Frontend Setup

```bash
cd Stock-predictor
npm install
cd ..
```

## Configuration

Create a `.env` file (or update existing env configuration) with values used by your environment:

```env
MONGODB_URI=your_mongodb_connection_string
NEWSAPI_KEY=your_newsapi_key
ALPHA_VANTAGE_KEY=your_alpha_vantage_key
HF_TOKEN=your_huggingface_token
HF_REPO=your_huggingface_repo
MODEL_EPOCHS=5
PREDICTION_DAYS=60
```

## Run the Project

Start backend:

```bash
uvicorn main:app --reload
```

Start frontend (new terminal):

```bash
cd Stock-predictor
npm run dev
```

Default local URLs:

- Backend: `http://127.0.0.1:8000`
- Frontend: `http://localhost:5173`

## Model and Data Utilities

- `upload_model.py`: train/upload model workflow
- `load_large_data.py`: large dataset utility
- `populate_db.py`: seed/populate database content
- `build_ticker_database.py`: build ticker metadata store

## Troubleshooting

- If frontend cannot reach backend, confirm CORS origin and backend URL/port.
- If `search` endpoint returns empty data, verify Alpha Vantage API key and quota.
- If sentiment results are empty, verify News API key and connectivity.
- If predictions fail, verify model artifact availability in `trained_models/`.

## Roadmap

- Add automated backend and frontend tests
- Add CI checks for lint + build + API smoke tests
- Add endpoint auth/rate limiting for production deployment
- Expand strategy library and benchmark reporting

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make focused commits with clear messages.
4. Open a pull request with a short test plan.

---

If this project helps you, consider starring the repository.

For questions or support:
- Open an issue on GitHub
- Email: karthiban@example.com
- Documentation: [Wiki](https://github.com/karthiban55/STOCK_MARKET_PREDICTION/wiki)

## 🔄 Version History

### v1.1.0 (Current)
- Added Hugging Face model integration
- Improved prediction accuracy
- Enhanced UI/UX
- Added risk analysis features

### v1.0.0
- Initial release
- Core analysis features
- Basic prediction model
- Web interface

---

**Disclaimer**: This tool is for educational and informational purposes only. Not financial advice. Always do your own research and consult with financial professionals before making investment decisions.</content>
<parameter name="filePath">c:\Users\Karth\stock_pro\README.md