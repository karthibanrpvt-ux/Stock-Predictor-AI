# Stock Predictor: Project Overview

## What this project is
Stock Predictor is a full-stack application for stock analysis and forecasting.
It combines market data retrieval, technical indicators, news sentiment, risk analysis, strategy guidance, and price prediction into one API + dashboard workflow.

## High-level architecture
- Backend: FastAPI service in the repository root.
- Frontend: React + Vite application in Stock-predictor.
- Data sources: Yahoo Finance (market data), News API (news/sentiment), optional external APIs.
- Storage: MongoDB for selected persisted data.
- Model layer: TensorFlow/Keras LSTM model (local + Hugging Face integration via helper scripts).

## Core backend modules
- main.py: FastAPI app entry point and route definitions.
- data_fetcher.py: Market data retrieval and preprocessing.
- model.py: Prediction/model-related logic.
- db.py: Database connectivity/utilities.
- run_analysis.py and mapreduce_analysis.py: analysis pipeline scripts.
- populate_db.py and build_ticker_database.py: data/ticker bootstrapping utilities.

### Agent layer (modular analysis)
Located in agents/:
- data_agent.py: Fetch and prepare stock data.
- technical_agent.py: Compute indicators (RSI, MACD, moving averages, etc.).
- sentiment_agent.py: Score market/news sentiment.
- prediction_agent.py: Generate model-based predictions.
- risk_agent.py: Volatility/risk metrics.
- strategy_agent.py: Strategy suggestions based on analysis outputs.
- comparison_agent.py: Multi-stock comparison workflows.
- visualizing_agent.py: Visualization-oriented response shaping.

## Frontend structure
Located in Stock-predictor/src/:
- pages/: App-level screens (Home, Compare, Predict, Risk, Strategy, News).
- components/: Reusable UI blocks (charts, cards, search, ticker tape, loaders).
- utils/: Shared helper functions.
- main.jsx / App.jsx: application bootstrap and routing shell.

## Typical request/data flow
1. User opens dashboard page in frontend.
2. Frontend calls backend endpoint for ticker or analysis.
3. Backend orchestrates agent modules:
   - data collection
   - technical analysis
   - sentiment analysis
   - prediction
   - risk/strategy synthesis
4. Backend returns aggregated JSON.
5. Frontend renders charts/cards/lists from returned payloads.

## Key data and artifact files
- tickers.json, fake_tickers.json, ticker_database.json: symbol/reference datasets.
- news.json, fake_news.json: news samples/testing data.
- ohlcv.json: sample OHLCV structure/data.
- trained_models/model.h5: local trained model artifact.

## Local development
### Backend
1. Create/activate Python virtual environment.
2. Install dependencies:
   - pip install -r requirements.txt
3. Start API:
   - python -m uvicorn main:app --reload
4. API URL:
   - http://127.0.0.1:8000

### Frontend
1. Go to frontend folder:
   - cd Stock-predictor
2. Install dependencies:
   - npm install
3. Start dev server:
   - npm run dev
4. App URL:
   - http://localhost:5173

## Environment/config expected
Create a .env in the project root with values like:
- MONGODB_URI
- NEWSAPI_KEY
- ALPHA_VANTAGE_KEY (optional)
- HF_TOKEN
- HF_REPO
- MODEL_EPOCHS (optional)
- PREDICTION_DAYS (optional)

## Scripts and utility entry points
- upload_model.py: train/upload model workflow.
- load_large_data.py: large dataset loading utility.
- scripts/test_mongo.py: MongoDB connectivity test.

## Current status snapshot
- Backend and frontend can run concurrently in development mode.
- Backend health endpoint responds successfully.
- Frontend serves via Vite dev server.

## Suggested next improvements
- Add automated tests for each analysis agent.
- Add API schema examples and endpoint-level docs in README.
- Add centralized config validation at startup.
- Add CI checks for backend lint/tests + frontend build/lint.
